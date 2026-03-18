from qiskit import QuantumCircuit, transpile
from qiskit.circuit import Gate, QuantumRegister
from qiskit.circuit.library import RXGate
from qiskit.circuit.equivalence_library import SessionEquivalenceLibrary
from qiskit.transpiler import Target
import numpy as np

class RXPiGate(Gate):
    def __init__(self, label=None):
        super().__init__("rx_pi", 1, [], label=label)

    def __array__(self, dtype=None):
        return RXGate(np.pi).to_matrix()

q = QuantumRegister(1, "q")
eq_circ = QuantumCircuit(q)
eq_circ.append(RXPiGate(), [q[0]])

SessionEquivalenceLibrary.add_equivalence(RXGate(np.pi), eq_circ)

target = Target(num_qubits=1)
target.add_instruction(RXPiGate())

circuit = QuantumCircuit(1)
circuit.rx(np.pi, 0)

transpile(circuit, target=target)