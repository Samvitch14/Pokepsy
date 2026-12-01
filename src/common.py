"""Chemins et sérialisation partagés par l'application."""

import json
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
INSTANCES_DIR = ROOT_DIR / "instances"
RESULTS_DIR = ROOT_DIR / "results"
FIGURES_DIR = ROOT_DIR / "figures"


def ensure_output_directories():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def print_json(value):
    print(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))
