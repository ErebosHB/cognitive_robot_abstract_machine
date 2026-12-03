[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.tool_based_actions.simple_demo.test_demo_cutting`

- **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py) (19 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Standalone smoke-test CLI runner (`main`) that executes `demo_cutting.main()`, printing a traceback and exiting with code 1 on any unhandled exception.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py:L5-L15`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py#L5-L15) (11 LOC)

```python
def main() -> None
```

**Explanation:** Smoke-test entry point invoking `demo_cutting.main()` inside a top-level `try/except` that prints a traceback and exits with status 1 on failure.

**Contract (Docstring):** Run the cutting demo and exit non-zero with a traceback on failure.

**Returns:** `None`

**Implementation Details:**
- Key calls: `demo_cutting.main`, `traceback.print_exc`, `exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py:19 (<module>)`
