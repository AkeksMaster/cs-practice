import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    rows = []
    with open(ROOT / "data/source.csv", encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            row["event"] = int(row["event"])
            row["block"] = int(row["block"])
            row["duration"] = float(row["duration"])
            row["waiting"] = int(row["waiting"])
            rows.append(row)
    return rows
