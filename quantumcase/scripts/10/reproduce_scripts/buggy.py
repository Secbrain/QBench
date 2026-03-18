import os
import numpy as np
import qiskit
from qiskit import QuantumCircuit

# THE MUTATION
def morphCircuit():
    circuit = QuantumCircuit(4, 0)
    circuit.initialize(0, circuit.qubits)
    #circuit.reset(circuit.qubits)
    circuit.h(0)
    circuit.h(1)
    circuit.h(2)
    circuit.h(3)
    return circuit.copy()

# MAIN::BLACK BOX
def main():
    circuit = morphCircuit()
    inverse = circuit.inverse()

if __name__ == "__main__":
    main()