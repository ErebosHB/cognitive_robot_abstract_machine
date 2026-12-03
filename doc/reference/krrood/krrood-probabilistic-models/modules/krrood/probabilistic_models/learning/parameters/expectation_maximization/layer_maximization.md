[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py) (382 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 8 classes, 0 top-level functions, 19 total functions/methods (18 active, 0 test-only, 1 unreferenced)

## Overview

Defines sufficient-statistic containers (`SufficientStatistics`, `EdgeCounts`, `GaussianStatistics`, `StateCounts`) and per-layer closed-form M-step rules (`LayerMaximization`, `SumLayerMaximization`, `GaussianLayerMaximization`, `DiscreteLayerMaximization`). Translates autodiff parameter gradients and node counts into damped, regularized parameter updates.

> **Module docstring:** The rules by which tensorized expectation maximization learns the parameters of every
type of layer: the sufficient statistics a batch gives a layer, read off the gradient of
the total log-likelihood, and the maximization step that updates the layer from them.

## Contents

- **Classes:** [`SufficientStatistics`](#class-sufficientstatistics) (3 methods), [`EdgeCounts`](#class-edgecounts) (2 methods), [`GaussianStatistics`](#class-gaussianstatistics) (2 methods), [`StateCounts`](#class-statecounts) (2 methods), [`LayerMaximization`](#class-layermaximization) (3 methods), [`SumLayerMaximization`](#class-sumlayermaximization) (2 methods), [`GaussianLayerMaximization`](#class-gaussianlayermaximization) (2 methods), [`DiscreteLayerMaximization`](#class-discretelayermaximization) (3 methods)

## Classes

### Class `SufficientStatistics`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L58-L89`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L58-L89) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 0 test

What the maximization step of a layer needs to know about the rows of the batches
since the last update, accumulated by adding the statistics of every batch.

#### `SufficientStatistics.arrays`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L66-L71`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L66-L71) (6 LOC)

```python
@property
@abstractmethod
def arrays(self) -> list[BackendArray]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[BackendArray]` — Every array of the statistics, in the order `from_arrays` takes them.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.EdgeCounts.arrays`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.GaussianStatistics.arrays`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.StateCounts.arrays`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:88 (SufficientStatistics.added)`

#### `SufficientStatistics.from_arrays`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L75-L80`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L75-L80) (6 LOC)

```python
@classmethod
@abstractmethod
def from_arrays(cls, *, arrays: list[BackendArray]) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `arrays`: `list[BackendArray]` — Arrays in the order and with the shapes of `arrays`.

**Returns:** `Self` — The statistics made of these arrays.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.EdgeCounts.from_arrays`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.GaussianStatistics.from_arrays`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.StateCounts.from_arrays`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:87 (SufficientStatistics.added)`

#### `SufficientStatistics.added`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L82-L89`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L82-L89) (8 LOC)

```python
def added(self, *, other: Self) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — Statistics of the same layer on other rows.

**Returns:** `Self` — The statistics of the rows of both.

**Implementation Details:**
- Key calls: `self.from_arrays`, `zip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:118 (JaxExpectationMaximization.step)`

### Class `EdgeCounts`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L93-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L93-L110) | **Bases:** `SufficientStatistics` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The expected number of rows that pass through every edge of a sum layer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `counts` | `BackendArray` | *(required)* | The expected count of every edge, laid out as the edges of the layer store values. |

#### `EdgeCounts.arrays`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L104-L105`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L104-L105) (2 LOC)

```python
@property
def arrays(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.counts]`.

**Returns:** `list[BackendArray]` — Every array of the statistics, in the order `from_arrays` takes them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SufficientStatistics.arrays`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:88 (SufficientStatistics.added)`

#### `EdgeCounts.from_arrays`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L108-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L108-L110) (3 LOC)

```python
@classmethod
def from_arrays(cls, *, arrays: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arrays`: `list[BackendArray]` — Arrays in the order and with the shapes of `arrays`.

**Returns:** `Self` — The statistics made of these arrays.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SufficientStatistics.from_arrays`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:138 (DiscretizedPartTables.group_of_each_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:86 (JaxExpectationMaximization.register_as_pytree)`

