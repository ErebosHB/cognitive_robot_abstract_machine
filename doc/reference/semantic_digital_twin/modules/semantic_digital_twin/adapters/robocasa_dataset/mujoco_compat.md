[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.robocasa_dataset.mujoco_compat`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/mujoco_compat.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/mujoco_compat.py) (60 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides the `robocasa_version_assertions_relaxed` context manager that temporarily spoofs `mujoco.__version__` and `numpy.__version__` during `import robocasa` so RoboCasa works with workspace-pinned versions.

## Contents

- **Top-Level Functions:** [`robocasa_version_assertions_relaxed`](#robocasa_version_assertions_relaxed)

## Top-Level Functions

### `robocasa_version_assertions_relaxed`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/mujoco_compat.py:L13-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/mujoco_compat.py#L13-L60) (48 LOC)

```python
@contextlib.contextmanager
def robocasa_version_assertions_relaxed(robocasa_mujoco_version: str='3.3.1', robocasa_numpy_version: str='2.2.5') -> Iterator[None]
```

**Explanation:** Context manager that temporarily spoofs `mujoco.__version__` (default `'3.3.1'`) and `numpy.__version__` (default `'2.2.5'`) with warning logs while importing `robocasa`, restoring the actual installed versions in `finally`. Used across `experiments` and live session templates to bypass RoboCasa's hard import-time version assertions.

**Contract (Docstring):** Make RoboCasa's own `mujoco`/`numpy` version assertions pass for the duration of
an `import robocasa` (or `from robocasa...`) statement.

RoboCasa hard-asserts `mujoco.__version__ == "3.3.1"` and ``numpy.__version__ in
["2.2.5"]` at the top of `robocasa/__init__.py`` and refuses to import otherwise,
even though its public API does not depend on those exact patch versions. This
workspace pins other versions for other packages (see
`physics_simulators/pyproject.toml`), so importing RoboCasa unmodified fails here.
This context manager spoofs the two version strings RoboCasa reads while its package
body runs, then restores the real versions, so the rest of the process keeps seeing
the versions that are actually installed.

**Parameters:**
- `robocasa_mujoco_version`: `str` = `'3.3.1'` — The exact `mujoco` version RoboCasa's own `robocasa/__init__.py` asserts on import.
- `robocasa_numpy_version`: `str` = `'2.2.5'` — The exact `numpy` version RoboCasa's own `robocasa/__init__.py` asserts on import.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `logger.warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:28 (<module>)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:24 (<module>)`, `experiments/src/experiments/robocasa_kitchen_demo.py:38 (<module>)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:66 (<module>)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/conftest.py:21 (pytest_configure)`
