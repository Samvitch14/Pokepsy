"""Tentative uniforme et solveur à budget — contribution d'Aurélien."""

from .validator import validate_selection


def admissible_candidates(instance, selected):
    """Retourne les objets inutilisés qui tiennent encore dans le sac."""
    selected_set = set(selected)
    current_weight = sum(instance["objets"][index]["poids"] for index in selected)
    return [item["index"] for item in instance["objets"]
            if item["index"] not in selected_set
            and current_weight + item["poids"] <= instance["capacite"]]


def choose_uniform(candidates, rng):
    """Choisit un candidat uniformément avec un unique tirage aléatoire."""
    if not candidates:
        raise ValueError("La liste de candidats est vide.")
    position = min(int(rng.random() * len(candidates)), len(candidates) - 1)
    return candidates[position]


def run_attempt(instance, rng):
    """Construit une tentative uniforme depuis un sac vide."""
    selected = []
    while True:
        selection = validate_selection(instance, selected)
        if selection["est_temoin"]:
            return {"indices": list(selected), "selection": selection,
                    "succes": True, "raison_arret": "cible_atteinte"}
        candidates = admissible_candidates(instance, selected)
        if not candidates:
            return {"indices": list(selected), "selection": selection,
                    "succes": False, "raison_arret": "aucun_candidat"}
        selected.append(choose_uniform(candidates, rng))


def solve(instance, rng, budget):
    """Répète les tentatives et retourne OUI ou INCONNU."""
    if not isinstance(budget, int) or isinstance(budget, bool) or budget < 0:
        raise ValueError("Le budget doit être un entier non négatif.")
    for attempt_number in range(1, budget + 1):
        attempt = run_attempt(instance, rng)
        if attempt["succes"]:
            return {"verdict": "OUI", "temoin": attempt["selection"],
                    "tentatives_utilisees": attempt_number}
    return {"verdict": "INCONNU", "temoin": None, "tentatives_utilisees": budget}
