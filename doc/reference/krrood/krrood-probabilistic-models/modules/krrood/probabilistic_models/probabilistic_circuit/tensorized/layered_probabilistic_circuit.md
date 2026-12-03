[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py) (1107 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 62 total functions/methods (60 active, 2 test-only, 0 unreferenced)

## Overview

Implements `LayeredProbabilisticCircuit` (`GroundableCircuit[LayerNode]`, `DataclassDeepcopyMixin`) and its node handle `LayerNode`, representing a probabilistic circuit as a rooted DAG of vectorized `Layer` objects backed by any Python Array API backend (NumPy, JAX, PyTorch). Supports backend migration (`to_namespace`), edge/table layout switching (`store_edges_as`, `store_discrete_probabilities_as`), JAX gradient-descent fitting (`fit`), symbolic hash-to-index encoding/decoding, exact numeric queries (`log_likelihood`, `cumulative_distribution_function`, `probability_of_simple_event`, `moment`), host-side structural queries (`log_truncated`, batched multi-box truncation, `log_conditional`, `marginal`, `restrict_to_variables`, `folded`, `simplify`, `sample`, `log_mode`), and relational grounding hooks; heavily active cross-package in `experiments/circuit_learning` and `experiments/probabilistic_model_experiments`.

> **Module docstring:** Probabilistic circuits whose nodes are grouped into layers that store their parameters
as arrays of any Array API backend, and the queries they answer.

## Contents

- **Classes:** [`LayerNode`](#class-layernode) (1 methods), [`LayeredProbabilisticCircuit`](#class-layeredprobabilisticcircuit) (61 methods)

## Classes

### Class `LayerNode`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L125-L155`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L125-L155) | **Decorators:** `@dataclass` | **Class references:** 18 prod, 0 test

One node of a layer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `Layer` | *(required)* | The layer. |
| `node` | `int` | *(required)* | The index of the node in the layer. |

#### `LayerNode.as_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L140-L155`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L140-L155) (16 LOC)

```python
def as_circuit(self, variables: SortedSet[Variable]) -> LayeredProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables the layers refer to.

**Returns:** `LayeredProbabilisticCircuit` — The circuit rooted at the node, sharing its layers.

**Implementation Details:**
- Key calls: `LayeredProbabilisticCircuit`, `SortedSet`, `SumLayer.from_edges`, `InnerLayerEdges`, `np.zeros`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1043 (LayeredProbabilisticCircuit.subcircuit_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1062 (LayeredProbabilisticCircuit.root_mixture_components)`

### Class `LayeredProbabilisticCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L159-L1107`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L159-L1107) | **Bases:** `GroundableCircuit[LayerNode]`, `DataclassDeepcopyMixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A probabilistic circuit whose units are grouped into layers of numpy arrays.

The circuit is a rooted directed acyclic graph of `Layer` objects. Every
layer holds the parameters of all of its nodes in contiguous arrays, so that a query
is evaluated for all nodes of a layer at once instead of node by node.

The root layer has exactly one node, which is the output of the circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet[Variable]` | *(required)* | The variables of the circuit.  The layers refer to them by their index here. |
| `root` | `Layer` | *(required)* | The root layer of the circuit. |

#### `LayeredProbabilisticCircuit.variable_to_index_map`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L183-L187`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L183-L187) (5 LOC)

```python
@property
def variable_to_index_map(self) -> dict[Variable, int]
```

**Explanation:** Read-only property returning `{variable: index for index, variable in enumerate(self.variables)}`.

**Returns:** `dict[Variable, int]` — A map from every variable of the circuit to its column index.

**Implementation Details:**
- Key calls: `enumerate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.variable_to_index_map) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.variable_to_index_map`

#### `LayeredProbabilisticCircuit.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L190-L194`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L190-L194) (5 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Returns the total number of circuit units across all layers by summing `layer.number_of_nodes` over `self.root.all_layers()`. Actively used cross-package in `experiments/probabilistic_model_experiments/layered_circuit_speed.py` for circuit size reporting.

**Returns:** `int` — The number of nodes of the circuit.

**Implementation Details:**
- Key calls: `sum`, `self.root.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 3, tests: 27)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:615 (main)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:643 (main)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:652 (main)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:226 (LayeredProbabilisticCircuit.__repr__)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:188 (test_the_root_region_has_a_sum_unit_per_category_of_the_predicted_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:434 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:438 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:451 (test_shared_leaves_become_one_layer_with_two_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:859 (test_the_batched_pass_keeps_the_number_of_layers)` (+22 more)

#### `LayeredProbabilisticCircuit.number_of_parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L197-L201`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L197-L201) (5 LOC)

```python
@property
def number_of_parameters(self) -> int
```

**Explanation:** Returns the total scalar parameter count across all layers by delegating to `self.root.number_of_parameters`. Actively used cross-package to track model capacity in circuit learning experiments.

**Returns:** `int` — The number of parameters of the circuit.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:145 (TrainingMeasurement.run)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1528 (test_number_of_parameters)`

#### `LayeredProbabilisticCircuit.layers`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L204-L208`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L204-L208) (5 LOC)

```python
@property
def layers(self) -> list[Layer]
```

**Explanation:** Returns all layers reachable from `self.root` in topological parent-before-child order via `self.root.all_layers()`. Actively used both internally and cross-package in `experiments/circuit_learning/measurements.py`.

**Returns:** `list[Layer]` — Every layer of the circuit, parents before children.

**Implementation Details:**
- Key calls: `self.root.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 8, dynamic: 2, tests: 51)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:501 (QueryMeasurement.is_support_deterministic_over_first_variable)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:214 (LayeredProbabilisticCircuit.reset_scopes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:226 (LayeredProbabilisticCircuit.__repr__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:297 (LayeredProbabilisticCircuit.store_discrete_probabilities_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:401 (LayeredProbabilisticCircuit.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:589 (LayeredProbabilisticCircuit.can_truncate_in_one_batch)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:909 (LayeredProbabilisticCircuit.unnormalized_mixtures)` (+2 more)
- Test references: `test/experiments_test/circuit_learning_test/test_settings.py:69 (test_the_joint_probability_tree_is_folded)`, `test/experiments_test/circuit_learning_test/test_settings.py:99 (test_block_edges_are_stored_as_block_edge_matrices)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:67 (test_the_number_of_layers_does_not_grow_with_the_number_of_simple_sets)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:243 (test_learned_sum_product_network_mixes_rows_of_a_mixture)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:257 (test_learned_sum_product_network_factorizes_independent_variables_without_sums)` (+46 more)

#### `LayeredProbabilisticCircuit.reset_scopes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L210-L215`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L210-L215) (6 LOC)

```python
def reset_scopes(self)
```

**Explanation:** Drop the cached scope of every layer, after layers got new child layers.

**Implementation Details:**
- Key calls: `layer.reset_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1107 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `LayeredProbabilisticCircuit.validate`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L217-L221`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L217-L221) (5 LOC)

```python
def validate(self)
```

**Explanation:** Check that the parameter arrays of every layer have consistent shapes.

**Implementation Details:**
- Key calls: `self.root.validate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:374 (test_every_circuit_converts_and_keeps_its_variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:709 (assert_same_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1176 (test_layers_with_positive_scales_are_valid)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1187 (test_non_positive_scale_is_invalid)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1192 (test_truncated_gaussian_layer_with_one_scale_per_location_is_required)` (+3 more)

#### `LayeredProbabilisticCircuit.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L223-L227`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L223-L227) (5 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats a concise diagnostic description listing the circuit class name, `list(self.variables)`, total layer count, and total node count.

