import unittest

from src.instances import load_instance
from src.qualities import normalize, raw_qualities


class QualityTests(unittest.TestCase):
    def test_value_and_density(self):
        instance = load_instance("cours_3")
        self.assertEqual(raw_qualities(instance, "valeur"), [7.0, 5.0, 5.0])
        self.assertAlmostEqual(raw_qualities(instance, "densite")[0], 1.75)

    def test_min_max_normalization(self):
        self.assertEqual(normalize([2.0, 4.0, 6.0]), [0.0, 0.5, 1.0])

    def test_equal_scores_become_one(self):
        self.assertEqual(normalize([3.0, 3.0]), [1.0, 1.0])
