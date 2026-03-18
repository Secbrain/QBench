import pennylane as qml
import pennylane.estimator as qre

def qfunc():
    qml.RY(0.14512, wires=0)

decomp_qfunc = qml.clifford_t_decomposition(
    qfunc,
    epsilon=0.01,
    method="gridsynth",
)

print(qml.draw(decomp_qfunc)())

res_pl = qre.estimate(decomp_qfunc)()

print(res_pl)

print("counting T gates in qml.draw():", qml.draw(decomp_qfunc)().count("T"))
print("counting H gates in qml.draw():", qml.draw(decomp_qfunc)().count("H"))
print("counting S gates in qml.draw():", qml.draw(decomp_qfunc)().count("S"))