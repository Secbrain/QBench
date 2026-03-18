from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator 

n_wires = 4
qc = QuantumCircuit(n_wires, 1)

qc.cx(2, 3)
qc.ry(0.1, 3)
qc.cx(2, 3)
qc.ry(-0.1, 3)
qc.cx(2, 3)
qc.crz(0.3, 3, 1)  
qc.s(3)
qc.barrier()
qc.measure(0, 0)

backend = QasmSimulator() 
transpiled_qc = transpile(qc, backend=backend)

n_shots = 20_000
job = backend.run(transpiled_qc, shots=n_shots)
result = job.result()