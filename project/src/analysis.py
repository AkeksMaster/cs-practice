def total_population(rows):
    total = 0
    for row in rows:
        total += row["population"]
    return total


def population_by_district(rows):
    result = {}
    for row in rows:
        district = row["district"]
        if district not in result:
            result[district] = 0
        result[district] += row["population"]
    return result


def foundation_periods(rows):
    result = {}
    for row in rows:
        year = row["foundation_year"]
        period = year // 100 * 100
        if year < 1000:
            period = 900
        if period not in result:
            result[period] = 0
        result[period] += 1
    return result


def period_label(period):
    if period == 900:
        return "до 1000"
    return str(period) + "–" + str(period + 99)


def population(row):
    return row["population"]


def foundation_year(row):
    return row["foundation_year"]


def city_age(year):
    if year < 0:
        return 2026 - year - 1
    return 2026 - year
