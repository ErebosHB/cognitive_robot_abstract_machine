[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py) (656 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 63 total functions/methods (54 active, 4 test-only, 5 unreferenced)

## Overview

Defines the immutable `ProbabilityTable[StoredLogProbabilities]` (`HasParameterArrays`) interface and its two concrete implementations for discrete layers: `DenseProbabilityTable` (Array-API dense log-probability tensor supporting GPU/autodiff training with on-the-fly row log-softmax normalization and `trains_without_host_copies = True`) and `SparseProbabilityTable` (SciPy `csr_array`/`csc_array` storing only non-zero state probabilities for high-cardinality discrete domains), plus vectorized shifted-CDF inverse-transform sampling (`sample_state_indices`).

> **Module docstring:** The probabilities of the states of the nodes of a discrete layer, stored densely or
sparsely.

## Contents

- **Classes:** [`ProbabilityTable`](#class-probabilitytable) (21 methods), [`DenseProbabilityTable`](#class-denseprobabilitytable) (21 methods), [`SparseProbabilityTable`](#class-sparseprobabilitytable) (21 methods)

## Classes

### Class `ProbabilityTable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L48-L296`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L48-L296) | **Bases:** `HasParameterArrays`, `Generic[StoredLogProbabilities]`, `ABC` | **Class references:** 12 prod, 9 test

The probability of every state for every node of a discrete layer, a table of shape
(#nodes, #states).

A discrete layer answers every query through the operations of its table. A table is
not changed after it was created; every operation that changes the probabilities
returns a new table of the same type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_probabilities` | `StoredLogProbabilities` | *(required)* | The log-probabilities of the table.  Every type of table declares the representation it stores them in. |

#### `ProbabilityTable.from_entries`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L69-L83`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L69-L83) (15 LOC)

```python
@classmethod
@abstractmethod
def from_entries(cls, rows: NodeIndices, columns: StateIndices, probabilities: TableEntryValues, shape: MatrixShape2D) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `rows`: `NodeIndices` — The node of every entry.
- `columns`: `StateIndices` — The state of every entry.
- `probabilities`: `TableEntryValues` — The probability of every entry.
- `shape`: `MatrixShape2D` — The number of nodes and the number of states.

**Returns:** `Self` — The table that holds these entries and zero everywhere else.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.from_entries`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.from_entries`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:100 (ProbabilityTable.from_table)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:62 (table_of)`

#### `ProbabilityTable.entries`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L86-L92`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L86-L92) (7 LOC)

```python
@abstractmethod
def entries(self) -> tuple[NodeIndices, StateIndices, TableEntryValues]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[NodeIndices, StateIndices, TableEntryValues]` — The node, the state and the probability of every non-zero entry.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.entries`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.entries`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:428 (DiscreteLayer.table_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:100 (ProbabilityTable.from_table)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:255 (ProbabilityTable.cumulative_distribution_of_entries)`

#### `ProbabilityTable.from_table`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L95-L100`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L95-L100) (6 LOC)

```python
@classmethod
def from_table(cls, *, table: ProbabilityTable) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `table`: `ProbabilityTable` — A table of any type.

**Returns:** `Self` — A table of this type with the same probabilities.

**Implementation Details:**
- Key calls: `cls.from_entries`, `table.entries`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:303 (DiscreteLayer.stored_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:414 (DiscreteLayer.concatenate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:299 (LayeredProbabilisticCircuit.store_discrete_probabilities_as)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:214 (test_conversion_between_the_types)`

#### `ProbabilityTable.number_of_nodes`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L106-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L106-L110) (5 LOC)

```python
@property
@abstractmethod
def number_of_nodes(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The number of nodes, the rows of the table.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 4)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.number_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:92 (DiscreteLayer.number_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:151 (DiscreteLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:134 (ProbabilityTable.shape)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:266 (ProbabilityTable.cumulative_distribution_of_entries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:295 (ProbabilityTable.sample_state_indices)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:93 (test_shape)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:209 (TestStackingConditionedCopies.test_layers_that_conditioning_leaves_unchanged_are_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:216 (TestStackingConditionedCopies.test_equal_copies_are_one_shared_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:250 (TestCopiesNotAligned.test_differing_child_layers_are_reported_at_their_path)`

#### `ProbabilityTable.trains_without_host_copies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L113-L118`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L113-L118) (6 LOC)

```python
@property
def trains_without_host_copies(self) -> bool
```

**Explanation:** Read-only property returning `False`.

**Returns:** `bool` — Whether looking up the log-probabilities of states during a training step copies nothing from the host to the device of the table.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.trains_without_host_copies`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:141 (DiscreteLayer.trains_without_host_copies)`

#### `ProbabilityTable.number_of_states`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L122-L126`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L122-L126) (5 LOC)

```python
@property
@abstractmethod
def number_of_states(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The number of states, the columns of the table.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.number_of_states`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.number_of_states`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:151 (DiscreteLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:149 (DiscreteLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:134 (ProbabilityTable.shape)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:94 (test_shape)`

#### `ProbabilityTable.shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L129-L135`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L129-L135) (7 LOC)

```python
@property
def shape(self) -> MatrixShape2D
```

**Explanation:** Read-only property returning `MatrixShape2D(number_of_rows=self.number_of_nodes, number_of_columns=self.number_of_states)`.

**Returns:** `MatrixShape2D` — The number of nodes and of states.

**Implementation Details:**
- Key calls: `MatrixShape2D`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 10, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:100 (ProbabilityTable.from_table)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:633 (SparseProbabilityTable.restricted_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:642 (SparseProbabilityTable.normalized)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:68 (table_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:67 (table_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:93 (test_shape)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:94 (test_shape)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:173 (test_samples_follow_the_probabilities_of_their_node)`

#### `ProbabilityTable.number_of_stored_entries`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L139-L143`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L139-L143) (5 LOC)

```python
@property
@abstractmethod
def number_of_stored_entries(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The number of probabilities this table stores.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.number_of_stored_entries`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.number_of_stored_entries`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:103 (DiscreteLayer.number_of_own_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:261 (test_sparse_table_keeps_a_state_with_probability_one)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:268 (test_number_of_stored_entries)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:272 (test_number_of_stored_entries)`

#### `ProbabilityTable.log_probabilities_of_states`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L148-L158`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L148-L158) (11 LOC)

```python
@abstractmethod
def log_probabilities_of_states(self, *, indices: LeafStateIndices) -> SampleNodeValues
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `indices`: `LeafStateIndices` — One state index per value for every node, shape (#values,), or one per value and node, shape (#values, #nodes), `-1` for a value that is not a state.

**Returns:** `SampleNodeValues` — The log-probability of every value under every node, with shape (#values, #nodes).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.log_probabilities_of_states`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.log_probabilities_of_states`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:198 (DiscreteLayer.log_likelihood_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:106 (test_log_probabilities_of_states)`

#### `ProbabilityTable.probability_of_states`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L161-L166`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L161-L166) (6 LOC)

```python
@abstractmethod
def probability_of_states(self, selected: StateMask) -> NodeValues
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `selected`: `StateMask` — The states to sum over.

**Returns:** `NodeValues` — The probability of the selected states under every node.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.probability_of_states`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.probability_of_states`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:227 (DiscreteLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:265 (DiscreteLayer.renormalized_to)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:113 (test_probability_of_states)`

#### `ProbabilityTable.dot`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L169-L176`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L169-L176) (8 LOC)

```python
@abstractmethod
def dot(self, values: StateValues) -> NodeValues
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `values`: `StateValues` — The values of the states.

**Returns:** `NodeValues` — The product of the table with the values, the expectation of the values under every node, with shape (#nodes,), or (#nodes, k) for k values per state.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.dot`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.dot`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:550 (IntegerLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:562 (IntegerLayer.moment_of_nodes_own)`

#### `ProbabilityTable.probabilities_of_node`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L179-L185`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L179-L185) (7 LOC)

```python
@abstractmethod
def probabilities_of_node(self, node: int) -> tuple[StateIndices, TableEntryValues]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `int` — The index of a node.

**Returns:** `tuple[StateIndices, TableEntryValues]` — The states with a non-zero probability under the node, ascending, and their probabilities.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.probabilities_of_node`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.probabilities_of_node`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:279 (DiscreteLayer.probabilities_of_node)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:650 (test_discrete_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:843 (test_conditioning_a_discrete_layer_on_a_value)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:155 (test_probabilities_of_node)`

#### `ProbabilityTable.dense_probabilities`

- **Kind:** `abstractmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L188-L192`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L188-L192) (5 LOC)

```python
@abstractmethod
def dense_probabilities(self) -> NodeStateValues
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `NodeStateValues` — The whole table as a dense array. Meant for small tables and tests.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.dense_probabilities`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.dense_probabilities`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:126 (test_restricted_and_normalized)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:130 (test_a_node_without_mass_stays_without_mass)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:141 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:144 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:164 (test_copy_shares_nothing)` (+3 more)

#### `ProbabilityTable.restricted_to`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L197-L203`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L197-L203) (7 LOC)

```python
@abstractmethod
def restricted_to(self, selected: StateMask) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `selected`: `StateMask` — The states to keep.

**Returns:** `Self` — The table with the probability of every other state set to zero, without renormalizing.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.restricted_to`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.restricted_to`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:267 (DiscreteLayer.renormalized_to)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:124 (test_restricted_and_normalized)`

#### `ProbabilityTable.normalized`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L206-L211`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L206-L211) (6 LOC)

```python
@abstractmethod
def normalized(self) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Self` — The table with the probabilities of every node summing to one. A node without any probability keeps none.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.normalized`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.normalized`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:267 (DiscreteLayer.renormalized_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:272 (DiscreteLayer.normalize_own)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:124 (test_restricted_and_normalized)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:130 (test_a_node_without_mass_stays_without_mass)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:162 (test_copy_shares_nothing)`

#### `ProbabilityTable.select_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L214-L219`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L214-L219) (6 LOC)

```python
@abstractmethod
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `mask`: `NodeMask` — The nodes to keep.

**Returns:** `Self` — The table of the kept nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.select_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:396 (DiscreteLayer.select_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:140 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:257 (test_sparse_table_keeps_a_state_with_probability_one)`

#### `ProbabilityTable.concatenate`

- **Kind:** `abstract_classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L223-L228`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L223-L228) (6 LOC)

```python
@classmethod
@abstractmethod
def concatenate(cls, tables: list[Self]) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `tables`: `list[Self]` — Tables with the same states.

**Returns:** `Self` — One table with the nodes of all tables, in order.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.concatenate`

#### `ProbabilityTable.copy`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L231-L235`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L231-L235) (5 LOC)

```python
@abstractmethod
def copy(self) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Self` — A table with the same probabilities that shares no array with this one.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.copy`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.copy`

#### `ProbabilityTable.has_equal_probabilities`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L238-L243`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L238-L243) (6 LOC)

```python
@abstractmethod
def has_equal_probabilities(self, other: Self) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `other`: `Self` — A table of the same type and shape.

**Returns:** `bool` — Whether both tables hold the same probabilities.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.has_equal_probabilities`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.has_equal_probabilities`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:449 (DiscreteLayer.has_equal_parameters)`

#### `ProbabilityTable.cumulative_distribution_of_entries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L247-L268`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L247-L268) (22 LOC)

```python
def cumulative_distribution_of_entries(self) -> tuple[NodeIndices, StateIndices, TableEntryValues]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[NodeIndices, StateIndices, TableEntryValues]` — The node and the state of every non-zero entry, sorted by node and then by state, and the probability of the node for all states up to and including the state of the entry, divided by the total probability of the node.

**Implementation Details:**
- Key calls: `np.bincount`, `np.maximum.accumulate`, `np.where`, `np.arange`, `len`, `np.cumsum`, `np.zeros`, `self.entries`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:282 (ProbabilityTable.sample_state_indices)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:182 (test_cumulative_distribution_of_entries)`

#### `ProbabilityTable.sample_state_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L270-L296`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L270-L296) (27 LOC)

```python
def sample_state_indices(self, nodes: NodeIndices) -> StateIndices
```

**Explanation:** Draws one discrete state index per requested node in `nodes` in a single vectorized binary search without Python loops. Shifts each row's normalized CDF from `cumulative_distribution_of_entries()` by its integer node index `rows` (clamping each row's last entry to `row + 1.0`), queries `np.searchsorted(shifted_cumulative, nodes + U(0, 1))`, clamps against `last_entry_of_node` to prevent floating-point spillover across rows, and returns `-1` for zero-mass nodes.

**Contract (Docstring):** Draw one state per entry of `nodes` from the node of the entry, all at once.

Every row is turned into its cumulative distribution shifted by its node index,
so that all rows form one ascending sequence; a uniform number plus the node
index then finds the drawn state of that node with one search.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each state from.

**Returns:** `StateIndices` — The drawn state index per entry, `-1` for a node without mass.

**Implementation Details:**
- Key calls: `np.where`, `np.maximum`, `np.bincount`, `np.minimum`, `np.searchsorted`, `np.random.uniform`, `len`, `np.full`, `self.cumulative_distribution_of_entries`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:459 (DiscreteLayer.sample_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:170 (test_samples_follow_the_probabilities_of_their_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:192 (test_samples_of_unnormalized_rows)`

### Class `DenseProbabilityTable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L300-L475`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L300-L475) | **Bases:** `ProbabilityTable[NodeStateValues]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 9 prod, 21 test

A probability table stored as one dense array of log-probabilities.

A likelihood is a single gather from the array, so this is the fastest table for
looking up the probabilities of events. Use it when the variable has few states or
the nodes have most of them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_probabilities` | `NodeStateValues` | *(required)* | The log-probability of every state for every node, `-inf` for probability zero. |

#### `DenseProbabilityTable.parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L315-L316`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L315-L316) (2 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.log_probabilities]`.

**Returns:** `list[BackendArray]` — The parameter arrays, the only arrays an array backend may replace. All of them belong to one backend.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:68 (parameters_shifted)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:81 (test_circuit_parameters_hold_the_parameters_of_every_layer_once)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:80 (test_circuit_parameters_hold_the_parameters_of_every_layer_once)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:136 (test_converting_to_jax_and_back_keeps_the_log_likelihood)` (+2 more)

#### `DenseProbabilityTable.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L318-L320`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L318-L320) (3 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays of one backend in the order and with the shapes of `parameters`.

**Returns:** `Self` — A copy of this part with these parameter arrays, sharing its structure.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:284 (SumLayerMaximization.maximized_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:110 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:117 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:260 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:293 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)` (+1 more)

#### `DenseProbabilityTable.projected_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L322-L342`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L322-L342) (21 LOC)

```python
def projected_parameters(self, *, parameters: list[BackendArray]) -> list[BackendArray]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Log-probabilities in the shape of `log_probabilities`.

**Returns:** `list[BackendArray]` — The log-probabilities normalized per node. A node whose log-probabilities are all `-inf` has nothing to normalize and keeps them.

**Implementation Details:**
- Key calls: `namespace.where`, `namespace.isfinite`, `namespace.expand_dims`, `RowReduction.LOG_SUM_EXP.reduce_last_axis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:349 (DenseProbabilityTable.normalized_probabilities)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:398 (DenseProbabilityTable.log_probabilities_of_states)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:383 (test_projected_success_probabilities_are_probabilities)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:213 (test_projected_log_probabilities_are_normalized_per_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:230 (test_projection_keeps_a_node_without_probability_mass_impossible)`

#### `DenseProbabilityTable.normalized_probabilities`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L345-L352`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L345-L352) (8 LOC)

```python
@property
def normalized_probabilities(self) -> NodeStateValues
```

**Explanation:** Read-only property returning `self.namespace.where(self.namespace.isfinite(normalized), self.namespace.exp(normalized), 0.0)`.

**Returns:** `NodeStateValues` — The probability of every state for every node, normalized per node.

**Implementation Details:**
- Key calls: `self.namespace.where`, `self.namespace.isfinite`, `self.namespace.exp`, `self.projected_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:357 (DiscreteLayerMaximization.expected_statistics)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:373 (DiscreteLayerMaximization.maximized_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:457 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:454 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:452 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`

#### `DenseProbabilityTable.from_entries`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L355-L365`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L355-L365) (11 LOC)

```python
@classmethod
def from_entries(cls, rows: NodeIndices, columns: StateIndices, probabilities: TableEntryValues, shape: MatrixShape2D) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `NodeIndices` — The node of every entry.
- `columns`: `StateIndices` — The state of every entry.
- `probabilities`: `TableEntryValues` — The probability of every entry.
- `shape`: `MatrixShape2D` — The number of nodes and the number of states.

**Returns:** `Self` — The table that holds these entries and zero everywhere else.

**Implementation Details:**
- Key calls: `np.errstate`, `cls`, `np.log`, `np.zeros`, `shape.to_tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.from_entries`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:372 (DiscreteLayer.parameters_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:429 (DiscreteLayer.table_over)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:62 (table_of)`

#### `DenseProbabilityTable.entries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L367-L369`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L367-L369) (3 LOC)

```python
def entries(self) -> tuple[NodeIndices, StateIndices, TableEntryValues]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[NodeIndices, StateIndices, TableEntryValues]` — The node, the state and the probability of every non-zero entry.

**Implementation Details:**
- Key calls: `np.exp`, `np.nonzero`, `np.isfinite`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.entries`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:84 (AssociationRowWriter._rows_of_container)`

#### `DenseProbabilityTable.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L372-L373`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L372-L373) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `self.log_probabilities.shape[0]`.

**Returns:** `int` — The number of nodes, the rows of the table.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 18)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:404 (DenseProbabilityTable.log_probabilities_of_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:417 (DenseProbabilityTable.log_probabilities_of_states)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:331 (test_truncating_to_a_composite_interval_introduces_a_selecting_sum_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:366 (test_an_impossible_node_is_removed_but_its_siblings_survive)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:383 (test_a_structural_pass_does_not_write_into_the_circuit_it_reads)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:403 (test_a_structural_pass_does_not_write_into_the_circuit_it_reads)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:487 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)` (+13 more)

#### `DenseProbabilityTable.number_of_states`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L376-L377`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L376-L377) (2 LOC)

```python
@property
def number_of_states(self) -> int
```

**Explanation:** Read-only property returning `self.log_probabilities.shape[1]`.

**Returns:** `int` — The number of states, the columns of the table.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_states`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:412 (DenseProbabilityTable.log_probabilities_of_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:418 (DenseProbabilityTable.log_probabilities_of_states)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:94 (test_shape)`

#### `DenseProbabilityTable.trains_without_host_copies`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L380-L384`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L380-L384) (5 LOC)

```python
@property
def trains_without_host_copies(self) -> bool
```

**Explanation:** `ProbabilityTable.trains_without_host_copies` for dense tables, which do.

**Returns:** `bool` — Whether looking up the log-probabilities of states during a training step copies nothing from the host to the device of the table.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.trains_without_host_copies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.trains_without_host_copies`

#### `DenseProbabilityTable.number_of_stored_entries`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L387-L388`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L387-L388) (2 LOC)

```python
@property
def number_of_stored_entries(self) -> int
```

**Explanation:** Read-only property returning `int(self.log_probabilities.size)`.

**Returns:** `int` — The number of probabilities this table stores.

**Implementation Details:**
- Key calls: `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_stored_entries) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_stored_entries`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:261 (test_sparse_table_keeps_a_state_with_probability_one)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:268 (test_number_of_stored_entries)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:272 (test_number_of_stored_entries)`

#### `DenseProbabilityTable.log_probabilities_of_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L390-L423`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L390-L423) (34 LOC)

```python
def log_probabilities_of_states(self, *, indices: LeafStateIndices) -> SampleNodeValues
```

**Explanation:** Looks up row-normalized state log-probabilities for `indices` (shape `(#events,)` or `(#events, #nodes)`, with `-1` denoting unknown states) in an autodiff-friendly Array-API kernel. Normalizes `self.log_probabilities` per node via `projected_parameters`, appends an extra `-inf` column for unknown states, maps negative indices to that sentinel column, and performs either a 1D `namespace.take` transpose or a flattened 2D gather across `(node * (num_states + 1) + col)`.

**Contract (Docstring):** `ProbabilityTable.log_probabilities_of_states` read from the log-
probabilities normalized per node, so that their gradient lowers the other
states of a node wherever it raises one.

**Parameters:**
- `indices`: `LeafStateIndices` — One state index per value for every node, shape (#values,), or one per value and node, shape (#values, #nodes), `-1` for a value that is not a state.

**Returns:** `SampleNodeValues` — The log-probability of every value under every node, with shape (#values, #nodes).

**Implementation Details:**
- Key calls: `self.namespace.reshape`, `self.namespace.take`, `self.namespace.arange`, `self.namespace.where`, `self.namespace.concat`, `self.namespace.full`, `self.projected_parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.log_probabilities_of_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.log_probabilities_of_states`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:106 (test_log_probabilities_of_states)`

#### `DenseProbabilityTable.probability_of_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L425-L432`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L425-L432) (8 LOC)

```python
def probability_of_states(self, selected: StateMask) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `selected`: `StateMask` — The states to sum over.

**Returns:** `NodeValues` — The probability of the selected states under every node.

**Implementation Details:**
- Key calls: `self.namespace.sum`, `self.namespace.exp`, `self.namespace.take`, `self.namespace.asarray`, `np.flatnonzero`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probability_of_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probability_of_states`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:113 (test_probability_of_states)`

#### `DenseProbabilityTable.dot`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L434-L438`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L434-L438) (5 LOC)

```python
def dot(self, values: StateValues) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `StateValues` — The values of the states.

**Returns:** `NodeValues` — The product of the table with the values, the expectation of the values under every node, with shape (#nodes,), or (#nodes, k) for k values per state.

**Implementation Details:**
- Key calls: `self.namespace.matmul`, `self.namespace.exp`, `self.namespace.asarray`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.dot) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.dot`

#### `DenseProbabilityTable.probabilities_of_node`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L440-L442`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L440-L442) (3 LOC)

```python
def probabilities_of_node(self, node: int) -> tuple[StateIndices, TableEntryValues]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `int` — The index of a node.

**Returns:** `tuple[StateIndices, TableEntryValues]` — The states with a non-zero probability under the node, ascending, and their probabilities.

**Implementation Details:**
- Key calls: `np.exp`, `np.nonzero`, `np.isfinite`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probabilities_of_node) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probabilities_of_node`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:650 (test_discrete_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:843 (test_conditioning_a_discrete_layer_on_a_value)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:155 (test_probabilities_of_node)`

#### `DenseProbabilityTable.dense_probabilities`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L444-L445`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L444-L445) (2 LOC)

```python
def dense_probabilities(self) -> NodeStateValues
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeStateValues` — The whole table as a dense array. Meant for small tables and tests.

**Implementation Details:**
- Key calls: `np.exp`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.dense_probabilities`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:126 (test_restricted_and_normalized)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:130 (test_a_node_without_mass_stays_without_mass)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:141 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:144 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:164 (test_copy_shares_nothing)` (+3 more)

#### `DenseProbabilityTable.restricted_to`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L447-L448`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L447-L448) (2 LOC)

```python
def restricted_to(self, selected: StateMask) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `selected`: `StateMask` — The states to keep.

**Returns:** `Self` — The table with the probability of every other state set to zero, without renormalizing.

**Implementation Details:**
- Key calls: `self.__class__`, `np.where`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.restricted_to) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.restricted_to`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:124 (test_restricted_and_normalized)`

#### `DenseProbabilityTable.normalized`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L450-L462`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L450-L462) (13 LOC)

```python
def normalized(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The table with the probabilities of every node summing to one. A node without any probability keeps none.

**Implementation Details:**
- Key calls: `np.errstate`, `self.__class__`, `np.log`, `np.divide`, `np.zeros_like`, `probabilities.sum`, `np.exp`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.normalized) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.normalized`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:124 (test_restricted_and_normalized)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:130 (test_a_node_without_mass_stays_without_mass)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:162 (test_copy_shares_nothing)`

#### `DenseProbabilityTable.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L464-L465`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L464-L465) (2 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mask`: `NodeMask` — The nodes to keep.

**Returns:** `Self` — The table of the kept nodes.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.select_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:140 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:257 (test_sparse_table_keeps_a_state_with_probability_one)`

#### `DenseProbabilityTable.concatenate`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L468-L469`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L468-L469) (2 LOC)

```python
@classmethod
def concatenate(cls, tables: list[Self]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tables`: `list[Self]` — Tables with the same states.

**Returns:** `Self` — One table with the nodes of all tables, in order.

**Implementation Details:**
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.concatenate`

#### `DenseProbabilityTable.copy`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L471-L472`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L471-L472) (2 LOC)

```python
def copy(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — A table with the same probabilities that shares no array with this one.

**Implementation Details:**
- Key calls: `self.__class__`, `self.log_probabilities.copy`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.copy`

#### `DenseProbabilityTable.has_equal_probabilities`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L474-L475`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L474-L475) (2 LOC)

```python
def has_equal_probabilities(self, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A table of the same type and shape.

**Returns:** `bool` — Whether both tables hold the same probabilities.

**Implementation Details:**
- Key calls: `np.array_equal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.has_equal_probabilities) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.has_equal_probabilities`

### Class `SparseProbabilityTable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L479-L656`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L479-L656) | **Bases:** `ProbabilityTable[csr_array]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 20 test

A probability table that stores only the non-zero probabilities, row by row.

Operations over whole rows cost the number of stored entries instead of the size of
the table. A likelihood densifies only the columns of the states that the events
contain. Use it when the variable has many states and every node only a few of them,
as in the leaves of a joint probability tree over an integer variable with a wide
range.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_probabilities` | `csr_array` | *(required)* | The log-probability of every state with a non-zero probability, for every node.  A state that is not stored has probability zero. A stored zero is the log- probability of a state with probability one. |

#### `SparseProbabilityTable.parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L499-L504`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L499-L504) (6 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.log_probabilities.data]`.

**Returns:** `list[BackendArray]` — The stored log-probabilities. They are always numpy arrays, since the table is a scipy sparse array.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:551 (test_a_jax_step_on_rows_learns_what_a_step_on_the_batch_of_those_rows_learns.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:670 (torch_parameters_after_training)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:898 (test_batches_split_across_devices_train_as_on_one_device)`

#### `SparseProbabilityTable.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L506-L514`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L506-L514) (9 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** `HasParameterArrays.copy_with_parameters` that copies the values of the
parameters to the host, since the table is a scipy sparse array.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays of one backend in the order and with the shapes of `parameters`.

**Returns:** `Self` — A copy of this part with these parameter arrays, sharing its structure.

**Implementation Details:**
- Key calls: `dataclasses.replace`, `self.host_copy`, `self.log_probabilities.copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:941 (test_training_a_jax_circuit_on_mini_batches_raises_the_log_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:978 (test_training_a_torch_circuit_on_mini_batches_raises_the_log_likelihood)`

#### `SparseProbabilityTable.from_entries`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L517-L535`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L517-L535) (19 LOC)

```python
@classmethod
def from_entries(cls, rows: NodeIndices, columns: StateIndices, probabilities: TableEntryValues, shape: MatrixShape2D) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `NodeIndices` — The node of every entry.
- `columns`: `StateIndices` — The state of every entry.
- `probabilities`: `TableEntryValues` — The probability of every entry.
- `shape`: `MatrixShape2D` — The number of nodes and the number of states.

**Returns:** `Self` — The table that holds these entries and zero everywhere else.

**Implementation Details:**
- Key calls: `cls`, `csr_array`, `np.log`, `shape.to_tuple`, `table.sort_indices`, `table.sum_duplicates`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.from_entries`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:632 (SparseProbabilityTable.restricted_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:641 (SparseProbabilityTable.normalized)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:62 (table_of)`

#### `SparseProbabilityTable.entries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L537-L542`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L537-L542) (6 LOC)

```python
def entries(self) -> tuple[NodeIndices, StateIndices, TableEntryValues]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[NodeIndices, StateIndices, TableEntryValues]` — The node, the state and the probability of every non-zero entry.

**Implementation Details:**
- Key calls: `self.probabilities.indices.astype`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.entries`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:609 (SparseProbabilityTable.probability_of_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:630 (SparseProbabilityTable.restricted_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:637 (SparseProbabilityTable.normalized)`

#### `SparseProbabilityTable.probabilities`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L545-L556`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L545-L556) (12 LOC)

```python
@functools.cached_property
def probabilities(self) -> csr_array
```

**Explanation:** Cached property returning `csr_array((np.exp(self.log_probabilities.data), self.log_probabilities.indices, self.log_probabilities.indptr), self.log_probabilities.shape)`.

**Returns:** `csr_array` — The probability of every stored state, in linear space.

**Implementation Details:**
- Key calls: `csr_array`, `np.exp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 65, tests: 63)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:541 (SparseProbabilityTable.entries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:540 (SparseProbabilityTable.entries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:572 (SparseProbabilityTable.by_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:594 (SparseProbabilityTable.log_probabilities_of_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:617 (SparseProbabilityTable.dot)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:620 (SparseProbabilityTable.probabilities_of_node)` (+3 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:47 (test_the_probabilities_are_those_of_the_numbers_of_successes)`, `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:50 (test_the_probabilities_are_those_of_the_numbers_of_successes)`, `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:61 (test_a_distribution_around_a_location_is_centred_on_it_and_spread_as_asked)`, `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:63 (test_a_distribution_around_a_location_is_centred_on_it_and_spread_as_asked)`, `test/krrood_probabilistic_models_test/test_distributions/test_binomial.py:77 (test_a_distribution_narrower_than_a_half_is_a_single_value)` (+58 more)

#### `SparseProbabilityTable.rows_of_entries`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L559-L565`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L559-L565) (7 LOC)

```python
@functools.cached_property
def rows_of_entries(self) -> NodeIndices
```

**Explanation:** Cached property returning `np.repeat(np.arange(self.number_of_nodes), np.diff(self.log_probabilities.indptr))`.

**Returns:** `NodeIndices` — The row of every stored entry.

**Implementation Details:**
- Key calls: `np.repeat`, `np.arange`, `np.diff`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:539 (SparseProbabilityTable.entries)`

#### `SparseProbabilityTable.by_column`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L568-L572`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L568-L572) (5 LOC)

```python
@functools.cached_property
def by_column(self) -> csc_array
```

**Explanation:** Cached property returning `csc_array(self.probabilities)`.

**Returns:** `csc_array` — The table stored column by column, for looking up states.

**Implementation Details:**
- Key calls: `csc_array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:604 (SparseProbabilityTable.log_probabilities_of_states)`

#### `SparseProbabilityTable.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L575-L576`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L575-L576) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `self.log_probabilities.shape[0]`.

**Returns:** `int` — The number of nodes, the rows of the table.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 24)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:564 (SparseProbabilityTable.rows_of_entries)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:590 (SparseProbabilityTable.log_probabilities_of_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:598 (SparseProbabilityTable.log_probabilities_of_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:613 (SparseProbabilityTable.probability_of_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:639 (SparseProbabilityTable.normalized)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:434 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:438 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:451 (test_shared_leaves_become_one_layer_with_two_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:859 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:924 (test_truncation_removes_the_impossible_nodes)` (+19 more)

#### `SparseProbabilityTable.number_of_states`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L579-L580`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L579-L580) (2 LOC)

```python
@property
def number_of_states(self) -> int
```

**Explanation:** Read-only property returning `self.log_probabilities.shape[1]`.

**Returns:** `int` — The number of states, the columns of the table.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_states`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:94 (test_shape)`

#### `SparseProbabilityTable.number_of_stored_entries`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L583-L584`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L583-L584) (2 LOC)

```python
@property
def number_of_stored_entries(self) -> int
```

**Explanation:** Read-only property returning `int(self.log_probabilities.nnz)`.

**Returns:** `int` — The number of probabilities this table stores.

**Implementation Details:**
- Key calls: `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_stored_entries) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.number_of_stored_entries`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:261 (test_sparse_table_keeps_a_state_with_probability_one)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:268 (test_number_of_stored_entries)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:272 (test_number_of_stored_entries)`

#### `SparseProbabilityTable.log_probabilities_of_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L586-L606`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L586-L606) (21 LOC)

```python
def log_probabilities_of_states(self, *, indices: LeafStateIndices) -> SampleNodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `LeafStateIndices` — One state index per value for every node, shape (#values,), or one per value and node, shape (#values, #nodes), `-1` for a value that is not a state.

**Returns:** `SampleNodeValues` — The log-probability of every value under every node, with shape (#values, #nodes).

**Implementation Details:**
- Key calls: `known.any`, `np.unique`, `np.errstate`, `np.log`, `self.by_column[:, states].toarray`, `np.full`, `len`, `np.broadcast_to`, `np.arange`, `np.zeros` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.log_probabilities_of_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.log_probabilities_of_states`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:106 (test_log_probabilities_of_states)`

#### `SparseProbabilityTable.probability_of_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L608-L614`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L608-L614) (7 LOC)

```python
def probability_of_states(self, selected: StateMask) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `selected`: `StateMask` — The states to sum over.

**Returns:** `NodeValues` — The probability of the selected states under every node.

**Implementation Details:**
- Key calls: `np.bincount`, `self.entries`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probability_of_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probability_of_states`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:113 (test_probability_of_states)`

#### `SparseProbabilityTable.dot`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L616-L617`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L616-L617) (2 LOC)

```python
def dot(self, values: StateValues) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `StateValues` — The values of the states.

**Returns:** `NodeValues` — The product of the table with the values, the expectation of the values under every node, with shape (#nodes,), or (#nodes, k) for k values per state.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.dot) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.dot`

#### `SparseProbabilityTable.probabilities_of_node`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L619-L624`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L619-L624) (6 LOC)

```python
def probabilities_of_node(self, node: int) -> tuple[StateIndices, TableEntryValues]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `int` — The index of a node.

**Returns:** `tuple[StateIndices, TableEntryValues]` — The states with a non-zero probability under the node, ascending, and their probabilities.

**Implementation Details:**
- Key calls: `self.probabilities.indices[start:end].astype`, `self.probabilities.data[start:end].copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probabilities_of_node) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.probabilities_of_node`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:650 (test_discrete_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:843 (test_conditioning_a_discrete_layer_on_a_value)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:155 (test_probabilities_of_node)`

#### `SparseProbabilityTable.dense_probabilities`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L626-L627`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L626-L627) (2 LOC)

```python
def dense_probabilities(self) -> NodeStateValues
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeStateValues` — The whole table as a dense array. Meant for small tables and tests.

**Implementation Details:**
- Key calls: `self.probabilities.toarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.dense_probabilities`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:126 (test_restricted_and_normalized)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:130 (test_a_node_without_mass_stays_without_mass)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:141 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:144 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:164 (test_copy_shares_nothing)` (+3 more)

#### `SparseProbabilityTable.restricted_to`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L629-L634`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L629-L634) (6 LOC)

```python
def restricted_to(self, selected: StateMask) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `selected`: `StateMask` — The states to keep.

**Returns:** `Self` — The table with the probability of every other state set to zero, without renormalizing.

**Implementation Details:**
- Key calls: `self.from_entries`, `self.entries`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.restricted_to) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.restricted_to`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:124 (test_restricted_and_normalized)`

#### `SparseProbabilityTable.normalized`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L636-L643`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L636-L643) (8 LOC)

```python
def normalized(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The table with the probabilities of every node summing to one. A node without any probability keeps none.

**Implementation Details:**
- Key calls: `self.from_entries`, `np.bincount`, `self.entries`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.normalized) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.normalized`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:124 (test_restricted_and_normalized)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:130 (test_a_node_without_mass_stays_without_mass)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:162 (test_copy_shares_nothing)`

#### `SparseProbabilityTable.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L645-L646`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L645-L646) (2 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mask`: `NodeMask` — The nodes to keep.

**Returns:** `Self` — The table of the kept nodes.

**Implementation Details:**
- Key calls: `self.__class__`, `csr_array`, `np.flatnonzero`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.select_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:140 (test_select_nodes_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:257 (test_sparse_table_keeps_a_state_with_probability_one)`

#### `SparseProbabilityTable.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L649-L650`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L649-L650) (2 LOC)

```python
@classmethod
def concatenate(cls, tables: list[Self]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tables`: `list[Self]` — Tables with the same states.

**Returns:** `Self` — One table with the nodes of all tables, in order.

**Implementation Details:**
- Key calls: `cls`, `csr_array`, `vstack`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.concatenate`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:245 (test_sparse_table_keeps_a_state_with_probability_one)`

#### `SparseProbabilityTable.copy`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L652-L653`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L652-L653) (2 LOC)

```python
def copy(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — A table with the same probabilities that shares no array with this one.

**Implementation Details:**
- Key calls: `self.__class__`, `self.log_probabilities.copy`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.copy`

#### `SparseProbabilityTable.has_equal_probabilities`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py:L655-L656`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/probability_table.py#L655-L656) (2 LOC)

```python
def has_equal_probabilities(self, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A table of the same type and shape.

**Returns:** `bool` — Whether both tables hold the same probabilities.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.has_equal_probabilities) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable.has_equal_probabilities`
