import math

def normalize_vector(vec):
    denom = math.sqrt(sum(x * x for x in vec))
    if denom == 0:
        return vec
    return [x / denom for x in vec]
