from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import Estimator


def estimate_expectation():
    qc = QuantumCircuit(1)
    qc.x(0)
    observable = SparsePauliOp.from_list([("Z", 1.0)])
    est = Estimator()
    job = est.run([qc], [observable])
    result = job.result()
    return float(result.values[0])
