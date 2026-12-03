[Master Index](../../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py) (444 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 21 total functions/methods (20 active, 0 test-only, 1 unreferenced)

## Overview

Implements `TruncatedMultivariateGaussianLayer` (`AbstractMultivariateGaussianLayer`) for multivariate Gaussians confined to per-node `HyperrectangleArray` boxes with cached `log_normalizing_constant`. Evaluates masked truncated log-densities, truncated CDFs/box probabilities, per-node MPE modes and numerical moments, vectorized parallel Gibbs sampling (`samples_of_nodes`), box-intersection truncation, slice conditioning, and explicitly raises `NoClosedFormError` on partial marginalization.

> **Module docstring:** Input layers whose nodes are each a Gaussian over several continuous variables, confined
to a hyperrectangle.

## Contents

- **Classes:** [`TruncatedMultivariateGaussianLayer`](#class-truncatedmultivariategaussianlayer) (21 methods)

## Classes

### Class `TruncatedMultivariateGaussianLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L63-L443`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L63-L443) | **Bases:** `AbstractMultivariateGaussianLayer` | **Decorators:** `@dataclasses.dataclass(eq=False, repr=False)` | **Class references:** 5 prod, 5 test

A layer of Gaussians over several continuous variables, each confined to a
hyperrectangle.

This is the layer that truncating a `MultivariateGaussianLayer` to a
hyperrectangle produces.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hyperrectangles` | `HyperrectangleArray` | *(required)* | The hyperrectangle that every node is confined to. |
| `log_normalizing_constant` | `NodeValues` | *(required)* | The log-probability of the hyperrectangle of every node under its untruncated Gaussian. |
| `burn_in_period_length` | `int` | `100` | How many times each chain of the sampler draws every variable before its last state becomes a sample. |
| `moment_integration` | `MomentIntegration` | `dataclasses.field(default_factory=MomentIntegration)` | How the moments of every node are integrated numerically. |

#### `TruncatedMultivariateGaussianLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L97-L101`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L97-L101) (5 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `super().number_of_own_parameters + 2 * self.number_of_nodes * self.number_of_scope_variables`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.number_of_own_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`

#### `TruncatedMultivariateGaussianLayer.validate_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L103-L113`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L103-L113) (11 LOC)

```python
def validate_own(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`):** Check the shapes of the parameters stored in this layer alone.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ShapeMismatchError`, `super().validate_own`, `super`
- Raises: `ShapeMismatchError` (If a shape is inconsistent.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.validate_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`

#### `TruncatedMultivariateGaussianLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L115-L125`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L115-L125) (11 LOC)

```python
def node_distribution(self, *, index: int, variables: SortedSet) -> TruncatedMultivariateGaussianDistribution
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The index of a node.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `TruncatedMultivariateGaussianDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `TruncatedMultivariateGaussianDistribution`, `self.untruncated_distribution`, `self.hyperrectangles.simple_event_of`, `self.scope_variables`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.node_distribution`

#### `TruncatedMultivariateGaussianLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L128-L163`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L128-L163) (36 LOC)

```python
@classmethod
def from_distributions(cls, *, variables: SortedSet, distributions: list[TruncatedMultivariateGaussianDistribution]) -> Self
```

**Explanation:** Constructs a `TruncatedMultivariateGaussianLayer` from a list of `TruncatedMultivariateGaussianDistribution` instances aligned to `variables`. Determines sorted `scope`, packs untruncated means/covariances via `MultivariateGaussianArray.from_distributions`, stacks box intervals into a `HyperrectangleArray`, stores `np.log(normalizing_constant)`, and copies Gibbs `burn_in_period_length` and `moment_integration` settings from the first distribution.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `distributions`: `list[TruncatedMultivariateGaussianDistribution]` — Truncated Gaussians over the same variables, in any order.

**Returns:** `Self` — The layer with one node per distribution.

**Implementation Details:**
- Key calls: `cls`, `np.log`, `HyperrectangleArray.stack`, `HyperrectangleArray.of_simple_intervals`, `distribution.interval_of`, `MultivariateGaussianArray.from_distributions`, `cls.scope_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:238 (LeavesToInputLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:308 (MultivariateLeavesToLayerConverter.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:415 (truncated_multivariate_gaussian_layer_over)`

#### `TruncatedMultivariateGaussianLayer.with_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L165-L177`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L165-L177) (13 LOC)

```python
def with_nodes(self, indices: NodeSelection) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `NodeSelection` — A mask or index array over the nodes.

**Returns:** `Self` — A layer of only those nodes.

**Implementation Details:**
- Key calls: `dataclasses.replace`, `self.scope.copy`, `self.covariance.select`, `self.hyperrectangles.select`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:180 (TruncatedMultivariateGaussianLayer.select_nodes)`

#### `TruncatedMultivariateGaussianLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L179-L180`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L179-L180) (2 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — A layer that only holds the selected nodes.

**Implementation Details:**
- Key calls: `self.with_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.select_nodes`

#### `TruncatedMultivariateGaussianLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L183-L197`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L183-L197) (15 LOC)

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
- Key calls: `dataclasses.replace`, `layers[0].scope.copy`, `np.concatenate`, `CovarianceArray.concatenate`, `HyperrectangleArray.concatenate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`

#### `TruncatedMultivariateGaussianLayer.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L199-L215`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L199-L215) (17 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Like `AbstractMultivariateGaussianLayer.has_equal_parameters`, comparing
the boxes of the nodes too.

**Parameters:**
- `other`: `Self` — A layer that `concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same parameters.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().has_equal_parameters`, `super`, `np.array_equal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.has_equal_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:473 (TestEqualParametersOfEveryLeafLayerType.test_a_layer_has_the_parameters_of_its_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:482 (TestEqualParametersOfEveryLeafLayerType.test_a_changed_parameter_is_unequal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:493 (TestStackingCopiesOfLeafLayers.test_tables_of_different_types_are_unequal)`

#### `TruncatedMultivariateGaussianLayer.log_likelihood_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L220-L229`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L220-L229) (10 LOC)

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
- Key calls: `np.where`, `self.hyperrectangles.contains`, `self.untruncated_gaussians.log_density`, `self.values_of_scope`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:936 (test_json_round_trip)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:192 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`

#### `TruncatedMultivariateGaussianLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L232-L250`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L232-L250) (19 LOC)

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
- Key calls: `np.clip`, `np.exp`, `range`, `np.any`, `np.where`, `np.atleast_1d`, `multivariate_normal(self.mean[node], self.covariance.matrices[node]).cdf`, `multivariate_normal`, `np.minimum`, `np.zeros` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`

#### `TruncatedMultivariateGaussianLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L253-L269`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L253-L269) (17 LOC)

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
- Key calls: `np.exp`, `sum`, `self.untruncated_gaussians.probability_of_hyperrectangles`, `self.hyperrectangles.intersection_with`, `self.hyperrectangles_of`, `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`

#### `TruncatedMultivariateGaussianLayer.log_mode_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L272-L281`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L272-L281) (10 LOC)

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
- Key calls: `np.array`, `distribution.log_mode`, `self.node_distributions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:343 (ProductLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:548 (SumLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1287 (test_the_mode_of_a_product_fills_in_the_variables_of_the_other_factors)`

#### `TruncatedMultivariateGaussianLayer.moment_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L284-L302`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L284-L302) (19 LOC)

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
- Key calls: `enumerate`, `self.node_distributions`, `distribution.moment`, `float`, `int`, `len`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:373 (ProductLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:587 (SumLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:276 (UnivariateInputLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:163 (test_moments_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:225 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:222 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:451 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:450 (test_moment_of_nodes_on_every_backend)`

#### `TruncatedMultivariateGaussianLayer.samples_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L304-L337`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L304-L337) (34 LOC)

```python
def samples_of_nodes(self, nodes: NodeIndices) -> SampleScopeValues
```

**Explanation:** Draws approximate samples for every requested node index in `nodes` simultaneously via vectorized parallel Gibbs sampling. Computes precision matrices `inv(covariance)`, initializes every chain at `np.clip(mean, lower, upper)`, and runs `burn_in_period_length` coordinate sweeps updating each variable from its univariate conditional truncated normal (`scipy.stats.truncnorm.rvs`) given all other variables.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.

**Returns:** `SampleScopeValues` — One sample per entry of `nodes`.

**Implementation Details:**
- Key calls: `range`, `np.einsum`, `truncnorm.rvs`, `len`, `np.clip`, `np.sqrt`, `np.diagonal`, `np.linalg.inv`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.samples_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.samples_of_nodes`

#### `TruncatedMultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L341-L344`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L341-L344) (4 LOC)

```python
def type_of_layer_truncated_to_hyperrectangle(self, hyperrectangle: HyperrectangleArray) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `hyperrectangle`: `HyperrectangleArray` — A single hyperrectangle.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_hyperrectangle` returns for it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.type_of_layer_truncated_to_hyperrectangle`

#### `TruncatedMultivariateGaussianLayer.log_truncated_of_hyperrectangle`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L346-L381`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L346-L381) (36 LOC)

```python
def log_truncated_of_hyperrectangle(self, hyperrectangle: HyperrectangleArray) -> LayerWithLogProbabilities
```

**Explanation:** Truncates a `TruncatedMultivariateGaussianLayer` further to `hyperrectangle` by intersecting per-node boxes via `self.hyperrectangles.intersection_with(hyperrectangle)` and recomputing untruncated log-probabilities of the intersected boxes. Keeps original box parameters on impossible (`-inf`) nodes so later pruning removes them, and returns the updated layer paired with relative log-probabilities `new_log_Z - old_log_Z`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangle`):** Truncate every node to the same hyperrectangle.

**Parameters:**
- `hyperrectangle`: `HyperrectangleArray` — A single hyperrectangle.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probability of the hyperrectangle under every node.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `dataclasses.replace`, `self.scope.copy`, `self.mean.copy`, `self.covariance.copy`, `HyperrectangleArray`, `np.where`, `np.isfinite`, `self.untruncated_gaussians.log_probability_of_hyperrectangles`, `self.hyperrectangles.intersection_with`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangle) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangle`

#### `TruncatedMultivariateGaussianLayer.log_conditional_of_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L383-L418`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L383-L418) (36 LOC)

```python
def log_conditional_of_values(self, fixed: NodeIndices, free: NodeIndices, values: ScopeValues) -> LayerWithLogProbabilities
```

**Explanation:** Conditions a `TruncatedMultivariateGaussianLayer` on fixed coordinate `values` at positions `fixed`. Verifies containment inside the fixed slice of `self.hyperrectangles` (`inside`) and evaluates untruncated marginal `log_density`; if no `free` variables remain, returns `log_density - log_normalizing_constant` where inside (else `-inf`); otherwise computes conditional Gaussians over `free`, integrates them over the free box slices (`log_probability_of_slice`), and returns the sliced `TruncatedMultivariateGaussianLayer` with evidence `log_density + log_probability_of_slice - log_normalizing_constant`.

**Parameters:**
- `fixed`: `NodeIndices` — The positions in the scope of the variables held at a value.
- `free`: `NodeIndices` — The positions in the scope of the other variables, possibly none.
- `values`: `ScopeValues` — What the fixed variables are held at.

**Returns:** `LayerWithLogProbabilities` — The layer over the free variables conditioned on the values, which is meaningless without free variables, and the log-likelihood of the values under every node.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `np.where`, `dataclasses.replace`, `np.isfinite`, `conditionals.log_probability_of_hyperrectangles`, `self.hyperrectangles.over`, `gaussians.conditional`, `len`, `copy.deepcopy`, `gaussians.marginal(fixed).log_density` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_conditional_of_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_conditional_of_values`

#### `TruncatedMultivariateGaussianLayer.marginal_over`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L420-L423`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L420-L423) (4 LOC)

```python
def marginal_over(self, positions: NodeIndices) -> Layer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `positions`: `NodeIndices` — Some, but not all, positions in the scope, ascending.

**Returns:** `Layer` — The marginal of every node over those variables.

**Implementation Details:**
- Key calls: `NoClosedFormError`, `type`
- Raises: `NoClosedFormError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.marginal_over) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.marginal_over`

#### `TruncatedMultivariateGaussianLayer.reorder_scope`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L425-L427`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L425-L427) (3 LOC)

```python
def reorder_scope(self, order: NodeIndices)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.reorder_scope`):** Lay the parameters out in a new order of the variables, in place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `order`: `NodeIndices` — The old position of every variable, in the new order.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.hyperrectangles`
- Key calls: `self.hyperrectangles.over`, `super().reorder_scope`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.reorder_scope) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.reorder_scope`

#### `TruncatedMultivariateGaussianLayer.apply_translation_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L429-L435`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L429-L435) (7 LOC)

```python
def apply_translation_own(self, *, translation: VariableValues) -> None
```

**Explanation:** Like `AbstractMultivariateGaussianLayer.apply_translation_own`, moving the
boxes too.

**Parameters:**
- `translation`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.hyperrectangles`
- Key calls: `self.hyperrectangles.translated`, `super().apply_translation_own`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.apply_translation_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own`

#### `TruncatedMultivariateGaussianLayer.apply_scaling_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:L437-L443`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py#L437-L443) (7 LOC)

```python
def apply_scaling_own(self, *, scaling: VariableValues) -> None
```

**Explanation:** Like `AbstractMultivariateGaussianLayer.apply_scaling_own`, scaling the
boxes too.

**Parameters:**
- `scaling`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.hyperrectangles`
- Key calls: `self.hyperrectangles.scaled`, `super().apply_scaling_own`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.apply_scaling_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.apply_scaling_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own`
