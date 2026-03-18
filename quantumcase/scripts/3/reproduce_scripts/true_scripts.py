from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import InstructionDurations, PassManager
from qiskit.transpiler.passes import ASAPScheduleAnalysis

qc = QuantumCircuit(2)
qc.x(0)
qc.measure_all()

qc_transpiled=transpile(qc,basis_gates=['x'],optimization_level=0)
durations = InstructionDurations(
    [("x",None,60) , ("measure",None,100)], dt=1e-7
    )
schedule_pass = ASAPScheduleAnalysis(durations=durations)
pm = PassManager([schedule_pass])
qc_scheduled = pm.run(qc_transpiled)
