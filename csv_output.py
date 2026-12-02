"""Écriture déterministe des mesures CSV."""

import csv


FIELDS = ["instance", "policy", "quality", "temperature", "normalized",
          "seed", "attempts", "successes", "failures", "success_rate"]


def write_results(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in FIELDS})
