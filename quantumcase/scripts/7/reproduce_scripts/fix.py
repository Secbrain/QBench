from qiskit import QuantumCircuit, transpile
from qiskit.circuit import Gate
from qiskit.circuit.library import RXGate
from qiskit.transpiler import Target
from qiskit.dagcircuit import DAGCircuit
from qiskit.transpiler.basepasses import TransformationPass

import numpy as np

class RXPiGate(Gate):
    def __init__(self, label=None):
        super().__init__("rx_pi", 1, [], label=label)
    def __array__(self, dtype=None):
        return RXGate(np.pi).to_matrix()


class RXToRXPi(TransformationPass):
    def run(self, dag: DAGCircuit):
        for node in dag.topological_op_nodes():
            if isinstance(node.op, RXGate):
                angle = node.params[0]
                if angle == np.pi:
                    dag.substitute_node(node, RXPiGate())
        return dag
    

target = Target(num_qubits=1)
target.add_instruction(RXPiGate())

circuit = QuantumCircuit(1)
circuit.rx(np.pi, 0)
print(circuit)

circuit_rx = RXToRXPi()(circuit)
print(circuit_rx)

qct = transpile(circuit_rx, target=target)
print(qct)