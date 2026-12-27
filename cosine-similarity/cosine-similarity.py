import numpy as np
from numpy.linalg import norm

def cosine_similarity(a, b):
    norm_a = norm(a)
    norm_b = norm(b)
    
    if norm_a == 0 or norm_b == 0:
        return 0.0
        
    return float(np.dot(a, b) / (norm_a * norm_b))
