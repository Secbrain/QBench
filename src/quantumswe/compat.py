from __future__ import annotations

import json
import math
import random
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class LegacyInstance:
    instance_id: str
    track: str
    oracle_type: str
    path: Path
    metadata: dict[str, Any]
    oracle: dict[str, Any]


def load_legacy_instance(instance_dir: str | Path) -> LegacyInstance:
    instance_dir = Path(instance_dir)
    with (instance_dir / "metadata.json").open("r", encoding="utf-8-sig") as handle:
        metadata = json.load(handle)
    with (instance_dir / "oracle.json").open("r", encoding="utf-8-sig") as handle:
        oracle = json.load(handle)
    return LegacyInstance(
        instance_id=metadata["id"],
        track=metadata["track"],
        oracle_type=metadata["oracle_type"],
        path=instance_dir,
        metadata=metadata,
        oracle=oracle,
    )


def reset_buggy(instance_dir: str | Path) -> None:
    instance_dir = Path(instance_dir)
    original = instance_dir / "buggy_original.py"
    buggy = instance_dir / "buggy.py"
    if original.exists():
        shutil.copyfile(original, buggy)


def apply_mode(instance_dir: str | Path, mode: str) -> None:
    instance_dir = Path(instance_dir)
    buggy = instance_dir / "buggy.py"
    fixed = instance_dir / "fixed.py"
    if mode == "buggy":
        return
    if mode == "fixed":
        shutil.copyfile(fixed, buggy)
        return
    raise ValueError(f"Unsupported compatibility mode: {mode}")


def run_oracle_script(instance_dir: str | Path, timeout: int = 60) -> dict[str, Any]:
    instance_dir = Path(instance_dir)
    script = instance_dir / "run_oracle.py"
    proc = subprocess.run(
        ["python", str(script)],
        cwd=str(instance_dir),
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    if proc.returncode != 0:
        return {"error": proc.stderr.strip() or "runtime_error"}
    try:
        return json.loads(proc.stdout.strip())
    except json.JSONDecodeError:
        return {"error": "invalid_oracle_output", "raw": proc.stdout}


def normalize(dist: dict[str, float]) -> dict[str, float]:
    total = sum(dist.values())
    if total <= 0:
        return {key: 0.0 for key in dist}
    return {key: value / total for key, value in dist.items()}


def total_variation(p: dict[str, float], q: dict[str, float]) -> float:
    keys = set(p) | set(q)
    return 0.5 * sum(abs(p.get(key, 0.0) - q.get(key, 0.0)) for key in keys)


def kl_divergence(p: dict[str, float], q: dict[str, float], eps: float = 1e-12) -> float:
    keys = set(p) | set(q)
    acc = 0.0
    for key in keys:
        pk = max(p.get(key, 0.0), eps)
        qk = max(q.get(key, 0.0), eps)
        acc += pk * math.log(pk / qk)
    return acc


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def std(values: list[float]) -> float:
    if len(values) <= 1:
        return 0.0
    m = mean(values)
    return math.sqrt(sum((v - m) ** 2 for v in values) / (len(values) - 1))


def bootstrap_ci(values: list[float], level: float = 0.95, iters: int = 500) -> tuple[float, float]:
    if not values:
        return (0.0, 0.0)
    rng = random.Random(0)
    n = len(values)
    samples = []
    for _ in range(iters):
        sample = [values[rng.randrange(0, n)] for _ in range(n)]
        samples.append(mean(sample))
    samples.sort()
    lower = max(0, min(int(((1.0 - level) / 2.0) * iters), iters - 1))
    upper = max(0, min(int((1.0 - (1.0 - level) / 2.0) * iters) - 1, iters - 1))
    return (samples[lower], samples[upper])


def evaluate_legacy_instance(instance_dir: str | Path, mode: str, *,
                             repeats_default: int = 25,
                             prob_tolerance_default: float = 0.08,
                             kl_tolerance_default: float = 0.15) -> dict[str, Any]:
    instance = load_legacy_instance(instance_dir)
    reset_buggy(instance.path)
    apply_mode(instance.path, mode)

    if instance.oracle["type"] == "deterministic":
        observed = run_oracle_script(instance.path)
        if "error" in observed:
            return {"pass": False, "error": observed["error"]}
        return {
            "pass": observed.get("value") == instance.oracle["expected"],
            "observed": observed.get("value"),
        }

    if instance.oracle["type"] == "probabilistic":
        expected = normalize(instance.oracle["expected"])
        repeats = int(instance.oracle.get("repeats", repeats_default))
        tolerance = float(instance.oracle.get("tolerance", prob_tolerance_default))
        kl_tolerance = float(instance.oracle.get("kl_tolerance", kl_tolerance_default))

        observed_runs: list[dict[str, float]] = []
        errors = 0
        for _ in range(repeats):
            observed = run_oracle_script(instance.path)
            if "error" in observed:
                errors += 1
                continue
            observed_runs.append(normalize(observed.get("distribution", {})))

        if not observed_runs:
            return {"pass": False, "error": "all_runs_failed"}

        tvs = [total_variation(run, expected) for run in observed_runs]
        kls = [kl_divergence(run, expected) for run in observed_runs]
        tv_ci = bootstrap_ci(tvs)
        kl_ci = bootstrap_ci(kls)

        return {
            "pass": mean(tvs) <= tolerance and tv_ci[1] <= tolerance and mean(kls) <= kl_tolerance,
            "tv_mean": mean(tvs),
            "tv_std": std(tvs),
            "tv_ci": tv_ci,
            "kl_mean": mean(kls),
            "kl_ci": kl_ci,
            "error_runs": errors,
        }

    return {"pass": False, "error": f"unknown_oracle_type:{instance.oracle['type']}"}
