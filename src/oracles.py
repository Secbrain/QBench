import json
import math


def total_variation(p, q):
    keys = set(p) | set(q)
    return 0.5 * sum(abs(p.get(k, 0.0) - q.get(k, 0.0)) for k in keys)


def normalize(dist):
    s = sum(dist.values())
    if s <= 0:
        return {k: 0.0 for k in dist}
    return {k: v / s for k, v in dist.items()}


def evaluate_deterministic(observed, expected):
    return observed == expected


def evaluate_probabilistic(observed_runs, expected_dist, tolerance):
    distances = []
    expected = normalize(expected_dist)
    for obs in observed_runs:
        obs_norm = normalize(obs)
        distances.append(total_variation(obs_norm, expected))
    mean_dist = sum(distances) / len(distances) if distances else 1.0
    return {
        "pass": mean_dist <= tolerance,
        "mean_distance": mean_dist,
        "distances": distances,
    }


def load_oracle(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.load(f)
