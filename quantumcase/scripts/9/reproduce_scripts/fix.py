from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

n_wires = 4
qc = QuantumCircuit(n_wires, 1)

qc.cx(2, 3)
qc.ry(0.1, 3)
qc.cx(2, 3)
qc.ry(-0.1, 3)
qc.cx(2, 3)

# 【修改点】：根据开发者的建议，将触发 bug 的 crz 替换为 cp
# qc.crz(0.3, 3, 1)  # 原先报错的代码
qc.cp(0.3, 3, 1)     # 修复后的代码

qc.x(3)
qc.barrier()
qc.measure(0, 0)

backend = QasmSimulator()
transpiled_qc = transpile(qc, backend=backend)

n_shots = 20_000
job = backend.run(transpiled_qc, shots=n_shots)
result = job.result()
print("执行成功，结果为:", result.get_counts())