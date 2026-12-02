import unittest

from src.chart import build_temperature_svg
from src.experiments import run_compromis_10


class ChartTests(unittest.TestCase):
    def test_svg_contains_curve_and_uniform_reference(self):
        svg = build_temperature_svg(run_compromis_10())
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("Uniforme:", svg)
        self.assertIn("polyline", svg)
        self.assertIn("Température T", svg)
