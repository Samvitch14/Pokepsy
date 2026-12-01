import unittest

from src.instances import load_instance
from src.validator import validate_selection


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.instance = load_instance("cours_3")

    def test_manual_decisions(self):
        overweight = validate_selection(self.instance, [0, 1])
        weak = validate_selection(self.instance, [0])
        witness = validate_selection(self.instance, [1, 2])
        self.assertEqual((overweight["poids_total"], overweight["valeur_totale"], overweight["est_temoin"]), (7, 12, False))
        self.assertEqual((weak["poids_total"], weak["valeur_totale"], weak["est_temoin"]), (4, 7, False))
        self.assertEqual((witness["poids_total"], witness["valeur_totale"], witness["est_temoin"]), (6, 10, True))

    def test_rejects_duplicate_and_out_of_range_indices(self):
        result = validate_selection(self.instance, [1, 1, 7, -1])
        self.assertEqual(len(result["erreurs"]), 3)
        self.assertFalse(result["est_temoin"])

    def test_empty_bag_can_meet_zero_target(self):
        instance = dict(self.instance)
        instance["cible"] = 0
        self.assertTrue(validate_selection(instance, [])["est_temoin"])
