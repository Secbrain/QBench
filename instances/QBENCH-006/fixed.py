import random
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def bell_counts(shots=400, seed=11):
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    state = Statevector.from_instruction(qc)
    probs = state.probabilities_dict()
    rng = random.Random(seed)
    counts = {"00": 0, "01": 0, "10": 0, "11": 0}
    keys = list(counts.keys())
    weights = [probs.get(k, 0.0) for k in keys]
    total = sum(weights)
    for _ in range(shots):
        r = rng.random() * total
        acc = 0.0
        for k, w in zip(keys, weights):
            acc += w
            if r <= acc:
                counts[k] += 1
                break
    return counts
