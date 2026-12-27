import numpy as np
import math
def euclidean_distance(x: list, y: list) -> float:
    return math.sqrt(sum((a-b)**2 for a,b in zip(x,y)))