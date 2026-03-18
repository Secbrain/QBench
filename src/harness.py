import json
import os
import shutil
import subprocess
from . import config
from .oracles import load_oracle, evaluate_deterministic, evaluate_probabilistic


def run_oracle_script(instance_path):
    script = os.path.join(instance_path, "run_oracle.py")
    proc = subprocess.run(
        ["python", script],
        cwd=instance_path,
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        return {"error": proc.stderr.strip() or "runtime_error"}
    try:
        return json.loads(proc.stdout.strip())
    except json.JSONDecodeError:
        return {"error": "invalid_oracle_output", "raw": proc.stdout}


def evaluate_instance(instance):
    oracle = load_oracle(os.path.join(instance.path, "oracle.json"))
    if oracle["type"] == "deterministic":
        output = run_oracle_script(instance.path)
        if "error" in output:
            return {"pass": False, "error": output["error"]}
        ok = evaluate_deterministic(output.get("value"), oracle["expected"])
        return {"pass": ok, "observed": output.get("value")}

    if oracle["type"] == "probabilistic":
        runs = []
        errors = 0
        for _ in range(oracle.get("repeats", config.REPEATS)):
            output = run_oracle_script(instance.path)
            if "error" in output:
                errors += 1
                continue
            runs.append(output.get("distribution", {}))
        if not runs:
            return {"pass": False, "error": "all_runs_failed"}
        result = evaluate_probabilistic(runs, oracle["expected"], oracle["tolerance"])
        result["error_runs"] = errors
        return result

    return {"pass": False, "error": "unknown_oracle"}


def apply_patch(instance_path, mode):
    buggy = os.path.join(instance_path, "buggy.py")
    fixed = os.path.join(instance_path, "fixed.py")
    if mode == "noop":
        return
    if mode == "random":
        if os.path.exists(buggy):
            with open(buggy, "a", encoding="utf-8") as f:
                f.write("\n# random tweak\n")
        return
    if mode == "perfect":
        shutil.copyfile(fixed, buggy)
        return


def reset_buggy(instance_path):
    original = os.path.join(instance_path, "buggy_original.py")
    buggy = os.path.join(instance_path, "buggy.py")
    if os.path.exists(original):
        shutil.copyfile(original, buggy)
