import random

def measure_two_qubit(shots=200):
    rng = random.Random(9)
    counts = {"00": 0, "01": 0, "10": 0, "11": 0}
    for _ in range(shots):
        b0 = 0 if rng.random() < 0.5 else 1
        b1 = 0 if rng.random() < 0.5 else 1
        key = f"{b1}{b0}"
        counts[key] += 1
    return counts
