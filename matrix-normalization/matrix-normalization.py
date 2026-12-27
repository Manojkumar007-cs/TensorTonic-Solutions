import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    arr = np.asarray(matrix, dtype=np.float64)
    norm_type = norm_type.lower()

    if norm_type == "l1":
        norms = np.sum(np.abs(arr), axis=axis, keepdims=True)
    elif norm_type == "l2":
        norms = np.sqrt(np.sum(np.square(arr), axis=axis, keepdims=True))
    elif norm_type == "max":
        norms = np.max(np.abs(arr), axis=axis, keepdims=True)

    return np.where(norms > 0.0, arr / norms, 0.0)