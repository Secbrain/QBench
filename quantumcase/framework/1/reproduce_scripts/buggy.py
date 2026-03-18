from qiskit.circuit import QuantumCircuit
from qiskit.quantum_info import SparseObservable
from qiskit.circuit.library import PauliEvolutionGate

evo1 = PauliEvolutionGate(SparseObservable.from_list([(""XXII"", 1)]), 1)
evo2 = PauliEvolutionGate(SparseObservable.from_list([(""IXXI"", 1)]), 1)
evo3 = PauliEvolutionGate(SparseObservable.from_list([(""IIXX"", 1)]), 1)

qc = QuantumCircuit(4)
qc.append(evo1, [0, 1, 2, 3])
qc.append(evo2, [0, 1, 2, 3])
qc.append(evo3, [0, 1, 2, 3])

print(qc)