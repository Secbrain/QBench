# Reproduce Scripts for Issue #7831

## Dependencies

- Cirq (Specifically version around commit 9c443b65, or git checkout 9c443b65^)
- Python 3.8+

## Procedure

1. Install Cirq from source at the buggy commit (parent of fix):
   ```bash
   git checkout 9c443b65^
   cd cirq-core
   pip install -e .