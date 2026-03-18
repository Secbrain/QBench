# Reproduce Scripts

This folder contains scripts to reproduce PennyLane issue #8721:
https://github.com/PennyLaneAI/pennylane/issues/8721

Fix PR:
https://github.com/PennyLaneAI/pennylane/pull/8722

# Dependencies

- git
- Python 3.11 (recommended; issue was reproduced on Python 3.11.14)
- pip
- Network access to clone https://github.com/PennyLaneAI/pennylane

# Framework Configurations

- Enable graph-based decomposition:
  - `qml.decomposition.enable_graph()`
- Decomposition gate set:
  - `{"T", "Z", "X", "Adjoint(T)"}`

# Procedure

Run the reproducer:

```bash
bash reproduce.sh
This will generate:

../outputs/buggy.out

../outputs/fixed.out

../outputs/functionality.out

You can also run the core repro directly:
python buggy.py