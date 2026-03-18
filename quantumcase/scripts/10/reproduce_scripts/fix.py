import numpy as np
import qiskit
from qiskit import QuantumCircuit

# THE MUTATION
def morphCircuit():
    circuit = QuantumCircuit(4, 0)
    
    # 修复点：使用字符串 '0000'（或 '0' * circuit.num_qubits）替代整数 0
    # 这样可以避免 Qiskit 在求逆时触发 math.log2(0) 的错误
    circuit.prepare_state('0000', circuit.qubits)
    
    # circuit.reset(circuit.qubits)
    circuit.h(0)
    circuit.h(1)
    circuit.h(2)
    circuit.h(3)
    return circuit.copy()

# MAIN::BLACK BOX
def main():
    circuit = morphCircuit()
    inverse = circuit.inverse()
    print("成功生成逆电路！不再报 math domain error 。")
    # print(inverse.draw()) 

if __name__ == "__main__":
    main()