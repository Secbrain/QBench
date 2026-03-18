import random

def measure_bit(shots=200):
    rng = random.Random(7)
    counts = {"0": 0, "1": 0}
    for _ in range(shots):
        if rng.random() < 0.5:
            counts["0"] += 1
        else:
            counts["1"] += 1
    return counts
