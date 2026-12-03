[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.forward_sample_assignment`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py) (97 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (4 active, 2 test-only, 0 unreferenced)

## Overview

Provides top-down sample-row routing bookkeeping for `LayeredProbabilisticCircuit.sample` via `SampleRowsOfNode` and `ForwardSampleAssignment`. Accumulates row-index chunks routed to every node of every layer (keyed by layer object `id`) so shared child layers aggregate contributions from all parent layers before performing a single batched sampling step.

> **Module docstring:** Assignment of the sample rows of a forward sampling pass to the nodes of a layered
circuit.

## Contents

- **Classes:** [`SampleRowsOfNode`](#class-samplerowsofnode) (3 methods), [`ForwardSampleAssignment`](#class-forwardsampleassignment) (3 methods)

## Classes

### Class `SampleRowsOfNode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L24-L51`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L24-L51) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

The rows of the sample array that one node has to fill.

A node with several parents receives one chunk of rows from each of them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `chunks` | `list[SampleRows]` | `field(default_factory=list)` | The chunks of rows received so far. |

#### `SampleRowsOfNode.add`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L36-L40`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L36-L40) (5 LOC)

```python
def add(self, rows: SampleRows)
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `SampleRows` — Rows the node has to fill as well.

**Implementation Details:**
- Key calls: `self.chunks.append`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1011 (test_sample_rows_of_a_node_join_the_chunks_of_all_parents)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1012 (test_sample_rows_of_a_node_join_the_chunks_of_all_parents)`

#### `SampleRowsOfNode.is_empty`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L43-L44`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L43-L44) (2 LOC)

```python
@property
def is_empty(self) -> bool
```

**Explanation:** Returns `True` when no parent layer has routed any sample-row chunks to this node (`not self.chunks`). Checked by layer `sample_forward` implementations to skip nodes that received zero samples.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:392 (ProductLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:603 (SumLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:335 (UnivariateInputLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:247 (AbstractMultivariateGaussianLayer.sample_forward)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:593 (InsideOf.compute_containment_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:591 (InsideOf.compute_containment_ratio)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1010 (test_sample_rows_of_a_node_join_the_chunks_of_all_parents)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1013 (test_sample_rows_of_a_node_join_the_chunks_of_all_parents)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:423 (test_json_serialization_with_mesh)`

#### `SampleRowsOfNode.rows`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L47-L51`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L47-L51) (5 LOC)

```python
@property
def rows(self) -> SampleRows
```

**Explanation:** Read-only property returning `np.concatenate(self.chunks)`.

**Returns:** `SampleRows` — All rows the node has to fill.

**Implementation Details:**
- Key calls: `np.concatenate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:152 (test_reduce_by_row_with_logaddexp_is_the_logsumexp_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:170 (test_reduce_by_row_with_add_is_the_sum_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:266 (test_product_layer_stores_each_factor_of_a_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:293 (test_attaching_a_child_layer_stores_its_factors)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1001 (test_sparse_entries_concatenate_into_one_array)` (+1 more)

### Class `ForwardSampleAssignment`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L55-L97`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L55-L97) | **Decorators:** `@dataclass` | **Class references:** 13 prod, 2 test

Bookkeeping for a top-down sampling pass over a circuit.

A layer routes the output rows assigned to each of its nodes to the nodes of its
child layers; a child layer that is shared by several parents accumulates rows from
each of them before it is its own turn to route them further.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rows_by_layer` | `dict[int, list[SampleRowsOfNode]]` | *(required)* | For every layer, keyed by its id, the rows assigned to each of its nodes so far. |

#### `ForwardSampleAssignment.for_layers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L70-L80`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L70-L80) (11 LOC)

```python
@classmethod
def for_layers(cls, layers: Iterable[Layer]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layers`: `Iterable[Layer]` — Every layer that will be visited during the pass.

**Returns:** `Self` — An assignment without any rows for every node of every layer.

**Implementation Details:**
- Key calls: `cls`, `id`, `SampleRowsOfNode`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:441 (LayeredProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1135 (test_sampling_forward_fills_every_row_from_its_node)`

#### `ForwardSampleAssignment.assign`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L82-L90`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L82-L90) (9 LOC)

```python
def assign(self, layer: Layer, node: int, rows: SampleRows)
```

**Explanation:** Route output rows to one node of a layer.

**Parameters:**
- `layer`: `Layer` — The layer the node belongs to.
- `node`: `int` — The index of the node within that layer.
- `rows`: `SampleRows` — The output rows drawn from that node.

**Implementation Details:**
- Key calls: `self.rows_by_layer[id(layer)][node].add`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:394 (ProductLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:640 (SumLayer.route_rows_of_node)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:444 (LayeredProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:225 (labelled_clusters)`, `test/krrood_probabilistic_models_test/test_learning/test_row_kernel_mixture.py:145 (test_rows_of_every_variable_type_are_fitted)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1137 (test_sampling_forward_fills_every_row_from_its_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1138 (test_sampling_forward_fills_every_row_from_its_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1139 (test_sampling_forward_fills_every_row_from_its_node)` (+2 more)

#### `ForwardSampleAssignment.rows_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py:L92-L97`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/forward_sample_assignment.py#L92-L97) (6 LOC)

```python
def rows_of(self, layer: Layer) -> list[SampleRowsOfNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — The layer to read the assignment of.

**Returns:** `list[SampleRowsOfNode]` — The rows assigned to every node of that layer so far.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:389 (ProductLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:602 (SumLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:334 (UnivariateInputLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:246 (AbstractMultivariateGaussianLayer.sample_forward)`
