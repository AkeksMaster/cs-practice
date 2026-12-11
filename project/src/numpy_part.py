import numpy as np
from analysis import city_age


def numpy_results(rows):
    populations = []
    years = []
    ages = []

    for row in rows:
        populations.append(row["population"])
        years.append(row["foundation_year"])
        ages.append(city_age(row["foundation_year"]))

    values = np.array(populations)
    above_average = values[values > values.mean()]
    table = np.array([populations, years]).T

    return {
        "shape": values.shape,
        "mean": values.mean(),
        "maximum": values.max(),
        "above_average": len(above_average),
        "table_shape": table.shape,
        "table_slice": table[:3, :2].tolist(),
        "correlation": np.corrcoef(ages, populations)[0, 1],
    }
