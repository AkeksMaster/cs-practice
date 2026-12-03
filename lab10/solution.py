import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    table = np.arange(rows * columns).reshape(rows, columns)
    return table.tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    array = np.array(matrix)
    return array[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
                      column_start: int, column_stop: int,
                      value: float) -> list[list[float]]:
    array = np.array(matrix).copy()
    array[row_start:row_stop, column_start:column_stop] = value
    return array.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    return (np.array(matrix) @ np.array(vector)).tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    return (np.array(left) @ np.array(right)).tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.array(matrix).T.tolist()

def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    result = np.linalg.solve(np.array(matrix, dtype=float), np.array(vector, dtype=float))
    return np.round(result, 6).tolist()

def tensor_channel_mean(tensor: list) -> list:
    return np.array(tensor).mean(axis=-1).tolist()

def point_distance(first: list[float], second: list[float]) -> float:
    return round(float(np.linalg.norm(np.array(first) - np.array(second))), 6)