from qiskit import QuantumCircuit
from qiskit.transpiler.passes import ASAPScheduleAnalysis
from qiskit_ibm_runtime.fake_provider import FakeFez

target = FakeFez().target
assert target.durations() is not None
qc = QuantumCircuit(4, 4)
pass_ = ASAPScheduleAnalysis(target=target)
pass_(qc)