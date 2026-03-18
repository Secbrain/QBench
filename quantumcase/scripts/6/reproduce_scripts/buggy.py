from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.controlflow import ForLoopOp

theta = Parameter('θ')
body = QuantumCircuit(1)
body.rx(theta, 0)
indexset = range(3)
loop_parameter = theta
for_loop_op = ForLoopOp(indexset, loop_parameter, body)
qc = QuantumCircuit(1)
qc.append(for_loop_op, [0])
# This line triggers the error
qc.assign_parameters({theta: 3.14159 / 2}, inplace=True)