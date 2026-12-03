[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.orm.utils`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/utils.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/utils.py) (49 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (1 active, 0 test-only, 1 unreferenced)

## Overview

Provides `persistent_database_available` and `semantic_digital_twin_sessionmaker` utilities for checking database reachability and creating configured SQLAlchemy session factories.

## Contents

- **Top-Level Functions:** [`persistent_database_available`](#persistent_database_available), [`semantic_digital_twin_sessionmaker`](#semantic_digital_twin_sessionmaker)

## Top-Level Functions

### `persistent_database_available`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/utils.py:L11-L34`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/utils.py#L11-L34) (24 LOC)

```python
def persistent_database_available() -> bool
```

**Explanation:** Check if a persistent database is available for connection.

This function validates if the environment variable
`semantic_digital_twin_DATABASE_URI` is set and attempts to establish a connection
with the database using the provided URI. If the connection is successful, it
returns True, indicating the database is available. Otherwise, it returns False.

**Returns:** `bool` — Indicates whether the persistent database is accessible

**Implementation Details:**
- Key calls: `create_engine`, `engine.connect`, `os.environ.get`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `semantic_digital_twin_sessionmaker`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/utils.py:L38-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/utils.py#L38-L49) (12 LOC)

```python
@lru_cache
def semantic_digital_twin_sessionmaker()
```

**Explanation:** Creates a session maker for the semantic digital twin database.

This requires the environment variable `SEMANTIC_DIGITAL_TWIN_DATABASE_URI` to be
set to a reachable database.

**Returns:** Returns `sessionmaker(bind=engine)`.

**Implementation Details:**
- Key calls: `sessionmaker`, `create_engine`, `DatabaseNotAvailableError`, `os.environ.get`
- Raises: `DatabaseNotAvailableError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/scripts/fetch_and_safe_to_db.py:25 (save_fetched_world)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_orm.py:161 (test_sessionmaker)`
