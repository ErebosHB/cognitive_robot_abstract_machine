[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py) (323 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Implements the array-library-agnostic core of autodiff-based EM for `LayeredProbabilisticCircuit`s via `NodeCountQueryCache`, `TensorizedExpectationMaximization`, and `TensorizedExpectationMaximizationTraining`. Injects zero node-offset perturbations into `total_log_likelihood` so reverse-mode differentiation simultaneously yields exact edge responsibilities and node counts for `statistics_from_gradients` and `maximized_circuit_parameters`.

> **Module docstring:** Expectation maximization of the parameters of a layered circuit on any array library
that differentiates automatically: the expectation step is the gradient of the total
log-likelihood of a batch, the maximization step the update of every layer.

## Contents

- **Classes:** [`NodeCountQueryCache`](#class-nodecountquerycache) (1 methods), [`TensorizedExpectationMaximization`](#class-tensorizedexpectationmaximization) (8 methods), [`TensorizedExpectationMaximizationTraining`](#class-tensorizedexpectationmaximizationtraining) (6 methods)

## Classes

### Class `NodeCountQueryCache`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L44-L63`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L44-L63) | **Bases:** `QueryCache` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A pass that adds an offset to the log-likelihood of every node of some layers, so
that the derivative by the offset of a node is its node count.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_offsets` | `dict[QueryCacheKey, BackendArray]` | *(required)* | The offset of every node, one array per layer, by the key of the log-likelihood query of the layer. |

#### `NodeCountQueryCache.stored_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L56-L63`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L56-L63) (8 LOC)

```python
def stored_result(self, *, key: QueryCacheKey, result: Any) -> Any
```

**Explanation:** The result shifted by the offsets of its layer, if it is the log-likelihood of a
layer with offsets, see `QueryCache.stored_result`.

**Parameters:**
- `key`: `QueryCacheKey` — Which query, evaluated for which layer, gave the result.
- `result`: `Any` — What the query computed.

**Returns:** `Any` — What the pass stores and returns as the result, the result itself; a cache that changes results on their way up the circuit overrides it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.query_cache.QueryCache.stored_result`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/query_cache.py:107 (memoized.wrapper)`

### Class `TensorizedExpectationMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L70-L238`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L70-L238) | **Bases:** `CircuitParameterLearning[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Expectation maximization of every parameter of a circuit, accumulating the
sufficient statistics of every batch and updating after `batches_per_update`
batches, with the array library of its subclass.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `batches_per_update` | `int \| None` | `None` | The batches after which the parameters are updated, once at the end of every epoch if `None`, which is full-batch expectation maximization. |
| `step_size` | `float` | `1.0` | The share of the way from the parameters to the maximizing ones that an update moves, one for full updates and less for online expectation maximization. |
| `regularization` | `MaximizationRegularization` | `field(default_factory=MaximizationRegularization)` | How the maximization step keeps the learned weights and variances away from zero. |
| `layer_maximization_types` | `list[type[LayerMaximization]]` | `field(init=False)` | The rule of every learned layer, in the order of `learned_layers`. |

#### `TensorizedExpectationMaximization.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L101-L112`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L101-L112) (12 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Find the rule of every learned layer.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.layer_maximization_types`
- Key calls: `type`, `LayerMaximization.from_layer`, `self.learned_layers`, `super().__post_init__`, `super`
- Raises: `UnsupportedLayerError` (If a layer of the circuit has parameters that expectation maximization cannot learn.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__`
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximization.__post_init__`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:70 (JaxExpectationMaximization.__post_init__)`

#### `TensorizedExpectationMaximization.learned_layers`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L115-L120`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L115-L120) (6 LOC)

```python
@staticmethod
def learned_layers(*, root: Layer) -> list[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root`: `Layer` — The root of the circuit or of a copy of it.

**Returns:** `list[Layer]` — The layers with parameters, in the order of `all_layers`.

**Implementation Details:**
- Key calls: `root.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:97 (JaxExpectationMaximization.zero_node_counts)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:111 (TensorizedExpectationMaximization.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:130 (TensorizedExpectationMaximization.layer_maximizations)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:179 (TensorizedExpectationMaximization.total_log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:71 (TorchExpectationMaximization.zero_node_counts)`

#### `TensorizedExpectationMaximization.layer_maximizations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L122-L132`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L122-L132) (11 LOC)

```python
def layer_maximizations(self, *, root: Layer) -> list[LayerMaximization]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root`: `Layer` — The root of a copy of the circuit.

**Returns:** `list[LayerMaximization]` — The rule of every learned layer of the copy.

**Implementation Details:**
- Key calls: `layer_maximization_type`, `zip`, `self.learned_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:210 (TensorizedExpectationMaximization.statistics_from_gradients)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:231 (TensorizedExpectationMaximization.maximized_circuit_parameters)`

#### `TensorizedExpectationMaximization.zero_node_counts`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L135-L140`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L135-L140) (6 LOC)

```python
@abstractmethod
def zero_node_counts(self) -> list[BackendArray]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[BackendArray]` — A zero for every node of every learned layer, on the device and in the floating point type of the parameters.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximization.zero_node_counts`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.torch_expectation_maximization.TorchExpectationMaximization.zero_node_counts`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:155 (TensorizedExpectationMaximization.zero_statistics)`

#### `TensorizedExpectationMaximization.zero_statistics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L142-L156`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L142-L156) (15 LOC)

```python
def zero_statistics(self, *, parameters: list[BackendArray]) -> list[SufficientStatistics]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order of the circuit's parameters.

**Returns:** `list[SufficientStatistics]` — The statistics of no rows, for every learned layer.

**Implementation Details:**
- Key calls: `self.statistics_from_gradients`, `namespace.zeros_like`, `self.zero_node_counts`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:71 (JaxExpectationMaximization.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:156 (JaxExpectationMaximization.initial_state)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:141 (TorchExpectationMaximizationTraining.__post_init__)`

#### `TensorizedExpectationMaximization.total_log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L158-L183`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L158-L183) (26 LOC)

```python
def total_log_likelihood(self, *, parameters: list[BackendArray], node_offsets: list[BackendArray], data: SampleArray) -> BackendArray
```

**Explanation:** Evaluates the scalar sum of log-likelihoods over batch `data` under `parameters` while injecting per-layer `node_offsets` through a `NodeCountQueryCache`. Because differentiating the output with respect to zero `node_offsets` yields exact posterior node responsibilities and differentiating with respect to `parameters` yields weighted sufficient statistics, this function drives autodiff-based EM in both JAX and PyTorch.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order of the circuit's parameters.
- `node_offsets`: `list[BackendArray]` — An offset for every node of every learned layer, zero to compute node counts.
- `data`: `SampleArray` — The rows of a batch.

**Returns:** `BackendArray` — The sum of the log-likelihoods of the rows under the circuit with these parameters, each learned node's log-likelihood shifted by its offset.

**Implementation Details:**
- Key calls: `log_likelihoods.sum`, `root.log_likelihood_of_nodes`, `NodeCountQueryCache`, `QueryCacheKey.from_query`, `type`, `zip`, `self.learned_layers`, `self.layer.copy_with_circuit_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:105 (JaxExpectationMaximization.step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:80 (TorchExpectationMaximization.batch_statistics)`

#### `TensorizedExpectationMaximization.statistics_from_gradients`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L185-L212`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L185-L212) (28 LOC)

```python
def statistics_from_gradients(self, *, parameters: list[BackendArray], parameter_gradients: list[BackendArray], node_counts: list[BackendArray]) -> list[SufficientStatistics]
```

**Explanation:** Converts reverse-mode autodiff `parameter_gradients` and `node_counts` (derivatives of `total_log_likelihood`) into per-layer `SufficientStatistics` objects. Rebinds `parameters` onto `self.layer`, groups `parameter_gradients` per parameterized layer via `root.parameters_by_layer`, and delegates each layer's `(gradients, counts)` pair to its `LayerMaximization.expected_statistics`.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order of the circuit's parameters.
- `parameter_gradients`: `list[BackendArray]` — The derivative of `total_log_likelihood` by every parameter array.
- `node_counts`: `list[BackendArray]` — Its derivative by the offsets of every learned layer.

**Returns:** `list[SufficientStatistics]` — The sufficient statistics of every learned layer.

**Implementation Details:**
- Key calls: `layer_maximization.expected_statistics`, `zip`, `self.layer_maximizations`, `root.parameters_by_layer`, `self.layer.copy_with_circuit_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:110 (JaxExpectationMaximization.step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:150 (TensorizedExpectationMaximization.zero_statistics)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:87 (TorchExpectationMaximization.batch_statistics)`

#### `TensorizedExpectationMaximization.maximized_circuit_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L214-L238`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L214-L238) (25 LOC)

```python
def maximized_circuit_parameters(self, *, parameters: list[BackendArray], statistics: list[SufficientStatistics]) -> list[BackendArray]
```

**Explanation:** Produces the updated flat list of circuit parameter arrays by binding current `parameters` to `self.layer` and running `layer_maximization.maximized_parameters` on each learned layer's accumulated `SufficientStatistics` using `self.regularization` and `self.step_size`.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order of the circuit's parameters, those the statistics were computed with.
- `statistics`: `list[SufficientStatistics]` — The sufficient statistics of every learned layer since the last update.

**Returns:** `list[BackendArray]` — The updated parameter arrays.

**Implementation Details:**
- Key calls: `zip`, `self.layer_maximizations`, `layer_maximization.maximized_parameters`, `self.layer.copy_with_circuit_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:132 (JaxExpectationMaximization.update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:184 (TorchExpectationMaximizationTraining.update_parameters)`

### Class `TensorizedExpectationMaximizationTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L245-L323`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L245-L323) | **Bases:** `CircuitParameterTraining[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Mini-batch training by a `TensorizedExpectationMaximization`: every step
accumulates the statistics of its batch, and the parameters are updated after
`TensorizedExpectationMaximization.batches_per_update` batches.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `batches_per_update` | `int \| None` | *(required)* | The batches after which the parameters are updated, at the end of every epoch if `None`. |
| `batches_since_update` | `int` | `field(default=0, init=False)` | The batches whose statistics were accumulated since the last update. |

#### `TensorizedExpectationMaximizationTraining.accumulate_statistics`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L266-L274`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L266-L274) (9 LOC)

```python
@abstractmethod
def accumulate_statistics(self, *, batch: tuple[BackendArray, ...]) -> BackendArray
```

**Explanation:** Add the sufficient statistics of a batch to those since the last update.

**Parameters:**
- `batch`: `tuple[BackendArray, ...]` — The same rows of every training array.

**Returns:** `BackendArray` — The negative average log-likelihood of the rows of the batch, a scalar array of the backend.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximizationTraining.accumulate_statistics`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.torch_expectation_maximization.TorchExpectationMaximizationTraining.accumulate_statistics`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:314 (TensorizedExpectationMaximizationTraining.step_on_batch)`

#### `TensorizedExpectationMaximizationTraining.accumulate_statistics_and_update`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L277-L288`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L277-L288) (12 LOC)

```python
@abstractmethod
def accumulate_statistics_and_update(self, *, batch: tuple[BackendArray, ...]) -> BackendArray
```

**Explanation:** Add the sufficient statistics of a batch and update the parameters from all
statistics since the last update, starting to accumulate anew.

**Parameters:**
- `batch`: `tuple[BackendArray, ...]` — The same rows of every training array.

**Returns:** `BackendArray` — The negative average log-likelihood of the rows of the batch before the update, a scalar array of the backend.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximizationTraining.accumulate_statistics_and_update`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.torch_expectation_maximization.TorchExpectationMaximizationTraining.accumulate_statistics_and_update`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:313 (TensorizedExpectationMaximizationTraining.step_on_batch)`

#### `TensorizedExpectationMaximizationTraining.update_parameters`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L291-L296`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L291-L296) (6 LOC)

```python
@abstractmethod
def update_parameters(self) -> None
```

**Explanation:** Update the parameters from the statistics since the last update and start
accumulating anew.

**Returns:** `None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximizationTraining.update_parameters`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.torch_expectation_maximization.TorchExpectationMaximizationTraining.update_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:322 (TensorizedExpectationMaximizationTraining.finish_epoch)`

#### `TensorizedExpectationMaximizationTraining.count_batch_toward_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L298-L309`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L298-L309) (12 LOC)

```python
def count_batch_toward_update(self) -> bool
```

**Explanation:** Count one more batch since the last update.

**Returns:** `bool` — Whether the parameters are updated after this batch, from which the count starts anew.

**Implementation Details:**
- Mutates state: `self.batches_since_update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:234 (JaxExpectationMaximizationTraining.step_on_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:312 (TensorizedExpectationMaximizationTraining.step_on_batch)`

#### `TensorizedExpectationMaximizationTraining.step_on_batch`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L311-L314`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L311-L314) (4 LOC)

```python
def step_on_batch(self, *, batch: tuple[BackendArray, ...]) -> BackendArray
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`):** Update the parameters by one step on a batch.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[BackendArray, ...]` — The same rows of every training array.

**Returns:** `BackendArray` — The loss of the batch before the step, a float or a scalar array of the backend that may still be computed on its device.

**Implementation Details:**
- Key calls: `self.accumulate_statistics`, `self.count_batch_toward_update`, `self.accumulate_statistics_and_update`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:512 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:617 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:669 (torch_parameters_after_training)`

#### `TensorizedExpectationMaximizationTraining.finish_epoch`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:L316-L323`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py#L316-L323) (8 LOC)

```python
def finish_epoch(self, *, average_loss: float) -> None
```

**Explanation:** Update the parameters at the end of the epoch for full-batch expectation
maximization, see `MiniBatchTraining.finish_epoch`.

**Parameters:**
- `average_loss`: `float` — The average loss of the epoch.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.batches_since_update`
- Key calls: `self.update_parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.finish_epoch) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.finish_epoch`
