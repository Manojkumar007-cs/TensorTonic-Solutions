import numpy as np

def matrix_trace(A: list) -> float:
    return sum(A[a][b] for a in range(len(A)) for b in range(len(A[0])) if a==b )