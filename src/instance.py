import json
import os
from dataclasses import dataclass


@dataclass
class Instance:
    instance_id: str
    track: str
    oracle_type: str
    path: str
    metadata: dict


def load_instance(instance_path):
    meta_path = os.path.join(instance_path, "metadata.json")
    with open(meta_path, "r", encoding="utf-8-sig") as f:
        meta = json.load(f)
    return Instance(
        instance_id=meta["id"],
        track=meta["track"],
        oracle_type=meta["oracle_type"],
        path=instance_path,
        metadata=meta,
    )


def list_instances(root_dir):
    instances = []
    for name in sorted(os.listdir(root_dir)):
        path = os.path.join(root_dir, name)
        if not os.path.isdir(path):
            continue
        meta = os.path.join(path, "metadata.json")
        if os.path.exists(meta):
            instances.append(load_instance(path))
    return instances
