[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.scripts.parse_procthor_worlds_and_calculate_containment_ratio`

- **Source:** [`semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py`](../../../../../semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py) (104 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Dataset processing script that iterates over ProcTHOR-10k houses, constructs each `World` via `ProcTHORParser` backed by the asset database, annotates bodies with `ProcthorResolver`, and persists both the world DAOs and all pairwise `InsideOf` spatial containment ratios (> 0.0) into an experiments database.

> **Module docstring:** Loads the ProcTHOR worlds from the database and saves which of their objects lie inside
which others.

## Contents

- **Top-Level Functions:** [`parse_procthor_worlds_and_calculate_containment_ratio`](#parse_procthor_worlds_and_calculate_containment_ratio)

## Top-Level Functions

### `parse_procthor_worlds_and_calculate_containment_ratio`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py:L28-L100`](../../../../../semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py#L28-L100) (73 LOC)

```python
def parse_procthor_worlds_and_calculate_containment_ratio()
```

**Explanation:** Entry point that opens sessions to `SEMANTIC_DIGITAL_TWIN_DATABASE_URI` and `PROCTHOR_EXPERIMENTS_DATABASE_URI` and iterates over the `procthor-10k` training split (resuming from index 5058). For each house, builds the `World` with `ProcTHORParser`, resolves semantic annotations via `ProcthorResolver`, computes pairwise `InsideOf.compute_containment_ratio()` across all distinct kinematic entities, persists the world and positive containment DAOs, and clears sessions and `SymbolGraph` per iteration.

**Contract (Docstring):** Parse every ProcTHOR house into a world and save the world, together with which of
its objects lie inside which others, to the experiments database.

**Implementation Details:**
- Key calls: `enumerate`, `tqdm.tqdm`, `ProcTHORParser`, `parser.create_world`, `logging.error`, `ProcthorResolver`, `classes_of_module`, `issubclass`, `resolver.resolve`, `world.modify_world` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py:104 (<module>)`
