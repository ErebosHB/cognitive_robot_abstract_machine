[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.uniform_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py) (124 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements `UniformLayer` (`ContinuousLayerWithConstrainedSupport`) for univariate continuous uniform distributions over per-node intervals. Computes `-log(upper - lower)` log-density inside `included_condition`, clamped linear CDF, exact antiderivative-based arbitrary-order moments, and vectorized `np.random.uniform` sampling.

> **Module docstring:** Input layers whose nodes are each a uniform distribution over an interval of a
continuous variable.

## Contents

- **Classes:** [`UniformLayer`](#class-uniformlayer) (9 methods)

## Classes

### Class `UniformLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L28-L124`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L28-L124) | **Bases:** `ContinuousLayerWithConstrainedSupport` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 4 prod, 22 test

A layer of uniform distributions over one continuous variable.

#### `UniformLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L34-L35`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L34-L35) (2 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `2 * self.number_of_nodes`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`

#### `UniformLayer.log_probability_density_function_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L37-L42`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L37-L42) (6 LOC)

```python
def log_probability_density_function_value(self) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeValues` — The log-density of every node.

**Implementation Details:**
- Key calls: `np.errstate`, `self.namespace.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:49 (UniformLayer.log_likelihood_of_nodes_from_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:83 (UniformLayer.antiderivative_of_moment_at)`

#### `UniformLayer.log_likelihood_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L44-L51`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L44-L51) (8 LOC)

```python
def log_likelihood_of_nodes_from_column(self, values: SampleColumn) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column`):** Calculate the log-likelihood of every node for values of the variables of the
nodes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `values`: `SampleColumn` — The values for every node, shape (#events,), or the value of every node, shape (#events, #nodes).

**Returns:** `SampleNodeValues` — The log-likelihoods with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.namespace.where`, `self.included_condition`, `self.log_probability_density_function_value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1129 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1143 (test_sampling_forward_fills_every_row_from_its_node)`

#### `UniformLayer.cumulative_distribution_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L53-L60`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L53-L60) (8 LOC)

```python
def cumulative_distribution_of_nodes_from_column(self, values: SampleColumn) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column`):** Calculate the cumulative distribution function of every node for values of the
variables of the nodes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `values`: `SampleColumn` — The values for every node, shape (#events,), or the value of every node, shape (#events, #nodes).

**Returns:** `SampleNodeValues` — The values with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.namespace.minimum`, `self.namespace.maximum`, `self.float_column`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column`

#### `UniformLayer.moment_of_nodes_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L62-L71`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L62-L71) (10 LOC)

```python
def moment_of_nodes_own(self, *, order: int, center: float, variable: Variable) -> NodeValues
```

**Explanation:** Like `UnivariateInputLayer.moment_of_nodes_own`, in closed form from the
antiderivative of the moment.

**Parameters:**
- `order`: `int` — The order of the moment.
- `center`: `float` — The center of the moment.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `NodeValues` — The moments with shape (#nodes,).

**Implementation Details:**
- Key calls: `self.antiderivative_of_moment_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.moment_of_nodes_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:191 (MultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1047 (test_uniform_moment_is_the_difference_of_the_antiderivative)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1124 (test_samples_of_every_node_have_the_mean_of_the_node)`

#### `UniformLayer.antiderivative_of_moment_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L73-L84`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L73-L84) (12 LOC)

```python
def antiderivative_of_moment_at(self, bound: NodeValues, order: int, center: float) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bound`: `NodeValues` — One value per node.
- `order`: `int` — The order of the moment.
- `center`: `float` — The center of the moment.

**Returns:** `NodeValues` — The antiderivative of `density * (value - center) ** order` of every node at its bound.

**Implementation Details:**
- Key calls: `self.namespace.exp`, `self.log_probability_density_function_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:71 (UniformLayer.moment_of_nodes_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:69 (UniformLayer.moment_of_nodes_own)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1050 (test_uniform_moment_is_the_difference_of_the_antiderivative)`

#### `UniformLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L86-L91`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L86-L91) (6 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> UniformDistribution
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`):** Materialize one node of this layer as a univariate distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `UniformDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `UniformDistribution`, `self.simple_interval_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:495 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:488 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:513 (test_a_composite_assignment_mixes_the_truncations_to_its_simple_intervals)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:550 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:581 (test_dirac_delta_layer_agrees_with_the_scalar_truncation)`

#### `UniformLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L94-L115`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L94-L115) (22 LOC)

```python
@classmethod
def from_distributions(cls, *, variable_index: int, distributions: list[UniformDistribution]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`):** Create a layer from a list of distributions of the type of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[UniformDistribution]` — The distributions.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Key calls: `cls`, `np.full`, `len`, `np.array`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:160 (uniform_layer_of_assignment)`
- Test references: `test/krrood_probabilistic_models_test/circuit_building.py:59 (uniform_layer_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:448 (test_uniform_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:269 (uniform_layer_over)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:511 (test_only_the_given_nodes_multiply_the_attached_child_layer)`

#### `UniformLayer.sample_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py:L117-L124`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/uniform_layer.py#L117-L124) (8 LOC)

```python
def sample_of_nodes(self, *, nodes: NodeIndices, variables: SortedSet) -> SampleColumn
```

**Explanation:** Like `UnivariateInputLayer.sample_of_nodes`, drawing from the uniform
distributions of all nodes at once.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (#entries of `nodes`,).

**Implementation Details:**
- Key calls: `np.random.uniform`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1123 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1240 (test_samples_of_every_discrete_node_follow_its_distribution)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1257 (test_a_discrete_node_without_mass_samples_nothing)`
