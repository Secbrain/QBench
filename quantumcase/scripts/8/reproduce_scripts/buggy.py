from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile

def main():
    qr = QuantumRegister(6, 'q')
    cr = ClassicalRegister(4, 'c')
    qc = QuantumCircuit(qr, cr)
    
    ##### This fails
    with qc.if_test((cr[0], 1)):
        qc.dcx(0, 3)
        
        with qc.if_test((cr[1], 0)):
            pass

    ###### This works alone (comment above chunk)
    # qc.dcx(0, 3)

    return qc

from qiskit_aer import AerSimulator
backend = AerSimulator()
qc = main()
qc.measure_all()
uncompiled_circ = transpile(qc, backend, optimization_level=0) #Optimization level of 2 and 3 will solve the error as well
backend.run(uncompiled_circ, shots=10).result()