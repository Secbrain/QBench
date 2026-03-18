from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

def helper_layer_1():
    # 【修改点1】：这里只需要 1 个经典比特来存放 measure(0, 0) 的结果
    # 原代码为 QuantumCircuit(2, 2)
    sub_qc = QuantumCircuit(2, 1)
    sub_qc.h(0)
    sub_qc.measure(0, 0)
    return sub_qc.to_instruction()

def helper_nested_a():
    sub_qc = QuantumCircuit(3, 1)
    # 【修改点2】：只传入 1 个对应的经典比特[0]，避免无效的 [0, 0] 导致引脚冲突
    sub_qc.append(helper_layer_1(), [1, 2], [0])
    return sub_qc.to_instruction()

def main():
    qr = QuantumRegister(7, 'q')
    cr = ClassicalRegister(6, 'c')
    qc = QuantumCircuit(qr, cr)

    qc.h(0)
    qc.measure(0, 0)

    with qc.if_test((cr[0], 1)):
        qc.append(helper_nested_a(), [qr[1], qr[2], qr[3]], [cr[1]])

    return qc

backend = AerSimulator()
qc = main()
qc.measure_all()

uncompiled_circ = transpile(qc, backend, optimization_level=0)
print(f"Uncompiled circuit counts: {backend.run(uncompiled_circ, shots=10000).result().get_counts()}")

# Compile circuit at 3 different optimisation levels
for i in range(1, 4):
    compiled_circ = transpile(qc, backend, optimization_level=i)
    print(f"Optimization Level {i} counts: {backend.run(compiled_circ, shots=10000).result().get_counts()}")