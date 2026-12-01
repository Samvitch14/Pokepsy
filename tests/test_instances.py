import unittest

from src.instances import InstanceError, load_instance, validate_instance


class InstanceTests(unittest.TestCase):
    def test_loads_all_required_instances(self):
        names = ["cours_3", "impossible_3", "qualite_6", "compromis_10",
                 "independante_12", "independante_24", "independante_48",
                 "correlee_12", "correlee_24", "correlee_48"]
        self.assertEqual([load_instance(name)["nom"] for name in names], names)

    def test_preserves_duplicate_objects_by_index(self):
        instance = load_instance("cours_3")
        self.assertEqual(instance["objets"][1]["poids"], instance["objets"][2]["poids"])
        self.assertNotEqual(instance["objets"][1]["index"], instance["objets"][2]["index"])

    def test_rejects_invalid_weight(self):
        with self.assertRaises(InstanceError):
            validate_instance({"nom": "x", "capacite": 1, "cible": 1, "objets": [[0, 1]]})
