# QBench

**QBench** is an executable benchmark for evaluating software issue resolution and patch generation in **quantum software engineering** settings.

It is designed for benchmark construction, reproducible evaluation, and release-based comparison of automated repair systems, coding agents, and LLM-based debugging pipelines.

![avatar](./figs/overview.png)

QBench is organized around three principles:

1. **Executable instances** rather than only static issue text
2. **Frozen releases** rather than moving-target evaluations
3. **Structured oracles and pinned environments** rather than informal success criteria

---

## What QBench contains

QBench is not just a collection of scripts. It is a benchmark repository with four layers:

- **Raw bug corpus**: collected issues, metadata, and ground-truth fix diffs from quantum software projects
- **Pilot executable instances**: validated runnable benchmark cases used to prototype the benchmark protocol
- **Official releases**: frozen benchmark versions used for reporting results
- **Evaluation toolkit**: scripts and library code for normalization, validation, release construction, and scoring

QBench currently targets two task families:

- **RepoTrack**: bug fixing in repository-style settings with project context and file-level patches
- **ScriptTrack**: bug fixing in lightweight script-style settings with self-contained runnable programs

![avatar](./figs/pipeline.png)

---

## Why QBench

Existing software engineering benchmarks often focus on classical software repositories and deterministic test-based evaluation. Quantum software introduces additional challenges:

- hybrid symbolic + numeric behavior
- simulator and backend variability
- probabilistic outputs
- tolerance-sensitive correctness
- environment fragility across package versions

QBench is built to reflect these realities through:

- deterministic, tolerance-based, and probabilistic oracles
- repeated execution for stochastic behaviors
- isolated evaluation workflows
- release versioning and validation gates

---

## Repository layout

```text
QBench/
├── README.md
├── LICENSE
├── CITATION.cff
├── pyproject.toml
├── docs/
│   ├── schema.md
│   └── release_process.md
├── data/
│   ├── raw/
│   └── normalized/
├── examples/
│   ├── pilot_instances/
│   └── templates/
├── releases/
│   └── v0.1.0/
├── scripts/
│   ├── data_prep/
│   │   ├── normalize_issue_schema.py
│   │   ├── migrate_legacy_instances.py
│   │   └── build_release.py
│   └── validate_release.py
├── src/
│   └── quantumswe/
│       ├── cli.py
│       ├── compat.py
│       ├── manifest.py
│       ├── release_builder.py
│       ├── schemas.py
│       └── validation.py
└── tests/
```

### Repository layers

#### 1. `data/raw/`
Original collected corpus, such as issue metadata, patch diffs, and project provenance.

#### 2. `data/normalized/`
Schema-normalized exports used by downstream tooling.

#### 3. `examples/pilot_instances/`
Runnable pilot instances used to prototype the benchmark protocol.

#### 4. `releases/`
Frozen, versioned benchmark releases intended for official evaluation and reporting.

---

## Benchmark instance format

Each official QBench instance is organized as a structured bundle.

```text
QB-000123/
├── manifest.yaml
├── patch.diff
├── context/
│   ├── issue.json
│   └── notes.md
├── oracle/
│   └── oracle.yaml
├── env/
│   ├── requirements.txt
│   ├── runtime.txt
│   └── Dockerfile
└── reproduce/
    └── run.sh
```

### Required fields

Each instance should define:

- **instance id**
- **track** (`RepoTrack` or `ScriptTrack`)
- **project / provenance metadata**
- **buggy snapshot and fix patch**
- **context payload**
- **oracle configuration**
- **environment specification**
- **reproduction and evaluation commands**

This corresponds to the benchmark tuple:

`I = <R, c_bug, C, O, E, p*>`

where:

- `R` = repository or runnable artifact
- `c_bug` = buggy snapshot
- `C` = context
- `O` = oracle
- `E` = environment
- `p*` = ground-truth patch

---

## Oracle types

QBench supports multiple oracle types so the benchmark can evaluate both deterministic and stochastic behaviors.

### 1. Deterministic oracle
Used when a single exact output or exact property must hold.

Examples:
- exact return value
- exact file content
- exact exception behavior

### 2. Tolerance-based oracle
Used when outputs are numeric or floating-point sensitive.

Examples:
- value within absolute / relative tolerance
- approximate matrix or vector agreement
- bounded numerical error

### 3. Probabilistic oracle
Used when repeated execution produces distributions rather than single exact outputs.

Examples:
- measurement distribution agreement
- bounded divergence from expected histogram
- repeated-run acceptance under confidence-aware thresholds

---

## Quality gates

Before an instance is admitted into an official QBench release, it should pass benchmark-level validation.

### Required validation checks

- **Build / import sanity**: the buggy instance can be loaded and executed in its intended environment
- **Oracle discriminativity**: the buggy version fails while the fixed version passes
- **Patch integrity**: the reference patch is non-trivial and relevant to the issue
- **Isolation**: evaluation does not depend on leaked state from previous runs
- **Reproducibility**: the environment and commands are sufficiently pinned for replay

These checks are essential for benchmark credibility.

---

## Installation

### Option 1: local editable install

```bash
pip install -e .
```

### Option 2: install dependencies first

```bash
pip install -r requirements.txt
pip install -e .
```

---

## Quickstart

### 1. Normalize raw issue metadata

Use this to convert heterogeneous raw `issue.json` files into a stable JSONL export.

```bash
PYTHONPATH=src python scripts/data_prep/normalize_issue_schema.py \
  quantumswe/framework \
  data/normalized/issues.jsonl
```

### 2. Migrate legacy pilot instances into the structured instance layout

```bash
PYTHONPATH=src python scripts/data_prep/migrate_legacy_instances.py \
  instances \
  examples/pilot_instances
```

### 3. Validate legacy pilot instances

```bash
PYTHONPATH=src python scripts/validate_release.py legacy instances
```

### 4. Build a frozen benchmark release

```bash
PYTHONPATH=src python scripts/data_prep/build_release.py \
  examples/pilot_instances \
  releases/v0.1.0
```

### 5. Validate a release directory

```bash
PYTHONPATH=src python scripts/validate_release.py release releases/v0.1.0
```

---

## Command-line interface

QBench provides a lightweight CLI through the installed package.

```bash
quantumswe validate-legacy instances
quantumswe validate-release releases/v0.1.0
quantumswe build-release examples/pilot_instances releases/v0.1.0
```
