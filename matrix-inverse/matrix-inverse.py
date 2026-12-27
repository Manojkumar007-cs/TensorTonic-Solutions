import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    M = np.array(A, dtype=np.float64)
    n = M.shape[0]
    aug = np.hstack([M, np.eye(n, dtype=np.float64)])

    for col in range(n):
        pivot_row = col + int(np.argmax(np.abs(aug[col:, col])))
        if abs(aug[pivot_row, col]) < 1e-12:
            return None

        if pivot_row != col:
            aug[[col, pivot_row]] = aug[[pivot_row, col]]

        aug[col] = aug[col] / aug[col, col]

        for row in range(n):
            if row != col:
                aug[row] = aug[row] - aug[row, col] * aug[col]

    return aug[:, n:]