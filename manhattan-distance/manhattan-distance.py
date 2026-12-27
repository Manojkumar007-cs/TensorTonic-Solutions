import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    return float(np.sum(np.abs(np.asarray(x) - np.asarray(y))))