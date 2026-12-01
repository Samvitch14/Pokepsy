"""Validation d'une sélection d'objets."""


def validate_selection(instance, indices):
    errors = []
    seen = set()
    valid_indices = []
    for raw in indices:
        if isinstance(raw, bool) or not isinstance(raw, int):
            errors.append("Indice non entier: {!r}".format(raw))
            continue
        if raw < 0 or raw >= len(instance["objets"]):
            errors.append("Indice hors limites: {}".format(raw))
            continue
        if raw in seen:
            errors.append("Indice répété: {}".format(raw))
            continue
        seen.add(raw)
        valid_indices.append(raw)
    total_weight = sum(instance["objets"][i]["poids"] for i in valid_indices)
    total_value = sum(instance["objets"][i]["valeur"] for i in valid_indices)
    capacity_ok = total_weight <= instance["capacite"]
    target_met = total_value >= instance["cible"]
    return {
        "indices": valid_indices,
        "poids_total": total_weight,
        "valeur_totale": total_value,
        "respecte_capacite": capacity_ok,
        "atteint_cible": target_met,
        "est_temoin": not errors and capacity_ok and target_met,
        "erreurs": errors,
    }
