"""Interface en ligne de commande du projet."""

import argparse
import random
import subprocess
import sys

from .common import ROOT_DIR, print_json
from .experiments import run_deep_dive, run_required
from .instances import InstanceError, load_instance
from .policies import choose_candidate, softmax_probabilities
from .qualities import raw_qualities
from .solver import solve
from .validator import validate_selection


def parse_selection(value):
    if value.strip() == "":
        return []
    try:
        return [int(item.strip()) for item in value.split(",")]
    except ValueError:
        raise argparse.ArgumentTypeError("Indices entiers séparés par des virgules attendus.")


def verify_sampling(seed, draws):
    instance = load_instance("cours_3")
    scores = raw_qualities(instance, "densite")
    candidates = [0, 1, 2]
    probabilities = softmax_probabilities(candidates, scores, 0.10)
    rng = random.Random(seed)
    counts = [0, 0, 0]
    for _ in range(draws):
        counts[choose_candidate(candidates, rng, "softmax", scores, 0.10)] += 1
    rows = []
    for index, probability in enumerate(probabilities):
        frequency = counts[index] / draws
        rows.append({"objet": instance["noms"][index], "qualite": scores[index],
                     "probabilite": probability, "frequence": frequency,
                     "ecart_absolu": abs(frequency - probability)})
    return {"seed": seed, "tirages": draws,
            "somme_probabilites": sum(probabilities), "resultats": rows}


def build_parser():
    parser = argparse.ArgumentParser(description="Sac à dos 0-1")
    sub = parser.add_subparsers(dest="command")
    validate_cmd = sub.add_parser("validate")
    validate_cmd.add_argument("--instance", required=True)
    validate_cmd.add_argument("--selection", required=True, type=parse_selection)
    solve_cmd = sub.add_parser("solve")
    solve_cmd.add_argument("--instance", required=True)
    solve_cmd.add_argument("--policy", choices=("uniforme", "glouton", "softmax"), required=True)
    solve_cmd.add_argument("--quality", choices=("valeur", "densite"), default="densite")
    solve_cmd.add_argument("--temperature", type=float)
    solve_cmd.add_argument("--seed", type=int, required=True)
    solve_cmd.add_argument("--budget", type=int, required=True)
    sample_cmd = sub.add_parser("verify-sampling")
    sample_cmd.add_argument("--seed", type=int, default=101)
    sample_cmd.add_argument("--draws", type=int, default=100000)
    experiment_cmd = sub.add_parser("experiment")
    experiment_cmd.add_argument("--suite", choices=("required", "approfondissement"), required=True)
    sub.add_parser("verify-all")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    if not args.command:
        build_parser().print_help()
        return 2
    try:
        if args.command == "validate":
            print_json(validate_selection(load_instance(args.instance), args.selection))
        elif args.command == "solve":
            if args.policy == "glouton" and args.temperature not in (None, 0.0):
                raise ValueError("La température gloutonne doit être 0.")
            if args.policy == "softmax" and (args.temperature is None or args.temperature <= 0):
                raise ValueError("Softmax exige une température strictement positive.")
            result = solve(load_instance(args.instance), random.Random(args.seed), args.budget,
                           args.policy, args.quality, args.temperature, args.policy != "uniforme")
            print_json(result)
        elif args.command == "verify-sampling":
            if args.draws <= 0:
                raise ValueError("draws doit être strictement positif.")
            print_json(verify_sampling(args.seed, args.draws))
        elif args.command == "experiment":
            if args.suite == "required":
                result = run_required()
                print_json({"best": result["best"], "outputs": ["results/cours_3.csv", "results/qualite_6.csv", "results/compromis_10.csv", "figures/taux-succes-temperature.svg"]})
            else:
                print_json({"rows": len(run_deep_dive()), "output": "results/approfondissement.csv"})
        elif args.command == "verify-all":
            test = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], cwd=str(ROOT_DIR))
            if test.returncode:
                return test.returncode
            result = run_required()
            sampling = verify_sampling(101, 100000)
            if max(row["ecart_absolu"] for row in sampling["resultats"]) > 0.01:
                raise RuntimeError("Écart de fréquence supérieur à 1 point.")
            print_json({"tests": "OK", "experiences": "OK", "sampling": "OK", "best": result["best"]})
        return 0
    except (InstanceError, ValueError, RuntimeError) as exc:
        print("Erreur: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
