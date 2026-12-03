[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.ormatic_experiments.maintainability`

- **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py) (186 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 7 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Quantifies ORMatic's maintainability impact on CRAM (`measure_maintainability`, `MaintainabilityResult`, `main`) by comparing the developer-maintained `orm/model.py` files in `coraplex` and `semantic_digital_twin` against the auto-generated `coraplex/src/coraplex/orm/ormatic_interface.py`. Computes non-blank LOC, generated-to-maintained LOC ratio, Radon Maintainability Index and rank, AST-counted `DataAccessObject` classes, and manual `AlternativeMapping` subclasses, printing a Typst summary table.

> **Module docstring:** This module measures the maintainability of ORMatic's impact on the CRAM repository by
analyzing lines of code and maintainability indices of developer- authored files versus
auto-generated files.

It computes various metrics to understand the reduction of manual maintenance effort.

## Contents

- **Top-Level Functions:** [`_count_loc`](#_count_loc), [`_maintainability_index`](#_maintainability_index), [`_count_alternative_mappings`](#_count_alternative_mappings), [`_count_mapped_classes`](#_count_mapped_classes), [`_find_cram_model_files`](#_find_cram_model_files), [`measure_maintainability`](#measure_maintainability), [`main`](#main)
- **Classes:** [`MaintainabilityResult`](#class-maintainabilityresult) (0 methods)

## Top-Level Functions

### `_count_loc`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L28-L33`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L28-L33) (6 LOC)

```python
def _count_loc(path: pathlib.Path) -> int
```

**Explanation:** Count non-blank lines in a Python source file.

**Parameters:**
- `path`: `pathlib.Path`

**Returns:** `int` — Returns `sum((1 for line in f if line.strip()))`.

**Implementation Details:**
- Key calls: `path.open`, `sum`, `line.strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/maintainability.py:159 (measure_maintainability)`, `experiments/src/experiments/ormatic_experiments/maintainability.py:160 (measure_maintainability)`

### `_maintainability_index`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L36-L40`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L36-L40) (5 LOC)

```python
def _maintainability_index(source: str) -> float
```

**Explanation:** Return the radon Maintainability Index (0–100) for *source*.

**Parameters:**
- `source`: `str`

**Returns:** `float` — Returns `round(mi_visit(source, multi=True), 1)`.

**Implementation Details:**
- Key calls: `round`, `mi_visit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/maintainability.py:162 (measure_maintainability)`

### `_count_alternative_mappings`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L43-L55`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L43-L55) (13 LOC)

```python
def _count_alternative_mappings(model_path: pathlib.Path) -> int
```

**Explanation:** Count AlternativeMapping subclasses defined in *model_path*.

**Parameters:**
- `model_path`: `pathlib.Path`

**Returns:** `int`

**Implementation Details:**
- Key calls: `sum`, `ast.walk`, `isinstance`, `any`, `ast.unparse`, `ast.parse`, `model_path.read_text`, `model_path.exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/maintainability.py:169 (measure_maintainability)`

### `_count_mapped_classes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L58-L72`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L58-L72) (15 LOC)

```python
def _count_mapped_classes(interface_path: pathlib.Path) -> int
```

**Explanation:** Count DataAccessObject classes in *interface_path*.

Excludes the `DeclarativeBase` subclass and association-table helpers (those
inheriting from `AssociationDataAccessObject`).

**Parameters:**
- `interface_path`: `pathlib.Path`

**Returns:** `int` — Returns `sum((1 for node in ast.walk(tree) if isinstance(node, ast.ClassDef) and (not any(('DeclarativeBase' in ast.unparse(b) for b in node.bases))) and (not any(('AssociationDataAccessObj`.

**Implementation Details:**
- Key calls: `sum`, `ast.walk`, `isinstance`, `any`, `ast.unparse`, `ast.parse`, `interface_path.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/maintainability.py:168 (measure_maintainability)`

### `_find_cram_model_files`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L127-L138`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L127-L138) (12 LOC)

```python
def _find_cram_model_files(repo_root: pathlib.Path) -> list[pathlib.Path]
```

**Explanation:** Return `*/orm/model.py` files for coraplex and semantic_digital_twin only.

**Parameters:**
- `repo_root`: `pathlib.Path`

