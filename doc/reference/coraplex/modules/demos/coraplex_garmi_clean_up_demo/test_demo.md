[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_garmi_clean_up_demo.test_demo`

- **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/test_demo.py`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/test_demo.py) (21 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

CLI test-runner entry point for the GARMI clean-up demo that iterates over every `GraspSelection` mode (`GIVEN` and `BY_CLOSENESS`), invoking `demo.main(grasp_selection=...)` and exiting with status 1 on failure.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/test_demo.py:L5-L17`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/test_demo.py#L5-L17) (13 LOC)

```python
def main() -> None
```

**Explanation:** Test wrapper entry point that imports the sibling `demo` module, executes `demo.main(grasp_selection=...)` across every `demo.GraspSelection` member, and exits with status 1 and a traceback if any mode fails.

**Contract (Docstring):** Run the GARMI clean-up demo with every grasp selection, and exit non-zero with a
traceback on failure.

**Returns:** `None`

**Implementation Details:**
- Key calls: `demo.main`, `traceback.print_exc`, `exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/test_demo.py:21 (<module>)`
