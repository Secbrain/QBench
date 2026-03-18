import json
import os
from .instance import list_instances
from .harness import evaluate_instance, apply_patch, reset_buggy
from . import config


def run_benchmark(root_dir, baselines=None):
    baselines = baselines or config.BASELINES
    instances = list_instances(root_dir)
    details = []

    for baseline in baselines:
        for inst in instances:
            reset_buggy(inst.path)
            apply_patch(inst.path, baseline)
            result = evaluate_instance(inst)
            details.append(
                {
                    "baseline": baseline,
                    "id": inst.instance_id,
                    "track": inst.track,
                    "oracle_type": inst.oracle_type,
                    "pass": result.get("pass", False),
                    "diagnostics": result,
                }
            )

    summary = summarize(details)
    return summary, details


def summarize(details):
    summary = {"dataset": config.DATASET_NAME, "baselines": {}}
    by_baseline = {}
    for row in details:
        by_baseline.setdefault(row["baseline"], []).append(row)

    for baseline, rows in by_baseline.items():
        total = len(rows)
        passed = sum(1 for r in rows if r["pass"])
        by_oracle = {}
        for r in rows:
            by_oracle.setdefault(r["oracle_type"], []).append(r)
        oracle_stats = {}
        for otype, o_rows in by_oracle.items():
            o_total = len(o_rows)
            o_pass = sum(1 for r in o_rows if r["pass"])
            oracle_stats[otype] = {
                "total": o_total,
                "pass": o_pass,
                "pass_rate": round(o_pass / o_total, 4) if o_total else 0.0,
            }
        summary["baselines"][baseline] = {
            "total": total,
            "pass": passed,
            "pass_rate": round(passed / total, 4) if total else 0.0,
            "by_oracle": oracle_stats,
        }
    return summary


def save_report(report_path, details_path, summary, details):
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    with open(details_path, "w", encoding="utf-8") as f:
        json.dump(details, f, indent=2)
