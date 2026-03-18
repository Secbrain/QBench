from qiskit.synthesis.permutation import synth_permutation_reverse_lnn_kms

num_qubits_invalid = 0
print(f'Attempting to synthesize reverse permutation for N={num_qubits_invalid} qubits (expecting error)...')
qc_perm_invalid = synth_permutation_reverse_lnn_kms(num_qubits_invalid)