# Reproduce Scripts

This folder reproduces PennyLane issue #8720:
https://github.com/PennyLaneAI/pennylane/issues/8720

Fix PR:
https://github.com/PennyLaneAI/pennylane/pull/8725

# Dependencies

- git
- Python 3.11
- pip
- Network access to clone https://github.com/PennyLaneAI/pennylane

# Framework Configurations

- Enable graph-based decomposition:
  - `qml.decomposition.enable_graph()`
- Decomposition transform:
  - `qml.transforms.decompose`
- Target gate set:
  - `{"RZ", "RY", "CNOT", "GlobalPhase"}`

# Procedure

Run:

```bash
bash reproduce.sh