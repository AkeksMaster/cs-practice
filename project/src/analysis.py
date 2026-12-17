KINDS = ["Короткое", "Среднее", "Длинное"]


def group_by(rows, key):
    groups = {}
    for row in rows:
        groups.setdefault(row[key], []).append(row)
    return groups


def mean_wait(rows):
    return sum(row["waiting"] for row in rows) / len(rows)


def late_count(rows, minutes=60):
    return sum(row["waiting"] < minutes for row in rows)


def mean_margin(rows):
    margins = [row["waiting"] - 60 for row in rows]
    return sum(margins) / len(margins)


def check_forecast(rows):
    # Устанавливаем ориентиры по первым 180 наблюдениям.
    history = rows[:180]
    test = rows[180:]
    overall = mean_wait(history)
    forecasts = {}
    for kind, group in group_by(history, "kind").items():
        forecasts[kind] = mean_wait(group)

    simple_error = 0
    class_error = 0
    for row in test:
        actual = row["waiting"]
        simple_error += abs(actual - overall)
        class_error += abs(actual - forecasts[row["kind"]])
    return simple_error / len(test), class_error / len(test)
