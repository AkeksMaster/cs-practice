# Скачать открытый CSV и привести даты к формату год-месяц-день.
import csv
import os
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/selva86/datasets/master/supermarket_sales.csv"
urlretrieve(url, "data/temporary.csv")

with open("data/temporary.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    rows = list(reader)

for row in rows:
    month, day, year = row["Date"].split("/")
    row["Date"] = year + "-" + month.zfill(2) + "-" + day.zfill(2)

with open("data/source.csv", "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

os.remove("data/temporary.csv")
print("CSV скачан. Количество покупок:", len(rows))
