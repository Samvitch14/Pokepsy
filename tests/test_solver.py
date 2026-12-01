import random
import unittest

from src.instances import load_instance
from src.solver import run_attempt, solve


class SolverTests(unittest.TestCase):
    def test_uniform_rate_is_close_to_two_thirds(self):
        instance = load_instance("cours_3")
        rng = random.Random(101)
        successes = sum(run_attempt(instance, rng)["succes"] for _ in range(3000))
        self.assertLess(abs(successes / 3000 - 2 / 3), 0.04)

    def test_impossible_instance_returns_unknown(self):
        result = solve(load_instance("impossible_3"), random.Random(101), 100)
        self.assertEqual(result["verdict"], "INCONNU")
        self.assertIsNone(result["temoin"])

    def test_zero_budget_returns_unknown_without_attempt(self):
        result = solve(load_instance("cours_3"), random.Random(101), 0)
        self.assertEqual(result["verdict"], "INCONNU")
        self.assertEqual(result["tentatives_utilisees"], 0)
