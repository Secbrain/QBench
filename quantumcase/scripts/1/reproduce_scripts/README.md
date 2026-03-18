# Reproduce Scripts

This folder reproduces PennyLane issue #8566:
https://github.com/PennyLaneAI/pennylane/issues/8566


# Dependencies

- git
- Python 3.11
- pip

# Framework Configurations

- Clifford+T decomposition:
  - `qml.clifford_t_decomposition`
  - `epsilon=0.01`
  - `method="gridsynth"`
- Resource estimator:
  - `pennylane.estimator.estimate`
- Circuit drawing:
  - `qml.draw`

# Procedure
python buggy.py

python fixed.py