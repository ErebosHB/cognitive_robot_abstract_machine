[Master Index](../../../../README.md) / [Package Guide (`krrood/krrood`)](../../README.md)

# Module `krrood.conftest`

- **Source:** [`krrood/conftest.py`](../../../../../../krrood/conftest.py) (35 lines)
- **Package / Subpackage:** `krrood/krrood`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (0 active, 0 test-only, 1 unreferenced)

## Overview

Root pytest configuration module for test runs executed within the `krrood` meta-package directory. It installs a `pytest_runtest_call` hookwrapper that temporarily suppresses the live-logging CLI handler (`log_cli_handler`) while executing `DoctestItem` examples so live log output does not interfere with pytest stdout capture comparison.

> **Module docstring:** Pytest configuration for runs rooted in the `krrood` package directory.

## Contents

- **Top-Level Functions:** [`pytest_runtest_call`](#pytest_runtest_call)

## Top-Level Functions

### `pytest_runtest_call`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/conftest.py:L18-L35`](../../../../../../krrood/conftest.py#L18-L35) (18 LOC)

```python
@pytest.hookimpl(hookwrapper=True, trylast=True)
def pytest_runtest_call(item: pytest.Item) -> Generator[None, Any, None]
```

**Explanation:** Keep live logging silent while a doctest runs its examples.

Printing a record live hands the standard output back to pytest's capture, so an
example that logs loses the output its doctest compares. The record still appears in
the doctest's captured log.

**Parameters:**
- `item`: `pytest.Item`

**Returns:** `Generator[None, Any, None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `live_logging_handler.setLevel`, `item.config.pluginmanager.get_plugin`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
