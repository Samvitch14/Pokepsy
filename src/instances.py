"""Chargement et validation des instances JSON."""

import json
from pathlib import Path

from .common import INSTANCES_DIR


class InstanceError(ValueError):
    """Signale une instance absente ou invalide."""


def _is_integer(value):
    return isinstance(value, int) and not isinstance(value, bool)


def validate_instance(data):
    if not isinstance(data, dict):
        raise InstanceError("Une instance doit être un objet JSON.")
    for field in ("nom", "capacite", "cible", "objets"):
        if field not in data:
            raise InstanceError("Champ obligatoire manquant: {}".format(field))
    if not isinstance(data["nom"], str) or not data["nom"].strip():
        raise InstanceError("Le nom doit être une chaîne non vide.")
    for field in ("capacite", "cible"):
        if not _is_integer(data[field]) or data[field] < 0:
            raise InstanceError("{} doit être un entier non négatif.".format(field))
    if "optimum" in data and (not _is_integer(data["optimum"]) or data["optimum"] < 0):
        raise InstanceError("optimum doit être un entier non négatif.")
    if "famille" in data and data["famille"] not in ("independante", "correlee"):
        raise InstanceError("famille doit valoir independante ou correlee.")
    if not isinstance(data["objets"], list) or not data["objets"]:
        raise InstanceError("objets doit être une liste non vide.")
    objects = []
    for index, pair in enumerate(data["objets"]):
        if not isinstance(pair, list) or len(pair) != 2:
            raise InstanceError("L'objet {} doit être [poids, valeur].".format(index))
        weight, value = pair
        if not _is_integer(weight) or weight <= 0:
            raise InstanceError("Le poids de l'objet {} doit être positif.".format(index))
        if not _is_integer(value) or value < 0:
            raise InstanceError("La valeur de l'objet {} doit être non négative.".format(index))
        objects.append({"index": index, "poids": weight, "valeur": value})
    names = data.get("noms")
    if names is not None:
        if not isinstance(names, list) or len(names) != len(objects) or not all(isinstance(x, str) for x in names):
            raise InstanceError("noms doit contenir un nom par objet.")
    else:
        names = [str(item["index"]) for item in objects]
    for item, name in zip(objects, names):
        item["nom"] = name
    result = dict(data)
    result["objets"] = objects
    result["noms"] = names
    return result


def resolve_instance_path(name_or_path, instances_dir=None):
    base = Path(instances_dir) if instances_dir else INSTANCES_DIR
    candidate = Path(name_or_path)
    if candidate.is_file():
        return candidate
    if candidate.suffix != ".json":
        candidate = base / (str(candidate) + ".json")
    elif not candidate.is_absolute():
        candidate = base / candidate
    if not candidate.is_file():
        raise InstanceError("Instance introuvable: {}".format(name_or_path))
    return candidate


def load_instance(name_or_path, instances_dir=None):
    path = resolve_instance_path(name_or_path, instances_dir)
    try:
        with path.open("r", encoding="utf-8") as stream:
            return validate_instance(json.load(stream))
    except json.JSONDecodeError as exc:
        raise InstanceError("JSON invalide dans {}: {}".format(path, exc))
