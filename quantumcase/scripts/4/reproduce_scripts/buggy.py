from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile

def helper_layer_3():
    sub_qc = QuantumCircuit(2, 2)
    sub_qc.h(0)
    return sub_qc.to_instruction()

def helper_nested_a():
    sub_qc = QuantumCircuit(3, 1)
    sub_qc.append(helper_layer_3(), [1, 2], [0, 0])
    return sub_qc.to_instruction()

def main():
    qr = QuantumRegister(7, 'q')
    cr = ClassicalRegister(5, 'c')
    qc = QuantumCircuit(qr, cr)
    
    qc.append(helper_nested_a(), [qr[1], qr[2], qr[3]], [cr[3]])
    
    return qc

from qiskit_aer import AerSimulator
backend = AerSimulator()
qc = main()
qc.measure_all()
uncompiled_circ = transpile(qc, backend, optimization_level=2)