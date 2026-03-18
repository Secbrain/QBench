from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

def main():
    qr = QuantumRegister(6, 'q')
    cr = ClassicalRegister(4, 'c')
    qc = QuantumCircuit(qr, cr)

    with qc.if_test((cr[0], 1)):
        # 【修改点】：手动将 qc.dcx(0, 3) 展开为它等价的两个 cx 门
        # 这能直接绕过 BasisTranslator 在嵌套控制流中的解析 bug
        qc.cx(0, 3)
        qc.cx(3, 0)

        with qc.if_test((cr[1], 0)):
            pass

    return qc

backend = AerSimulator()
qc = main()
qc.measure_all()

# 现在即便使用 optimization_level=0 也能成功编译和运行
uncompiled_circ = transpile(qc, backend, optimization_level=0)
counts = backend.run(uncompiled_circ, shots=10).result().get_counts()
print("执行成功，结果为：", counts)