**Implementation Details:**
- Key calls: `list`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `LayeredProbabilisticCircuit.symbolic_encodings`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L232-L240`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L232-L240) (9 LOC)

```python
@property
def symbolic_encodings(self) -> dict[int, SymbolicEncoding]
```

**Explanation:** Read-only property returning `{column: SymbolicEncoding(variable) for column, variable in enumerate(self.variables) if isinstance(variable, Symbolic)}`.

**Returns:** `dict[int, SymbolicEncoding]` — The encoding of every symbolic variable, keyed by its column.

**Implementation Details:**
- Key calls: `SymbolicEncoding`, `enumerate`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:249 (LayeredProbabilisticCircuit.encoded)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:263 (LayeredProbabilisticCircuit.decoded)`

#### `LayeredProbabilisticCircuit.encoded`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L242-L255`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L242-L255) (14 LOC)

```python
def encoded(self, events: SampleArray) -> SampleArray
```

**Explanation:** Translates symbolic variable columns in an event/sample array from domain-element hashes into zero-based domain position indices via `self.symbolic_encodings` (returning `events` untouched on its original backend when no symbolic variables exist, or a float NumPy copy otherwise). Actively used cross-package in `experiments/circuit_learning/evaluation.py` and `methods.py`.

**Parameters:**
- `events`: `SampleArray` — Events whose symbolic values are hashes of domain elements.

**Returns:** `SampleArray` — The events with every symbolic value replaced by the position of its element in the domain, which the symbolic layers read, as a numpy array. Without symbolic variables, the events themselves, of their own backend.

**Implementation Details:**
- Key calls: `encodings.items`, `encoding.indices_of_hashes`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 1, tests: 23)
- Cross-package callers: `experiments/src/experiments/circuit_learning/evaluation.py:75 (ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods)`, `experiments/src/experiments/circuit_learning/methods.py:240 (TrainingContext.train_until_converged)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:381 (LayeredProbabilisticCircuit.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:409 (LayeredProbabilisticCircuit.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:415 (LayeredProbabilisticCircuit.cumulative_distribution_function)`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:100 (test_every_phase_trains_and_raises_the_training_log_likelihood)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:114 (test_fine_tuning_raises_the_training_log_likelihood_of_the_distilled_circuit)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:77 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:78 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_methods.py:69 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)` (+18 more)

#### `LayeredProbabilisticCircuit.decoded`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L257-L268`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L257-L268) (12 LOC)

```python
def decoded(self, samples: SampleArray) -> SampleArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `samples`: `SampleArray` — Samples whose symbolic values are positions in the domain.

**Returns:** `SampleArray` — The samples with every symbolic value replaced by the hash of its domain element, in place.

**Implementation Details:**
- Key calls: `self.symbolic_encodings.items`, `np.isnan`, `encoding.hashes_of_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:449 (LayeredProbabilisticCircuit.sample)`

#### `LayeredProbabilisticCircuit.encoded_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L270-L283`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L270-L283) (14 LOC)

```python
def encoded_point(self, point: PartialPointType) -> PartialPointType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `point`: `PartialPointType` — A partial point whose symbolic values are domain elements.

**Returns:** `PartialPointType` — The point with every symbolic value replaced by its position in the domain.

**Implementation Details:**
- Key calls: `isinstance`, `SymbolicEncoding(variable).index_of_element`, `SymbolicEncoding`, `point.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:682 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1020 (LayeredProbabilisticCircuit.condition_on_point_in_place)`

#### `LayeredProbabilisticCircuit.store_discrete_probabilities_as`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L285-L300`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L285-L300) (16 LOC)

```python
def store_discrete_probabilities_as(self, table_type: type[ProbabilityTable]) -> Self
```

**Explanation:** Store the probabilities of every discrete layer in a table of the given type, in
place.

**Parameters:**
- `table_type`: `type[ProbabilityTable]` — The type of table, for instance `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable` for variables with many states of which every node has only a few.

**Returns:** `Self` — This circuit.

**Implementation Details:**
- Key calls: `isinstance`, `table_type.from_table`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:121 (circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1446 (test_every_discrete_layer_is_stored_sparsely)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1463 (test_sparse_and_dense_tables_answer_queries_alike)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1490 (test_samples_of_a_sparse_circuit_are_likely_under_the_dense_one)`

#### `LayeredProbabilisticCircuit.parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L305-L310`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L305-L310) (6 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Returns the ordered flat list of backend parameter arrays across all layers (`self.root.circuit_parameters`) in `all_layers()` order. Actively used cross-package in `experiments/circuit_learning/evaluation.py` to compile and evaluate JAX/Torch parameter trees.

**Returns:** `list[BackendArray]` — The parameter arrays of every layer, the layers in the order of `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.all_layers`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 17)
- Cross-package callers: `experiments/src/experiments/circuit_learning/evaluation.py:49 (ChunkedLogLikelihoodEvaluation.compiled_log_likelihood)`, `experiments/src/experiments/circuit_learning/evaluation.py:74 (ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:349 (LayeredProbabilisticCircuit.to_namespace)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:388 (LayeredProbabilisticCircuit.raise_if_parameters_are_not_on_host)`
- Test references: `test/krrood_probabilistic_models_test/test_orm/test_layered_circuit_storage.py:128 (test_parameters_of_another_backend_are_loaded_as_numpy_arrays)`, `test/krrood_probabilistic_models_test/test_orm/test_layered_circuit_storage.py:129 (test_parameters_of_another_backend_are_loaded_as_numpy_arrays)`, `test/krrood_probabilistic_models_test/test_orm/test_layered_circuit_storage.py:154 (test_a_jax_training_state_is_loaded_with_its_parameters_and_loss)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:70 (test_a_region_graph_builds_a_layered_circuit_with_numpy_parameters)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:83 (test_the_circuit_of_a_region_graph_moves_to_jax_with_the_same_likelihoods)` (+12 more)

#### `LayeredProbabilisticCircuit.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L312-L322`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L312-L322) (11 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `parameters`, which may be traced by `jax.jit`.

**Returns:** `Self` — A copy of this circuit with these parameter arrays, sharing its structure.

**Implementation Details:**
- Key calls: `self.__class__`, `self.root.copy_with_circuit_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:338 (LayeredProbabilisticCircuit.to_namespace)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:110 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:117 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:260 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:293 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)` (+3 more)

#### `LayeredProbabilisticCircuit.to_namespace`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L324-L351`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L324-L351) (28 LOC)

```python
def to_namespace(self, namespace: ModuleType, device: Any=None, floating_point_type: Any=None) -> Self
```

**Explanation:** Returns a structure-sharing copy of the circuit whose parameter arrays have been moved to Array API `namespace` (e.g., `numpy`, `jax.numpy`, `torch`), placed on `device`, and cast to `floating_point_type` (defaulting to `namespace.float64`) by copying each parameter through `HasParameterArrays.host_copy`. Actively used cross-package in `experiments/circuit_learning/runner.py` and `settings.py`.

**Parameters:**
- `namespace`: `ModuleType` — The Array API namespace to store the parameters in.
- `device`: `Any` = `None` — The device of that namespace to store them on, its default if `None`.
- `floating_point_type`: `Any` = `None` — The floating point type to store them in, which the numeric queries then compute in; float64 if `None`.

**Returns:** `Self` — A copy of this circuit whose parameters are arrays of that namespace.

