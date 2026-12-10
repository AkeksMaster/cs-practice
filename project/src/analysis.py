def total_revenue(rows):
    total = 0
    for row in rows:
        total += row["revenue"]
    return total


def revenue_by(rows, column):
    result = {}
    for row in rows:
        name = row[column]
        if name not in result:
            result[name] = 0
        result[name] += row["revenue"]
    return result


def largest_group(groups):
    best_name = ""
    best_total = -1
    for name in groups:
        if groups[name] > best_total:
            best_total = groups[name]
            best_name = name
    return best_name, best_total


def average_purchase(rows):
    return total_revenue(rows) / len(rows)
