from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit.transpiler import InstructionDurations, PassManager
from qiskit.transpiler.passes import ASAPScheduleAnalysis

qc = QuantumCircuit(2)
qc.x(0)
qc.measure_all()

qc_transpiled = transpile(qc, basis_gates=['x'], optimization_level=0)

durations = InstructionDurations(
    [(XGate, [q], 60) for q in range(qc.num_qubits)],
)
schedule_pass = ASAPScheduleAnalysis(durations=durations)

pm = PassManager([schedule_pass])
qc_scheduled = pm.run(qc_transpiled)