[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `scripts.regenerate_all_orm`

- **Source:** [`scripts/regenerate_all_orm.py`](../../../../../scripts/regenerate_all_orm.py) (33 lines)
- **Package / Subpackage:** `root/scripts`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

User-facing and CI CLI script that rebuilds all seven repository ORMatic interfaces (`ormatic_interface.py`) from scratch in dependency order by delegating to `WORKSPACE_ORM_INTERFACES.regenerate`. Runnable from any working directory (paths resolve relative to the installed `cognitive_robot_abstract_machine` package) and accepts `--debug` to stream raw generator logging directly to the terminal instead of showing the `tqdm` progress bar; used in developer workflows, Cramployer setup (`orm-build`), and GitHub Actions (`examples_and_demos.yml`, `reproduce_bug_reports.yml`).

> **Module docstring:** Regenerate the ORM interfaces of every package that has one.

Runnable from any working directory: the interfaces are resolved relative to the
installed `cognitive_robot_abstract_machine` package.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/regenerate_all_orm.py:L15-L29`](../../../../../scripts/regenerate_all_orm.py#L15-L29) (15 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for `scripts/regenerate_all_orm.py`, used by developers, Cramployer's `orm-build` command, and CI workflows (`examples_and_demos.yml`, `reproduce_bug_reports.yml`) to rebuild all workspace ORM interfaces. Parses the optional `--debug` flag and delegates directly to `WORKSPACE_ORM_INTERFACES.regenerate(show_generator_output=arguments.debug)`, which clears existing `ormatic_interface.py` files and runs all seven generators in topological order inside one Python interpreter.

**Contract (Docstring):** Build every ORM interface of this repository anew.

**Returns:** `None`

**Implementation Details:**
- Key calls: `WORKSPACE_ORM_INTERFACES.regenerate`, `parser.parse_args`, `parser.add_argument`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block; Repository utility script entry point (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/regenerate_all_orm.py:33 (<module>)`
