import numpy as np

def matrix_trace(A: list) -> float:
    return float(sum(A[i][i] for i in range(len(A))))