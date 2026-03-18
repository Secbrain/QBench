import pennylane as qml
from functools import partial

qml.decomposition.enable_graph()

@partial(qml.transforms.decompose, gate_set={"T", "Z", "X", "Adjoint(T)"})
@qml.qnode(qml.device("default.qubit"))
def circuit():
    qml.change_op_basis(qml.change_op_basis(qml.T(0), qml.X(0)), qml.Z(0))
    return qml.expval(qml.Z(0))