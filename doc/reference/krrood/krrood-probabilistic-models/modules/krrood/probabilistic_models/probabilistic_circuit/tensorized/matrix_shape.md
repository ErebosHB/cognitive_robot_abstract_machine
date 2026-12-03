[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.matrix_shape`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py) (39 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the hashable `MatrixShape2D` dataclass storing normalized Python `int` `number_of_rows` and `number_of_columns` dimensions with a `to_tuple()` converter for array libraries, used by edge matrices and probability tables.

> **Module docstring:** The shape of a matrix of the layers of a layered circuit, such as an edge matrix or a
probability table.

## Contents

- **Classes:** [`MatrixShape2D`](#class-matrixshape2d) (2 methods)

## Classes

### Class `MatrixShape2D`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py:L13-L39`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py#L13-L39) | **Decorators:** `@dataclass(kw_only=True, unsafe_hash=True)` | **Class references:** 29 prod, 19 test

The number of rows and of columns of a matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_rows` | `int` | *(required)* | The number of rows. |
| `number_of_columns` | `int` | *(required)* | The number of columns. |

#### `MatrixShape2D.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py:L28-L33`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py#L28-L33) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Store the numbers as Python integers, whatever integer type they were given as.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.number_of_columns`, `self.number_of_rows`
- Key calls: `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MatrixShape2D.to_tuple`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py:L35-L39`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/matrix_shape.py#L35-L39) (5 LOC)

```python
def to_tuple(self) -> tuple[int, int]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[int, int]` — The shape as array libraries take it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:617 (DenseEdgeMatrix.stored_shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:627 (DenseEdgeMatrix.from_edge_positions)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:634 (DenseEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:362 (DenseProbabilityTable.from_entries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:527 (SparseProbabilityTable.from_entries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:533 (SparseProbabilityTable.from_entries)`
