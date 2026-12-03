[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py) (562 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 37 total functions/methods (34 active, 2 test-only, 1 unreferenced)

## Overview

Implements `DiscreteLayer` (`UnivariateInputLayer`) along with `SymbolicLayer` (categorical distributions indexed by `SymbolicEncoding` domain positions) and `IntegerLayer` (ordered discrete distributions adding CDF via threshold dot-products and closed-form moments). Delegates probability storage and queries to a pluggable `ProbabilityTable` (`DenseProbabilityTable` or `SparseProbabilityTable`), resolves values via Array-API `searchsorted`, and supports truncation/conditioning via state masking and renormalization.

> **Module docstring:** Input layers whose nodes are each a distribution over the states of a symbolic or an
integer variable.

## Contents

- **Classes:** [`DiscreteLayer`](#class-discretelayer) (30 methods), [`SymbolicLayer`](#class-symboliclayer) (3 methods), [`IntegerLayer`](#class-integerlayer) (4 methods)

## Classes

### Class `DiscreteLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L70-L462`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L70-L462) | **Bases:** `UnivariateInputLayer`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 6 prod, 6 test

Abstract base class for the input layers of discrete univariate distributions.

The probability of every state for every node is held by a
`krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.ProbabilityTable`,
whose type decides how the probabilities are stored. Choose it with the
`table_type` of `from_distributions` or with `stored_as`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `states` | `States` | *(required)* | The states of the variable, sorted ascending: the columns of the table. |
| `table` | `ProbabilityTable` | *(required)* | The probability of every state for every node. |

#### `DiscreteLayer.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L91-L92`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L91-L92) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `self.table.number_of_nodes`.

**Returns:** `int` — The number of nodes in this layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:152 (DiscreteLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:434 (DiscreteLayer.table_over)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:434 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:438 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:451 (test_shared_leaves_become_one_layer_with_two_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:859 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:924 (test_truncation_removes_the_impossible_nodes)` (+1 more)

#### `DiscreteLayer.number_of_states`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L95-L99`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L95-L99) (5 LOC)

```python
@property
def number_of_states(self) -> int
```

**Explanation:** Read-only property returning `len(self.states)`.

**Returns:** `int` — The number of states of the variable.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:152 (DiscreteLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:149 (DiscreteLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:183 (DiscreteLayer.state_indices_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:250 (DiscreteLayer.log_conditional_of_value)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:508 (SymbolicLayer.selected_states)`

#### `DiscreteLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L102-L103`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L102-L103) (2 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `self.table.number_of_stored_entries`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`

#### `DiscreteLayer.parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L106-L107`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L106-L107) (2 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `self.table.parameters`.

**Returns:** `list[BackendArray]` — The parameter arrays, the only arrays an array backend may replace. All of them belong to one backend.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:130 (DiscreteLayer.float_states)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:206 (comparable_parameters)`

#### `DiscreteLayer.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L109-L112`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L109-L112) (4 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays of one backend in the order and with the shapes of `parameters`.

**Returns:** `Self` — A copy of this part with these parameter arrays, sharing its structure.

**Implementation Details:**
- Key calls: `dataclasses.replace`, `self.table.copy_with_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:284 (SumLayerMaximization.maximized_parameters)`

#### `DiscreteLayer.projected_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L114-L120`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L114-L120) (7 LOC)

```python
def projected_parameters(self, *, parameters: list[BackendArray]) -> list[BackendArray]
```

**Explanation:** Like `Layer.projected_parameters`, as the `table` projects them.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `parameters`, for instance after a step of gradient descent.

**Returns:** `list[BackendArray]` — The closest arrays that are valid parameters of this layer, the arrays themselves for a layer whose parameters are not constrained.

**Implementation Details:**
- Key calls: `self.table.projected_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.projected_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:263 (Layer.projected_circuit_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:383 (test_projected_success_probabilities_are_probabilities)`

#### `DiscreteLayer.float_states`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L123-L133`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L123-L133) (11 LOC)

```python
@property
def float_states(self) -> BackendArray
```

**Explanation:** Read-only property returning `self.namespace.astype(self.structure_array_copies.placed(array=self.states, values=self.parameters[0]), self.floating_point_type)`.

**Returns:** `BackendArray` — The states as floats in an array of the backend of the parameters, the way the layer reads the values of events.

**Implementation Details:**
- Key calls: `self.namespace.astype`, `self.structure_array_copies.placed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:180 (DiscreteLayer.state_indices_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:548 (IntegerLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:562 (IntegerLayer.moment_of_nodes_own)`

#### `DiscreteLayer.trains_without_host_copies`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L136-L141`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L136-L141) (6 LOC)

```python
@property
def trains_without_host_copies(self) -> bool
```

**Explanation:** `Layer.trains_without_host_copies` as the `table` reads its
probabilities.

**Returns:** `bool` — Whether a training step through this layer copies nothing from the host to the device of its parameters, as recording the step as a CUDA graph requires.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.trains_without_host_copies`

#### `DiscreteLayer.validate_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L143-L153`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L143-L153) (11 LOC)

```python
def validate_own(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ShapeMismatchError`, `super().validate_own`, `super`
- Raises: `ShapeMismatchError` (If the table does not have one column per state, in addition to what `Layer.validate_own` raises.); `UnsortedNodeVariablesError` (If the nodes are not sorted by variable.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`

#### `DiscreteLayer.selected_states`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L156-L164`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L156-L164) (9 LOC)

```python
@abstractmethod
def selected_states(self, *, assignment: AbstractCompositeSet, variable: Variable) -> StateMask
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `StateMask` — The states the assignment contains.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.SymbolicLayer.selected_states`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.IntegerLayer.selected_states`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:228 (DiscreteLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:245 (DiscreteLayer.log_truncated_of_assignment)`

#### `DiscreteLayer.state_indices_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L166-L192`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L166-L192) (27 LOC)

```python
def state_indices_of(self, *, values: LeafValues) -> LeafStateIndices
```

**Explanation:** Maps event values (integer values or encoded symbolic domain positions) to column indices in `self.states` using backend-portable `namespace.searchsorted` on `self.float_states`. Clips positions to the valid range, verifies exact value equality against `namespace.take(states, ...)`, and maps any out-of-domain value to `-1`.

**Contract (Docstring):** Look up the index of every value in `states`.

**Parameters:**
- `values`: `LeafValues` — The values of the variables as the layers read them: the value itself for an integer variable and the position of the domain element for a symbolic variable, see `SymbolicEncoding`. One value for every node, shape (#events,), or the value of every node, shape (#events, #nodes).

**Returns:** `LeafStateIndices` — The index of every value, in the shape of `values`, or `-1` for values that are not a state.

**Implementation Details:**
- Key calls: `self.namespace.where`, `self.namespace.reshape`, `self.namespace.take`, `self.namespace.clip`, `self.namespace.searchsorted`, `max`, `self.float_column`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:199 (DiscreteLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:251 (DiscreteLayer.log_conditional_of_value)`

#### `DiscreteLayer.log_likelihood_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L195-L200`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L195-L200) (6 LOC)

```python
@memoized
def log_likelihood_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`):** Calculate the log-likelihood of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The log-likelihoods with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.table.log_probabilities_of_states`, `self.state_indices_of`, `self.column_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:400 (test_log_likelihood_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:397 (test_log_likelihood_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:467 (test_log_likelihood_of_nodes_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:472 (test_log_likelihood_of_nodes_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:509 (test_a_layer_that_answered_a_query_can_be_deep_copied)` (+3 more)

#### `DiscreteLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L203-L206`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L203-L206) (4 LOC)

```python
@memoized
def cumulative_distribution_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`):** Calculate the cumulative distribution function of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The values with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `UndefinedCumulativeDistributionError`
- Raises: `UndefinedCumulativeDistributionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.IntegerLayer.cumulative_distribution_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:542 (IntegerLayer.cumulative_distribution_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:417 (test_cumulative_distribution_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:414 (test_cumulative_distribution_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:486 (test_cumulative_distribution_of_nodes_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:490 (test_cumulative_distribution_of_nodes_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1607 (test_a_symbolic_layer_has_no_cumulative_distribution)` (+1 more)

#### `DiscreteLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L209-L229`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L209-L229) (21 LOC)

```python
@memoized
def probability_of_simple_event_of_nodes(self, *, event: SimpleEvent, variables: SortedSet, cache: QueryCache | None=None) -> NodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`):** Calculate the probability of a simple event for every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeValues` — The probabilities with shape (#nodes,).

**Implementation Details:**
- Key calls: `self.table.probability_of_states`, `self.selected_states`, `self.namespace.concat`, `group.probability_of_simple_event_of_nodes`, `self.groups_of_one_variable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:436 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:433 (test_probability_of_simple_event_of_nodes_on_every_backend)`

#### `DiscreteLayer.type_of_truncated_layer`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L231-L234`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L231-L234) (4 LOC)

```python
def type_of_truncated_layer(self, *, assignment: AbstractCompositeSet, singleton_allowed: bool) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_assignment` returns for that assignment.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer`

#### `DiscreteLayer.log_truncated_of_assignment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L236-L246`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L236-L246) (11 LOC)

```python
def log_truncated_of_assignment(self, *, assignment: AbstractCompositeSet, variable: Variable, singleton_allowed: bool) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`):** Truncate every node of a layer over one variable to the assignment of its
variable at once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `assignment`: `AbstractCompositeSet` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probabilities of its nodes.

**Implementation Details:**
- Key calls: `self.renormalized_to`, `self.selected_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:439 (UnivariateInputLayer.log_truncated_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:201 (test_a_truncated_layer_holds_the_truncated_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:226 (test_a_truncated_layer_keeps_the_success_probabilities_as_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:240 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:243 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:319 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)` (+5 more)

#### `DiscreteLayer.log_conditional_of_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L248-L254`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L248-L254) (7 LOC)

```python
def log_conditional_of_value(self, *, value: Any) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`):** Condition every node of a layer over one variable on a value of its variable at
once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `Any` — The value.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer, with as many nodes as this one, and the log- likelihoods of the value under its nodes.

**Implementation Details:**
- Key calls: `self.renormalized_to`, `self.state_indices_of`, `np.array`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:518 (UnivariateInputLayer.log_conditional_of_point)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:261 (test_conditioning_on_a_value_keeps_only_that_value)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:841 (test_conditioning_a_discrete_layer_on_a_value)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:845 (test_conditioning_a_discrete_layer_on_a_value)`

#### `DiscreteLayer.renormalized_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L256-L269`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L256-L269) (14 LOC)

```python
def renormalized_to(self, selected: StateMask) -> LayerWithLogProbabilities
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `selected`: `StateMask` — The states to keep.

**Returns:** `LayerWithLogProbabilities` — The layer with the probability of every other state set to zero and renormalized, and the log-probability of the kept states under every node. A node without probability for the kept states keeps none and is removed by the prune pass.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `self.copy_with_table`, `self.table.restricted_to(selected).normalized`, `self.table.restricted_to`, `np.errstate`, `np.log`, `self.table.probability_of_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:244 (DiscreteLayer.log_truncated_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:254 (DiscreteLayer.log_conditional_of_value)`

#### `DiscreteLayer.normalize_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L271-L272`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L271-L272) (2 LOC)

```python
def normalize_own(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.normalize_own`):** Normalize the parameters stored in this layer alone in-place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self.table`
- Key calls: `self.table.normalized`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.normalize_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:684 (Layer.normalize)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1093 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `DiscreteLayer.probabilities_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L274-L286`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L274-L286) (13 LOC)

```python
def probabilities_of_node(self, node: int) -> MissingDict
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `int` — The index of a node.

**Returns:** `MissingDict` — The probability of every state with a non-zero probability.

**Implementation Details:**
- Key calls: `MissingDict`, `int`, `float`, `zip`, `self.table.probabilities_of_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:493 (SymbolicLayer.node_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:523 (IntegerLayer.node_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:650 (test_discrete_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:843 (test_conditioning_a_discrete_layer_on_a_value)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:155 (test_probabilities_of_node)`

#### `DiscreteLayer.copy_with_table`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L288-L296`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L288-L296) (9 LOC)

```python
def copy_with_table(self, *, table: ProbabilityTable) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `table`: `ProbabilityTable` — The probability table of the new layer, over the nodes and the states of this one.

**Returns:** `Self` — A layer over the same variables and states as this one with this table.

**Implementation Details:**
- Key calls: `dataclasses.replace`, `self.node_variables.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:267 (DiscreteLayer.renormalized_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:303 (DiscreteLayer.stored_as)`

#### `DiscreteLayer.stored_as`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L298-L303`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L298-L303) (6 LOC)

```python
def stored_as(self, table_type: type[ProbabilityTable]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `table_type`: `type[ProbabilityTable]` — The type of table to store the probabilities in.

**Returns:** `Self` — This layer with its probabilities stored in a table of that type.

**Implementation Details:**
- Key calls: `self.copy_with_table`, `table_type.from_table`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:797 (test_a_symbolic_layer_with_a_sparse_table_does_not_train_without_host_copies)`

#### `DiscreteLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L306-L319`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L306-L319) (14 LOC)

```python
@classmethod
def from_distributions(cls, *, variable_index: int, distributions: list[DiscreteDistribution], table_type: type[ProbabilityTable]=DenseProbabilityTable) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`):** Create a layer from a list of distributions of the type of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[DiscreteDistribution]` — The distributions.
- `table_type`: `type[ProbabilityTable]` = `DenseProbabilityTable` — The type of table to store the probabilities in.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Key calls: `cls`, `np.full`, `len`, `cls.parameters_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:111 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:127 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:737 (LayeredProbabilisticCircuit.point_masses_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:741 (LayeredProbabilisticCircuit.point_masses_layer)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:236 (integer_case)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:338 (symbolic_case)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1319 (test_a_distribution_over_elements_with_large_hashes_keeps_its_probabilities)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1582 (test_symbolic_layer_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1617 (test_integer_layer_cumulative_distribution)` (+4 more)

#### `DiscreteLayer.parameters_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L322-L379`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L322-L379) (58 LOC)

```python
@classmethod
def parameters_of(cls, distributions: list[DiscreteDistribution], table_type: type[ProbabilityTable]) -> tuple[States, ProbabilityTable]
```

**Explanation:** Converts a list of scalar `DiscreteDistribution` objects into the sorted `states` array and a `ProbabilityTable` of `table_type`. Extracts per-distribution `{state: probability}` maps via `cls.probabilities_by_state_of`, collects the sorted union of states, converts sparse `(row, state, probability)` triples via `np.searchsorted`, and delegates table construction to `table_type.from_entries`.

**Parameters:**
- `distributions`: `list[DiscreteDistribution]` — Distributions over the variable of this layer.
- `table_type`: `type[ProbabilityTable]` — The type of table to store the probabilities in.

**Returns:** `tuple[States, ProbabilityTable]` — The states that any of the distributions has, and the table of the probability of every state under every distribution.

**Implementation Details:**
- Key calls: `table_type.from_entries`, `MatrixShape2D`, `len`, `np.array`, `probabilities.values`, `np.searchsorted`, `np.concatenate`, `np.full`, `enumerate`, `sorted` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:318 (DiscreteLayer.from_distributions)`

#### `DiscreteLayer.probabilities_by_state_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L382-L390`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L382-L390) (9 LOC)

```python
@classmethod
def probabilities_by_state_of(cls, distribution: DiscreteDistribution) -> dict[int, float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `distribution`: `DiscreteDistribution` — A distribution over the variable of this layer.

**Returns:** `dict[int, float]` — The probability of every state of the distribution, keyed by the state as this layer stores it.

**Implementation Details:**
- Key calls: `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.SymbolicLayer.probabilities_by_state_of`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:334 (DiscreteLayer.parameters_of)`

#### `DiscreteLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L392-L397`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L392-L397) (6 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`):** Create a layer that only holds the nodes selected by a mask.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — The reduced layer.

**Implementation Details:**
- Key calls: `dataclasses.replace`, `self.table.select_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`

#### `DiscreteLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L400-L418`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L400-L418) (19 LOC)

```python
@classmethod
def concatenate(cls, *, layers: list[Self]) -> Self
```

**Explanation:** Like `LeafLayer.concatenate`; the result is over the states of any of the
layers, a state a layer lacks having probability zero under its nodes, and is
stored like the table of the first layer.

**Parameters:**
- `layers`: `list[Self]` — The layers to join.

**Returns:** `Self` — The joined layer.

**Implementation Details:**
- Key calls: `dataclasses.replace`, `np.concatenate`, `table_type.concatenate`, `table_type.from_table`, `layer.table_over`, `np.unique`, `type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:127 (MixtureOverFourVariables.mixed)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:216 (test_concatenated_symbolic_layers_pad_the_states_a_variable_lacks)`

#### `DiscreteLayer.table_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L420-L436`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L420-L436) (17 LOC)

```python
def table_over(self, *, states: States) -> ProbabilityTable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `states`: `States` — Sorted states that include those of this layer.

**Returns:** `ProbabilityTable` — The table of this layer over these states, a state this layer lacks having probability zero.

**Implementation Details:**
- Key calls: `type(self.table).from_entries`, `type`, `np.searchsorted`, `MatrixShape2D`, `len`, `self.table.entries`, `np.array_equal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:414 (DiscreteLayer.concatenate)`

#### `DiscreteLayer.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L438-L450`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L438-L450) (13 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Like `LeafLayer.has_equal_parameters`, but tables stored in different
types count as different, whatever they hold.

The states are compared too, since equal tables over different states are
different distributions.

**Parameters:**
- `other`: `Self` — A layer that `concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same parameters.

**Implementation Details:**
- Key calls: `np.array_equal`, `type`, `self.table.has_equal_probabilities`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters`

#### `DiscreteLayer.sample_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L452-L462`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L452-L462) (11 LOC)

```python
def sample_of_nodes(self, *, nodes: NodeIndices, variables: SortedSet) -> SampleColumn
```

**Explanation:** Like `UnivariateInputLayer.sample_of_nodes`, drawing the states from the
`table`; a node without probability gives `nan`.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (#entries of `nodes`,).

**Implementation Details:**
- Key calls: `np.where`, `self.states[np.maximum(indices, 0)].astype`, `np.maximum`, `self.table.sample_state_indices`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes`

### Class `SymbolicLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L466-L510`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L466-L510) | **Bases:** `DiscreteLayer` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 12 prod, 18 test

A layer of categorical distributions over one symbolic variable.

The states are the positions of the domain elements, see `SymbolicEncoding`.

#### `SymbolicLayer.probabilities_by_state_of`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L474-L481`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L474-L481) (8 LOC)

```python
@classmethod
def probabilities_by_state_of(cls, distribution: SymbolicDistribution) -> dict[int, float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `distribution`: `SymbolicDistribution` — A distribution over the variable of this layer.

**Returns:** `dict[int, float]` — The probability of every state of the distribution, keyed by the state as this layer stores it.

**Implementation Details:**
- Key calls: `encoding.index_of_hash`, `distribution.probabilities.items`, `SymbolicEncoding`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.probabilities_by_state_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.probabilities_by_state_of`

#### `SymbolicLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L483-L496`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L483-L496) (14 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> SymbolicDistribution
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`):** Materialize one node of this layer as a univariate distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `SymbolicDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `SymbolicDistribution`, `MissingDict`, `hash`, `self.probabilities_of_node(index).items`, `self.probabilities_of_node`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`

#### `SymbolicLayer.selected_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L498-L510`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L498-L510) (13 LOC)

```python
def selected_states(self, *, assignment: Set, variable: Variable) -> StateMask
```

**Explanation:** Like `DiscreteLayer.selected_states`; a state past the domain of the
variable, which a layer over several variables pads, is never selected.

**Parameters:**
- `assignment`: `Set` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `StateMask` — The states the assignment contains.

**Implementation Details:**
- Key calls: `np.isin`, `np.zeros`, `len`, `SymbolicEncoding`, `np.array`, `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.selected_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.selected_states`

### Class `IntegerLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L514-L562`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L514-L562) | **Bases:** `DiscreteLayer` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 6 prod, 16 test

A layer of distributions over one integer variable.

#### `IntegerLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L519-L524`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L519-L524) (6 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> IntegerDistribution
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`):** Materialize one node of this layer as a univariate distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `IntegerDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `IntegerDistribution`, `self.probabilities_of_node`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:495 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:488 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:513 (test_a_composite_assignment_mixes_the_truncations_to_its_simple_intervals)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:550 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:581 (test_dirac_delta_layer_agrees_with_the_scalar_truncation)`

#### `IntegerLayer.selected_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L526-L529`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L526-L529) (4 LOC)

```python
def selected_states(self, *, assignment: Interval, variable: Variable) -> StateMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `Interval` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `StateMask` — The states the assignment contains.

**Implementation Details:**
- Key calls: `np.array`, `self.states.tolist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.selected_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.selected_states`

#### `IntegerLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L532-L552`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L532-L552) (21 LOC)

```python
@memoized
def cumulative_distribution_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation:** Unlike `DiscreteLayer.cumulative_distribution_of_nodes`, integers are
ordered: the result is the probability of the states up to every value.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The values with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.table.dot`, `self.namespace.astype`, `self.float_column`, `self.column_of`, `self.namespace.concat`, `group.cumulative_distribution_of_nodes`, `self.groups_of_one_variable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.cumulative_distribution_of_nodes, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:417 (test_cumulative_distribution_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:414 (test_cumulative_distribution_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:486 (test_cumulative_distribution_of_nodes_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:490 (test_cumulative_distribution_of_nodes_compiles_with_jax)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1607 (test_a_symbolic_layer_has_no_cumulative_distribution)`

#### `IntegerLayer.moment_of_nodes_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:L554-L562`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py#L554-L562) (9 LOC)

```python
def moment_of_nodes_own(self, *, order: int, center: float, variable: Variable) -> NodeValues
```

**Explanation:** Like :meth:`~krrood.probabilistic_models.probabilistic_circuit.tensorized.input_
layer.ba se.UnivariateInputLayer.moment_of_nodes_own`, as the expectation of the
centered states under the table of every node.

**Parameters:**
- `order`: `int` — The order of the moment.
- `center`: `float` — The center of the moment.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `NodeValues` — The moments with shape (#nodes,).

**Implementation Details:**
- Key calls: `self.table.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.moment_of_nodes_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:191 (MultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1047 (test_uniform_moment_is_the_difference_of_the_antiderivative)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1124 (test_samples_of_every_node_have_the_mean_of_the_node)`
