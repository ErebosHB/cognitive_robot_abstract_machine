[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.scripts.fetch_and_safe_to_db`

- **Source:** [`semantic_digital_twin/scripts/fetch_and_safe_to_db.py`](../../../../../semantic_digital_twin/scripts/fetch_and_safe_to_db.py) (47 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Standalone ROS 2 utility script that connects to a running world service via `fetch_world_from_service`, recreates the configured SQL database schema, converts the fetched `World` into an ORM DAO with `to_dao`, and commits it for offline persistence.

> **Module docstring:** Fetches the world a running world service publishes and saves it to the database.

## Contents

- **Top-Level Functions:** [`save_fetched_world`](#save_fetched_world)

## Top-Level Functions

### `save_fetched_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`semantic_digital_twin/scripts/fetch_and_safe_to_db.py:L19-L43`](../../../../../semantic_digital_twin/scripts/fetch_and_safe_to_db.py#L19-L43) (25 LOC)

```python
def save_fetched_world() -> None
```

**Explanation:** Entry point that recreates the SQL database schema via `semantic_digital_twin_sessionmaker`, `drop_database`, and `Base.metadata.create_all`, then initializes a ROS 2 node spun on a background `SingleThreadedExecutor` thread. Fetches the active world over the ROS service using `fetch_world_from_service(node)`, converts it via `to_dao`, and commits the persisted world DAO.

**Contract (Docstring):** Recreate the database, fetch the world from the world service and save it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `session.commit`, `session.add`, `to_dao`, `fetch_world_from_service`, `time.sleep`, `thread.start`, `threading.Thread`, `executor.add_node`, `SingleThreadedExecutor`, `rclpy.create_node` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/fetch_and_safe_to_db.py:47 (<module>)`
