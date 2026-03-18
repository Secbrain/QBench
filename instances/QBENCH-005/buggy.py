from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Pauli


def expectation_z():
    qc = QuantumCircuit(1)
    qc.h(0)
    state = Statevector.from_instruction(qc)
    return float(state.expectation_value(Pauli("Z")))
