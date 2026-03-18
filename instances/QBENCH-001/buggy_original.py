import math

def normalize_vector(vec):
    total = sum(abs(x) for x in vec)
    if total == 0:
        return vec
    return [x / total for x in vec]
