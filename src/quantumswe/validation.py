from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .compat import evaluate_legacy_instance
from .manifest import load_manifest


REQUIRED_RELEASE_FILES = [
    "manifest.yaml",
    "patch.diff",
    "context/issue.json",
    "oracle/oracle.yaml",
    "reproduce/run.sh",
]


@dataclass
class ValidationMessage:
    level: str
    code: str
    message: str


@dataclass
class ValidationResult:
    path: str
    ok: bool
    messages: list[ValidationMessage] = field(default_factory=list)
    details: dict[str, Any] = field(default_factory=dict)


def _msg(level: str, code: str, message: str) -> ValidationMessage:
    return ValidationMessage(level=level, code=code, message=message)


def validate_release_instance(instance_dir: str | Path) -> ValidationResult:
    instance_dir = Path(instance_dir)
    messages: list[ValidationMessage] = []
    details: dict[str, Any] = {}
    ok = True

    for rel_path in REQUIRED_RELEASE_FILES:
        if not (instance_dir / rel_path).exists():
            ok = False
            messages.append(_msg("error", "missing_file", rel_path))

    env_ok = any((instance_dir / "env" / candidate).exists() for candidate in ["Dockerfile", "requirements.txt", "runtime.txt"])
    if not env_ok:
        ok = False
        messages.append(_msg("error", "missing_env", "Need at least one of env/Dockerfile, env/requirements.txt, env/runtime.txt"))

    manifest_path = instance_dir / "manifest.yaml"
    if manifest_path.exists():
        manifest = load_manifest(manifest_path)
        details["id"] = manifest.id
        if manifest.oracle.type not in {"deterministic", "tolerance", "probabilistic"}:
            ok = False
            messages.append(_msg("error", "bad_oracle_type", manifest.oracle.type))
        for command_name in ["setup", "apply_patch", "evaluate"]:
            if command_name not in manifest.commands:
                ok = False
                messages.append(_msg("error", "missing_command", command_name))

    return ValidationResult(path=str(instance_dir), ok=ok, messages=messages, details=details)


def validate_release_tree(instances_root: str | Path) -> list[ValidationResult]:
    instances_root = Path(instances_root)
    results = []
    for instance_dir in sorted(instances_root.iterdir()):
        if instance_dir.is_dir():
            results.append(validate_release_instance(instance_dir))
    return results


def validate_legacy_instance(instance_dir: str | Path) -> ValidationResult:
    instance_dir = Path(instance_dir)
    messages: list[ValidationMessage] = []
    details: dict[str, Any] = {}
    ok = True

    required = ["metadata.json", "oracle.json", "buggy_original.py", "fixed.py", "run_oracle.py"]
    for name in required:
        if not (instance_dir / name).exists():
            ok = False
            messages.append(_msg("error", "missing_file", name))

    if not ok:
        return ValidationResult(path=str(instance_dir), ok=False, messages=messages, details=details)

    buggy_result = evaluate_legacy_instance(instance_dir, "buggy")
    fixed_result = evaluate_legacy_instance(instance_dir, "fixed")
    details["buggy"] = buggy_result
    details["fixed"] = fixed_result

    if buggy_result.get("pass"):
        ok = False
        messages.append(_msg("error", "non_discriminative_oracle", "Buggy version unexpectedly passes the oracle"))
    if not fixed_result.get("pass"):
        ok = False
        messages.append(_msg("error", "fixed_does_not_pass", "Ground-truth fixed version does not pass the oracle"))

    if fixed_result.get("tv_std", 0.0) == 0.0 and fixed_result.get("error_runs", 0) == 0 and fixed_result.get("tv_mean") is not None:
        messages.append(_msg("warning", "possible_fixed_seed", "Repeated probabilistic evaluation shows zero variance; inspect random seeding"))

    return ValidationResult(path=str(instance_dir), ok=ok, messages=messages, details=details)


def validate_legacy_tree(instances_root: str | Path) -> list[ValidationResult]:
    instances_root = Path(instances_root)
    results = []
    for instance_dir in sorted(instances_root.iterdir()):
        if instance_dir.is_dir():
            results.append(validate_legacy_instance(instance_dir))
    return results