**Implementation Details:**
- Key calls: `self.copy_with_parameters`, `namespace.asarray`, `HasParameterArrays.host_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 35)
- Cross-package callers: `experiments/src/experiments/circuit_learning/runner.py:202 (RunExecution.execute)`, `experiments/src/experiments/circuit_learning/settings.py:231 (ComputationSetting.placed)`, `experiments/src/experiments/circuit_learning/settings.py:233 (ComputationSetting.placed)`
- Test references: `test/experiments_test/circuit_learning_test/test_log_likelihood_evaluation.py:34 (test_chunked_log_likelihoods_of_a_jax_circuit_are_those_of_its_host_circuit)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:138 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)`, `test/krrood_probabilistic_models_test/test_orm/test_layered_circuit_storage.py:124 (test_parameters_of_another_backend_are_loaded_as_numpy_arrays)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:82 (test_the_circuit_of_a_region_graph_moves_to_jax_with_the_same_likelihoods)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:154 (test_fitting_a_layered_circuit_raises_the_log_likelihood_of_its_data)` (+30 more)

#### `LayeredProbabilisticCircuit.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L353-L382`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L353-L382) (30 LOC)

```python
def fit(self, *, data: SampleArray, epochs: int=100, optimizer: optax.GradientTransformation | None=None, loss: Loss | None=None) -> Self
```

**Explanation:** Optimizes the circuit's parameters in place on `data` using JAX gradient descent by lazily importing `JaxGradientDescent` (keeping JAX outside the core package boundary). Encodes symbolic columns via `self.encoded(data)`, minimizes `loss` (defaulting to `AverageNegativeLogLikelihood()`) for `epochs` full-batch steps with `optimizer` (default Adam `1e-3`), replaces `self.root`, and returns `self`.

**Contract (Docstring):** Minimize a loss of the circuit on the data by gradient descent with jax, in
place.

**Parameters:**
- `data`: `SampleArray` — The data, whose symbolic values are hashes of domain elements.
- `epochs`: `int` = `100` — The number of full batch steps.
- `optimizer`: `optax.GradientTransformation | None` = `None` — The optimizer, Adam with a learning rate of 1e-3 if `None`.
- `loss`: `Loss | None` = `None` — The loss of the circuit on the encoded data, the average negative log-likelihood if `None`.

**Returns:** `Self` — This circuit.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `JaxGradientDescent(layer=self.root, loss=AverageNegativeLogLikelihood() if loss is None else loss, optimizer=optimizer).`, `JaxGradientDescent`, `AverageNegativeLogLikelihood`, `self.encoded`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:357 (LatentVariableDistillation.latent_states)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:159 (test_fitting_a_layered_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:317 (test_a_trained_classifying_circuit_separates_two_categories)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:339 (test_learned_circuit_has_normalized_parameters)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:373 (test_classification_circuit_predicts_a_distribution_over_the_target)`

#### `LayeredProbabilisticCircuit.raise_if_parameters_are_not_on_host`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L384-L390`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L384-L390) (7 LOC)

```python
def raise_if_parameters_are_not_on_host(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Key calls: `is_numpy_array`, `HostOnlyQueryError`, `array_namespace`
- Raises: `HostOnlyQueryError` (If a parameter of the circuit is not a numpy array.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:428 (LayeredProbabilisticCircuit.support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:432 (LayeredProbabilisticCircuit.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:439 (LayeredProbabilisticCircuit.sample)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:467 (LayeredProbabilisticCircuit.is_deterministic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:499 (LayeredProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:679 (LayeredProbabilisticCircuit.log_conditional_in_place)` (+3 more)

#### `LayeredProbabilisticCircuit.store_edges_as`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L392-L404`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L392-L404) (13 LOC)

```python
def store_edges_as(self, edge_matrix_type: type[EdgeMatrix]) -> Self
```

**Explanation:** Converts the edge storage representation of every `InnerLayer` in the circuit in place to `edge_matrix_type` (such as `DenseEdgeMatrix`, `SparseEdgeMatrix`, or `BlockEdgeMatrix`) via `layer.store_edges_as(edge_matrix_type)` and returns `self`. Actively used cross-package in benchmark and training setups.

**Contract (Docstring):** Store the edges of every inner layer in a matrix of the given type, in place.

**Parameters:**
- `edge_matrix_type`: `type[EdgeMatrix]` — The type of edge matrix, for instance `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix` for layers whose nodes are connected to most child nodes.

**Returns:** `Self` — This circuit.

**Implementation Details:**
- Key calls: `isinstance`, `layer.store_edges_as`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/circuit_learning/settings.py:232 (ComputationSetting.placed)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:295 (test_storing_the_edges_in_another_matrix_keeps_the_log_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:116 (RandomSumProductNetworkCase.layered)`

#### `LayeredProbabilisticCircuit.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L408-L409`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L408-L409) (2 LOC)

```python
def log_likelihood(self, *, events: SampleArray) -> SampleValues
```

**Explanation:** Evaluates the log-likelihood of every row in `events` by encoding symbolic columns via `self.encoded(events)`, invoking `self.root.log_likelihood_of_nodes`, and returning column `0` (the unique root node). Actively used cross-package in `gaussian_mixture_speed.py` and `layered_circuit_speed.py`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`):** Calculate the log-likelihood of an event.

Check the documentation of `likelihood` for more information.

**Parameters:**
- `events`: `SampleArray` — The full evidence event with shape (#events, #variables)

**Returns:** `SampleValues` — The log-likelihood of the event with shape (#events).

**Implementation Details:**
- Key calls: `self.root.log_likelihood_of_nodes`, `self.encoded`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 3, tests: 164)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:295 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:358 (measure_query_durations)`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:116 (test_every_phase_trains_and_raises_the_training_log_likelihood)`, `test/experiments_test/circuit_learning_test/test_log_likelihood_evaluation.py:38 (test_chunked_log_likelihoods_of_a_jax_circuit_are_those_of_its_host_circuit)`, `test/experiments_test/circuit_learning_test/test_methods.py:82 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)`, `test/experiments_test/circuit_learning_test/test_settings.py:83 (test_placing_keeps_the_likelihood)`, `test/experiments_test/circuit_learning_test/test_settings.py:80 (test_placing_keeps_the_likelihood)` (+159 more)

#### `LayeredProbabilisticCircuit.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L411-L417`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L411-L417) (7 LOC)

```python
def cumulative_distribution_function(self, events: SampleArray) -> SampleValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`):** Calculate the cumulative distribution function of an event-array.

The event belongs to the class of full evidence queries.

> **Note:** The cdf only exists if all variables are continuous or integers.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `SampleArray` — The array of full evidence events. The shape of the array has to be (n, len(self.variables)).

**Returns:** `SampleValues` — The cumulative distribution function of the circuit at every event.

