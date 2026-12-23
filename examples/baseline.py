"""Reproduce the launch example offline. Run from any directory with Python 3.10+."""
from pathlib import Path
import csv

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


items = rows("lesson.csv")
for name, field, target in [("colour", "colour", "blue"), ("shape", "shape", "square")]:
    for phase in ("demonstration", "diagnostic", "practice"):
        subset = [r for r in items if r["phase"] == phase]
        correct = sum((r[field] == target) == (r["accept"] == "yes") for r in subset)
        print(f"{name} rule | {phase} | {correct}/{len(subset)}")
