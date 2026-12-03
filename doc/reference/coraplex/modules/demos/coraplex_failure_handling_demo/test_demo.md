[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_failure_handling_demo.test_demo`

- **Source:** [`coraplex/demos/coraplex_failure_handling_demo/test_demo.py`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/test_demo.py) (19 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

CLI test-runner entry point wrapping `coraplex_failure_handling_demo/demo.py` to execute `demo.main()` and exit non-zero with a printed traceback if recovery or execution fails.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/test_demo.py:L5-L15`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/test_demo.py#L5-L15) (11 LOC)

```python
def main() -> None
```

**Explanation:** Test wrapper entry point that imports the sibling `demo` module, executes `demo.main()`, and exits with status 1 after printing a traceback on any failure.

**Contract (Docstring):** Run the failure handling demo and exit non-zero with a traceback on failure.

**Returns:** `None`

**Implementation Details:**
- Key calls: `demo.main`, `traceback.print_exc`, `exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_failure_handling_demo/test_demo.py:19 (<module>)`
