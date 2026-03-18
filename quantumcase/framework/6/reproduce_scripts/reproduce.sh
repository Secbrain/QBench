#!/bin/bash

# Ensure we are using a clean environment or venv
echo "Setting up environment..."

# Install the dependencies required to reproduce the bug
# The issue report mentions Qiskit 2.2.1
pip install qiskit==2.2.1 qiskit-ibm-runtime

# Run the reproduction script
echo "Running buggy.py..."
python buggy.py