**Returns:** `list[pathlib.Path]` — Returns `sorted((p for p in repo_root.rglob('orm/model.py') if '__pycache__' not in p.parts and 'test' not in p.parts and ('.git' not in p.parts) and (p.relative_to(repo_root).parts[0] in _`.

**Implementation Details:**
- Key calls: `sorted`, `repo_root.rglob`, `p.relative_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/maintainability.py:156 (measure_maintainability)`

### `measure_maintainability`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L141-L171`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L141-L171) (31 LOC)

```python
def measure_maintainability(repo_root: pathlib.Path=_REPO_ROOT, cram_interface: pathlib.Path=_coraplex_INTERFACE) -> MaintainabilityResult
```

**Explanation:** Scans `coraplex` and `semantic_digital_twin` for `orm/model.py` files via `_find_cram_model_files`, concatenates their source to compute the Radon Maintainability Index (`mi_visit`) and rank (`mi_rank`), and sums non-blank maintained LOC and AST-detected `AlternativeMapping` subclasses. Compares those against the generated `cram_interface` file's non-blank LOC and `DataAccessObject` class count (excluding `DeclarativeBase` and `AssociationDataAccessObject`), returning a `MaintainabilityResult` with the generated-to-maintained ratio.

**Contract (Docstring):** Measure ORMatic's maintainability impact on the CRAM repository.

Scans the coraplex and semantic_digital_twin model.py files (the developer-
maintained ORMatic input) and compares them against coraplex's ormatic_interface.py
(the generated output that would otherwise require manual maintenance).

**Parameters:**
- `repo_root`: `pathlib.Path` = `_REPO_ROOT` — Root of the CRAM repository to scan.
- `cram_interface`: `pathlib.Path` = `_coraplex_INTERFACE` — Path to the generated CRAM ormatic_interface.py.

**Returns:** `MaintainabilityResult` — A single result summarising the maintainability comparison.

**Implementation Details:**
- Key calls: `MaintainabilityResult`, `mi_rank`, `_count_mapped_classes`, `sum`, `_count_alternative_mappings`, `round`, `_maintainability_index`, `_count_loc`, `'\n'.join`, `f.read_text` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/maintainability.py:175 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L174-L182`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L174-L182) (9 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.ormatic_experiments.maintainability`) that executes `measure_maintainability()`, prints the `MaintainabilityResult` formatted as a Typst table via `TypstRenderer`, and prints a one-line summary stating the LOC reduction factor achieved by ORMatic.

**Implementation Details:**
- Key calls: `print`, `round`, `TypstRenderer(ExperimentsTable([result])).render_table`, `TypstRenderer`, `ExperimentsTable`, `measure_maintainability`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/maintainability.py:186 (<module>)`

## Classes

### Class `MaintainabilityResult`

**Source:** [`experiments/src/experiments/ormatic_experiments/maintainability.py:L76-L124`](../../../../../../experiments/src/experiments/ormatic_experiments/maintainability.py#L76-L124) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Single-row summary of ORMatic's maintainability impact on CRAM.

Compares the developer-maintained model.py files (coraplex + semantic_digital_twin)
against the generated ormatic_interface.py.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `maintainability_index` | `float` | *(required)* | Radon MI score (0–100) computed on the concatenated coraplex and semantic_digital_twin model.py sources.  Higher is more maintainable. |
| `maintainability_rank` | `str` | *(required)* | Radon MI rank: A (>19), B (9–19), or C (≤9). |
| `mapped_classes` | `int` | *(required)* | Number of DataAccessObject classes in the generated interface (excludes the DeclarativeBase root and association-table helpers). |
| `alternative_mappings` | `int` | *(required)* | Total AlternativeMapping subclasses across coraplex's and semantic_digital_twin's model.py files — the manual mapping effort that ORMatic cannot automate. |
| `maintained_lines_of_code` | `int` | *(required)* | Non-blank LOC across the coraplex and semantic_digital_twin model.py files — the code a developer authors and maintains when using ORMatic. |
| `generated_lines_of_code` | `int` | *(required)* | Non-blank LOC of coraplex's ormatic_interface.py — the SQLAlchemy mapping code ORMatic generates automatically, which would otherwise need manual maintenance. |
| `ratio` | `float` | *(required)* | Ratio of generated LOC to maintained LOC (generated / maintained). |

*No methods defined directly on this class (pure data/enum/marker class).*
