"""Politiques uniforme, gloutonne et softmax."""

import math


def softmax_probabilities(candidates, scores, temperature):
    if not candidates:
        raise ValueError("La liste de candidats est vide.")
    if not math.isfinite(temperature) or temperature <= 0:
        raise ValueError("La température softmax doit être strictement positive et finie.")
    maximum = max(scores[index] for index in candidates)
    weights = [math.exp((scores[index] - maximum) / temperature) for index in candidates]
    total = sum(weights)
    return [weight / total for weight in weights]


def choose_candidate(candidates, rng, policy="uniforme", scores=None, temperature=None):
    if not candidates:
        raise ValueError("La liste de candidats est vide.")
    u = rng.random()
    if policy == "uniforme":
        return candidates[min(int(u * len(candidates)), len(candidates) - 1)]
    if scores is None:
        raise ValueError("Les scores sont requis pour cette politique.")
    if policy == "glouton":
        maximum = max(scores[index] for index in candidates)
        best = [index for index in candidates if scores[index] == maximum]
        return best[min(int(u * len(best)), len(best) - 1)]
    if policy != "softmax":
        raise ValueError("Politique inconnue: {}".format(policy))
    probabilities = softmax_probabilities(candidates, scores, temperature)
    cumulative = 0.0
    for candidate, probability in zip(candidates, probabilities):
        cumulative += probability
        if cumulative > u:
            return candidate
    return candidates[-1]
