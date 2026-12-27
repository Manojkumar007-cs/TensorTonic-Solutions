import numpy as np
def euclidean_distance(x: list, y: list) -> float:
    return np.linalg.norm(np.asarray(x,dtype = np.float64) - np.asarray(y,dtype = np.float64))