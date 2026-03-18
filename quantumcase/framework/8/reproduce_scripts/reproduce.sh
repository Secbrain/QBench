#!/bin/bash

# Setup environment variables or install dependencies if needed
# For this issue, we assume the environment is already set to the buggy commit (parent of fix)
# git checkout 9c443b65^
# pip install -e .

echo "Running reproduction script..."
python buggy.py