[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `scripts.run_library_tests`

- **Source:** [`scripts/run_library_tests.py`](../../../../../scripts/run_library_tests.py) (50 lines)
- **Package / Subpackage:** `root/scripts`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

CI test-execution driver invoked inside `.github/workflows/ci_reusable.yml` to execute a single matrix job's library test suites. It loads per-library environment overrides (such as `QT_QPA_PLATFORM=offscreen` or `MUJOCO_GL=egl`) from `.github/continuous_integration_jobs.toml`, parses the `--test-paths` JSON matrix payload with `LibraryTests.from_test_paths_json`, runs every library in its own isolated `pytest` subprocess without short-circuiting on earlier failures, and exits 0 only if all library runs succeeded.

> **Module docstring:** Run the tests of each library of a CI test job, each library in a pytest process of its
own, and exit non-zero when any of them failed.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/run_library_tests.py:L20-L46`](../../../../../scripts/run_library_tests.py#L20-L46) (27 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point invoked by `.github/workflows/ci_reusable.yml` to run all libraries assigned to a CI matrix job. Parses `--test-paths <JSON>`, reads `.github/continuous_integration_jobs.toml` via `ContinuousIntegrationJobLayout.from_toml` to fetch per-library `test_environments` (e.g., `QT_QPA_PLATFORM=offscreen`, `MUJOCO_GL=egl`), deserializes the library entries with `LibraryTests.from_test_paths_json`, executes each library's `pytest` suite in its own subprocess (collecting all outcomes without early abort), and exits `0` only if every library passed.

**Contract (Docstring):** Run the tests the given matrix entry lists, every library even after another one
failed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sys.exit`, `all`, `library_tests.run`, `layout.test_environments.get`, `LibraryTests.from_test_paths_json`, `ContinuousIntegrationJobLayout.from_toml`, `(repository_root / RepositoryFile.CONTINUOUS_INTEGRATION_JOBS).read_text`, `Path(__file__).resolve`, `Path`, `parser.parse_args` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block; Repository utility script entry point (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/run_library_tests.py:50 (<module>)`
