from __future__ import annotations

import argparse
import json
from pathlib import Path

from .release_builder import build_release
from .validation import validate_legacy_tree, validate_release_tree


def _print_results(results: list) -> int:
    failed = 0
    for result in results:
        status = "OK" if result.ok else "FAIL"
        print(f"[{status}] {result.path}")
        for message in result.messages:
            print(f"  - {message.level.upper()} {message.code}: {message.message}")
        if not result.ok:
            failed += 1
    print(f"\nChecked {len(results)} instance(s); failures: {failed}")
    return 1 if failed else 0


def main() -> None:
    parser = argparse.ArgumentParser(description="QuantumSWE release tooling")
    subparsers = parser.add_subparsers(dest="command", required=True)

    legacy = subparsers.add_parser("validate-legacy", help="Validate current legacy pilot instances")
    legacy.add_argument("instances_root")

    release = subparsers.add_parser("validate-release", help="Validate normalized release instances")
    release.add_argument("instances_root")

    build = subparsers.add_parser("build-release", help="Build a frozen release from normalized instances")
    build.add_argument("instances_root")
    build.add_argument("release_root")
    build.add_argument("--split-json", default="", help="Optional JSON file mapping split name to instance id list")

    args = parser.parse_args()

    if args.command == "validate-legacy":
        raise SystemExit(_print_results(validate_legacy_tree(args.instances_root)))
    if args.command == "validate-release":
        raise SystemExit(_print_results(validate_release_tree(args.instances_root)))
    if args.command == "build-release":
        split_seed_ids = None
        if args.split_json:
            with Path(args.split_json).open("r", encoding="utf-8") as handle:
                split_seed_ids = json.load(handle)
        summary = build_release(args.instances_root, args.release_root, split_seed_ids=split_seed_ids)
        print(json.dumps(summary, indent=2))
