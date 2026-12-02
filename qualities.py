"""Calcul des qualités valeur et densité."""


def raw_qualities(instance, criterion):
    if criterion == "valeur":
        return [float(item["valeur"]) for item in instance["objets"]]
    if criterion == "densite":
        return [float(item["valeur"]) / item["poids"] for item in instance["objets"]]
    raise ValueError("Critère inconnu: {}".format(criterion))


def normalize(values):
    if not values:
        return []
    minimum = min(values)
    maximum = max(values)
    if maximum == minimum:
        return [1.0 for _ in values]
    span = maximum - minimum
    return [(value - minimum) / span for value in values]


def quality_set(instance, criterion, normalized=False):
    raw = raw_qualities(instance, criterion)
    return normalize(raw) if normalized else raw
