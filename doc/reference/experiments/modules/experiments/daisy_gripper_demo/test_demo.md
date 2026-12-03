[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.daisy_gripper_demo.test_demo`

- **Source:** [`experiments/src/experiments/daisy_gripper_demo/test_demo.py`](../../../../../../experiments/src/experiments/daisy_gripper_demo/test_demo.py) (27 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Smoke-test CLI wrapper (`main`) that verifies the simulated DAiSy gripper demo runs cleanly when the DAiSy robot description is installed (`DAiSy.is_description_installed()`), skipping gracefully if absent and printing a full traceback with exit code 1 on failure.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/daisy_gripper_demo/test_demo.py:L5-L23`](../../../../../../experiments/src/experiments/daisy_gripper_demo/test_demo.py#L5-L23) (19 LOC)

```python
def main() -> None
```

**Explanation:** Smoke-test entry point that checks `DAiSy.is_description_installed()` (skipping gracefully if the robot URDF package is absent) and runs `experiments.daisy_gripper_demo.demo.main()` in kinematic simulation, printing the traceback and calling `exit(1)` if any exception occurs.

**Contract (Docstring):** Run the DAiSy gripper demo and exit non-zero with a traceback on failure.

The demo is skipped when DAiSy is not installed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `DAiSy.is_description_installed`, `print`, `demo.main`, `traceback.print_exc`, `exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/daisy_gripper_demo/test_demo.py:27 (<module>)`
