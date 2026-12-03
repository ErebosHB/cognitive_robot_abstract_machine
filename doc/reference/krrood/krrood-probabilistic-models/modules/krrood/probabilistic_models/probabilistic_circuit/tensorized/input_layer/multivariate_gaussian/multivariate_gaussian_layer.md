[Master Index](../../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py) (270 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 15 total functions/methods (14 active, 0 test-only, 1 unreferenced)

## Overview

Implements `MultivariateGaussianLayer` (`AbstractMultivariateGaussianLayer`) for unconstrained multi-variable Gaussian leaves. Evaluates batched Cholesky log-densities, SciPy multivariate CDFs, hyperrectangle probabilities, exact mean-point MPE modes, marginal univariate moments via `GaussianLayer`, Cholesky ancestral sampling, closed-form partial conditioning, marginalization, and truncation into `TruncatedMultivariateGaussianLayer`.

> **Module docstring:** Input layers whose nodes are each a multivariate Gaussian over several continuous
variables.

## Contents

- **Classes:** [`MultivariateGaussianLayer`](#class-multivariategaussianlayer) (15 methods)

## Classes

### Class `MultivariateGaussianLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L66-L270`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L66-L270) | **Bases:** `AbstractMultivariateGaussianLayer` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 2 prod, 6 test

A layer of Gaussians over several continuous variables at once.

#### `MultivariateGaussianLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L71-L74`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L71-L74) (4 LOC)

```python
def node_distribution(self, *, index: int, variables: SortedSet) -> MultivariateGaussianDistribution
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The index of a node.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `MultivariateGaussianDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `self.untruncated_distribution`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.node_distribution`

#### `MultivariateGaussianLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L77-L92`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L77-L92) (16 LOC)

```python
@classmethod
def from_distributions(cls, *, variables: SortedSet, distributions: list[MultivariateGaussianDistribution]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `distributions`: `list[MultivariateGaussianDistribution]` — Gaussians over the same variables, in any order.

**Returns:** `Self` — The layer with one node per distribution.

**Implementation Details:**
- Key calls: `cls`, `MultivariateGaussianArray.from_distributions`, `cls.scope_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:238 (LeavesToInputLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:308 (MultivariateLeavesToLayerConverter.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:401 (multivariate_gaussian_layer_with_variance_of_x)`

#### `MultivariateGaussianLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L94-L99`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L94-L99) (6 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — A layer that only holds the selected nodes.

**Implementation Details:**
- Key calls: `self.__class__`, `self.scope.copy`, `self.covariance.select`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.select_nodes`

#### `MultivariateGaussianLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L102-L109`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L102-L109) (8 LOC)

```python
@classmethod
def concatenate(cls, *, layers: list[Self]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`):** Join layers of this type over the same variables into one layer, the nodes of
`layers[k]` as one contiguous block.

Only layers that were truncated from the same layer are concatenated, which is
why the parameters that all nodes share may be taken from the first one.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `layers`: `list[Self]` — The layers to join.

**Returns:** `Self` — The joined layer.

**Implementation Details:**
- Key calls: `cls`, `layers[0].scope.copy`, `np.concatenate`, `CovarianceArray.concatenate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`

#### `MultivariateGaussianLayer.log_likelihood_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L114-L117`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L114-L117) (4 LOC)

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
- Key calls: `self.untruncated_gaussians.log_density`, `self.values_of_scope`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:936 (test_json_round_trip)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:192 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`

#### `MultivariateGaussianLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L120-L134`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L120-L134) (15 LOC)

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
- Key calls: `np.stack`, `np.atleast_1d`, `multivariate_normal(self.mean[node], self.covariance.matrices[node]).cdf`, `multivariate_normal`, `range`, `self.values_of_scope`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`

#### `MultivariateGaussianLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L137-L152`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L137-L152) (16 LOC)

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
- Key calls: `sum`, `self.untruncated_gaussians.probability_of_hyperrectangles`, `hyperrectangle.broadcast_to`, `self.hyperrectangles_of`, `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`

#### `MultivariateGaussianLayer.log_mode_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L155-L172`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L155-L172) (18 LOC)

```python
@memoized
def log_mode_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> tuple[list[Event], NodeValues]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`):** Calculate the mode of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `tuple[list[Event], NodeValues]` — One event per node and the log-likelihoods of the modes.

**Implementation Details:**
- Key calls: `math.log`, `np.linalg.slogdet`, `SimpleEvent.from_data({variable: singleton(float(value)) for variable, value in zip(scope_variables, mean)}).as_composit`, `SimpleEvent.from_data`, `singleton`, `float`, `zip`, `self.scope_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:343 (ProductLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:548 (SumLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1287 (test_the_mode_of_a_product_fills_in_the_variables_of_the_other_factors)`

#### `MultivariateGaussianLayer.moment_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L175-L196`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L175-L196) (22 LOC)

```python
@memoized
def moment_of_nodes(self, query: MomentQuery, variables: SortedSet, cache: QueryCache | None=None) -> NodeVariableValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`):** Calculate the moment of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `query`: `MomentQuery` — The order and center of the moment.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeVariableValues` — The moments with shape (#nodes, #variables of the circuit).

**Implementation Details:**
- Key calls: `enumerate`, `GaussianLayer`, `np.full`, `np.log`, `marginal.moment_of_nodes_own`, `int`, `float`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:373 (ProductLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:587 (SumLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:276 (UnivariateInputLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:163 (test_moments_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:225 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:222 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:451 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:450 (test_moment_of_nodes_on_every_backend)`

#### `MultivariateGaussianLayer.samples_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L198-L203`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L198-L203) (6 LOC)

```python
def samples_of_nodes(self, nodes: NodeIndices) -> SampleScopeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.

**Returns:** `SampleScopeValues` — One sample per entry of `nodes`.

**Implementation Details:**
- Key calls: `np.einsum`, `np.linalg.cholesky`, `np.random.standard_normal`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.samples_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.samples_of_nodes`

#### `MultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L207-L212`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L207-L212) (6 LOC)

```python
def type_of_layer_truncated_to_hyperrectangle(self, hyperrectangle: HyperrectangleArray) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `hyperrectangle`: `HyperrectangleArray` — A single hyperrectangle.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_hyperrectangle` returns for it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:220 (MultivariateGaussianLayer.log_truncated_of_hyperrectangle)`

#### `MultivariateGaussianLayer.log_truncated_of_hyperrectangle`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L214-L241`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L214-L241) (28 LOC)

```python
def log_truncated_of_hyperrectangle(self, hyperrectangle: HyperrectangleArray) -> LayerWithLogProbabilities
```

**Explanation:** Truncates all nodes of a `MultivariateGaussianLayer` to a single `HyperrectangleArray`. Returns a deep copy with zero log-probabilities when `hyperrectangle.is_whole_space`; otherwise broadcasts the box across nodes, computes `log_probabilities` via `untruncated_gaussians.log_probability_of_hyperrectangles`, and constructs a `TruncatedMultivariateGaussianLayer` caching `log_normalizing_constant`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangle`):** Truncate every node to the same hyperrectangle.

**Parameters:**
- `hyperrectangle`: `HyperrectangleArray` — A single hyperrectangle.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probability of the hyperrectangle under every node.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `TruncatedMultivariateGaussianLayer`, `self.scope.copy`, `self.mean.copy`, `self.covariance.copy`, `log_probabilities.copy`, `self.untruncated_gaussians.log_probability_of_hyperrectangles`, `hyperrectangle.broadcast_to`, `self.type_of_layer_truncated_to_hyperrectangle`, `copy.deepcopy` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangle) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangle`

#### `MultivariateGaussianLayer.log_conditional_of_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L243-L253`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L243-L253) (11 LOC)

```python
def log_conditional_of_values(self, fixed: NodeIndices, free: NodeIndices, values: ScopeValues) -> LayerWithLogProbabilities
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `fixed`: `NodeIndices` — The positions in the scope of the variables held at a value.
- `free`: `NodeIndices` — The positions in the scope of the other variables, possibly none.
- `values`: `ScopeValues` — What the fixed variables are held at.

**Returns:** `LayerWithLogProbabilities` — The layer over the free variables conditioned on the values, which is meaningless without free variables, and the log-likelihood of the values under every node.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `self.over`, `gaussians.conditional`, `len`, `copy.deepcopy`, `gaussians.marginal(fixed).log_density`, `gaussians.marginal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_conditional_of_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_conditional_of_values`

#### `MultivariateGaussianLayer.marginal_over`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L255-L256`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L255-L256) (2 LOC)

```python
def marginal_over(self, positions: NodeIndices) -> Layer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `positions`: `NodeIndices` — Some, but not all, positions in the scope, ascending.

**Returns:** `Layer` — The marginal of every node over those variables.

**Implementation Details:**
- Key calls: `self.over`, `self.untruncated_gaussians.marginal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.marginal_over) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.marginal_over`

#### `MultivariateGaussianLayer.over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:L258-L270`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py#L258-L270) (13 LOC)

```python
def over(self, positions: NodeIndices, gaussians: MultivariateGaussianArray) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `positions`: `NodeIndices` — Positions in the scope of this layer, ascending.
- `gaussians`: `MultivariateGaussianArray` — One Gaussian per node over the variables at those positions.

**Returns:** `Self` — The layer of those Gaussians.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:251 (MultivariateGaussianLayer.log_conditional_of_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:256 (MultivariateGaussianLayer.marginal_over)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:77 (test_over_keeps_the_variables_in_the_given_order)`
