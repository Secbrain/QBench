import pennylane as qml
from functools import partial

qml.decomposition.enable_graph()

@partial(qml.transforms.decompose, gate_set={"RZ", "RY", "CNOT", "GlobalPhase"})
@qml.qnode(qml.device("default.qubit"))
def circuit():
    qml.MultiControlledX([0, 1, 2, 3])
    return qml.expval(qml.Z(0))