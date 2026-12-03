[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `scripts.select_continuous_integration_jobs`

- **Source:** [`scripts/select_continuous_integration_jobs.py`](../../../../../scripts/select_continuous_integration_jobs.py) (79 lines)
- **Package / Subpackage:** `root/scripts`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

CI change-impact analyzer and GitHub Actions matrix generator invoked by `.github/workflows/ci.yml`. It locates the git repository root, loads `.github/continuous_integration_jobs.toml` and workspace metadata into `krrood`'s `RepositoryTestSuite`, computes either the full test suite or only tests affected by `git diff --name-only <REVISION> HEAD` when `--since` is given, groups affected tests into `ContinuousIntegrationJobMatrix` entries, and writes the JSON matrix to `$GITHUB_OUTPUT` under GitHub Actions or stdout locally.

> **Module docstring:** Write the matrix of the CI test jobs a change needs, as JSON, to the step's output file
under GitHub Actions and to the standard output elsewhere.

With `--since`, the jobs run the tests the files changed since that revision can
affect; without it, every test.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/select_continuous_integration_jobs.py:L26-L75`](../../../../../scripts/select_continuous_integration_jobs.py#L26-L75) (50 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point invoked by `.github/workflows/ci.yml` to compute the GitHub Actions test job matrix for a commit or pull request. Resolves the git top-level directory, loads `.github/continuous_integration_jobs.toml` and workspace topology into `RepositoryTestSuite`, computes either `all_tests()` or—when `--since <REVISION>` is supplied—`affected_tests(...)` from `git diff --name-only <REVISION> HEAD`, maps affected tests to jobs via `layout.jobs_running`, wraps them in `ContinuousIntegrationJobMatrix`, and writes the result either to `$GITHUB_OUTPUT` in GitHub Actions or as JSON to stdout locally.

**Contract (Docstring):** Write the matrix of the jobs the change since the given revision needs.

**Returns:** `None`

**Implementation Details:**
- Key calls: `matrix.write_github_output`, `Path`, `print`, `matrix.to_json`, `os.environ.get`, `ContinuousIntegrationJobMatrix`, `layout.jobs_running`, `subprocess.run(['git', 'diff', '--name-only', arguments.since, 'HEAD'], capture_output=True, text=True, check=True, cwd=`, `subprocess.run`, `test_suite.affected_tests` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block; Repository utility script entry point (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/select_continuous_integration_jobs.py:79 (<module>)`
