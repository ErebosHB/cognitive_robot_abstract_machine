[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.progressive.progressive_circuit`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py) (332 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 13 total functions/methods (11 active, 1 test-only, 1 unreferenced)

## Overview

Implements continual-learning progressive circuits (`CircuitColumn`, `AlignedUnits`, `ProgressiveProbabilisticCircuit`). Instantiates task-specific columns from a shared template circuit, laterally links every new `SumUnit` to aligned sum units of all prior columns with configurable `earlier_column_share`, and weights tasks by sample counts.

> **Module docstring:** The structure of a progressive probabilistic circuit: its columns and how they connect.

## Contents

- **Classes:** [`CircuitColumn`](#class-circuitcolumn) (3 methods), [`AlignedUnits`](#class-alignedunits) (1 methods), [`ProgressiveProbabilisticCircuit`](#class-progressiveprobabilisticcircuit) (9 methods)

## Classes

### Class `CircuitColumn`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L28-L86`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L28-L86) | **Decorators:** `@dataclass` | **Class references:** 14 prod, 13 test

The copy of the template that models one task inside a progressive circuit.

> **Note:**

    The column records its units when it is created, so it must be created before
    edges from it to other columns exist.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_name` | `str` | *(required)* | Readable name of the task. |
| `root` | `Unit` | *(required)* | Root unit of the column. |
| `unit_indices` | `frozenset[int]` | `field(init=False)` | Indices of the units the column owns. |
| `sample_count` | `int` | `field(default=0, init=False)` | Number of rows the column was last learned from; `ProgressiveProbabilisticCircuit.root` weights the column by its share of these rows. |

#### `CircuitColumn.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L60-L67`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L60-L67) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Record the units the column owns: its root and every unit below it.

**Implementation Details:**
- Mutates state: `self.unit_indices`
- Key calls: `frozenset`, `self.root.probabilistic_circuit.descendants`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CircuitColumn.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L69-L76`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L69-L76) (8 LOC)

```python
def contains(self, unit: Unit) -> bool
```

**Explanation:** Check whether a unit belongs to the column.

**Parameters:**
- `unit`: `Unit` — The unit to check.

**Returns:** `bool` — Whether the column owns the unit.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:86 (CircuitColumn.children_of)`

#### `CircuitColumn.children_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L78-L86`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L78-L86) (9 LOC)

```python
def children_of(self, unit: Unit) -> list[Unit]
```

**Explanation:** Get the children of a unit inside the column.

**Parameters:**
- `unit`: `Unit` — A unit the column owns.

**Returns:** `list[Unit]` — The children of the unit that the column owns, without those in other columns.

**Implementation Details:**
- Key calls: `self.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:316 (ProgressiveProbabilisticCircuit.aligned_units)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:315 (ProgressiveProbabilisticCircuit.aligned_units)`

### Class `AlignedUnits`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L91-L114`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L91-L114) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 7 prod, 2 test

Two units at the same structural position in two columns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left` | `Unit` | *(required)* | The unit of the first column. |
| `right` | `Unit` | *(required)* | The unit of the second column. |

#### `AlignedUnits.match`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L106-L114`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L106-L114) (9 LOC)

```python
def match(self) -> bool
```

**Explanation:** Check whether the two units have the same structure.

**Returns:** `bool` — Whether both units have the same type and model the same variables.

**Implementation Details:**
- Key calls: `type`, `tuple`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ProgressiveProbabilisticCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L119-L332`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L119-L332) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 42 test

A probabilistic circuit that learns tasks one after another, one column per task, as
progressive neural networks do.

Every column is a copy of `template`. Each sum unit of a new column also mixes
the aligned sum units of every earlier column, so the new column can reuse them
while they stay unchanged.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `template` | `ProbabilisticCircuit` | *(required)* | Circuit every column is copied from, structure and initial parameters. |
| `earlier_column_share` | `float` | `0.5` | Share of the start weight of every sum unit of a new column that goes to the aligned sum units of the earlier columns, split equally among them; the column's own children keep the rest in the proportions of `template`.  In `[0, 1)`; with `0` new columns do not read from earlier columns. |
| `columns` | `list[CircuitColumn]` | `field(default_factory=list, init=False)` | The columns, oldest first. |
| `circuit` | `ProbabilisticCircuit` | `field(init=False)` | The circuit holding `root` and every column. |
| `root` | `SumUnit` | `field(init=False)` | Sum unit mixing the roots of all columns. |

#### `ProgressiveProbabilisticCircuit.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L158-L168`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L158-L168) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Create the empty circuit and its root, which the columns are added below.

**Implementation Details:**
- Mutates state: `self.circuit`, `self.root`
- Key calls: `SumUnit`, `ProbabilisticCircuit`, `EarlierColumnShareOutOfRangeError`
- Raises: `EarlierColumnShareOutOfRangeError` (If `earlier_column_share` is not in `[0, 1)`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProgressiveProbabilisticCircuit.validate_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L170-L179`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L170-L179) (10 LOC)

