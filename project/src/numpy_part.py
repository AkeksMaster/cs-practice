import numpy as np


def numpy_results(rows):
    prices = []
    quantities = []

    for row in rows:
        prices.append(row["price"])
        quantities.append(row["quantity"])

    values = np.array(prices)
    above_average = values[values > values.mean()]

    # Две строки данных превращаем в два столбца через .T.
    table = np.array([prices, quantities]).T

    return {
        "shape": values.shape,
        "mean": values.mean(),
        "maximum": values.max(),
        "above_average": len(above_average),
        "table_shape": table.shape,
        "table_slice": table[:3, :2].tolist(),
    }
