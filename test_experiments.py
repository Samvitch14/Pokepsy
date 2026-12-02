import csv
import tempfile
import unittest
from pathlib import Path

from src.csv_output import FIELDS, write_results
from src.experiments import run_compromis_10


class ExperimentTests(unittest.TestCase):
    def test_compromise_has_21_reproducible_rows(self):
        first = run_compromis_10()
        second = run_compromis_10()
        self.assertEqual(len(first), 21)
        self.assertEqual(first, second)
        self.assertTrue(all(row["attempts"] == 300 for row in first))
        self.assertEqual({row["seed"] for row in first}, {101, 202, 303})

    def test_csv_contract(self):
        rows = run_compromis_10()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "results.csv"
            write_results(path, rows)
            with path.open(encoding="utf-8", newline="") as stream:
                reader = csv.DictReader(stream)
                written = list(reader)
            self.assertEqual(reader.fieldnames, FIELDS)
            self.assertEqual(len(written), 21)
            self.assertTrue(all(int(r["successes"]) + int(r["failures"]) == 300 for r in written))
