from __future__ import annotations

from pathlib import Path

from .schemas import InstanceManifest, dump_yaml, load_yaml


def load_manifest(path: str | Path) -> InstanceManifest:
    return InstanceManifest.from_dict(load_yaml(path))


def save_manifest(path: str | Path, manifest: InstanceManifest) -> None:
    dump_yaml(path, manifest.to_dict())
