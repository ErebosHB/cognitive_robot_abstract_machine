[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.sage_10k.create_sage10k_scene_in_database`

- **Source:** [`experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py`](../../../../../../experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py) (50 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Standalone database-seeding CLI script (`main`) that drops and recreates a SQLAlchemy database at `SAGE10k_DATABASE_URI` using `semantic_digital_twin.orm.ormatic_interface.Base`, loads `Sage10kSouthwesternStoreDemo` via `create_world()`, and persists the resulting `World` via `to_dao()` so subsequent runs can reload the scene roughly 5x faster than parsing raw Sage10k scene assets.

> **Module docstring:** Recreates the Sage10k database holding one loaded scene.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py:L17-L46`](../../../../../../experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py#L17-L46) (30 LOC)

```python
def main()
```

**Explanation:** Entry-point function that resets and populates a Sage10k SQLAlchemy database pointed to by the `SAGE10k_DATABASE_URI` environment variable. Locally imports `semantic_digital_twin.orm.ormatic_interface.Base`, calls `drop_database(engine)` and `Base.metadata.create_all(engine)`, instantiates `Sage10kSouthwesternStoreDemo`, runs `demo.create_world()` to load and preprocess the scene with the HSRB robot, converts `demo.world` via `to_dao()`, commits it to the session, and prints elapsed timings alongside the persisted `dao.database_id`.

**Contract (Docstring):** Drop the entire Sage10k database and recreate it with one loaded scene in it.

Loading this scene from the database is ~ 5 times faster than loading it from the
files.

**Implementation Details:**
- Key calls: `print`, `time.time`, `session.commit`, `session.add`, `to_dao`, `demo.create_world`, `Sage10kSouthwesternStoreDemo`, `sessionmaker(engine)`, `sessionmaker`, `Base.metadata.create_all` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py:50 (<module>)`
