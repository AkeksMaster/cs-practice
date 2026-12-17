import numpy as np


def numpy_summary(rows):
    values = np.array([r["waiting"] for r in rows])
    above_average = values[values > values.mean()]
    table = np.array([[r["duration"], r["waiting"]] for r in rows])
    return [
        f"Форма массива {values.shape}",
        f"Среднее {values.mean():.2f} мин, максимум {values.max()} мин",
        f"Выше среднего {len(above_average)}",
        f"Таблица [длительность, ожидание] {table.shape}",
        str(table[:3, :2]),
    ]