```python
def validate_column(self, column: CircuitColumn) -> None
```

**Explanation:** Check that a column was added to this progressive circuit.

**Parameters:**
- `column`: `CircuitColumn` — The column to check.

**Returns:** `None`

**Implementation Details:**
- Key calls: `UnregisteredColumnError`
- Raises: `UnregisteredColumnError` (If the column belongs to another progressive circuit.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:72 (ProgressiveExpectationMaximization.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:268 (ProgressiveProbabilisticCircuit.restrict_root_to)`

#### `ProgressiveProbabilisticCircuit.add_column`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L181-L211`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L181-L211) (31 LOC)

```python
def add_column(self, task_name: str) -> CircuitColumn
```

**Explanation:** Appends a new continual-learning task column named `task_name` to a `ProgressiveProbabilisticCircuit`. Deep-copies `self.template`, verifies structural alignment against all existing columns (`_aligned_sum_units`, raising `ColumnStructureMismatchError` before mutating the circuit), mounts the copy into `self.circuit`, adds lateral edges from every new sum unit to aligned earlier sum units via `_connect_to_earlier_columns`, attaches the column under `self.root`, and reweights tasks by sample count.

**Contract (Docstring):** Add a column for a new task, connected to every earlier column.

Every sum unit of the new column also mixes the aligned sum unit of each earlier
column, starting with `earlier_column_share` of its weight. The circuit
stays unchanged if the template no longer matches the earlier columns.

**Parameters:**
- `task_name`: `str` — Readable name of the task.

**Returns:** `CircuitColumn` — The new column.

**Implementation Details:**
- Key calls: `self.weight_root_by_sample_count`, `self.root.add_subcircuit`, `self.columns.append`, `self._connect_to_earlier_columns`, `AlignedUnits`, `CircuitColumn`, `self.circuit.mount`, `self._aligned_sum_units`, `copy.deepcopy`
- Raises: `ColumnStructureMismatchError` (If the template differs in structure from the earlier columns.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (51 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 51)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:150 (test_progressive_circuit_leaves_template_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:161 (test_add_column_registers_column_below_normalized_root)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:173 (test_restrict_root_to_gives_whole_root_weight_to_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:174 (test_restrict_root_to_gives_whole_root_weight_to_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:190 (test_restrict_root_to_rejects_unregistered_column)` (+46 more)

#### `ProgressiveProbabilisticCircuit._connect_to_earlier_columns`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L213-L241`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L213-L241) (29 LOC)

```python
def _connect_to_earlier_columns(self, aligned_sum_units: list[AlignedUnits]) -> None
```

**Explanation:** Creates lateral transfer connections from each `SumUnit` in a newly mounted column to its structurally aligned `SumUnit`s in all earlier columns. Scales every new sum unit's existing outgoing edge weights by `1 - earlier_column_share` (in log space) and adds edges to earlier aligned sum units each weighted by `log(earlier_column_share / len(self.columns))`, doing nothing when `earlier_column_share == 0.0`.

**Contract (Docstring):** Make every earlier sum unit a child of its aligned sum unit of the new column,
with `earlier_column_share` of the start weight split equally among the
earlier columns.

With an `earlier_column_share` of `0`, the new column is not connected.

**Parameters:**
- `aligned_sum_units`: `list[AlignedUnits]` — The sum units of the new column, already in the circuit, paired with the aligned sum unit of each earlier column.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.circuit.add_edge`, `math.log`, `len`, `sum_unit.normalize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:202 (ProgressiveProbabilisticCircuit.add_column)`

#### `ProgressiveProbabilisticCircuit._aligned_sum_units`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L243-L258`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L243-L258) (16 LOC)

```python
def _aligned_sum_units(self, column: CircuitColumn) -> list[AlignedUnits]
```

**Explanation:** Pair every sum unit of a column with the aligned sum unit of each earlier
column, earliest column first.

**Parameters:**
- `column`: `CircuitColumn` — A column that is not part of the circuit yet.

**Returns:** `list[AlignedUnits]` — The pairs, the unit of `column` on the left.

**Implementation Details:**
- Key calls: `self.aligned_units`, `isinstance`
- Raises: `ColumnStructureMismatchError` (If the column differs in structure from an earlier column.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:195 (ProgressiveProbabilisticCircuit.add_column)`

#### `ProgressiveProbabilisticCircuit.restrict_root_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L260-L274`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L260-L274) (15 LOC)

```python
def restrict_root_to(self, column: CircuitColumn) -> None
```

**Explanation:** Give the whole weight of `root` to one column.

**Parameters:**
- `column`: `CircuitColumn` — The column that gets the whole weight.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.circuit.add_edge`, `self.validate_column`
- Raises: `UnregisteredColumnError` (If the column belongs to another progressive circuit.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:78 (ProgressiveExpectationMaximization.learn)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:176 (test_restrict_root_to_gives_whole_root_weight_to_column)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:195 (test_restrict_root_to_rejects_unregistered_column)`

#### `ProgressiveProbabilisticCircuit.weight_root_by_sample_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L276-L295`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L276-L295) (20 LOC)

```python
def weight_root_by_sample_count(self) -> None
```

**Explanation:** Weight every column below `root` by its share of all rows the columns were
learned from, so columns that were not learned get no weight.

Before any column was learned, every column gets the same weight.

**Returns:** `None`

**Implementation Details:**
- Key calls: `math.log`, `self.circuit.add_edge`, `self.root.normalize`, `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:83 (ProgressiveExpectationMaximization.learn)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:210 (ProgressiveProbabilisticCircuit.add_column)`

#### `ProgressiveProbabilisticCircuit.aligned_units`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L297-L323`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L297-L323) (27 LOC)

```python
def aligned_units(self, left: CircuitColumn, right: CircuitColumn) -> Iterator[AlignedUnits]
```

**Explanation:** Simultaneously traverses two `CircuitColumn` subgraphs (`left` and `right`) in breadth-first order following only intra-column edges (`column.children_of`), yielding paired `AlignedUnits` at structurally corresponding positions. Validates unit-type/scope agreement (`aligned.match()`) and identical child counts at every step, raising `ColumnStructureMismatchError` on any divergence.

**Contract (Docstring):** Walk two columns in parallel, without following edges between columns.

**Parameters:**
- `left`: `CircuitColumn` — The first column.
- `right`: `CircuitColumn` — The second column.

**Returns:** `Iterator[AlignedUnits]` — The units at matching positions, starting with the roots.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `queue.popleft`, `visited.add`, `left.children_of`, `right.children_of`, `aligned.match`, `len`, `ColumnStructureMismatchError`, `queue.extend`, `AlignedUnits`, `zip` (+2 more)
- Raises: `ColumnStructureMismatchError` (If the columns differ in structure.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:256 (ProgressiveProbabilisticCircuit._aligned_sum_units)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:352 (test_aligned_units_pair_every_unit_of_both_columns)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:370 (test_aligned_units_rejects_different_unit_types)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:384 (test_aligned_units_rejects_different_scopes)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:406 (test_aligned_units_rejects_different_child_counts)`

#### `ProgressiveProbabilisticCircuit.units_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py:L325-L332`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/progressive_circuit.py#L325-L332) (8 LOC)

```python
def units_of(self, column: CircuitColumn) -> set[Unit]
```

**Explanation:** Get the units of a column from the circuit.

**Parameters:**
- `column`: `CircuitColumn` — A column of this progressive circuit.

**Returns:** `set[Unit]` — The units the column owns.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/expectation_maximization.py:95 (ProgressiveExpectationMaximization.learnable_units)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:91 (_gaussian_leaves)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:105 (_sum_unit_weights)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:355 (test_aligned_units_pair_every_unit_of_both_columns)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:358 (test_aligned_units_pair_every_unit_of_both_columns)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:422 (test_units_of_columns_are_disjoint)` (+4 more)
