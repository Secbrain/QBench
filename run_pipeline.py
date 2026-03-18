import argparse
import os
from src import config
from src.dataset import run_benchmark, save_report


def path(*parts):
    return os.path.join(os.path.dirname(__file__), *parts)


def main():
    parser = argparse.ArgumentParser(description="QBench toy benchmark")
    parser.add_argument("--mode", choices=["all"], default="all")
    args = parser.parse_args()

    root = path("instances")
    summary, details = run_benchmark(root)
    save_report(path(config.REPORT_PATH), path(config.DETAILS_PATH), summary, details)
    print(f"Report: {path(config.REPORT_PATH)}")
    print(f"Details: {path(config.DETAILS_PATH)}")


if __name__ == "__main__":
    main()
