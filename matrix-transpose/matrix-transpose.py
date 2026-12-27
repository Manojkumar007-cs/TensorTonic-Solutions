import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    return np.array([list(rows) for rows in zip(*A)])