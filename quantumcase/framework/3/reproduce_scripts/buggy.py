import gzip
from qiskit import QuantumCircuit, qpy

qc = QuantumCircuit(2)
qc.h(0); qc.h(1)

with gzip.open("circuit.qpy.gz", "wb") as f:
    qpy.dump(qc, f)
