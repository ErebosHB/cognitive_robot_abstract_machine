[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.scripts.generate_orm`

- **Source:** [`semantic_digital_twin/scripts/generate_orm.py`](../../../../../semantic_digital_twin/scripts/generate_orm.py) (101 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

ORM code-generation entry point that introspects `semantic_digital_twin` with `ORMatic.from_package` (building on `krrood.probabilistic_models.orm.ormatic_interface` and custom `TrimeshType` mappings) and regenerates `semantic_digital_twin/orm/ormatic_interface.py`.

> **Module docstring:** Generate the ORM interface of semantic_digital_twin, built on the one of
`krrood.probabilistic_models`.

Classes that `semantic_digital_twin.orm.model` maps itself are mapped there.

## Contents

- **Top-Level Functions:** [`generate_orm`](#generate_orm)

## Top-Level Functions

### `generate_orm`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`semantic_digital_twin/scripts/generate_orm.py:L70-L97`](../../../../../semantic_digital_twin/scripts/generate_orm.py#L70-L97) (28 LOC)

```python
def generate_orm()
```

**Explanation:** Code-generation entry point that configures logging and runs `ORMatic.from_package` over `semantic_digital_twin`, depending on `krrood.probabilistic_models.orm.ormatic_interface`, excluding `ignore_classes`, and mapping `trimesh.Trimesh` to `TrimeshType`. Builds all SQLAlchemy table definitions with `make_all_tables()` and writes the generated module to `src/semantic_digital_twin/orm/ormatic_interface.py`.

**Contract (Docstring):** Generate the ORM classes for the coraplex package.

**Implementation Details:**
- Key calls: `open`, `ormatic.to_sqlalchemy_file`, `Path`, `ormatic.make_all_tables`, `ORMatic.from_package`, `logging.getLogger('krrood').setLevel`, `logging.getLogger`, `logging.basicConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/generate_orm.py:101 (<module>)`
