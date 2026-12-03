[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_hsr_mujoco_demo.test_demo`

- **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/test_demo.py`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/test_demo.py) (20 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

CLI test-runner entry point for the HSR MuJoCo demo that invokes `demo.main(headless=True)` without opening a viewer and exits non-zero with a traceback on failure.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_hsr_mujoco_demo/test_demo.py:L5-L16`](../../../../../../coraplex/demos/coraplex_hsr_mujoco_demo/test_demo.py#L5-L16) (12 LOC)

```python
def main() -> None
```

**Explanation:** Test wrapper entry point that imports the sibling `demo` module, runs `demo.main(headless=True)` without a viewer, and prints a traceback before exiting with status 1 on failure.

**Contract (Docstring):** Run the HSR MuJoCo demo without a viewer and exit non-zero with a traceback on
failure.

**Returns:** `None`

**Implementation Details:**
- Key calls: `demo.main`, `traceback.print_exc`, `exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/test_demo.py:20 (<module>)`
