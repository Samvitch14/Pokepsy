import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-m", "src.cli"] + list(args), cwd=str(ROOT), text=True, capture_output=True)

    def test_validate_command(self):
        result = self.run_cli("validate", "--instance", "cours_3", "--selection", "1,2")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["est_temoin"])

    def test_solve_unknown_command_result(self):
        result = self.run_cli("solve", "--instance", "impossible_3", "--policy", "uniforme", "--seed", "101", "--budget", "10")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["verdict"], "INCONNU")

    def test_invalid_softmax_temperature(self):
        result = self.run_cli("solve", "--instance", "cours_3", "--policy", "softmax", "--temperature", "0", "--seed", "101", "--budget", "10")
        self.assertNotEqual(result.returncode, 0)