### Class `GaussianStatistics`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L114-L148`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L114-L148) | **Bases:** `SufficientStatistics` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The expected number of rows of every Gaussian of a layer, and their first two
moments about the location the statistics were computed with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `counts` | `NodeValues` | *(required)* | The node count of every node. |
| `centered_sums` | `NodeValues` | *(required)* | The sum of the deviations of the rows from the location, each weighted by the node's share of it, for every node. |
| `centered_squared_sums` | `NodeValues` | *(required)* | The weighted sum of the squared deviations of the rows from the location, for every node. |

#### `GaussianStatistics.arrays`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L138-L139`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L138-L139) (2 LOC)

```python
@property
def arrays(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.counts, self.centered_sums, self.centered_squared_sums]`.

**Returns:** `list[BackendArray]` — Every array of the statistics, in the order `from_arrays` takes them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SufficientStatistics.arrays`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:88 (SufficientStatistics.added)`

#### `GaussianStatistics.from_arrays`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L142-L148`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L142-L148) (7 LOC)

```python
@classmethod
def from_arrays(cls, *, arrays: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arrays`: `list[BackendArray]` — Arrays in the order and with the shapes of `arrays`.

**Returns:** `Self` — The statistics made of these arrays.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SufficientStatistics.from_arrays`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:138 (DiscretizedPartTables.group_of_each_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:86 (JaxExpectationMaximization.register_as_pytree)`

### Class `StateCounts`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L152-L170`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L152-L170) | **Bases:** `SufficientStatistics` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The expected number of rows with every state that every node of a probability table
explains.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `counts` | `NodeStateValues` | *(required)* | The expected count of every state for every node. |

#### `StateCounts.arrays`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L164-L165`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L164-L165) (2 LOC)

```python
@property
def arrays(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.counts]`.

**Returns:** `list[BackendArray]` — Every array of the statistics, in the order `from_arrays` takes them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SufficientStatistics.arrays`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:88 (SufficientStatistics.added)`

#### `StateCounts.from_arrays`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L168-L170`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L168-L170) (3 LOC)

```python
@classmethod
def from_arrays(cls, *, arrays: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arrays`: `list[BackendArray]` — Arrays in the order and with the shapes of `arrays`.

**Returns:** `Self` — The statistics made of these arrays.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SufficientStatistics.from_arrays`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/relational_checks.py:138 (DiscretizedPartTables.group_of_each_part)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:86 (JaxExpectationMaximization.register_as_pytree)`

### Class `LayerMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L177-L240`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L177-L240) | **Bases:** `Generic[LearnedLayerType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

How expectation maximization learns the parameters of one layer.

The node count of a node is the derivative of the total log-likelihood of a batch by
the log-value of the node, the expected number of rows the node explains.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `LearnedLayerType` | *(required)* | The layer whose parameters are learned. |

#### `LayerMaximization.from_layer`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L191-L209`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L191-L209) (19 LOC)

```python
@classmethod
def from_layer(cls, *, layer: Layer) -> LayerMaximization
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — A layer with parameters.

**Returns:** `LayerMaximization` — The rule of the closest type of the layer that a rule is declared for.

**Implementation Details:**
- Key calls: `UnsupportedLayerError`, `type`, `rule.get_type_of_generic_parameter`, `rule`, `recursive_subclasses`, `inspect.isabstract`
- Raises: `UnsupportedLayerError` (If no rule is declared for any type of the layer.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:110 (TensorizedExpectationMaximization.__post_init__)`

#### `LayerMaximization.expected_statistics`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L212-L222`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L212-L222) (11 LOC)

```python
@abstractmethod
def expected_statistics(self, *, parameter_gradients: list[BackendArray], node_counts: NodeValues) -> SufficientStatistics
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `parameter_gradients`: `list[BackendArray]` — The derivative of the total log-likelihood of a batch by every parameter array, in the order of the layer's parameters.
- `node_counts`: `NodeValues` — The node count of every node of the layer on the batch.

**Returns:** `SufficientStatistics` — The sufficient statistics of the batch, zero for zero gradients and counts.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SumLayerMaximization.expected_statistics`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.GaussianLayerMaximization.expected_statistics`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.DiscreteLayerMaximization.expected_statistics`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:206 (TensorizedExpectationMaximization.statistics_from_gradients)`

#### `LayerMaximization.maximized_parameters`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L225-L240`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L225-L240) (16 LOC)

