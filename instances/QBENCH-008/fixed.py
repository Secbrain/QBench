from qiskit import QuantumCircuit
from qiskit.primitives import Sampler


def parity_counts(shots=300, seed=21):
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    qc.z(0)
    qc.h(0)
    sampler = Sampler()
    job = sampler.run([qc], shots=shots, seed=seed)
    result = job.result()
    dist = result.quasi_dists[0]
    counts = {"00": 0, "01": 0, "10": 0, "11": 0}
    for key, prob in dist.items():
        bitstr = format(key, "02b")
        counts[bitstr] = int(round(prob * shots))
    return counts
