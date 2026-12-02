"""Protocole expérimental reproductible."""

import math
import random

from .chart import write_temperature_svg
from .common import FIGURES_DIR, RESULTS_DIR, ensure_output_directories
from .csv_output import write_results
from .instances import load_instance
from .solver import run_attempt


SEEDS = (101, 202, 303)
ATTEMPTS = 300


def measure(instance, policy, seed, attempts=ATTEMPTS, quality="", temperature="", normalized=False):
    rng = random.Random(seed)
    successes = 0
    for _ in range(attempts):
        result = run_attempt(instance, rng, policy, quality or "densite",
                             None if temperature == "" else temperature, normalized)
        successes += int(result["succes"])
    return {
        "instance": instance["nom"], "policy": policy, "quality": quality,
        "temperature": temperature, "normalized": str(bool(normalized)).lower(),
        "seed": seed, "attempts": attempts, "successes": successes,
        "failures": attempts - successes, "success_rate": successes / attempts,
    }


def run_cours_3():
    instance = load_instance("cours_3")
    return [measure(instance, "uniforme", seed) for seed in SEEDS]


def run_qualite_6():
    instance = load_instance("qualite_6")
    configs = [("uniforme", "", "", False),
               ("glouton", "valeur", 0, True),
               ("glouton", "densite", 0, True)]
    return [measure(instance, p, seed, quality=q, temperature=t, normalized=n)
            for p, q, t, n in configs for seed in SEEDS]


def run_compromis_10():
    instance = load_instance("compromis_10")
    configs = [("uniforme", "", "", False), ("glouton", "densite", 0, True)]
    configs += [("softmax", "densite", t, True) for t in (0.05, 0.15, 0.30, 0.70, 2.0)]
    return [measure(instance, p, seed, quality=q, temperature=t, normalized=n)
            for p, q, t, n in configs for seed in SEEDS]


def aggregate(rows):
    groups = {}
    for row in rows:
        key = (row["policy"], row["quality"], row["temperature"])
        group = groups.setdefault(key, {"successes": 0, "attempts": 0})
        group["successes"] += row["successes"]
        group["attempts"] += row["attempts"]
    return [{"policy": key[0], "quality": key[1], "temperature": key[2],
             "successes": value["successes"], "attempts": value["attempts"],
             "success_rate": value["successes"] / value["attempts"]}
            for key, value in groups.items()]


def best_setting(rows):
    return max(aggregate(rows), key=lambda item: item["success_rate"])


def run_required(write_files=True):
    ensure_output_directories()
    cours, quality, compromise = run_cours_3(), run_qualite_6(), run_compromis_10()
    if write_files:
        write_results(RESULTS_DIR / "cours_3.csv", cours)
        write_results(RESULTS_DIR / "qualite_6.csv", quality)
        write_results(RESULTS_DIR / "compromis_10.csv", compromise)
        write_temperature_svg(FIGURES_DIR / "taux-succes-temperature.svg", compromise)
    return {"cours_3": cours, "qualite_6": quality,
            "compromis_10": compromise, "best": best_setting(compromise)}


def run_deep_dive(write_files=True):
    rows = []
    for family in ("independante", "correlee"):
        for size in (12, 24, 48):
            base = load_instance("{}_{}".format(family, size))
            for fraction in (0.70, 0.90, 1.00):
                instance = dict(base)
                instance["cible"] = int(math.ceil(base["optimum"] * fraction))
                instance["nom"] = "{}_{}_{}".format(family, size, int(fraction * 100))
                configs = [("uniforme", "", "", False),
                           ("glouton", "densite", 0, True),
                           ("softmax", "densite", 0.15, True)]
                for p, q, t, n in configs:
                    for seed in SEEDS:
                        rows.append(measure(instance, p, seed, quality=q, temperature=t, normalized=n))
    if write_files:
        write_results(RESULTS_DIR / "approfondissement.csv", rows)
    return rows