**Implementation Details:**
- Key calls: `self.root.cumulative_distribution_of_nodes`, `self.encoded`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:187 (test_cumulative_distribution_function_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:184 (test_cumulative_distribution_function_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:262 (test_cumulative_distribution_function_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:518 (test_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:515 (test_cumulative_distribution_function)` (+4 more)

#### `LayeredProbabilisticCircuit.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L419-L424`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L419-L424) (6 LOC)

```python
def probability_of_simple_event(self, event: SimpleEvent) -> float
```

**Explanation:** Computes the exact probability of a single `SimpleEvent` by calling `self.root.probability_of_simple_event_of_nodes(event=event, variables=self.variables)` and returning root node entry `0` as a Python `float`. Actively used cross-package in speed benchmarks.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`):** Calculate the probability of a simple event.

The event belongs to the class of marginal queries.

> **Note:** You can read more about queries of this class in Definition 11 in :cite:p:`choi2020probabilistic`
    or watch the `video tutorial <https://youtu.be/2RAG5-L9R70?si=8aEGIqmoDTiUR2u6&t=1089>`_.
    :cite:p:`youtube2020probabilistic`

**Parameters:**
- `event`: `SimpleEvent` — The event.

**Returns:** `float` — The probability of the event.

**Implementation Details:**
- Key calls: `float`, `self.root.probability_of_simple_event_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 25)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:315 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:383 (measure_query_durations)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:381 (test_classification_circuit_predicts_a_distribution_over_the_target)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:204 (test_folded_probability_of_an_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:203 (test_folded_probability_of_an_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:564 (test_probability_of_a_simple_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:561 (test_probability_of_a_simple_event)` (+20 more)

#### `LayeredProbabilisticCircuit.support`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L427-L429`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L427-L429) (3 LOC)

```python
@property
def support(self) -> Event
```

**Explanation:** Read-only property returning `self.root.support_of_nodes(self.variables)[0]`.

**Returns:** `Event` — The support of the model.

**Implementation Details:**
- Key calls: `self.root.support_of_nodes`, `self.raise_if_parameters_are_not_on_host`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:175 (test_a_structural_query_of_a_jax_circuit_raises)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:597 (test_support)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:596 (test_support)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1344 (test_the_support_of_a_symbolic_circuit_agrees_with_rustworkx)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1655 (test_the_support_of_point_masses_has_probability_one)` (+8 more)

#### `LayeredProbabilisticCircuit.log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L431-L436`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L431-L436) (6 LOC)

```python
def log_mode(self, check_determinism: bool=True) -> LogMode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `check_determinism`: `bool` = `True` — Whether to check that the circuit is deterministic.

**Returns:** `LogMode` — The mode of the circuit and its log-likelihood.

**Implementation Details:**
- Key calls: `LogMode`, `float`, `self.root.log_mode_of_nodes`, `self.is_deterministic`, `IntractableError`, `self.raise_if_parameters_are_not_on_host`
- Raises: `IntractableError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.log_mode, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.log_mode`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:626 (test_mode_of_a_deterministic_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:627 (test_mode_of_a_deterministic_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:636 (test_mode_of_a_non_deterministic_circuit_is_intractable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:381 (test_mode_is_the_mean)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:384 (test_mode_is_the_mean)` (+2 more)

#### `LayeredProbabilisticCircuit.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L438-L449`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L438-L449) (12 LOC)

```python
def sample(self, amount: int) -> SampleArray
```

**Explanation:** Draws `amount` samples on the NumPy host (raising `HostOnlyQueryError` if parameters reside on another backend). Initializes a `ForwardSampleAssignment` over `self.root.all_layers()`, assigns `np.arange(amount)` to root node 0, allocates a NaN-filled `(amount, len(variables))` matrix, executes `layer.sample_forward` top-down, and decodes symbolic columns back to domain hashes via `self.decoded`. Actively used cross-package in `experiments/circuit_learning/measurements.py` and speed benchmarks.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `SampleArray` — The samples.

**Implementation Details:**
- Key calls: `self.decoded`, `layer.sample_forward`, `np.full`, `len`, `assignment.assign`, `np.arange`, `ForwardSampleAssignment.for_layers`, `self.root.all_layers`, `self.raise_if_parameters_are_not_on_host`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 4, tests: 58)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:332 (QueryMeasurement.sampling_speed)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:305 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:371 (measure_query_durations)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:237 (events_over)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:174 (test_a_structural_query_of_a_jax_circuit_raises)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:256 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:290 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:354 (test_training_with_weight_decay_keeps_zero_probability_weights)` (+53 more)

#### `LayeredProbabilisticCircuit.moment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L451-L460`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L451-L460) (10 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`):** Calculate the (centralized) moment of the distribution.

.. math::

    \int_{-\infty}^{\infty} (x - center)^{order} pdf(x) dx

> **Note:** You can read more about queries of this class in Definition 22 in :cite:p:`choi2020probabilistic`_.
    :cite:p:`youtube2020probabilistic`

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `order`: `OrderType` — The orders of the moment as a variable map for every continuous and integer variable.
- `center`: `CenterType` — The center of the moment as a variable map for every continuous and integer variable.

**Returns:** `MomentType` — The moments of the variables in `order`.

**Implementation Details:**
- Key calls: `MomentType`, `enumerate`, `self.root.moment_of_nodes`, `MomentQuery.from_maps`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 17)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:279 (test_folded_moment)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:280 (test_folded_moment)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:294 (test_folded_samples_follow_the_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:525 (test_moment)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:526 (test_moment)` (+12 more)

#### `LayeredProbabilisticCircuit.is_deterministic`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L462-L468`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L462-L468) (7 LOC)

```python
def is_deterministic(self) -> bool
```

**Explanation:** Checks on the NumPy host (`raise_if_parameters_are_not_on_host`) whether every sum node in the circuit mixes children with pairwise-disjoint supports by delegating to `self.root.is_deterministic(self.variables)`. Actively used cross-package and before exact MPE (`log_mode`).

**Returns:** `bool` — Whether every sum node of this circuit has children with pairwise disjoint supports.

**Implementation Details:**
- Key calls: `self.root.is_deterministic`, `self.raise_if_parameters_are_not_on_host`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 8)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:484 (QueryMeasurement.exact_queries)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:433 (LayeredProbabilisticCircuit.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:275 (test_fitted_distribution_is_deterministic)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:885 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:905 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:906 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_rx/test_product_unit.py:73 (test_is_deterministic)` (+3 more)

#### `LayeredProbabilisticCircuit.is_decomposable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L470-L475`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L470-L475) (6 LOC)

```python
def is_decomposable(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether every product node of this circuit factorizes over disjoint scopes.

**Implementation Details:**
- Key calls: `self.root.is_decomposable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1893 (ProbabilisticCircuit.is_decomposable)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:207 (test_counted_circuit_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:103 (test_hidden_chow_liu_tree_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:155 (test_hidden_chow_liu_tree_over_continuous_variables_has_finite_likelihoods)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:215 (test_distilled_circuit_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:231 (test_learned_sum_product_network_is_a_normalized_decomposable_circuit)` (+5 more)

#### `LayeredProbabilisticCircuit.log_truncated`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L479-L483`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L479-L483) (5 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation:** Non-mutating event truncation that deep-copies `self` and delegates to `log_truncated_in_place(event, singleton_allowed)`. Actively used cross-package.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`):** Calculate the truncated distribution P(*| event) and the probability of the
event.

Check the documentation of `truncated` for more information.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event.

**Returns:** `LogTruncation[Self]` — The truncated distribution and the log-probability of the event.

**Implementation Details:**
- Key calls: `result.log_truncated_in_place`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:390 (QueryMeasurement.truncation_speeds)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:213 (test_folded_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:214 (test_folded_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:550 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:581 (test_dirac_delta_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:640 (test_discrete_layer_agrees_with_the_scalar_truncation)` (+3 more)

#### `LayeredProbabilisticCircuit.log_truncated_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L485-L545`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L485-L545) (61 LOC)

```python
def log_truncated_in_place(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation:** Truncates the circuit in place on the NumPy host to a composite `Event`, returning `LogTruncation.impossible()` for empty or zero-mass events. Pads missing variables, delegates single-box events to `log_truncated_of_simple_event_in_place`, uses batched replication (`truncated_root_of_simple_events`) whenever `can_truncate_in_one_batch` holds to avoid layer explosion, and otherwise truncates each simple set without copying the circuit and mixes surviving roots via `SumLayer.mixture_of` and `normalize()`.

**Contract (Docstring):** Truncate this circuit to an event in place.

A composite event is truncated to each of its disjoint simple sets, and the
results become the children of a new root sum layer weighted by the probability
of the set they were truncated to.

**Parameters:**
- `event`: `Event` — The event to truncate to.
- `singleton_allowed`: `bool` = `False` — Whether singletons are allowed in the event.

**Returns:** `LogTruncation[Self]` — This circuit and the log-probability of the event.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `LogTruncation`, `self.root.normalize`, `SumLayer.mixture_of`, `float`, `logsumexp`, `np.array`, `LogTruncation.impossible`, `self.truncated_root_of_simple_event`, `self.can_truncate_in_one_batch`, `self.truncated_root_of_simple_events` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:66 (uniform_measure_of_event)`

#### `LayeredProbabilisticCircuit.truncated_root_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L547-L576`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L547-L576) (30 LOC)

```python
def truncated_root_of_simple_event(self, event: SimpleEvent, singleton_allowed: bool=False) -> LogTruncation[Layer]
```

**Explanation:** Non-destructively constructs a new truncated root `Layer` and log-probability for a single `SimpleEvent`. Runs `self.root.log_truncated_of_simple_event` with a fresh `StructuralQuery` and `QueryCache`, returns `LogTruncation.impossible()` if root evidence is `-np.inf` or pruning eliminates the root, and otherwise prunes impossible nodes, simplifies, and normalizes the new root.

**Contract (Docstring):** Build the root of this circuit truncated to a simple event.

This leaves the circuit itself untouched: the pass creates new layers rather than
writing into the existing ones, which is what lets a truncation to a composite
event reuse one circuit for all of its simple sets instead of copying it per set.

**Parameters:**
- `event`: `SimpleEvent` — The simple event to truncate to.
- `singleton_allowed`: `bool` = `False` — Whether singletons are allowed in the event.

**Returns:** `LogTruncation[Layer]` — The new root layer and the log-probability of the event.

**Implementation Details:**
- Key calls: `LogTruncation`, `root.normalize`, `pruned.simplify`, `LogTruncation.impossible`, `truncated.layer.prune`, `float`, `self.root.log_truncated_of_simple_event`, `QueryCache`, `StructuralQuery`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:523 (LayeredProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:656 (LayeredProbabilisticCircuit.log_truncated_of_simple_event_in_place)`

#### `LayeredProbabilisticCircuit.can_truncate_in_one_batch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L578-L590`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L578-L590) (13 LOC)

```python
def can_truncate_in_one_batch(self, events: list[SimpleEvent], singleton_allowed: bool=False) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `events`: `list[SimpleEvent]` — The simple events to truncate to.
- `singleton_allowed`: `bool` = `False` — Whether singletons are allowed in the events.

**Returns:** `bool` — Whether `truncated_root_of_simple_events` can truncate this circuit to the events.

**Implementation Details:**
- Key calls: `all`, `layer.can_truncate_in_one_batch`, `StructuralQuery`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:511 (LayeredProbabilisticCircuit.log_truncated_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:866 (test_a_gaussian_circuit_batches_truncation_to_several_simple_sets)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:890 (test_a_batch_whose_simple_sets_disagree_on_the_layer_type_reports_it)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:557 (test_truncation_to_several_boxes_in_one_batch)`

#### `LayeredProbabilisticCircuit.truncated_root_of_simple_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L592-L644`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L592-L644) (53 LOC)

```python
def truncated_root_of_simple_events(self, events: list[SimpleEvent], singleton_allowed: bool=False) -> LogTruncation[Layer]
```

**Explanation:** Truncates the circuit to multiple disjoint `SimpleEvent` boxes in one batched pass (requiring `can_truncate_in_one_batch`), replicating every layer once per event so layer depth remains constant instead of growing with box count. Combines the replicated root copies under a single-node `SumLayer` weighted by each copy's log-probability, computes `total_log_probability` via `logsumexp`, records it in `query.log_probabilities`, prunes dead nodes, simplifies, and normalizes.

**Contract (Docstring):** Build the root of this circuit truncated to several simple events in one pass.

Every layer is replicated once per event, so the result has the same number of
*layers* as this circuit and blocks that are as many times taller as there are
events. Truncating once per event and mixing the results instead would produce
one set of layers per event, which is what makes the following queries slow:
with a hundred simple sets, the same circuit ends up spread over hundreds of
layers of a few nodes each.

Only valid if `can_truncate_in_one_batch` holds.

**Parameters:**
- `events`: `list[SimpleEvent]` — The simple events to truncate to.
- `singleton_allowed`: `bool` = `False` — Whether singletons are allowed in the events.

**Returns:** `LogTruncation[Layer]` — The new root and the log-probability of the union of the events.

**Implementation Details:**
- Key calls: `LogTruncation`, `root.normalize`, `pruned.simplify`, `LogTruncation.impossible`, `mixture.prune`, `query.log_probabilities.record`, `LayerWithLogProbabilities`, `np.array`, `SumLayer.from_entries`, `SparseEntries` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:512 (LayeredProbabilisticCircuit.log_truncated_in_place)`

#### `LayeredProbabilisticCircuit.log_truncated_of_simple_event_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L646-L661`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L646-L661) (16 LOC)

```python
def log_truncated_of_simple_event_in_place(self, event: SimpleEvent, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation:** Truncate this circuit to a simple event in place.

**Parameters:**
- `event`: `SimpleEvent` — The simple event to truncate to.
- `singleton_allowed`: `bool` = `False` — Whether singletons are allowed in the event.

**Returns:** `LogTruncation[Self]` — This circuit and the log-probability of the event.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `LogTruncation`, `LogTruncation.impossible`, `self.truncated_root_of_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:506 (LayeredProbabilisticCircuit.log_truncated_in_place)`

#### `LayeredProbabilisticCircuit.log_conditional`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L663-L665`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L663-L665) (3 LOC)

```python
def log_conditional(self, point: PartialPointType) -> LogConditioning[Self]
```

**Explanation:** Non-mutating point conditioning that deep-copies `self` and delegates to `log_conditional_in_place(point)`. Actively used cross-package in `experiments/circuit_learning/measurements.py` and `gaussian_mixture_speed.py`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`):** Calculate the conditioned distribution P(*| point) and the probability of the
event. Check the documentation of `conditional` for more information.

**Parameters:**
- `point`: `PartialPointType` — A partial point to calculate the conditioned distribution on.

**Returns:** `LogConditioning[Self]` — The conditioned distribution and the log-likelihood of the point.

**Implementation Details:**
- Key calls: `result.log_conditional_in_place`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 20)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:363 (QueryMeasurement.conditioning_speeds)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:437 (GaussianMixtureBenchmark.measure_conditioning)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:243 (test_folded_conditioning)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:244 (test_folded_conditioning)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1008 (test_conditioning_on_a_symbolic_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1009 (test_conditioning_on_a_symbolic_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1022 (test_conditioning_on_an_integer_variable)` (+15 more)

#### `LayeredProbabilisticCircuit.log_conditional_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L667-L714`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L667-L714) (48 LOC)

```python
def log_conditional_in_place(self, point: PartialPointType) -> LogConditioning[Self]
```

**Explanation:** Conditions the circuit in place on a partial point assignment `point` on the NumPy host. Runs `self.root.log_conditional_of_point` on `self.encoded_point(point)`, checks for `-np.inf` evidence, prunes dead nodes, marginalizes the surviving circuit to unconditioned `remaining` variables and restores the full variable indexing, constructs point-mass input layers for every conditioned variable via `point_masses_layer`, and combines them under a simplified, normalized `ProductLayer.product_of` root.

**Contract (Docstring):** Condition this circuit on a partial point in place.

The variables of the point are marginalized out of the conditioned circuit and
reattached as Dirac layers under a new product root.

**Parameters:**
- `point`: `PartialPointType` — The partial point.

**Returns:** `LogConditioning[Self]` — This circuit and the log-density at the point.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `LogConditioning`, `self.root.normalize`, `ProductLayer.product_of(children).simplify`, `ProductLayer.product_of`, `point.items`, `children.append`, `self.point_masses_layer`, `original_variables.index`, `make_dirac`, `self.marginal_in_place` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:583 (measure_conditioning)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:579 (measure_conditioning)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1571 (ProbabilisticCircuit._condition_leaves_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1645 (ProbabilisticCircuit.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1657 (ProbabilisticCircuit.condition_on_point_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:665 (LayeredProbabilisticCircuit.log_conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:202 (TestConditioningTheLeaf.test_fixing_every_variable_while_keeping_the_structure_leaves_diracs)`

#### `LayeredProbabilisticCircuit.point_masses_layer`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L717-L746`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L717-L746) (30 LOC)

```python
@staticmethod
def point_masses_layer(variable_index: int, distributions: list[UnivariateDistribution]) -> UnivariateInputLayer
```

**Explanation:** Factory creating a single `UnivariateInputLayer` for a list of homogeneous point-mass distributions at `variable_index`: returns `SymbolicLayer` for `SymbolicDistribution`, `IntegerLayer` for `IntegerDistribution`, and `DiracDeltaLayer` for continuous Dirac deltas. Used during point conditioning and relational grounding (`LayeredProducts.point_mass_factors`).

**Contract (Docstring):** The layer of several point masses on one variable, such as the one a conditioned
variable is reattached with.

For a discrete variable this is a discrete layer, since a Dirac delta layer can
neither hold the symbolic or integer distributions that
`krrood.probabilistic_models.distributions.helper.make_dirac` creates for it nor
answer a set of symbols as an event.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[UnivariateDistribution]` — Distributions of one type that each put all of their mass on one value, as `krrood.probabilistic_models.distributions.helper.make_dirac` creates them.

**Returns:** `UnivariateInputLayer` — The input layer with one node per distribution.

**Implementation Details:**
- Key calls: `DiracDeltaLayer.from_distributions`, `isinstance`, `IntegerLayer.from_distributions`, `SymbolicLayer.from_distributions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:707 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:209 (LayeredProducts.point_mass_factors)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:367 (integer_point_mass_at)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:547 (test_every_point_mass_puts_its_mass_on_its_value)`

#### `LayeredProbabilisticCircuit.restore_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L748-L759`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L748-L759) (12 LOC)

```python
def restore_variables(self, variables: SortedSet)
```

**Explanation:** Re-embed the circuit into a larger set of variables.

**Parameters:**
- `variables`: `SortedSet` — The variables to embed into. Every variable of this circuit must be one of them.

**Implementation Details:**
- Mutates state: `self.variables`
- Key calls: `self.root.remap_variables`, `np.array`, `variables.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:702 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1074 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `LayeredProbabilisticCircuit.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L761-L765`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L761-L765) (5 LOC)

```python
def marginal(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Non-mutating marginalization that deep-copies `self`, invokes `marginal_in_place(variables)`, and returns the marginalized copy or `None` if no requested variable is modeled. Actively used cross-package.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`):** Calculate the marginal distribution of a set of variables.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to calculate the marginal distribution on.

**Returns:** `Self | None` — The marginal distribution over the variables.

**Implementation Details:**
- Key calls: `result.marginal_in_place`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 3, tests: 20)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:574 (measure_conditioning)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:379 (test_classification_circuit_predicts_a_distribution_over_the_target)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:268 (test_folded_marginal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:267 (test_folded_marginal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1073 (test_marginal_of_one_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1080 (test_marginal_of_one_variable)` (+15 more)

#### `LayeredProbabilisticCircuit.marginal_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L767-L776`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L767-L776) (10 LOC)

```python
def marginal_in_place(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Restrict this circuit to a subset of its variables in place.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep.

**Returns:** `Self | None` — This circuit, or `None` if it models none of the variables.

**Implementation Details:**
- Key calls: `self.simplify`, `self.restrict_to_variables_in_place`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.marginal_in_place`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:700 (LayeredProbabilisticCircuit.log_conditional_in_place)`

#### `LayeredProbabilisticCircuit.restrict_to_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L778-L780`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L778-L780) (3 LOC)

```python
def restrict_to_variables(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Non-mutating variable restriction that deep-copies `self` and delegates to `restrict_to_variables_in_place(variables)` without collapsing identity layers via `simplify()`.

**Parameters:**
- `variables`: `Iterable[Variable]`

**Returns:** `Self | None`

**Implementation Details:**
- Key calls: `result.restrict_to_variables_in_place`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/causal.py:197 (RelationalCausalCircuit.from_grounded_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:196 (test_restriction_keeps_the_named_variables)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:206 (test_restriction_keeps_the_branches_of_the_mixtures_it_restricts_to)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:216 (test_restriction_keeps_the_distribution_of_the_variables_it_keeps)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:230 (test_restriction_to_a_variable_the_circuit_does_not_model_gives_nothing)`

#### `LayeredProbabilisticCircuit.restrict_to_variables_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L782-L814`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L782-L814) (33 LOC)

```python
def restrict_to_variables_in_place(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation:** Marginalizes the circuit in place on the NumPy host to `variables` without calling `simplify()`, preserving mixture layer boundaries needed by causal verification and relational grounding. Builds a boolean `kept` mask over `self.variables`, invokes `self.root.marginal(kept)`, remaps remaining layer variable indices to contiguous `0..len(kept_variables)-1`, and updates `self.root` and `self.variables` (returning `None` if no variable survives).

**Contract (Docstring):** Restrict this circuit to a subset of its variables in place, without
`simplify`'s removal of the identity layers.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep.

**Returns:** `Self | None` — This circuit, or `None` if it models none of the variables.

**Implementation Details:**
- Mutates state: `self.root`, `self.variables`
- Key calls: `new_root.remap_variables`, `enumerate`, `self.variables.index`, `np.full`, `len`, `self.root.marginal`, `np.array`, `SortedSet`, `set`, `self.raise_if_parameters_are_not_on_host`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:774 (LayeredProbabilisticCircuit.marginal_in_place)`

#### `LayeredProbabilisticCircuit.folded`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L816-L823`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L816-L823) (8 LOC)

```python
def folded(self) -> Self
```

**Explanation:** Returns a new `LayeredProbabilisticCircuit` with the same distribution whose same-height layers of matching type have been folded into batched wide layers via `LayerFolding(root=copy.deepcopy(self.root)).folded_root()` (requires NumPy host parameters). Actively used cross-package to optimize learned circuits prior to GPU/JAX/Torch benchmarking.

**Returns:** `Self` — A copy of this circuit whose layers of one type at one height are one layer each, see `LayerFolding`; it answers every query as this one.

**Implementation Details:**
- Key calls: `self.__class__`, `LayerFolding(root=copy.deepcopy(self.root)).folded_root`, `LayerFolding`, `copy.deepcopy`, `self.raise_if_parameters_are_not_on_host`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 9)
- Cross-package callers: `experiments/src/experiments/circuit_learning/settings.py:231 (ComputationSetting.placed)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:159 (test_folding_merges_the_leaf_layers_of_one_type)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:180 (test_folded_log_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:192 (test_folded_log_likelihood_in_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:203 (test_folded_probability_of_an_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:213 (test_folded_truncation)` (+4 more)

#### `LayeredProbabilisticCircuit.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L825-L833`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L825-L833) (9 LOC)

```python
def simplify(self) -> Self
```

**Explanation:** Remove the layers that have no effect on the distribution, in place.

**Returns:** `Self` — This circuit.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `self.root.simplify`, `self.raise_if_parameters_are_not_on_host`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:776 (LayeredProbabilisticCircuit.marginal_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:176 (test_a_structural_query_of_a_jax_circuit_raises)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1282 (test_simplify_keeps_the_likelihood)`

#### `LayeredProbabilisticCircuit.normalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L835-L842`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L835-L842) (8 LOC)

```python
def normalize(self) -> Self
```

**Explanation:** Normalize the weights of every sum layer in place.

**Returns:** `Self` — This circuit.

**Implementation Details:**
- Key calls: `self.root.normalize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1025 (LayeredProbabilisticCircuit.condition_on_point_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1266 (test_normalize_makes_the_weights_sum_to_one)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:189 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`

#### `LayeredProbabilisticCircuit.update_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L844-L861`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L844-L861) (18 LOC)

```python
def update_variables(self, new_variables: VariableMap)
```

**Explanation:** Replace variables of this circuit by other ones.

**Parameters:**
- `new_variables`: `VariableMap` — A map from the variables to replace to their replacement.

**Implementation Details:**
- Mutates state: `self.variables`
- Key calls: `self.root.remap_variables`, `np.array`, `replaced.index`, `new_variables.get`, `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.update_variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:872 (LayeredProbabilisticCircuit.rename_variables_with_prefix)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:365 (test_update_variables_renames_a_leaf_root)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1248 (test_renaming_keeps_the_column_order)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:918 (test_renaming_that_reorders_the_variables)`, `test/krrood_test/test_random_events/test_product_algebra.py:407 (EventTestCase.test_update_variables)`

#### `LayeredProbabilisticCircuit.rename_variables_with_prefix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L863-L882`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L863-L882) (20 LOC)

```python
def rename_variables_with_prefix(self, prefix: str, excluded_variables: Iterable[Variable]=()) -> None
```

**Explanation:** Prefix the name of every variable of this circuit with a namespace.

**Parameters:**
- `prefix`: `str` — The prefix to prepend.
- `excluded_variables`: `Iterable[Variable]` = `()` — The variables to leave unchanged.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_variables`, `VariableMap`, `type(variable)`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/markov_chain.py:132 (MarkovChainDistributionTemplate._ground_and_rename_part)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_variable_namespacing.py:38 (test_renaming_with_prefix_namespaces_every_variable)`, `test/krrood_probabilistic_models_test/test_rx/test_variable_namespacing.py:53 (test_renaming_with_prefix_leaves_variables_already_in_the_namespace)`, `test/krrood_probabilistic_models_test/test_rx/test_variable_namespacing.py:65 (test_renaming_with_prefix_leaves_excluded_variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1233 (test_renaming_variables_with_a_prefix)`

#### `LayeredProbabilisticCircuit.apply_translation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L884-L891`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L884-L891) (8 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, float]) -> None
```

**Explanation:** Translates the layers by the translation of every variable.

**Parameters:**
- `translation`: `dict[Variable, float]` — The variable value pairs to translate the model by.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.root.apply_translation`, `translation.items`, `self.variables.index`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1199 (test_transformation_matches_rustworkx)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:888 (test_translation_moves_the_density)`

#### `LayeredProbabilisticCircuit.apply_scaling`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L893-L900`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L893-L900) (8 LOC)

```python
def apply_scaling(self, *, scaling: dict[Variable, float]) -> None
```

**Explanation:** Scales the layers by the scaling of every variable.

**Parameters:**
- `scaling`: `dict[Variable, float]` — The variable value pairs to scale the model by.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.root.apply_scaling`, `scaling.items`, `self.variables.index`, `np.ones`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1204 (test_transformation_matches_rustworkx)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:901 (test_scaling_scales_the_density)`

#### `LayeredProbabilisticCircuit.unnormalized_mixtures`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L904-L911`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L904-L911) (8 LOC)

```python
def unnormalized_mixtures(self, tolerance: float=1e-06) -> list[UnnormalizedMixture[LayerNode]]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.unnormalized_mixtures`):** Find the mixtures whose component weights do not sum to one.

A mixture of no component counts as normalized.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `tolerance`: `float` = `1e-06` — How far the logarithmic weights of a mixture may sum away from zero.

**Returns:** `list[UnnormalizedMixture[LayerNode]]` — Every mixture of the circuit that is not normalized.

**Implementation Details:**
- Key calls: `self._unnormalized_mixtures_of_layer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.unnormalized_mixtures`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:382 (CausalCircuit._check_mixtures_normalized)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:95 (test_a_normalized_circuit_reports_no_unnormalized_mixture)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:103 (test_an_unnormalized_mixture_is_reported_with_what_its_weights_sum_to)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:110 (test_a_mixture_within_the_tolerance_is_not_reported)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:116 (test_a_circuit_of_one_leaf_has_no_mixture_to_report)`

#### `LayeredProbabilisticCircuit._unnormalized_mixtures_of_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L913-L930`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L913-L930) (18 LOC)

```python
def _unnormalized_mixtures_of_layer(self, layer: Layer, tolerance: float) -> list[UnnormalizedMixture[LayerNode]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — The layer to read.
- `tolerance`: `float` — How far a mixture's logarithmic weights may sum from zero.

**Returns:** `list[UnnormalizedMixture[LayerNode]]` — One report per node of the layer that mixes and is not normalized.

**Implementation Details:**
- Key calls: `UnnormalizedMixture`, `LayerNode`, `int`, `float`, `np.flatnonzero`, `np.abs`, `mixing.any`, `layer.nodes_with_components`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:910 (LayeredProbabilisticCircuit.unnormalized_mixtures)`

#### `LayeredProbabilisticCircuit.mixtures_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L932-L940`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L932-L940) (9 LOC)

```python
def mixtures_over(self, variables: SortedSet[Variable]) -> list[MixtureOverVariable[LayerNode]]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixtures_over`):** Read what every component of every mixture models of some variables.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables to read the mixtures through.

**Returns:** `list[MixtureOverVariable[LayerNode]]` — Every mixture of the circuit that mixes at least two components, once per variable it models.

**Implementation Details:**
- Key calls: `reversed`, `self._mixtures_of_layer_over`, `QueryCache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixtures_over`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:453 (CausalCircuit._check_support_disjointness)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:161 (test_a_mixture_of_one_component_is_not_reported)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:168 (test_a_variable_the_circuit_does_not_model_reports_nothing)`

#### `LayeredProbabilisticCircuit._mixtures_of_layer_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L942-L964`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L942-L964) (23 LOC)

```python
def _mixtures_of_layer_over(self, layer: Layer, variables: SortedSet[Variable], cache: QueryCache) -> list[MixtureOverVariable[LayerNode]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — The layer to read.
- `variables`: `SortedSet[Variable]` — The variables to read it through.
- `cache`: `QueryCache` — The shared cache of the current pass.

**Returns:** `list[MixtureOverVariable[LayerNode]]` — One report per mixing node and variable the layer models, or nothing if it models none of them.

**Implementation Details:**
- Key calls: `MixtureOverVariable`, `LayerNode`, `support.marginal`, `layer.component_supports`, `mixing.mixes`, `self._variables_of_layer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:939 (LayeredProbabilisticCircuit.mixtures_over)`

#### `LayeredProbabilisticCircuit._variables_of_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L966-L979`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L966-L979) (14 LOC)

```python
def _variables_of_layer(self, layer: Layer, variables: SortedSet[Variable]) -> list[Variable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — The layer to ask about.
- `variables`: `SortedSet[Variable]` — The variables of interest.

**Returns:** `list[Variable]` — Those of them the layer models.

**Implementation Details:**
- Key calls: `self.variables.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:952 (LayeredProbabilisticCircuit._mixtures_of_layer_over)`

#### `LayeredProbabilisticCircuit.mixture_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L984-L990`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L984-L990) (7 LOC)

```python
@classmethod
def mixture_of(cls, components: list[Self], log_weights: Iterable[float]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixture_of`):** Mix copies of circuits over the same variables, normalized.

The components stay as they are.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `components`: `list[Self]` — The components to mix, at least one.
- `log_weights`: `Iterable[float]` — The logarithmic weight of every component.

**Returns:** `Self` — The mixture.

**Implementation Details:**
- Key calls: `cls`, `SortedSet`, `root.normalize_own`, `SumLayer.mixture_of`, `copy.deepcopy`, `ProbabilisticCircuitRepresentation.validate_mixture`, `list`
- Raises: `EmptyCompositionError` (If there is no component.); `MixtureOverDifferentVariablesError` (If the components are not over the same variables.); `NumberOfWeightsMismatchError` (If there is not one weight per component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.mixture_of`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:639 (CausalCircuit._interventional_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:724 (CausalCircuit._effect_branch_adjusted_over)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:106 (test_a_mixture_weights_every_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:114 (test_a_mixture_normalizes_weights_that_do_not_sum_to_one)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:126 (test_a_mixture_is_over_the_variables_of_its_components)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:132 (test_a_mixture_of_one_component_is_that_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:141 (test_a_mixture_leaves_its_components_as_they_are)` (+4 more)

#### `LayeredProbabilisticCircuit.product_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L993-L1006`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L993-L1006) (14 LOC)

```python
@classmethod
def product_of(cls, factors: list[Self]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.product_of`):** Multiply copies of circuits over disjoint variables.

The factors stay as they are.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `factors`: `list[Self]` — The factors to multiply, at least one.

**Returns:** `Self` — The product.

**Implementation Details:**
- Key calls: `cls`, `ProductLayer.product_of`, `copy.deepcopy`, `factor_copy.restore_variables`, `copies.append`, `SortedSet`, `ProbabilisticCircuitRepresentation.validate_product`
- Raises: `EmptyCompositionError` (If there is no factor.); `ProductOverSharedVariablesError` (If several factors are over one variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation.ProbabilisticCircuitRepresentation.product_of`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:590 (CausalCircuit._product_for_cause_region)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:176 (test_a_product_multiplies_the_probabilities_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:184 (test_a_product_is_over_the_variables_of_all_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:192 (test_a_product_of_one_factor_is_that_factor)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:201 (test_a_product_leaves_its_factors_as_they_are)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:208 (test_a_product_of_no_factor_raises)` (+3 more)

#### `LayeredProbabilisticCircuit.condition_on_point_in_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L1010-L1026`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L1010-L1026) (17 LOC)

```python
def condition_on_point_in_place(self, point: PartialPointType) -> bool
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.condition_on_point_in_place`):** Condition the circuit on a point in place, keeping its structure. Variables of
the point that the circuit does not model are ignored.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `point`: `PartialPointType` — The point.

**Returns:** `bool` — Whether the point is possible. An impossible point leaves the circuit unchanged.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `self.normalize`, `conditioned.layer.prune`, `self.root.log_conditional_of_point`, `self.encoded_point`, `QueryCache`, `StructuralQuery`, `point.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.condition_on_point_in_place`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1727 (ProbabilisticCircuit._mounted_product)`

#### `LayeredProbabilisticCircuit.lowest_product_nodes_over`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L1028-L1040`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L1028-L1040) (13 LOC)

```python
def lowest_product_nodes_over(self, variables: SortedSet[Variable]) -> list[LayerNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables every returned node must model.

**Returns:** `list[LayerNode]` — The product nodes that model all of the variables and have no such node below them, so none of them is an ancestor of another.

**Implementation Details:**
- Key calls: `reversed`, `layer.nodes_with_child_in`, `layer.products_over`, `result.extend`, `LayerNode`, `int`, `np.flatnonzero`, `id`, `self.variables.index`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.lowest_product_nodes_over) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.lowest_product_nodes_over`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:136 (test_groundable_circuits_return_nodes_of_their_node_type)`

#### `LayeredProbabilisticCircuit.subcircuit_at`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L1042-L1043`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L1042-L1043) (2 LOC)

```python
def subcircuit_at(self, node: LayerNode) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `LayerNode` — A node of the circuit.

**Returns:** `Self` — The circuit rooted at the node.

**Implementation Details:**
- Key calls: `node.as_circuit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.subcircuit_at) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.subcircuit_at`

#### `LayeredProbabilisticCircuit.remove_variables_in_place`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L1045-L1058`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L1045-L1058) (14 LOC)

```python
def remove_variables_in_place(self, variables: SortedSet[Variable], nodes: list[LayerNode]) -> list[LayerNode]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.remove_variables_in_place`):** Marginalize variables out of the circuit in place, keeping its structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables to remove.
- `nodes`: `list[LayerNode]` — Nodes of the circuit to keep track of.

**Returns:** `list[LayerNode]` — The nodes in the marginalized circuit.

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `LayerNode`, `cache.result_of`, `int`, `np.cumsum`, `node.layer.nodes_over`, `self.root.marginal`, `QueryCache`, `np.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.remove_variables_in_place) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.remove_variables_in_place`

#### `LayeredProbabilisticCircuit.root_mixture_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L1060-L1064`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L1060-L1064) (5 LOC)

```python
def root_mixture_components(self) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Self]` — The circuits that the root of the circuit mixes, or nothing if the root does not mix.

**Implementation Details:**
- Key calls: `LayerNode(layer, node).as_circuit`, `LayerNode`, `self.root.mixture_components`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.root_mixture_components`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:496 (ExchangeablePartGrounder._distinct_component_regions)`

#### `LayeredProbabilisticCircuit.multiply_nodes_by_mixtures`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:L1066-L1107`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py#L1066-L1107) (42 LOC)

```python
def multiply_nodes_by_mixtures(self, nodes: list[LayerNode], products: ProductsOfCopies, log_weights: DenseEdgeValues | None)
```

**Explanation:** Implements `GroundableCircuit.multiply_nodes_by_mixtures` for tensorized circuits: builds one stacked `ProductLayer` for `products` via `LayeredProducts`, expands `self.variables` and remaps existing layers via `restore_variables`, optionally wraps the product layer in a normalized `SumLayer` over finite entries of `log_weights` (one row per mounting node), groups mounting `LayerNode` entries by their owning `ProductLayer`, attaches the new child layer to each via `attach_child_layer`, and calls `reset_scopes()`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.multiply_nodes_by_mixtures`):** Make product nodes of the circuit multiply mixtures of products, in place.

**Parameters:**
- `nodes`: `list[LayerNode]` — The product nodes.
- `products`: `ProductsOfCopies` — The products.
- `log_weights`: `DenseEdgeValues | None` — The weight of every product in the mixture of every node, shape (#nodes, #products), `-inf` where a node does not use a product. `None` if there is one product, which every node multiplies.

**Implementation Details:**
- Key calls: `self.reset_scopes`, `nodes_per_layer.values`, `layer.attach_child_layer`, `np.array`, `enumerate`, `nodes_per_layer.setdefault`, `id`, `layer_nodes.append`, `children.append`, `np.zeros` (+11 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.multiply_nodes_by_mixtures) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.groundable_circuit.GroundableCircuit.multiply_nodes_by_mixtures`
