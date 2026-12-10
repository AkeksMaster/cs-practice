import csv


def load_data(filename):
    sales = []

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            price = float(row["Unit price"])
            quantity = int(row["Quantity"])
            revenue = price * quantity

            sale = {
                "city": row["City"],
                "category": row["Product line"],
                "date": row["Date"],
                "month": row["Date"][:7],
                "price": price,
                "quantity": quantity,
                "revenue": revenue,
            }
            sales.append(sale)

    return sales
