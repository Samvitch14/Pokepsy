import math
import random
import unittest

from src.instances import load_instance
from src.policies import choose_candidate, softmax_probabilities
from src.qualities import raw_qualities


class FixedRng:
    def __init__(self, value):
        self.value = value
        self.calls = 0

    def random(self):
        self.calls += 1
        return self.value


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.instance = load_instance("cours_3")
        self.scores = raw_qualities(self.instance, "densite")

    def test_softmax_probabilities_and_u_point_six(self):
        probabilities = softmax_probabilities([0, 1, 2], self.scores, 0.10)
        self.assertAlmostEqual(sum(probabilities), 1.0)
        rng = FixedRng(0.60)
        self.assertEqual(choose_candidate([0, 1, 2], rng, "softmax", self.scores, 0.10), 1)
        self.assertEqual(rng.calls, 1)

    def test_greedy_tie_is_seeded_uniform(self):
        rng = FixedRng(0.75)
        self.assertEqual(choose_candidate([1, 2], rng, "glouton", self.scores, 0), 2)
        self.assertEqual(rng.calls, 1)

    def test_invalid_temperature(self):
        for value in (0, -1, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                softmax_probabilities([0, 1], self.scores, value)

    def test_last_candidate_rounding_fallback(self):
        rng = FixedRng(1.0)
        self.assertEqual(choose_candidate([0, 1, 2], rng, "softmax", self.scores, 0.10), 2)
