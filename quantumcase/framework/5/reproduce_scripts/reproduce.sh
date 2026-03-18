#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
OUT_DIR="${ROOT_DIR}/outputs"
REPO_DIR="${ROOT_DIR}/pennylane-src"
REPO_URL="https://github.com/PennyLaneAI/pennylane.git"
BUG_REF="93d9e488c009b845b474261f408f12721b7aeb09"
FIX_REF="v0.44.0"
PYTHON_BIN="${PYTHON_BIN:-python3}"
VENV_DIR="${ROOT_DIR}/.venv"

mkdir -p "${OUT_DIR}"

if [ ! -d "${REPO_DIR}/.git" ]; then
  git clone "${REPO_URL}" "${REPO_DIR}"
fi

cd "${REPO_DIR}"
git fetch origin --tags --prune

if [ ! -d "${VENV_DIR}" ]; then
  "${PYTHON_BIN}" -m venv "${VENV_DIR}"
fi

source "${VENV_DIR}/bin/activate"
python -m pip install -U pip setuptools wheel >/dev/null

run_one() {
  local ref="$1"
  local out="$2"
  git checkout -f "${ref}" >/dev/null
  python -m pip install -e . >/dev/null
  python -Wdefault "${SCRIPT_DIR}/buggy.py" > "${out}" 2>&1
}

run_one "${BUG_REF}" "${OUT_DIR}/buggy.out"
run_one "${FIX_REF}" "${OUT_DIR}/fixed.out"

git checkout -f "${FIX_REF}" >/dev/null
python -m pip install -e . >/dev/null

python - <<'PY' > "${OUT_DIR}/functionality.out" 2>&1
import pennylane as qml
from functools import partial

qml.decomposition.enable_graph()

@partial(qml.transforms.decompose, gate_set={"RZ", "RY", "CNOT", "GlobalPhase"})
@qml.qnode(qml.device("default.qubit"))
def circuit():
    qml.MultiControlledX([0, 1, 2, 3])
    return qml.expval(qml.Z(0))

val = float(circuit())
print("value:", val)
PY