```python
@abstractmethod
def maximized_parameters(self, *, statistics: SufficientStatistics, regularization: MaximizationRegularization, step_size: float) -> list[BackendArray]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `statistics`: `SufficientStatistics` — The sufficient statistics accumulated since the last update, computed with the layer's parameters.
- `regularization`: `MaximizationRegularization` — How the learned weights and variances stay positive.
- `step_size`: `float` — The share of the way from the parameters to those that maximize the expected log-likelihood, one for a full update.

**Returns:** `list[BackendArray]` — The updated parameter arrays; nodes no row reached keep theirs.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.SumLayerMaximization.maximized_parameters`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.GaussianLayerMaximization.maximized_parameters`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.DiscreteLayerMaximization.maximized_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:233 (TensorizedExpectationMaximization.maximized_circuit_parameters)`

### Class `SumLayerMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L244-L285`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L244-L285) | **Bases:** `LayerMaximization[SumLayer]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Expectation maximization of the weights of a sum layer.

#### `SumLayerMaximization.expected_statistics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L249-L257`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L249-L257) (9 LOC)

```python
def expected_statistics(self, *, parameter_gradients: list[BackendArray], node_counts: NodeValues) -> EdgeCounts
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameter_gradients`: `list[BackendArray]` — The derivative of the total log-likelihood of a batch by every parameter array, in the order of the layer's parameters.
- `node_counts`: `NodeValues` — The node count of every node of the layer on the batch.

**Returns:** `EdgeCounts` — The sufficient statistics of the batch, zero for zero gradients and counts.

**Implementation Details:**
- Key calls: `EdgeCounts`, `self.layer.edges.values_of_rows`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.LayerMaximization.expected_statistics`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:206 (TensorizedExpectationMaximization.statistics_from_gradients)`

#### `SumLayerMaximization.maximized_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L259-L285`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L259-L285) (27 LOC)

```python
def maximized_parameters(self, *, statistics: EdgeCounts, regularization: MaximizationRegularization, step_size: float) -> list[BackendArray]
```

**Explanation:** Computes the damped, smoothed M-step update for a tensorized `SumLayer`'s edge log-weights from `statistics: EdgeCounts`. It adds `regularization.smoothing` strictly on finite edges, normalizes counts per row via `edges.reduce_by_row(SUM)`, blends old normalized weights with new proportions using `step_size`, clips proportions at `minimum_mixture_proportion` before taking logs (leaving non-edges at `-inf`), and returns the re-normalized log-weight tensor.

**Parameters:**
- `statistics`: `EdgeCounts` — The sufficient statistics accumulated since the last update, computed with the layer's parameters.
- `regularization`: `MaximizationRegularization` — How the learned weights and variances stay positive.
- `step_size`: `float` — The share of the way from the parameters to those that maximize the expected log-likelihood, one for a full update.

**Returns:** `list[BackendArray]` — The updated parameter arrays; nodes no row reached keep theirs.

**Implementation Details:**
- Key calls: `layer.copy_with_parameters`, `namespace.where`, `namespace.log`, `namespace.clip`, `layer.edges.values_of_rows`, `layer.edges.reduce_by_row`, `namespace.isfinite`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.LayerMaximization.maximized_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:233 (TensorizedExpectationMaximization.maximized_circuit_parameters)`

### Class `GaussianLayerMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L289-L333`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L289-L333) | **Bases:** `LayerMaximization[GaussianLayer]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Expectation maximization of the locations and scales of a Gaussian layer.

#### `GaussianLayerMaximization.expected_statistics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L294-L303`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L294-L303) (10 LOC)

