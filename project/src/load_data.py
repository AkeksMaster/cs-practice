import csv


def load_data(filename):
    cities = []

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["city"]
            if name == "":
                name = row["address"].split("г ")[-1]

            city = {
                "city": name,
                "region": row["region"],
                "district": row["federal_district"],
                "population": int(row["population"]),
                "foundation_year": int(row["foundation_year"]),
                "latitude": row["geo_lat"],
                "longitude": row["geo_lon"],
            }
            cities.append(city)

    return cities


def save_csv(rows, filename):
    with open(filename, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
