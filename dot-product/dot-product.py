import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    count = 0.0
    for i in range(len(x)):
        count+=x[i]*y[i]
    return count