```python
def expected_statistics(self, *, parameter_gradients: list[BackendArray], node_counts: NodeValues) -> GaussianStatistics
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameter_gradients`: `list[BackendArray]` — The derivative of the total log-likelihood of a batch by every parameter array, in the order of the layer's parameters.
- `node_counts`: `NodeValues` — The node count of every node of the layer on the batch.

**Returns:** `GaussianStatistics` — The sufficient statistics of the batch, zero for zero gradients and counts.

**Implementation Details:**
- Key calls: `GaussianStatistics`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.LayerMaximization.expected_statistics`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:206 (TensorizedExpectationMaximization.statistics_from_gradients)`

#### `GaussianLayerMaximization.maximized_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L305-L333`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L305-L333) (29 LOC)

```python
def maximized_parameters(self, *, statistics: GaussianStatistics, regularization: MaximizationRegularization, step_size: float) -> list[BackendArray]
```

**Explanation:** Computes the damped, variance-floored M-step update for a tensorized `GaussianLayer`'s `[location, log_scale]` arrays from `statistics: GaussianStatistics`. For nodes with `counts > 0`, it computes the mean shift `centered_sums / counts`, clamps empirical variance at `regularization.minimum_gaussian_variance`, computes the exact mixture-blended variance `(1 - step_size) * scale^2 + step_size * var + step_size * (1 - step_size) * shift^2`, and preserves unreached nodes' parameters unchanged.

**Parameters:**
- `statistics`: `GaussianStatistics` — The sufficient statistics accumulated since the last update, computed with the layer's parameters.
- `regularization`: `MaximizationRegularization` — How the learned weights and variances stay positive.
- `step_size`: `float` — The share of the way from the parameters to those that maximize the expected log-likelihood, one for a full update.

**Returns:** `list[BackendArray]` — The updated parameter arrays; nodes no row reached keep theirs.

**Implementation Details:**
- Key calls: `namespace.where`, `namespace.log`, `namespace.clip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.LayerMaximization.maximized_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:233 (TensorizedExpectationMaximization.maximized_circuit_parameters)`

### Class `DiscreteLayerMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L337-L382`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L337-L382) | **Bases:** `LayerMaximization[DiscreteLayer]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Expectation maximization of the probabilities of a discrete layer whose table is a
`DenseProbabilityTable`.

#### `DiscreteLayerMaximization.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L343-L348`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L343-L348) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `UnsupportedLayerError`, `type`
- Raises: `UnsupportedLayerError` (If the table of the layer is not dense.)

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DiscreteLayerMaximization.expected_statistics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L350-L359`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L350-L359) (10 LOC)

```python
def expected_statistics(self, *, parameter_gradients: list[BackendArray], node_counts: NodeValues) -> StateCounts
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameter_gradients`: `list[BackendArray]` — The derivative of the total log-likelihood of a batch by every parameter array, in the order of the layer's parameters.
- `node_counts`: `NodeValues` — The node count of every node of the layer on the batch.

**Returns:** `StateCounts` — The sufficient statistics of the batch, zero for zero gradients and counts.

**Implementation Details:**
- Key calls: `StateCounts`, `table.namespace.expand_dims`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.LayerMaximization.expected_statistics`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:206 (TensorizedExpectationMaximization.statistics_from_gradients)`

#### `DiscreteLayerMaximization.maximized_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:L361-L382`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py#L361-L382) (22 LOC)

```python
def maximized_parameters(self, *, statistics: StateCounts, regularization: MaximizationRegularization, step_size: float) -> list[BackendArray]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statistics`: `StateCounts` — The sufficient statistics accumulated since the last update, computed with the layer's parameters.
- `regularization`: `MaximizationRegularization` — How the learned weights and variances stay positive.
- `step_size`: `float` — The share of the way from the parameters to those that maximize the expected log-likelihood, one for a full update.

**Returns:** `list[BackendArray]` — The updated parameter arrays; nodes no row reached keep theirs.

**Implementation Details:**
- Key calls: `namespace.where`, `namespace.log`, `namespace.sum`, `namespace.clip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.layer_maximization.LayerMaximization.maximized_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:233 (TensorizedExpectationMaximization.maximized_circuit_parameters)`
