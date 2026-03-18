from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable

import yaml


def _strip_bom(value: str) -> str:
    return value.replace("\ufeff", "") if isinstance(value, str) else value


def _clean_key(key: str) -> str:
    key = _strip_bom(str(key)).strip()
    key = key.replace("1ines", "lines")
    key = key.replace("file name", "file_name")
    key = key.replace("File Name", "file_name")
    return key


def _coerce_lines(value: Any) -> list[list[int]]:
    if not value:
        return []
    output: list[list[int]] = []
    for item in value:
        if isinstance(item, (list, tuple)) and len(item) == 2:
            start, end = int(item[0]), int(item[1])
            output.append([start, end])
    return output


@dataclass
class NormalizedFixFile:
    file_name: str
    lines: list[list[int]] = field(default_factory=list)

    @classmethod
    def from_raw(cls, raw: dict[str, Any]) -> "NormalizedFixFile":
        cleaned = {_clean_key(k): v for k, v in raw.items()}
        return cls(
            file_name=str(cleaned.get("file_name", "")).strip(),
            lines=_coerce_lines(cleaned.get("lines")),
        )


@dataclass
class NormalizedIssue:
    index: int | None
    project_name: str
    project_link: str
    task_type: str
    fix_commit: str
    fix_files: list[NormalizedFixFile]
    issue_link: str
    issue_title: str
    issue_description: str
    pr_link: str | None = None
    language: str | None = None
    source_dir: str | None = None

    @classmethod
    def from_raw(cls, raw: dict[str, Any], source_dir: str | None = None) -> "NormalizedIssue":
        raw = {_clean_key(k): v for k, v in raw.items()}
        fix_files = [NormalizedFixFile.from_raw(item) for item in raw.get("Fix Files", [])]
        return cls(
            index=int(raw["Index"]) if raw.get("Index") not in (None, "") else None,
            project_name=str(raw.get("Project Name", "")).strip(),
            project_link=str(raw.get("Project Link", "")).strip(),
            task_type=str(raw.get("Task Type", "")).strip(),
            fix_commit=str(raw.get("Fix Commit", "")).strip(),
            fix_files=fix_files,
            issue_link=str(raw.get("Issue Link", "")).strip(),
            issue_title=str(raw.get("Issue Title", "")).strip(),
            issue_description=str(raw.get("Issue Description", "")).strip(),
            pr_link=(str(raw.get("PR Link", "")).strip() or None),
            language=(str(raw.get("Language", "")).strip() or None),
            source_dir=source_dir,
        )

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["fix_files"] = [asdict(item) for item in self.fix_files]
        return payload


@dataclass
class OracleSpec:
    type: str
    expected: Any
    tolerance: float | None = None
    kl_tolerance: float | None = None
    repeats: int | None = None

    def to_dict(self) -> dict[str, Any]:
        payload = {"type": self.type, "expected": self.expected}
        if self.tolerance is not None:
            payload["tolerance"] = self.tolerance
        if self.kl_tolerance is not None:
            payload["kl_tolerance"] = self.kl_tolerance
        if self.repeats is not None:
            payload["repeats"] = self.repeats
        return payload


@dataclass
class InstanceManifest:
    id: str
    track: str
    summary: str
    oracle: OracleSpec
    repo: dict[str, Any] = field(default_factory=dict)
    environment: dict[str, Any] = field(default_factory=dict)
    commands: dict[str, str] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "InstanceManifest":
        oracle_raw = raw.get("oracle", {})
        oracle = OracleSpec(
            type=oracle_raw["type"],
            expected=oracle_raw["expected"],
            tolerance=oracle_raw.get("tolerance"),
            kl_tolerance=oracle_raw.get("kl_tolerance"),
            repeats=oracle_raw.get("repeats"),
        )
        return cls(
            id=raw["id"],
            track=raw["track"],
            summary=raw.get("summary", ""),
            oracle=oracle,
            repo=raw.get("repo", {}),
            environment=raw.get("environment", {}),
            commands=raw.get("commands", {}),
            metadata=raw.get("metadata", {}),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "track": self.track,
            "summary": self.summary,
            "oracle": self.oracle.to_dict(),
            "repo": self.repo,
            "environment": self.environment,
            "commands": self.commands,
            "metadata": self.metadata,
        }


def load_json(path: str | Path) -> Any:
    path = Path(path)
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def dump_yaml(path: str | Path, payload: dict[str, Any]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(payload, handle, sort_keys=False, allow_unicode=True)


def load_yaml(path: str | Path) -> dict[str, Any]:
    path = Path(path)
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def write_jsonl(path: str | Path, rows: Iterable[dict[str, Any]]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
