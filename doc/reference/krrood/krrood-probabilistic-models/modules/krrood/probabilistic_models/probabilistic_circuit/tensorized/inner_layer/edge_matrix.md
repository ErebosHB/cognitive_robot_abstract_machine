[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py) (1310 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 11 classes, 0 top-level functions, 77 total functions/methods (76 active, 1 test-only, 0 unreferenced)

## Overview

Implements the pluggable connectivity and reduction engine for inner layers via `RowReduction` (`SUM`, `PRODUCT`, `LOG_SUM_EXP` with autodiff-safe max-shifting), `SparseEntries`, `EdgeWeighting`, `EdgePositions`, and the abstract `EdgeMatrix` with three concrete layouts: `SparseEdgeMatrix` (rank-grouped ragged reductions without padding), `DenseEdgeMatrix` (full boolean-masked matrix reductions), and `BlockEdgeMatrix` (stacking equal-shape dense blocks into `EdgeBlockStack` for batched `matmul` weighted/log-weighted sums and `CrossProductRanges` structured cross-product reductions).

> **Module docstring:** The edges of an inner layer of a layered circuit, as the entries of a matrix whose rows
are the nodes of the layer and whose columns are the nodes of its child layers, and the
reductions that combine values along the edges of every node.

## Contents

- **Classes:** [`RowReduction`](#class-rowreduction) (5 methods), [`SparseEntries`](#class-sparseentries) (1 methods), [`EdgeWeighting`](#class-edgeweighting) (0 methods), [`EdgePositions`](#class-edgepositions) (0 methods), [`EdgeMatrix`](#class-edgematrix) (15 methods), [`SparseEdgeMatrix`](#class-sparseedgematrix) (11 methods), [`DenseEdgeMatrix`](#class-denseedgematrix) (11 methods), [`EdgeBlockStackShape`](#class-edgeblockstackshape) (2 methods), [`CrossProductRanges`](#class-crossproductranges) (5 methods), [`EdgeBlockStack`](#class-edgeblockstack) (12 methods), [`BlockEdgeMatrix`](#class-blockedgematrix) (15 methods)

## Classes

### Class `RowReduction`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L41-L140`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L41-L140) | **Bases:** `Enum` | **Class references:** 34 prod, 24 test

An associative and commutative operation that combines the values along the edges of
a node.

#### `RowReduction.identity`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L63-L73`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L63-L73) (11 LOC)

```python
@property
def identity(self) -> float
```

**Explanation:** Implementation defined in source.

**Returns:** `float` — The result of combining no values.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:546 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:566 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:657 (DenseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1300 (BlockEdgeMatrix.nodes_in_order)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:208 (test_reduce_by_row_gives_a_row_without_entries_the_identity)`

#### `RowReduction.combine`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L75-L90`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L75-L90) (16 LOC)

```python
def combine(self, namespace: ModuleType, first: BackendArray, second: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `namespace`: `ModuleType` — The array namespace of both arrays.
- `first`: `BackendArray` — Values to combine element by element.
- `second`: `BackendArray` — Values of the same shape as `first`.

**Returns:** `BackendArray` — Both values combined element by element.

**Implementation Details:**
- Key calls: `namespace.add`, `namespace.multiply`, `namespace.logaddexp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:359 (EdgeMatrix.reduce_child_values_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:557 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:819 (CrossProductRanges.combine_ranges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1020 (EdgeBlockStack.weighted_reduction)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:407 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `RowReduction.reduce_last_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L92-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L92-L110) (19 LOC)

```python
def reduce_last_axis(self, namespace: ModuleType, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `namespace`: `ModuleType` — The array namespace of the values.
- `values`: `BackendArray` — The values to combine, along the last axis.

**Returns:** `BackendArray` — The values combined along the last axis, which is removed.

**Implementation Details:**
- Key calls: `namespace.sum`, `namespace.prod`, `self.finite_largest_value`, `namespace.exp`, `self.shifted_logarithm`, `namespace.squeeze`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:659 (DenseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:972 (EdgeBlockStack.reduce_child_values_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1018 (EdgeBlockStack.weighted_reduction)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1236 (BlockEdgeMatrix.reduce_by_row)`

#### `RowReduction.finite_largest_value`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L113-L124`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L113-L124) (12 LOC)

```python
@staticmethod
def finite_largest_value(*, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `BackendArray` — Logarithms of values to add up along the last axis.

**Returns:** `BackendArray` — The largest value along the last axis, kept as an axis of length one, or zero where every value is `-inf`, a constant of automatic differentiation, as subtracting it and adding it back cancels out.

**Implementation Details:**
- Key calls: `GradientStop.from_arrays(arrays=[values]).stop_gradient`, `GradientStop.from_arrays`, `namespace.where`, `namespace.isfinite`, `namespace.max`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:106 (RowReduction.reduce_last_axis)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1071 (EdgeBlockStack.log_weighted_sums)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1072 (EdgeBlockStack.log_weighted_sums)`

#### `RowReduction.shifted_logarithm`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L127-L140`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L127-L140) (14 LOC)

```python
@staticmethod
def shifted_logarithm(*, total: BackendArray, shift: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `total`: `BackendArray` — Non-negative sums of the exponentials of values minus `shift`.
- `shift`: `BackendArray` — What was subtracted from the logarithms before they were summed.

**Returns:** `BackendArray` — The logarithm of the sums plus `shift`, `-inf` where a sum is zero.

**Implementation Details:**
- Key calls: `namespace.where`, `namespace.log`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:108 (RowReduction.reduce_last_axis)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1077 (EdgeBlockStack.log_weighted_sums)`

### Class `SparseEntries`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L147-L179`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L147-L179) | **Decorators:** `@dataclass` | **Class references:** 26 prod, 23 test

Entries of a two dimensional matrix, as one array per coordinate.

The `k`-th entry of every array belongs to the `k`-th entry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `BackendArray` | *(required)* | The value of every entry. |
| `rows` | `npt.NDArray[np.int64]` | *(required)* | The row of every entry. |
| `columns` | `npt.NDArray[np.int64]` | *(required)* | The column of every entry. |

#### `SparseEntries.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L170-L179`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L170-L179) (10 LOC)

```python
@classmethod
def concatenate(cls, parts: list[SparseEntries]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parts`: `list[SparseEntries]` — The entries to join, in order.

**Returns:** `Self` — All entries of the parts.

**Implementation Details:**
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:998 (test_sparse_entries_concatenate_into_one_array)`

### Class `EdgeWeighting`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L186-L201`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L186-L201) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 6 test

Values along the edges that the value of the child of every edge is joined with
before the values along the edges of a node are reduced.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stored` | `BackendArray` | *(required)* | The values along the edges, as the edge matrix stores them. |
| `combination` | `RowReduction` | *(required)* | The reduction whose `RowReduction.combine` joins the value of a child with the value of its edge. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EdgePositions`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L208-L223`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L208-L223) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

The row and the column of every edge of an edge matrix.

The `k`-th entry of both arrays belongs to the `k`-th edge.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rows` | `npt.NDArray[np.int64]` | *(required)* | The node of every edge. |
| `columns` | `npt.NDArray[np.int64]` | *(required)* | The column of the child node of every edge. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EdgeMatrix`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L230-L411`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L230-L411) | **Bases:** `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 16 prod, 8 test

Which entries of the matrix of shape (#nodes, total number of nodes of the child
layers) are edges, and how values along the edges of every node are combined.

The edges are structure, fixed once constructed. Values along the edges are laid out
as the subclass stores them, which only the methods of the subclass read.

#### `EdgeMatrix.shape`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L241-L245`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L241-L245) (5 LOC)

```python
@property
@abstractmethod
def shape(self) -> MatrixShape2D
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `MatrixShape2D` — The number of nodes and the total number of nodes of the child layers.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 20, tests: 5)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.shape`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.shape`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.shape`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:800 (InnerLayer.number_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:808 (InnerLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:807 (InnerLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:897 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:388 (EdgeMatrix.gather)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:392 (EdgeMatrix.gather)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:352 (reduced_by_definition)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:368 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:394 (test_reduce_weighted_child_values_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:406 (test_reduce_weighted_child_values_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:496 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn)`

#### `EdgeMatrix.rows`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L249-L253`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L249-L253) (5 LOC)

```python
@property
@abstractmethod
def rows(self) -> npt.NDArray[np.int64]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `npt.NDArray[np.int64]` — The node of every edge, the edges in the order of this matrix.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (16 sites) (cross-pkg: 0, intra-pkg: 16, dynamic: 8, tests: 14)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.rows`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.rows`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.rows`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:897 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:925 (InnerLayer.inner_layer_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:369 (EdgeMatrix.number_of_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:388 (EdgeMatrix.gather)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:395 (EdgeMatrix.gather)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:399 (EdgeMatrix.gather)` (+10 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:351 (reduced_by_definition)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:368 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:394 (test_reduce_weighted_child_values_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:402 (test_reduce_weighted_child_values_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:130 (RandomSumProductNetworkCase.host_after)` (+9 more)

#### `EdgeMatrix.columns`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L257-L262`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L257-L262) (6 LOC)

```python
@property
@abstractmethod
def columns(self) -> npt.NDArray[np.int64]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `npt.NDArray[np.int64]` — The column of the child node of every edge, the edges in the order of this matrix.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 6, tests: 6)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.columns`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.columns`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.columns`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:897 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:922 (InnerLayer.inner_layer_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:346 (SumLayer.values_of_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:370 (SumLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:707 (SumLayer._structural_pass)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:942 (SumLayer.is_identity)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:351 (reduced_by_definition)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:368 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:394 (test_reduce_weighted_child_values_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:402 (test_reduce_weighted_child_values_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:408 (test_reduce_weighted_child_values_by_row_on_every_backend)` (+1 more)

#### `EdgeMatrix.stored_shape`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L266-L270`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L266-L270) (5 LOC)

```python
@property
@abstractmethod
def stored_shape(self) -> tuple[int, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[int, ...]` — The shape of the values along the edges as this matrix stores them.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.stored_shape`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.stored_shape`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.stored_shape`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:302 (SumLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:300 (SumLayer.validate_own)`

#### `EdgeMatrix.from_edge_positions`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L274-L287`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L274-L287) (14 LOC)

```python
@classmethod
@abstractmethod
def from_edge_positions(cls, *, rows: npt.NDArray[np.int64], columns: npt.NDArray[np.int64], shape: MatrixShape2D) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The node of every edge.
- `columns`: `npt.NDArray[np.int64]` — The column of the child node of every edge.
- `shape`: `MatrixShape2D` — The number of nodes and of child nodes.

**Returns:** `Self` — The matrix with these edges.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.from_edge_positions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.from_edge_positions`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.from_edge_positions`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:896 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:141 (ProductLayer.from_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:109 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:71 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:367 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:393 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `EdgeMatrix.stored_values`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L290-L297`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L290-L297) (8 LOC)

```python
@abstractmethod
def stored_values(self, *, entries: SparseEntries, padding: float) -> BackendArray
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `entries`: `SparseEntries` — Values at edges of this matrix, in any order if this matrix stores entries that are not edges, in its own order otherwise.
- `padding`: `float` — The value of the stored entries that are not edges.

**Returns:** `BackendArray` — The values as this matrix stores them, an array of their backend.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 4)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.stored_values`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.stored_values`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.stored_values`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:373 (SumLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:712 (SumLayer._structural_pass)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:76 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:207 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:394 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:400 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `EdgeMatrix.edge_values`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L300-L305`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L300-L305) (6 LOC)

```python
@abstractmethod
def edge_values(self, *, stored: BackendArray) -> EdgeValues
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `stored`: `BackendArray` — Values as this matrix stores them.

**Returns:** `EdgeValues` — The value of every edge, in the order of this matrix.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.edge_values`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.edge_values`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.edge_values`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:384 (SumLayer.edge_log_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:410 (SumLayer.normalized_edge_log_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:600 (SumLayer.sample_forward)`

#### `EdgeMatrix.values_of_columns`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L308-L313`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L308-L313) (6 LOC)

```python
@abstractmethod
def values_of_columns(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.

**Returns:** `BackendArray` — The value of the column of every edge, as this matrix stores values.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.values_of_columns`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.values_of_columns`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.values_of_columns`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:357 (EdgeMatrix.reduce_child_values_by_row)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:79 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:375 (test_reduce_by_row_on_every_backend)`

#### `EdgeMatrix.values_of_rows`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L316-L321`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L316-L321) (6 LOC)

```python
@abstractmethod
def values_of_rows(self, *, values: NodeValues) -> BackendArray
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `values`: `NodeValues` — One value per node of a layer.

**Returns:** `BackendArray` — The value of the node of every edge, as this matrix stores values.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.values_of_rows`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.values_of_rows`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.values_of_rows`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:401 (SumLayer.normalized_log_weights)`

#### `EdgeMatrix.reduce_by_row`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L324-L336`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L324-L336) (13 LOC)

```python
@abstractmethod
def reduce_by_row(self, *, values: BackendArray, reduction: RowReduction) -> BackendArray
```

**Explanation:** Combine the values along the edges of every node, giving the identity of the
reduction to a node without edges.

**Parameters:**
- `values`: `BackendArray` — Values along the edges, as this matrix stores them.
- `reduction`: `RowReduction` — How the values along the edges of a node are combined.

**Returns:** `BackendArray` — The combined values with the nodes in the last axis, an array of the backend of `values`.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 6)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.SparseEdgeMatrix.reduce_by_row`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix.reduce_by_row`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.reduce_by_row`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:362 (EdgeMatrix.reduce_child_values_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:391 (SumLayer.log_normalization_constants)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:78 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:374 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:158 (test_reduce_by_row_with_logaddexp_is_the_logsumexp_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:176 (test_reduce_by_row_with_add_is_the_sum_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:189 (test_reduce_by_row_of_only_minus_infinity_with_logaddexp_is_minus_infinity)` (+1 more)

#### `EdgeMatrix.reduce_child_values_by_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L338-L362`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L338-L362) (25 LOC)

```python
def reduce_child_values_by_row(self, *, values: BackendArray, reduction: RowReduction, weighting: EdgeWeighting | None=None) -> BackendArray
```

**Explanation:** Default implementation combining child-node `values` along each row's incident edges in an `EdgeMatrix`. Gathers column values via `values_of_columns`, optionally combines them with edge weights via `weighting.combination.combine` when `weighting` is supplied, and reduces along rows using `reduce_by_row` (assigning `reduction.identity` to edgeless nodes).

**Contract (Docstring):** Combine the values of the children of every node, each first joined with the
value of its edge if a weighting is given, giving the identity of the reduction
to a node without edges.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.
- `reduction`: `RowReduction` — How the values along the edges of a node are combined.
- `weighting`: `EdgeWeighting | None` = `None` — The values along the edges and how they join the values of the children.

**Returns:** `BackendArray` — The combined values with the nodes in the last axis, an array of the backend of `values`.

**Implementation Details:**
- Key calls: `self.reduce_by_row`, `weighting.combination.combine`, `array_namespace`, `self.values_of_columns`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 4)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.BlockEdgeMatrix.reduce_child_values_by_row`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:263 (ProductLayer.combine_factors)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:440 (SumLayer._weighted_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:473 (SumLayer.log_weighted_sum)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:200 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:243 (test_gradients_of_block_reduction_are_those_of_the_sparse_reduction.gradients.total)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:390 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:411 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `EdgeMatrix.number_of_edges`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L365-L369`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L365-L369) (5 LOC)

```python
@property
def number_of_edges(self) -> int
```

**Explanation:** Read-only property returning `len(self.rows)`.

**Returns:** `int` — The number of edges.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 3, tests: 9)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:392 (EdgeMatrix.gather)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:396 (EdgeMatrix.gather)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:481 (SparseEdgeMatrix.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:507 (SparseEdgeMatrix.stored_shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1130 (BlockEdgeMatrix.stored_shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:623 (ProductLayer.is_identity)` (+6 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:118 (test_hidden_chow_liu_tree_has_one_mixture_of_the_hidden_states_at_its_root)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:196 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:229 (test_gradients_of_block_reduction_are_those_of_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:383 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:427 (test_stack_shape_counts_the_blocks_and_their_rows_and_columns)` (+4 more)

#### `EdgeMatrix.structure_array_copies`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L372-L377`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L372-L377) (6 LOC)

```python
@functools.cached_property
def structure_array_copies(self) -> StructureArrayCopies
```

**Explanation:** Cached property returning `StructureArrayCopies()`.

**Returns:** `StructureArrayCopies` — The copies of the arrays of this matrix on the devices of the values they are used with.

**Implementation Details:**
- Key calls: `StructureArrayCopies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 2, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:530 (SparseEdgeMatrix.values_of_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:535 (SparseEdgeMatrix.values_of_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:551 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:571 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:655 (DenseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1210 (BlockEdgeMatrix.values_of_columns)` (+2 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:74 (test_copies_of_an_input_layer_share_its_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:107 (test_a_deep_copy_of_an_input_layer_starts_without_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:106 (test_a_deep_copy_of_an_input_layer_starts_without_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:109 (test_a_deep_copy_of_an_input_layer_starts_without_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:127 (test_a_layer_copied_back_from_torch_round_trips_through_json)`

#### `EdgeMatrix.gather`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L380-L400`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L380-L400) (21 LOC)

```python
@functools.cached_property
def gather(self) -> npt.NDArray[np.int64]
```

**Explanation:** The positions of the edges of every node in the order of this matrix, as a
rectangular index matrix of shape (#nodes, largest number of edges of a node).

Nodes with fewer edges are padded with the position one past the last edge,
which `pad` fills with a neutral value.

**Returns:** `npt.NDArray[np.int64]` — Returns `result`.

**Implementation Details:**
- Key calls: `np.arange`, `np.repeat`, `np.concatenate`, `np.cumsum`, `np.argsort`, `np.full`, `max`, `len`, `int`, `counts.max` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:480 (SparseEdgeMatrix.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:623 (SumLayer.route_rows_of_node)`

#### `EdgeMatrix.pad`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L403-L411`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L403-L411) (9 LOC)

```python
@staticmethod
def pad(values: EdgeValues, padding: float) -> EdgeValues
```

**Explanation:** Append the slot that `gather` pads with.

**Parameters:**
- `values`: `EdgeValues` — One value per edge.
- `padding`: `float` — The value of the padding slot.

**Returns:** `EdgeValues` — The values with one extra entry.

**Implementation Details:**
- Key calls: `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:599 (SumLayer.sample_forward)`

### Class `SparseEdgeMatrix`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L415-L573`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L415-L573) | **Bases:** `EdgeMatrix` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 9 prod, 14 test

An edge matrix that stores one value per edge.

Reducing values by node gathers the values of the `k`-th edge of every node with
more than `k` edges at once, so it never pads a node to the one with most edges.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `edge_rows` | `npt.NDArray[np.int64]` | *(required)* | The node of every edge. |
| `edge_columns` | `npt.NDArray[np.int64]` | *(required)* | The column of the child node of every edge. |
| `matrix_shape` | `MatrixShape2D` | *(required)* | The number of nodes and of child nodes. |
| `rows_by_entry_count` | `npt.NDArray[np.int64]` | `field(init=False)` | The nodes ordered by their number of edges, the one with most edges first. |
| `entry_count_ranks` | `npt.NDArray[np.int64]` | `field(init=False)` | The position of every node in `rows_by_entry_count`. |
| `entry_positions_by_rank` | `list[npt.NDArray[np.int64]]` | `field(init=False)` | Element `k` lists the position of the `k`-th edge of every node with more than `k` edges, the nodes ordered as `rows_by_entry_count`. For edges of the nodes `[2, 0, 2, 1, 2, 0]`:  .. code-block:: python      rows_by_entry_count     = [2, 0, 1, 3]     entry_positions_by_rank = [[0, 1, 3],  # the first edge of nodes 2, 0 and 1                               [2, 5],     # the second edge of nodes 2 and 0                               [4]]        # the third edge of node 2 |
| `stores_every_column_once_in_order` | `bool` | `field(init=False)` | Whether the `k`-th edge is in column `k` and every column holds one edge, so that taking the columns of the edges from a row of values is the identity. |

#### `SparseEdgeMatrix.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L468-L491`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L468-L491) (24 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Derive the order of the nodes by their number of edges and the positions of
their edges by rank.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.edge_columns`, `self.edge_rows`, `self.entry_count_ranks`, `self.entry_positions_by_rank`, `self.rows_by_entry_count`, `self.stores_every_column_once_in_order`
- Key calls: `len`, `np.array_equal`, `np.arange`, `enumerate`, `(gather_by_entry_count < self.number_of_edges).sum`, `np.argsort`, `np.bincount`, `np.asarray`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SparseEdgeMatrix.shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L494-L495`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L494-L495) (2 LOC)

```python
@property
def shape(self) -> MatrixShape2D
```

**Explanation:** Read-only property returning `self.matrix_shape`.

**Returns:** `MatrixShape2D` — The number of nodes and the total number of nodes of the child layers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (20 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 20, tests: 12)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.shape`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:543 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:554 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:565 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:594 (DenseEdgeMatrix.shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:593 (DenseEdgeMatrix.shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:775 (CrossProductRanges.from_block_columns)` (+14 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:53 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:141 (test_sums_of_one_shape_are_one_stack)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:142 (test_sums_of_one_shape_are_one_stack)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:198 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:193 (test_block_reduction_of_child_values_is_the_sparse_reduction)` (+7 more)

#### `SparseEdgeMatrix.rows`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L498-L499`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L498-L499) (2 LOC)

```python
@property
def rows(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `self.edge_rows`.

**Returns:** `npt.NDArray[np.int64]` — The node of every edge, the edges in the order of this matrix.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 19)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.rows`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:177 (SparseEntries.concatenate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:609 (DenseEdgeMatrix.rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:636 (DenseEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1122 (BlockEdgeMatrix.rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1193 (BlockEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:397 (ProductLayer.sample_forward)` (+2 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:48 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:72 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:95 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:104 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:156 (test_blocks_of_consecutive_regions_have_contiguous_columns)` (+14 more)

#### `SparseEdgeMatrix.columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L502-L503`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L502-L503) (2 LOC)

```python
@property
def columns(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `self.edge_columns`.

**Returns:** `npt.NDArray[np.int64]` — The column of the child node of every edge, the edges in the order of this matrix.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 18)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.columns`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:178 (SparseEntries.concatenate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:613 (DenseEdgeMatrix.columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:637 (DenseEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1126 (BlockEdgeMatrix.columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1194 (BlockEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:111 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:49 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:73 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:96 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:104 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:157 (test_blocks_of_consecutive_regions_have_contiguous_columns)` (+13 more)

#### `SparseEdgeMatrix.stored_shape`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L506-L507`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L506-L507) (2 LOC)

```python
@property
def stored_shape(self) -> tuple[int, ...]
```

**Explanation:** Read-only property returning `(self.number_of_edges,)`.

**Returns:** `tuple[int, ...]` — The shape of the values along the edges as this matrix stores them.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_shape) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_shape`

#### `SparseEdgeMatrix.from_edge_positions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L510-L517`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L510-L517) (8 LOC)

```python
@classmethod
def from_edge_positions(cls, *, rows: npt.NDArray[np.int64], columns: npt.NDArray[np.int64], shape: MatrixShape2D) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The node of every edge.
- `columns`: `npt.NDArray[np.int64]` — The column of the child node of every edge.
- `shape`: `MatrixShape2D` — The number of nodes and of child nodes.

**Returns:** `Self` — The matrix with these edges.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.from_edge_positions`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:896 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:141 (ProductLayer.from_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:109 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:71 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:192 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:225 (test_gradients_of_block_reduction_are_those_of_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:379 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:367 (test_reduce_by_row_on_every_backend)` (+1 more)

#### `SparseEdgeMatrix.stored_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L519-L520`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L519-L520) (2 LOC)

```python
def stored_values(self, *, entries: SparseEntries, padding: float) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entries`: `SparseEntries` — Values at edges of this matrix, in any order if this matrix stores entries that are not edges, in its own order otherwise.
- `padding`: `float` — The value of the stored entries that are not edges.

**Returns:** `BackendArray` — The values as this matrix stores them, an array of their backend.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_values`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:119 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:76 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:207 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:394 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:400 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `SparseEdgeMatrix.edge_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L522-L523`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L522-L523) (2 LOC)

```python
def edge_values(self, *, stored: BackendArray) -> EdgeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stored`: `BackendArray` — Values as this matrix stores them.

**Returns:** `EdgeValues` — The value of every edge, in the order of this matrix.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.edge_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.edge_values`

#### `SparseEdgeMatrix.values_of_columns`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L525-L532`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L525-L532) (8 LOC)

```python
def values_of_columns(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.

**Returns:** `BackendArray` — The value of the column of every edge, as this matrix stores values.

**Implementation Details:**
- Key calls: `self.structure_array_copies.values_at_positions`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_columns) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_columns`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:79 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:375 (test_reduce_by_row_on_every_backend)`

#### `SparseEdgeMatrix.values_of_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L534-L537`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L534-L537) (4 LOC)

```python
def values_of_rows(self, *, values: NodeValues) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `NodeValues` — One value per node of a layer.

**Returns:** `BackendArray` — The value of the node of every edge, as this matrix stores values.

**Implementation Details:**
- Key calls: `self.structure_array_copies.values_at_positions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_rows`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:256 (SumLayerMaximization.expected_statistics)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:272 (SumLayerMaximization.maximized_parameters)`

#### `SparseEdgeMatrix.reduce_by_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L539-L573`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L539-L573) (35 LOC)

```python
def reduce_by_row(self, *, values: BackendArray, reduction: RowReduction) -> BackendArray
```

**Explanation:** Performs padding-free ragged row reduction on a `SparseEdgeMatrix` across any Array API backend. Iterates in reverse over `entry_positions_by_rank` (from highest-degree edge rank down to rank 0), combining each rank's gathered entries with the growing partial result of higher-degree rows and concatenating newly active rows, pads edgeless rows with `reduction.identity`, and scatters rows back to original node order via `entry_count_ranks`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_by_row`):** Combine the values along the edges of every node, giving the identity of the
reduction to a node without edges.

**Parameters:**
- `values`: `BackendArray` — Values along the edges, as this matrix stores them.
- `reduction`: `RowReduction` — How the values along the edges of a node are combined.

**Returns:** `BackendArray` — The combined values with the nodes in the last axis, an array of the backend of `values`.

**Implementation Details:**
- Key calls: `self.structure_array_copies.values_at_positions`, `namespace.concat`, `namespace.full`, `array_api_compat.device`, `reversed`, `reduction.combine`, `tuple`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_by_row`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:273 (SumLayerMaximization.maximized_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:78 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:374 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:158 (test_reduce_by_row_with_logaddexp_is_the_logsumexp_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:176 (test_reduce_by_row_with_add_is_the_sum_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:189 (test_reduce_by_row_of_only_minus_infinity_with_logaddexp_is_minus_infinity)` (+1 more)

### Class `DenseEdgeMatrix`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L577-L659`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L577-L659) | **Bases:** `EdgeMatrix` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 2 test

An edge matrix that stores a value for every entry of the matrix, edge or not.

Reducing values by node combines whole rows at once, the entries that are not edges
replaced by the identity of the reduction.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `is_edge` | `NodeColumnMask` | *(required)* | Whether each entry of the matrix is an edge. |

#### `DenseEdgeMatrix.shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L591-L595`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L591-L595) (5 LOC)

```python
@property
def shape(self) -> MatrixShape2D
```

**Explanation:** Read-only property returning `MatrixShape2D(number_of_rows=self.is_edge.shape[0], number_of_columns=self.is_edge.shape[1])`.

**Returns:** `MatrixShape2D` — The number of nodes and the total number of nodes of the child layers.

**Implementation Details:**
- Key calls: `MatrixShape2D`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 18, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.shape`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:617 (DenseEdgeMatrix.stored_shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:634 (DenseEdgeMatrix.stored_values)`

#### `DenseEdgeMatrix.edge_positions`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L598-L605`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L598-L605) (8 LOC)

```python
@functools.cached_property
def edge_positions(self) -> EdgePositions
```

**Explanation:** Cached property returning `EdgePositions(rows=rows.astype(np.int64), columns=columns.astype(np.int64))`.

**Returns:** `EdgePositions` — The row and the column of every edge, row by row.

**Implementation Details:**
- Key calls: `EdgePositions`, `rows.astype`, `columns.astype`, `np.nonzero`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:609 (DenseEdgeMatrix.rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:613 (DenseEdgeMatrix.columns)`

#### `DenseEdgeMatrix.rows`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L608-L609`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L608-L609) (2 LOC)

```python
@property
def rows(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `self.edge_positions.rows`.

**Returns:** `npt.NDArray[np.int64]` — The node of every edge, the edges in the order of this matrix.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.rows`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:642 (DenseEdgeMatrix.edge_values)`

#### `DenseEdgeMatrix.columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L612-L613`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L612-L613) (2 LOC)

```python
@property
def columns(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `self.edge_positions.columns`.

**Returns:** `npt.NDArray[np.int64]` — The column of the child node of every edge, the edges in the order of this matrix.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.columns`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:642 (DenseEdgeMatrix.edge_values)`

#### `DenseEdgeMatrix.stored_shape`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L616-L617`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L616-L617) (2 LOC)

```python
@property
def stored_shape(self) -> tuple[int, ...]
```

**Explanation:** Read-only property returning `self.shape.to_tuple()`.

**Returns:** `tuple[int, ...]` — The shape of the values along the edges as this matrix stores them.

**Implementation Details:**
- Key calls: `self.shape.to_tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_shape) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_shape`

#### `DenseEdgeMatrix.from_edge_positions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L620-L631`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L620-L631) (12 LOC)

```python
@classmethod
def from_edge_positions(cls, *, rows: npt.NDArray[np.int64], columns: npt.NDArray[np.int64], shape: MatrixShape2D) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The node of every edge.
- `columns`: `npt.NDArray[np.int64]` — The column of the child node of every edge.
- `shape`: `MatrixShape2D` — The number of nodes and of child nodes.

**Returns:** `Self` — The matrix with these edges.

**Implementation Details:**
- Key calls: `cls`, `np.asarray`, `np.zeros`, `shape.to_tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.from_edge_positions`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:896 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:141 (ProductLayer.from_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:109 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:71 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:367 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:393 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `DenseEdgeMatrix.stored_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L633-L639`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L633-L639) (7 LOC)

```python
def stored_values(self, *, entries: SparseEntries, padding: float) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entries`: `SparseEntries` — Values at edges of this matrix, in any order if this matrix stores entries that are not edges, in its own order otherwise.
- `padding`: `float` — The value of the stored entries that are not edges.

**Returns:** `BackendArray` — The values as this matrix stores them, an array of their backend.

**Implementation Details:**
- Key calls: `array_namespace(entries.data).asarray`, `array_namespace`, `np.asarray`, `np.full`, `self.shape.to_tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_values`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:119 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:76 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:207 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:394 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:400 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `DenseEdgeMatrix.edge_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L641-L642`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L641-L642) (2 LOC)

```python
def edge_values(self, *, stored: BackendArray) -> EdgeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stored`: `BackendArray` — Values as this matrix stores them.

**Returns:** `EdgeValues` — The value of every edge, in the order of this matrix.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.edge_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.edge_values`

#### `DenseEdgeMatrix.values_of_columns`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L644-L645`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L644-L645) (2 LOC)

```python
def values_of_columns(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.

**Returns:** `BackendArray` — The value of the column of every edge, as this matrix stores values.

**Implementation Details:**
- Key calls: `array_namespace(values).expand_dims`, `array_namespace`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_columns) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_columns`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:79 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:375 (test_reduce_by_row_on_every_backend)`

#### `DenseEdgeMatrix.values_of_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L647-L648`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L647-L648) (2 LOC)

```python
def values_of_rows(self, *, values: NodeValues) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `NodeValues` — One value per node of a layer.

**Returns:** `BackendArray` — The value of the node of every edge, as this matrix stores values.

**Implementation Details:**
- Key calls: `array_namespace(values).expand_dims`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_rows`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:256 (SumLayerMaximization.expected_statistics)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:272 (SumLayerMaximization.maximized_parameters)`

#### `DenseEdgeMatrix.reduce_by_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L650-L659`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L650-L659) (10 LOC)

```python
def reduce_by_row(self, *, values: BackendArray, reduction: RowReduction) -> BackendArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_by_row`):** Combine the values along the edges of every node, giving the identity of the
reduction to a node without edges.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `values`: `BackendArray` — Values along the edges, as this matrix stores them.
- `reduction`: `RowReduction` — How the values along the edges of a node are combined.

**Returns:** `BackendArray` — The combined values with the nodes in the last axis, an array of the backend of `values`.

**Implementation Details:**
- Key calls: `reduction.reduce_last_axis`, `namespace.where`, `self.structure_array_copies.placed`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_by_row`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:273 (SumLayerMaximization.maximized_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:78 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:374 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:158 (test_reduce_by_row_with_logaddexp_is_the_logsumexp_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:176 (test_reduce_by_row_with_add_is_the_sum_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:189 (test_reduce_by_row_of_only_minus_infinity_with_logaddexp_is_minus_infinity)` (+1 more)

### Class `EdgeBlockStackShape`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L663-L694`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L663-L694) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

The number of blocks of an `EdgeBlockStack` and the shape of each block.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_blocks` | `int` | *(required)* | The number of blocks in the stack. |
| `rows_per_block` | `int` | *(required)* | The number of rows of every block. |
| `columns_per_block` | `int` | *(required)* | The number of columns of every block. |

#### `EdgeBlockStackShape.number_of_entries`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L684-L688`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L684-L688) (5 LOC)

```python
@property
def number_of_entries(self) -> int
```

**Explanation:** Read-only property returning `self.number_of_blocks * self.rows_per_block * self.columns_per_block`.

**Returns:** `int` — The number of entries of all blocks together.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:874 (EdgeBlockStack.number_of_edges)`

#### `EdgeBlockStackShape.to_tuple`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L690-L694`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L690-L694) (5 LOC)

```python
def to_tuple(self) -> tuple[int, int, int]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[int, int, int]` — The shape as array libraries take it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:983 (EdgeBlockStack.reduce_child_values_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1038 (EdgeBlockStack.weighted_sums)`

### Class `CrossProductRanges`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L698-L833`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L698-L833) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Groups of equally long ranges of columns, one group after another without gaps,
whose blocks each have one row that combines one column of every range of a group,
every combination once.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first_column` | `int` | *(required)* | The first column of the first range of the first group. |
| `number_of_groups` | `int` | *(required)* | The number of groups of ranges. |
| `ranges_per_group` | `int` | *(required)* | The number of ranges in every group, the columns every block combines. |
| `columns_per_range` | `int` | *(required)* | The number of columns of every range. |

#### `CrossProductRanges.number_of_columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L726-L730`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L726-L730) (5 LOC)

```python
@property
def number_of_columns(self) -> int
```

**Explanation:** Read-only property returning `self.number_of_groups * self.ranges_per_group * self.columns_per_range`.

**Returns:** `int` — The number of columns of all ranges together.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:812 (CrossProductRanges.combine_ranges)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:198 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:230 (test_gradients_of_block_reduction_are_those_of_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:278 (cross_product_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:386 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`

#### `CrossProductRanges.combinations_per_group`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L733-L737`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L733-L737) (5 LOC)

```python
@property
def combinations_per_group(self) -> int
```

**Explanation:** Read-only property returning `self.columns_per_range ** self.ranges_per_group`.

**Returns:** `int` — The number of blocks of every group.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:832 (CrossProductRanges.combine_ranges)`

#### `CrossProductRanges.block_columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L740-L763`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L740-L763) (24 LOC)

```python
@property
def block_columns(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `(group_starts[:, None, None] + offsets[None]).reshape(-1, self.ranges_per_group)`.

**Returns:** `npt.NDArray[np.int64]` — The columns of every block, shape (#blocks, `ranges_per_group`), the blocks in the order of their group and then of their columns.

**Implementation Details:**
- Key calls: `(group_starts[:, None, None] + offsets[None]).reshape`, `np.arange`, `np.stack`, `grid.reshape`, `enumerate`, `np.meshgrid`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 11, tests: 5)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:795 (CrossProductRanges.from_block_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:866 (EdgeBlockStack.stack_shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:891 (EdgeBlockStack.edge_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:900 (EdgeBlockStack.has_contiguous_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:905 (EdgeBlockStack.has_contiguous_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:903 (EdgeBlockStack.has_contiguous_columns)` (+5 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:53 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:142 (test_sums_of_one_shape_are_one_stack)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:163 (test_blocks_of_consecutive_regions_have_contiguous_columns)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:271 (cross_product_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:304 (test_cross_products_of_ranges_list_every_combination_in_order)`

#### `CrossProductRanges.from_block_columns`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L766-L798`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L766-L798) (33 LOC)

```python
@classmethod
def from_block_columns(cls, *, block_columns: npt.NDArray[np.int64]) -> CrossProductRanges | None
```

**Explanation:** Detects whether a 2D `block_columns` array (of single-row blocks) equals the exact lexicographic cross-product of `number_of_groups` contiguous equal-width column-range groups (`ranges_per_group >= 2`, `columns_per_range >= 2`). Infers candidate dimensions arithmetically from `first_column`, `width`, and `number_of_blocks`, verifies exact divisibility and element-wise equality with `candidate.block_columns`, and returns the `CrossProductRanges` descriptor or `None`.

**Parameters:**
- `block_columns`: `npt.NDArray[np.int64]` — The columns of every block of one row, shape (#blocks, #columns of a block).

**Returns:** `CrossProductRanges | None` — The ranges of at least two columns whose cross products the blocks are, in the order of `block_columns`, or `None` if they are none.

**Implementation Details:**
- Key calls: `np.array_equal`, `cls`, `round`, `int`, `block_columns.max`, `block_columns.min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:946 (EdgeBlockStack.cross_product_ranges)`

#### `CrossProductRanges.combine_ranges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L800-L833`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L800-L833) (34 LOC)

```python
def combine_ranges(self, *, values: BackendArray, reduction: RowReduction) -> BackendArray
```

**Explanation:** Computes all cross-product combinations of a `CrossProductRanges` block stack directly from contiguous column slices without an index gather. Slices `values[..., first_column : first_column + number_of_columns]`, reshapes to `(..., number_of_groups, ranges_per_group, columns_per_range)`, iteratively broadcasts and combines each range axis with `reduction.combine`, and flattens to `(..., number_of_groups * combinations_per_group)`.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.
- `reduction`: `RowReduction` — How the values of the columns of a block are combined.

**Returns:** `BackendArray` — The combined values of every block in the order of `block_columns`, in the last axis.

**Implementation Details:**
- Key calls: `namespace.reshape`, `range`, `reduction.combine`, `namespace.expand_dims`, `tuple`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:965 (EdgeBlockStack.reduce_child_values_by_row)`

### Class `EdgeBlockStack`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L837-L1079`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L837-L1079) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Full blocks of one shape of an edge matrix: every row of a block has an edge to
every column of the block.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `block_rows` | `npt.NDArray[np.int64]` | *(required)* | The rows of every block, shape (#blocks, #rows of a block). |
| `block_columns` | `npt.NDArray[np.int64]` | *(required)* | The columns of every block, shape (#blocks, #columns of a block). |
| `first_position` | `int` | *(required)* | The position of the first edge of this stack among the edges of the matrix. |

#### `EdgeBlockStack.stack_shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L859-L867`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L859-L867) (9 LOC)

```python
@property
def stack_shape(self) -> EdgeBlockStackShape
```

**Explanation:** Read-only property returning `EdgeBlockStackShape(number_of_blocks=int(self.block_rows.shape[0]), rows_per_block=int(self.block_rows.shape[1]), columns_per_block=int(self.block_columns.shape[1]))`.

**Returns:** `EdgeBlockStackShape` — The number of blocks and the shape of each block.

**Implementation Details:**
- Key calls: `EdgeBlockStackShape`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:874 (EdgeBlockStack.number_of_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:882 (EdgeBlockStack.edge_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:891 (EdgeBlockStack.edge_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:944 (EdgeBlockStack.cross_product_ranges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:963 (EdgeBlockStack.reduce_child_values_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1038 (EdgeBlockStack.weighted_sums)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:420 (test_stack_shape_counts_the_blocks_and_their_rows_and_columns)`

#### `EdgeBlockStack.number_of_edges`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L870-L874`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L870-L874) (5 LOC)

```python
@property
def number_of_edges(self) -> int
```

**Explanation:** Read-only property returning `self.stack_shape.number_of_entries`.

**Returns:** `int` — The number of edges of all blocks of this stack.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:981 (EdgeBlockStack.reduce_child_values_by_row)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:118 (test_hidden_chow_liu_tree_has_one_mixture_of_the_hidden_states_at_its_root)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:196 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:427 (test_stack_shape_counts_the_blocks_and_their_rows_and_columns)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:148 (test_reduce_by_row_with_logaddexp_is_the_logsumexp_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:167 (test_reduce_by_row_with_add_is_the_sum_of_every_row)` (+2 more)

#### `EdgeBlockStack.edge_rows`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L877-L883`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L877-L883) (7 LOC)

```python
@property
def edge_rows(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `np.repeat(self.block_rows, self.stack_shape.columns_per_block, axis=1).reshape(-1)`.

**Returns:** `npt.NDArray[np.int64]` — The row of every edge, block by block and row by row.

**Implementation Details:**
- Key calls: `np.repeat(self.block_rows, self.stack_shape.columns_per_block, axis=1).reshape`, `np.repeat`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:473 (SparseEdgeMatrix.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:476 (SparseEdgeMatrix.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:499 (SparseEdgeMatrix.rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:536 (SparseEdgeMatrix.values_of_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1116 (BlockEdgeMatrix.edge_positions)`

#### `EdgeBlockStack.edge_columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L886-L892`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L886-L892) (7 LOC)

```python
@property
def edge_columns(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `np.tile(self.block_columns, (1, self.stack_shape.rows_per_block)).reshape(-1)`.

**Returns:** `npt.NDArray[np.int64]` — The column of every edge, block by block and row by row.

**Implementation Details:**
- Key calls: `np.tile(self.block_columns, (1, self.stack_shape.rows_per_block)).reshape`, `np.tile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:474 (SparseEdgeMatrix.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:490 (SparseEdgeMatrix.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:488 (SparseEdgeMatrix.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:503 (SparseEdgeMatrix.columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:531 (SparseEdgeMatrix.values_of_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1117 (BlockEdgeMatrix.edge_positions)`

#### `EdgeBlockStack.has_contiguous_columns`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L895-L907`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L895-L907) (13 LOC)

```python
@functools.cached_property
def has_contiguous_columns(self) -> bool
```

**Explanation:** Cached property returning `bool(np.array_equal(self.block_columns, first_column + np.arange(self.block_columns.size).reshape(self.block_columns.shape)))`.

**Returns:** `bool` — Whether the columns of all blocks form one range without gaps, those of every block following those of the block before it.

**Implementation Details:**
- Key calls: `bool`, `np.array_equal`, `np.arange(self.block_columns.size).reshape`, `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:917 (EdgeBlockStack.block_column_values)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:161 (test_blocks_of_consecutive_regions_have_contiguous_columns)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:163 (test_blocks_of_consecutive_regions_have_contiguous_columns)`

#### `EdgeBlockStack.block_column_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L909-L928`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L909-L928) (20 LOC)

```python
def block_column_values(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.

**Returns:** `BackendArray` — The values of the columns of every block, an array of the backend of `values` with shape (..., #blocks, #columns of a block).

**Implementation Details:**
- Key calls: `namespace.reshape`, `int`, `self.structure_array_copies.values_at_positions`, `tuple`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:968 (EdgeBlockStack.reduce_child_values_by_row)`

#### `EdgeBlockStack.structure_array_copies`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L931-L936`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L931-L936) (6 LOC)

```python
@functools.cached_property
def structure_array_copies(self) -> StructureArrayCopies
```

**Explanation:** Cached property returning `StructureArrayCopies()`.

**Returns:** `StructureArrayCopies` — The copies of the columns of the blocks on the devices of the values they index.

**Implementation Details:**
- Key calls: `StructureArrayCopies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:919 (EdgeBlockStack.block_column_values)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:74 (test_copies_of_an_input_layer_share_its_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:107 (test_a_deep_copy_of_an_input_layer_starts_without_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:106 (test_a_deep_copy_of_an_input_layer_starts_without_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:109 (test_a_deep_copy_of_an_input_layer_starts_without_structure_array_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:127 (test_a_layer_copied_back_from_torch_round_trips_through_json)`

#### `EdgeBlockStack.cross_product_ranges`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L939-L946`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L939-L946) (8 LOC)

```python
@functools.cached_property
def cross_product_ranges(self) -> CrossProductRanges | None
```

**Explanation:** Computes and returns the `cross_product_ranges` value via `CrossProductRanges.from_block_columns`.

**Returns:** `CrossProductRanges | None` — The ranges whose cross products the blocks of this stack are, `None` if a block has several rows or the blocks are no such cross products.

**Implementation Details:**
- Key calls: `CrossProductRanges.from_block_columns`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:965 (EdgeBlockStack.reduce_child_values_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:964 (EdgeBlockStack.reduce_child_values_by_row)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:331 (test_rows_that_combine_every_column_of_ranges_are_found_as_cross_products)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:364 (test_blocks_that_are_not_cross_products_report_none)`

#### `EdgeBlockStack.reduce_child_values_by_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L948-L991`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L948-L991) (44 LOC)

```python
def reduce_child_values_by_row(self, *, values: BackendArray, reduction: RowReduction, weighting: EdgeWeighting | None=None) -> BackendArray
```

**Explanation:** Computes row reductions for all equal-shape dense blocks in an `EdgeBlockStack`. Fast-paths unweighted cross-product stacks through `cross_product_ranges.combine_ranges`; otherwise slices or gathers child block values via `block_column_values`, either reducing the last axis and broadcasting across identical block rows (unweighted) or delegating to `weighted_reduction` with reshaped block weights, then flattens `(number_of_blocks, rows_per_block)` into the output node axis.

**Contract (Docstring):** `EdgeMatrix.reduce_child_values_by_row` for the rows of this stack only.

**Parameters:**
- `values`: `BackendArray`
- `reduction`: `RowReduction`
- `weighting`: `EdgeWeighting | None` = `None`

**Returns:** `BackendArray` — The combined values of the rows of every block, block by block, in the last axis.

**Implementation Details:**
- Key calls: `namespace.reshape`, `namespace.broadcast_to`, `namespace.expand_dims`, `reduction.reduce_last_axis`, `self.weighted_reduction`, `shape.to_tuple`, `self.block_column_values`, `self.cross_product_ranges.combine_ranges`, `tuple`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1256 (BlockEdgeMatrix.reduce_child_values_by_row)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:200 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:243 (test_gradients_of_block_reduction_are_those_of_the_sparse_reduction.gradients.total)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:390 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:411 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `EdgeBlockStack.weighted_reduction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L993-L1023`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L993-L1023) (31 LOC)

```python
def weighted_reduction(self, *, children: BackendArray, edge_values: BackendArray, reduction: RowReduction, combination: RowReduction) -> BackendArray
```

**Explanation:** Dispatches weighted block reductions in an `EdgeBlockStack` to hardware-friendly batched `matmul` kernels for the two primary probabilistic circuit operations: `(SUM, PRODUCT)` routes to `weighted_sums` and `(LOG_SUM_EXP, SUM)` routes to `log_weighted_sums`; any other `(reduction, combination)` pair falls back to broadcast element-wise `combination.combine` followed by `reduction.reduce_last_axis`.

**Parameters:**
- `children`: `BackendArray` — The values of the columns of every block, shape (..., #blocks, #columns of a block).
- `edge_values`: `BackendArray` — The value of every edge, the shape of this stack.
- `reduction`: `RowReduction` — How the joined values along the edges of a row are combined.
- `combination`: `RowReduction` — How the value of a child joins the value of its edge.

**Returns:** `BackendArray` — The combined values of every row, shape (..., #blocks, #rows of a block).

**Implementation Details:**
- Key calls: `reduction.reduce_last_axis`, `combination.combine`, `namespace.expand_dims`, `self.weighted_sums`, `self.log_weighted_sums`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:977 (EdgeBlockStack.reduce_child_values_by_row)`

#### `EdgeBlockStack.weighted_sums`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1025-L1053`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1025-L1053) (29 LOC)

```python
def weighted_sums(self, *, children: BackendArray, weights: BackendArray) -> BackendArray
```

**Explanation:** Evaluates linear weighted sums across all blocks of an `EdgeBlockStack` in a single batched matrix multiplication (`namespace.matmul`). Flattens leading batch dimensions, permutes to `(number_of_blocks, batch, columns_per_block)`, multiplies by transposed `weights` `(number_of_blocks, columns_per_block, rows_per_block)`, and restores the original `batch_shape + (number_of_blocks, rows_per_block)` layout.

**Parameters:**
- `children`: `BackendArray` — The values of the columns of every block, shape (..., #blocks, #columns of a block).
- `weights`: `BackendArray` — The weight of every edge, the shape of this stack.

**Returns:** `BackendArray` — The sum of the weighted values of the children of every row, shape (..., #blocks, #rows of a block).

**Implementation Details:**
- Key calls: `namespace.reshape`, `namespace.permute_dims`, `namespace.matmul`, `math.prod`, `self.stack_shape.to_tuple`, `tuple`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1013 (EdgeBlockStack.weighted_reduction)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1073 (EdgeBlockStack.log_weighted_sums)`

#### `EdgeBlockStack.log_weighted_sums`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1055-L1079`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1055-L1079) (25 LOC)

```python
def log_weighted_sums(self, *, children: BackendArray, log_weights: BackendArray) -> BackendArray
```

**Explanation:** Evaluates numerically stable log-space weighted sums (`logsumexp(children + log_weights)`) across an `EdgeBlockStack` using batched `matmul`. Computes stop-gradient max shifts `child_shift` and `weight_shift` via `RowReduction.finite_largest_value`, exponentiates shifted operands, computes `total = self.weighted_sums(...)`, and recovers log-space totals via `RowReduction.shifted_logarithm` (handling `-inf` rows cleanly).

**Contract (Docstring):** > **Warning:**
    A row whose children and weights both spread over more than the exponent
    range of their floating point type can come out as `-inf`.

**Parameters:**
- `children`: `BackendArray` — The logarithms of the values of the columns of every block, shape (..., #blocks, #columns of a block).
- `log_weights`: `BackendArray` — The logarithm of the weight of every edge, the shape of this stack.

**Returns:** `BackendArray` — The logarithm of the sum of the weighted values of the children of every row, shape (..., #blocks, #rows of a block).

**Implementation Details:**
- Key calls: `RowReduction.shifted_logarithm`, `namespace.squeeze`, `self.weighted_sums`, `namespace.exp`, `RowReduction.finite_largest_value`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1015 (EdgeBlockStack.weighted_reduction)`

### Class `BlockEdgeMatrix`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1083-L1310`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1083-L1310) | **Bases:** `EdgeMatrix` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 4 prod, 44 test

An edge matrix whose rows with the same child columns form full blocks, the blocks
of one shape stacked.

Reducing by node takes one batched operation per shape of block, which suits layers
whose nodes each mix all nodes of a region, such as the folded sums of a RAT-SPN.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stacks` | `list[EdgeBlockStack]` | *(required)* | The blocks of every shape, their edges in this order. |
| `matrix_shape` | `MatrixShape2D` | *(required)* | The number of nodes and of child nodes. |

#### `BlockEdgeMatrix.shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1103-L1104`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1103-L1104) (2 LOC)

```python
@property
def shape(self) -> MatrixShape2D
```

**Explanation:** Read-only property returning `self.matrix_shape`.

**Returns:** `MatrixShape2D` — The number of nodes and the total number of nodes of the child layers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (17 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 17, tests: 12)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.shape`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:543 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:554 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:565 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:594 (DenseEdgeMatrix.shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:593 (DenseEdgeMatrix.shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:775 (CrossProductRanges.from_block_columns)` (+11 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:53 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:141 (test_sums_of_one_shape_are_one_stack)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:142 (test_sums_of_one_shape_are_one_stack)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:198 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:193 (test_block_reduction_of_child_values_is_the_sparse_reduction)` (+7 more)

#### `BlockEdgeMatrix.edge_positions`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1107-L1118`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1107-L1118) (12 LOC)

```python
@functools.cached_property
def edge_positions(self) -> EdgePositions
```

**Explanation:** Computes and returns the `edge_positions` value via `EdgePositions, np.concatenate, np.zeros`.

**Returns:** `EdgePositions` — The row and the column of every edge, stack by stack.

**Implementation Details:**
- Key calls: `EdgePositions`, `np.concatenate`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1122 (BlockEdgeMatrix.rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1126 (BlockEdgeMatrix.columns)`

#### `BlockEdgeMatrix.rows`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1121-L1122`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1121-L1122) (2 LOC)

```python
@property
def rows(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `self.edge_positions.rows`.

**Returns:** `npt.NDArray[np.int64]` — The node of every edge, the edges in the order of this matrix.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 25)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.rows`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1198 (BlockEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1216 (BlockEdgeMatrix.values_of_rows)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:48 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:72 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:95 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:104 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:108 (test_stored_values_follow_their_edges)` (+20 more)

#### `BlockEdgeMatrix.columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1125-L1126`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1125-L1126) (2 LOC)

```python
@property
def columns(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `self.edge_positions.columns`.

**Returns:** `npt.NDArray[np.int64]` — The column of the child node of every edge, the edges in the order of this matrix.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 14)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.columns`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1198 (BlockEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1211 (BlockEdgeMatrix.values_of_columns)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:49 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:73 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:96 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:104 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:108 (test_stored_values_follow_their_edges)` (+9 more)

#### `BlockEdgeMatrix.stored_shape`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1129-L1130`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1129-L1130) (2 LOC)

```python
@property
def stored_shape(self) -> tuple[int, ...]
```

**Explanation:** Read-only property returning `(self.number_of_edges,)`.

**Returns:** `tuple[int, ...]` — The shape of the values along the edges as this matrix stores them.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_shape) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_shape`

#### `BlockEdgeMatrix.node_positions`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1133-L1146`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1133-L1146) (14 LOC)

```python
@functools.cached_property
def node_positions(self) -> npt.NDArray[np.int64]
```

**Explanation:** Cached property returning `np.argsort(order).astype(np.int64)`.

**Returns:** `npt.NDArray[np.int64]` — The position of every node in the result of reducing the stacks one after another, followed by the nodes without edges.

**Implementation Details:**
- Key calls: `np.argsort(order).astype`, `np.argsort`, `np.concatenate`, `np.setdiff1d`, `np.arange`, `np.zeros`, `stack.block_rows.reshape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1273 (BlockEdgeMatrix.reduces_nodes_in_order)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1309 (BlockEdgeMatrix.nodes_in_order)`

#### `BlockEdgeMatrix.from_edge_positions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1149-L1188`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1149-L1188) (40 LOC)

```python
@classmethod
def from_edge_positions(cls, *, rows: npt.NDArray[np.int64], columns: npt.NDArray[np.int64], shape: MatrixShape2D) -> Self
```

**Explanation:** Builds a `BlockEdgeMatrix` from raw `(rows, columns)` edge coordinates by lexicographically sorting edges, grouping rows that share identical child-column tuples into full rectangular blocks, and stacking all blocks sharing the same `(rows_per_block, columns_per_block)` `MatrixShape2D` into contiguous `EdgeBlockStack` objects with cumulative `first_position` offsets.

**Parameters:**
- `rows`: `npt.NDArray[np.int64]` — The node of every edge.
- `columns`: `npt.NDArray[np.int64]` — The column of the child node of every edge.
- `shape`: `MatrixShape2D` — The number of nodes and of child nodes.

**Returns:** `Self` — The matrix with these edges.

**Implementation Details:**
- Key calls: `cls`, `blocks_by_shape.values`, `EdgeBlockStack`, `np.array`, `stacks.append`, `rows_by_columns.items`, `MatrixShape2D`, `len`, `blocks_by_shape.setdefault(block_shape, []).append`, `blocks_by_shape.setdefault` (+10 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 13)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.from_edge_positions`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:896 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:141 (ProductLayer.from_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:109 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:47 (test_rows_with_the_same_columns_form_one_block)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:71 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:94 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:125 (sums_of_a_region_graph)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:155 (test_blocks_of_consecutive_regions_have_contiguous_columns)` (+8 more)

#### `BlockEdgeMatrix.stored_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1190-L1204`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1190-L1204) (15 LOC)

```python
def stored_values(self, *, entries: SparseEntries, padding: float) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entries`: `SparseEntries` — Values at edges of this matrix, in any order if this matrix stores entries that are not edges, in its own order otherwise.
- `padding`: `float` — The value of the stored entries that are not edges.

**Returns:** `BackendArray` — The values as this matrix stores them, an array of their backend.

**Implementation Details:**
- Key calls: `namespace.take`, `namespace.asarray`, `array_api_compat.device`, `array_namespace`, `np.searchsorted`, `np.argsort`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.stored_values`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:119 (SumLayer.from_entries)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:76 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:100 (test_stored_values_follow_their_edges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:207 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:394 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:400 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `BlockEdgeMatrix.edge_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1206-L1207`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1206-L1207) (2 LOC)

```python
def edge_values(self, *, stored: BackendArray) -> EdgeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stored`: `BackendArray` — Values as this matrix stores them.

**Returns:** `EdgeValues` — The value of every edge, in the order of this matrix.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.edge_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.edge_values`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:99 (test_stored_values_follow_their_edges)`

#### `BlockEdgeMatrix.values_of_columns`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1209-L1212`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1209-L1212) (4 LOC)

```python
def values_of_columns(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.

**Returns:** `BackendArray` — The value of the column of every edge, as this matrix stores values.

**Implementation Details:**
- Key calls: `self.structure_array_copies.values_at_positions`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_columns) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_columns`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:79 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:375 (test_reduce_by_row_on_every_backend)`

#### `BlockEdgeMatrix.values_of_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1214-L1217`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1214-L1217) (4 LOC)

```python
def values_of_rows(self, *, values: NodeValues) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `NodeValues` — One value per node of a layer.

**Returns:** `BackendArray` — The value of the node of every edge, as this matrix stores values.

**Implementation Details:**
- Key calls: `self.structure_array_copies.values_at_positions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.values_of_rows`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:256 (SumLayerMaximization.expected_statistics)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:272 (SumLayerMaximization.maximized_parameters)`

#### `BlockEdgeMatrix.reduce_by_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1219-L1241`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1219-L1241) (23 LOC)

```python
def reduce_by_row(self, *, values: BackendArray, reduction: RowReduction) -> BackendArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_by_row`):** Combine the values along the edges of every node, giving the identity of the
reduction to a node without edges.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `values`: `BackendArray` — Values along the edges, as this matrix stores them.
- `reduction`: `RowReduction` — How the values along the edges of a node are combined.

**Returns:** `BackendArray` — The combined values with the nodes in the last axis, an array of the backend of `values`.

**Implementation Details:**
- Key calls: `self.nodes_in_order`, `namespace.reshape`, `stack_shape.to_tuple`, `reduced.append`, `reduction.reduce_last_axis`, `tuple`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_by_row`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:273 (SumLayerMaximization.maximized_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:78 (test_block_reduction_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:374 (test_reduce_by_row_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:158 (test_reduce_by_row_with_logaddexp_is_the_logsumexp_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:176 (test_reduce_by_row_with_add_is_the_sum_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:189 (test_reduce_by_row_of_only_minus_infinity_with_logaddexp_is_minus_infinity)` (+1 more)

#### `BlockEdgeMatrix.reduce_child_values_by_row`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1243-L1263`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1243-L1263) (21 LOC)

```python
def reduce_child_values_by_row(self, *, values: BackendArray, reduction: RowReduction, weighting: EdgeWeighting | None=None) -> BackendArray
```

**Explanation:** Read the values of the children of every block once and combine them one stack
at a time, see `EdgeMatrix.reduce_child_values_by_row`.

**Parameters:**
- `values`: `BackendArray` — One value per column, the columns in the last axis.
- `reduction`: `RowReduction` — How the values along the edges of a node are combined.
- `weighting`: `EdgeWeighting | None` = `None` — The values along the edges and how they join the values of the children.

**Returns:** `BackendArray` — The combined values with the nodes in the last axis, an array of the backend of `values`.

**Implementation Details:**
- Key calls: `self.nodes_in_order`, `stack.reduce_child_values_by_row`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_child_values_by_row) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.EdgeMatrix.reduce_child_values_by_row`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:200 (test_block_reduction_of_child_values_is_the_sparse_reduction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:243 (test_gradients_of_block_reduction_are_those_of_the_sparse_reduction.gradients.total)`, `test/krrood_probabilistic_models_test/test_tensorized/test_block_edge_matrix.py:390 (test_log_weighted_sums_of_impossible_children_or_edges_are_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:411 (test_reduce_weighted_child_values_by_row_on_every_backend)`

#### `BlockEdgeMatrix.reduces_nodes_in_order`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1266-L1275`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1266-L1275) (10 LOC)

```python
@functools.cached_property
def reduces_nodes_in_order(self) -> bool
```

**Explanation:** Cached property returning `bool(np.array_equal(self.node_positions, np.arange(self.matrix_shape.number_of_rows)))`.

**Returns:** `bool` — Whether reducing the stacks one after another puts every node at its own position already.

**Implementation Details:**
- Key calls: `bool`, `np.array_equal`, `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1306 (BlockEdgeMatrix.nodes_in_order)`

#### `BlockEdgeMatrix.nodes_in_order`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:L1277-L1310`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py#L1277-L1310) (34 LOC)

```python
def nodes_in_order(self, *, reduced: list[BackendArray], reduction: RowReduction, values: BackendArray) -> BackendArray
```

**Explanation:** Assembles the final node-ordered output array from per-stack reduction outputs `reduced` in a `BlockEdgeMatrix`. Appends a block of `reduction.identity` values when any rows have zero edges (or `reduced` is empty), concatenates stack chunks, and returns directly when `self.reduces_nodes_in_order` holds or permutes via `structure_array_copies.values_at_positions(values=result, positions=self.node_positions)` otherwise.

**Parameters:**
- `reduced`: `list[BackendArray]` — The reduced values of the nodes of every stack, the stacks in order.
- `reduction`: `RowReduction` — The reduction, whose identity the nodes without edges get.
- `values`: `BackendArray` — The values that were reduced.

**Returns:** `BackendArray` — The reduced values of all nodes in the order of the nodes, an array of the backend, type and device of `values`.

**Implementation Details:**
- Key calls: `self.structure_array_copies.values_at_positions`, `len`, `namespace.concat`, `namespace.full`, `tuple`, `array_api_compat.device`, `sum`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1241 (BlockEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1254 (BlockEdgeMatrix.reduce_child_values_by_row)`
