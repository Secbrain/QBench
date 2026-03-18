from __future__ import annotations

import json
import shutil
from pathlib import Path

from .manifest import load_manifest
from .schemas import write_jsonl


def collect_manifest_rows(instances_root: str | Path) -> list[dict]:
    rows = []
    instances_root = Path(instances_root)
    for instance_dir in sorted(instances_root.iterdir()):
        manifest_path = instance_dir / "manifest.yaml"
        if instance_dir.is_dir() and manifest_path.exists():
            manifest = load_manifest(manifest_path)
            rows.append(
                {
                    "id": manifest.id,
                    "track": manifest.track,
                    "summary": manifest.summary,
                    "oracle_type": manifest.oracle.type,
                    "instance_dir": str(instance_dir),
                }
            )
    return rows


def build_release(instances_root: str | Path, release_root: str | Path, *,
                  split_seed_ids: dict[str, list[str]] | None = None,
                  copy_instances: bool = True) -> dict[str, int]:
    instances_root = Path(instances_root)
    release_root = Path(release_root)
    release_instances = release_root / "instances"
    release_instances.mkdir(parents=True, exist_ok=True)

    rows = []
    for instance_dir in sorted(instances_root.iterdir()):
        manifest_path = instance_dir / "manifest.yaml"
        if not instance_dir.is_dir() or not manifest_path.exists():
            continue

        target_dir = release_instances / instance_dir.name
        if copy_instances:
            if target_dir.exists():
                shutil.rmtree(target_dir)
            shutil.copytree(instance_dir, target_dir)
            row_dir = target_dir
        else:
            row_dir = instance_dir

        manifest = load_manifest(row_dir / "manifest.yaml")
        rows.append(
            {
                "id": manifest.id,
                "track": manifest.track,
                "summary": manifest.summary,
                "oracle_type": manifest.oracle.type,
                "instance_dir": str(row_dir.relative_to(release_root)),
            }
        )

    write_jsonl(release_root / "manifest.jsonl", rows)

    split_seed_ids = split_seed_ids or {}
    split_dir = release_root / "splits"
    split_dir.mkdir(parents=True, exist_ok=True)
    for split_name, ids in split_seed_ids.items():
        with (split_dir / f"{split_name}.txt").open("w", encoding="utf-8") as handle:
            for instance_id in ids:
                handle.write(f"{instance_id}\n")

    return {
        "instances": len(rows),
        "splits": len(split_seed_ids),
    }
