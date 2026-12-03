[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.real_stretch_apartment_demo.test_demo`

- **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/test_demo.py`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/test_demo.py) (19 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Smoke-test CLI runner (`main`) that invokes `experiments.real_stretch_apartment_demo.demo.main()` in kinematic simulation mode and exits with status 1 and a printed traceback if any step fails.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/real_stretch_apartment_demo/test_demo.py:L5-L15`](../../../../../../experiments/src/experiments/real_stretch_apartment_demo/test_demo.py#L5-L15) (11 LOC)

```python
def main() -> None
```

**Explanation:** Smoke-test entry point that runs `experiments.real_stretch_apartment_demo.demo.main()` under its default kinematic simulation configuration and exits with status 1 after printing a traceback on any failure.

**Contract (Docstring):** Run the apartment demo and exit non-zero with a traceback on failure.

**Returns:** `None`

**Implementation Details:**
- Key calls: `demo.main`, `traceback.print_exc`, `exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/real_stretch_apartment_demo/test_demo.py:19 (<module>)`
