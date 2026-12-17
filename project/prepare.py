"""Однократная подготовка открытого набора. Интернет не нужен."""
import csv
from pathlib import Path

data = Path(__file__).resolve().parent / "data"
with open(data / "faithful.csv", encoding="utf-8") as source, open(
    data / "source.csv", "w", encoding="utf-8", newline=""
) as target:
    writer = csv.writer(target)
    writer.writerow(["event", "duration", "waiting", "kind", "block"])
    for row in csv.DictReader(source):
        number = int(row["rownames"])
        duration = float(row["eruptions"])
        if duration < 2.5:
            kind = "Короткое"
        elif duration < 3.5:
            kind = "Среднее"
        else:
            kind = "Длинное"
        # 17 равных блоков по 16 последовательных записей.
        block = (number - 1) // 16 + 1
        writer.writerow([number, duration, row["waiting"], kind, block])
