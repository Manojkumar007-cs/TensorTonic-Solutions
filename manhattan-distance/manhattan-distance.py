import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    return sum(abs(a-b) for a,b in zip(x,y))