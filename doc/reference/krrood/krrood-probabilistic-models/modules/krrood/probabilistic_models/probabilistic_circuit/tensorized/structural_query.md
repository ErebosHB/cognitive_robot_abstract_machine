[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.structural_query`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py) (102 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `LayerWithLogProbabilities`, `LogProbabilitiesOfLayers`, and `StructuralQuery`, carrying shared configuration (`variables`, `singleton_allowed`) and per-layer node log-probabilities during truncation and conditioning passes. Tracks impossible nodes (`-np.inf`) while preserving layer shapes during the upward rewrite so the subsequent `prune` pass can cleanly strip dead nodes.

> **Module docstring:** The log probabilities every layer of a circuit computes for one query.

## Contents

- **Classes:** [`LayerWithLogProbabilities`](#class-layerwithlogprobabilities) (0 methods), [`LogProbabilitiesOfLayers`](#class-logprobabilitiesoflayers) (2 methods), [`StructuralQuery`](#class-structuralquery) (0 methods)

## Classes

### Class `LayerWithLogProbabilities`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py:L25-L39`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py#L25-L39) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 2 test

A layer that a structural query created, with the log-probability of the query under
each of its nodes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `Layer` | *(required)* | The created layer. |
| `log_probabilities` | `NodeValues` | *(required)* | The log-probability of every node of the layer. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LogProbabilitiesOfLayers`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py:L43-L76`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py#L43-L76) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 2 test

The log-probabilities that a structural query recorded for the layers it created.

A structural query keeps the number of nodes of every layer it rewrites, so that the
edges of the parents stay valid, and marks the nodes that became impossible with a
log-probability of `-inf`. The prune pass that follows reads them back from here.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `by_layer_id` | `dict[int, NodeValues]` | `field(default_factory=dict)` | The log-probabilities of the nodes of every recorded layer, keyed by the `id` of the layer. |

#### `LogProbabilitiesOfLayers.record`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py:L58-L65`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py#L58-L65) (8 LOC)

```python
def record(self, result: LayerWithLogProbabilities) -> LayerWithLogProbabilities
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `LayerWithLogProbabilities` — A layer created by the query and the log-probabilities of its nodes.

**Returns:** `LayerWithLogProbabilities` — The same result.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:419 (ProductLayer._structural_pass)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:487 (ProductLayer.log_truncated_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:715 (SumLayer._structural_pass)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:779 (SumLayer.log_truncated_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:436 (UnivariateInputLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:484 (UnivariateInputLayer.log_truncated_of_simple_events)` (+6 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1029 (test_alive_nodes_of_recorded_and_unrecorded_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:126 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:143 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/living_worlds.py:209 (LivingWorlds.create_and_record)`

#### `LogProbabilitiesOfLayers.alive_nodes_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py:L67-L76`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py#L67-L76) (10 LOC)

```python
def alive_nodes_of(self, layer: Layer) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — A layer of the circuit the query created.

**Returns:** `NodeMask` — Which nodes of the layer are still possible. A layer that nothing was recorded for was not rewritten, so all of its nodes are.

**Implementation Details:**
- Key calls: `np.ones`, `self.by_layer_id.get`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:601 (Layer.prune)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:807 (SumLayer.live_edges)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1033 (test_alive_nodes_of_recorded_and_unrecorded_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1036 (test_alive_nodes_of_recorded_and_unrecorded_layers)`

### Class `StructuralQuery`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py:L80-L102`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structural_query.py#L80-L102) | **Decorators:** `@dataclass` | **Class references:** 33 prod, 2 test

The arguments that every layer of a structural query, a truncation or a
conditioning, shares.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet` | *(required)* | The variables of the circuit. |
| `singleton_allowed` | `bool` | `False` | Whether a truncation to a singleton creates a Dirac delta rather than an impossible node. |
| `log_probabilities` | `LogProbabilitiesOfLayers` | `field(default_factory=LogProbabilitiesOfLayers)` | The log-probabilities of the nodes of every layer the query created. |

*No methods defined directly on this class (pure data/enum/marker class).*
