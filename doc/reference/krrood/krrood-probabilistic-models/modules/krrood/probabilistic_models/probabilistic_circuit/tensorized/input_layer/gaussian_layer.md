[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py) (525 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 41 total functions/methods (36 active, 3 test-only, 2 unreferenced)

## Overview

Implements `HasLocationAndScale`, `GaussianLayer` (`trains_without_host_copies = True`), and `TruncatedGaussianLayer` for univariate continuous normal and box-truncated normal leaves parameterized by `location` and `log_scale` (with `minimum_scale = 1e-3` projection). Computes log-density and CDF through backend-agnostic `NormalDistributionFunctions`, derives closed-form Gaussian central moments from `raw_moments`, samples via `scipy.stats.norm`/`truncnorm`, and promotes bounded interval truncations of `GaussianLayer` into `TruncatedGaussianLayer`.

> **Module docstring:** Tensorized input layers whose leaves are Gaussian and truncated Gaussian distributions.

## Contents

- **Classes:** [`HasLocationAndScale`](#class-haslocationandscale) (9 methods), [`GaussianLayer`](#class-gaussianlayer) (16 methods), [`TruncatedGaussianLayer`](#class-truncatedgaussianlayer) (16 methods)

## Classes

### Class `HasLocationAndScale`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L53-L152`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L53-L152) | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 4 prod, 0 test

Base class for the layers whose nodes are described by a Gaussian with a location
and a scale.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `location` | `NodeValues` | *(required)* | The mean of the Gaussian of every node. |
| `log_scale` | `NodeValues` | *(required)* | The natural logarithm of the standard deviation of the Gaussian of every node. |

#### `HasLocationAndScale.scale`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L70-L74`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L70-L74) (5 LOC)

```python
@property
def scale(self) -> NodeValues
```

**Explanation:** Read-only property returning `self.namespace.exp(self.log_scale)`.

**Returns:** `NodeValues` — The standard deviation of the Gaussian of every node.

**Implementation Details:**
- Key calls: `self.namespace.exp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 2, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:120 (HasLocationAndScale.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:122 (HasLocationAndScale.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:132 (HasLocationAndScale.normal_log_density)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:131 (HasLocationAndScale.normal_log_density)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:143 (HasLocationAndScale.normal_cumulative_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:142 (HasLocationAndScale.normal_cumulative_distribution)` (+5 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:717 (test_gaussian_layer_truncated_to_the_real_line_stays_gaussian)`

#### `HasLocationAndScale.parameters`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L77-L81`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L77-L81) (5 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.location, self.log_scale]`.

**Returns:** `list[BackendArray]` — The location and the logarithm of the scale of every node.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.parameters`

#### `HasLocationAndScale.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L83-L89`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L83-L89) (7 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Replace the locations and the logarithms of the scales, see
`Layer.copy_with_parameters`.

**Parameters:**
- `parameters`: `list[BackendArray]`

**Returns:** `Self` — Returns `dataclasses.replace(self, location=location, log_scale=log_scale)`.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.copy_with_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:72 (test_copies_of_an_input_layer_share_its_structure_array_copies)`

#### `HasLocationAndScale.minimum_scale`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L92-L97`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L92-L97) (6 LOC)

```python
@classproperty
def minimum_scale(cls) -> float
```

**Explanation:** The smallest scale `projected_parameters` keeps, so that no density
becomes infinitely narrow.

**Returns:** `float` — Returns `0.001`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:271 (RandomInitialParameters.gaussian_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:353 (CountedParameters.gaussian_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:325 (LatentVariableDistillation.autoencoder_inputs)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:729 (LearnSumProductNetwork.leaf_unit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:108 (HasLocationAndScale.projected_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:164 (test_a_latent_state_with_equal_values_keeps_the_minimum_scale)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:205 (test_projected_gaussian_scales_are_at_least_the_minimum_scale)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:304 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)`

#### `HasLocationAndScale.projected_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L99-L109`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L99-L109) (11 LOC)

```python
def projected_parameters(self, *, parameters: list[BackendArray]) -> list[BackendArray]
```

**Explanation:** Keep the logarithm of every scale at least the logarithm of
`minimum_scale`, see `Layer.projected_parameters`.

**Parameters:**
- `parameters`: `list[BackendArray]`

**Returns:** `list[BackendArray]` — Returns `others + [self.namespace.clip(log_scale, min=math.log(self.minimum_scale))]`.

**Implementation Details:**
- Key calls: `self.namespace.clip`, `math.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:263 (Layer.projected_circuit_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:120 (DiscreteLayer.projected_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:383 (test_projected_success_probabilities_are_probabilities)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:201 (test_projected_gaussian_scales_are_at_least_the_minimum_scale)`

#### `HasLocationAndScale.validate_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L111-L122`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L111-L122) (12 LOC)

```python
def validate_own(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `non_positive.any`, `NonPositiveScaleError`, `ShapeMismatchError`, `super().validate_own`, `super`
- Raises: `NonPositiveScaleError` (If a scale is not positive.); `ShapeMismatchError` (If there is not one scale per location.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.validate_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:368 (TruncatedGaussianLayer.validate_own)`

#### `HasLocationAndScale.normal_log_density`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L124-L132`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L124-L132) (9 LOC)

```python
def normal_log_density(self, *, column: BackendArray) -> SampleNodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `column`: `BackendArray` — The values with shape (#events, 1).

**Returns:** `SampleNodeValues` — The log-density of the Gaussian of every node at every value, shape (#events, #nodes).

**Implementation Details:**
- Key calls: `NormalDistributionFunctions.from_arrays(self.location, self.scale).log_density`, `NormalDistributionFunctions.from_arrays`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:179 (GaussianLayer.log_likelihood_of_nodes_from_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:409 (TruncatedGaussianLayer.log_likelihood_of_nodes_from_column)`

#### `HasLocationAndScale.normal_cumulative_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L134-L143`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L134-L143) (10 LOC)

```python
def normal_cumulative_distribution(self, values: NodeValues) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `NodeValues` — Values that broadcast against the nodes, such as one per node or a column of shape (#events, 1).

**Returns:** `NodeValues` — The cumulative distribution function of the Gaussian of every node at the values.

**Implementation Details:**
- Key calls: `NormalDistributionFunctions.from_arrays(self.location, self.scale).cumulative_distribution`, `NormalDistributionFunctions.from_arrays`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:184 (GaussianLayer.cumulative_distribution_of_nodes_from_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:392 (TruncatedGaussianLayer.cumulative_distribution_to_lower)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:401 (TruncatedGaussianLayer.normalizing_constant)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:423 (TruncatedGaussianLayer.cumulative_distribution_of_nodes_from_column)`

#### `HasLocationAndScale.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L145-L152`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L145-L152) (8 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A layer that `LeafLayer.concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same location and scale.

**Implementation Details:**
- Key calls: `np.array_equal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.has_equal_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:376 (TruncatedGaussianLayer.has_equal_parameters)`

### Class `GaussianLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L156-L333`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L156-L333) | **Bases:** `HasLocationAndScale`, `ContinuousLayerWithDensity` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 17 prod, 50 test

A layer of Gaussian distributions over one continuous variable.

#### `GaussianLayer.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L162-L163`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L162-L163) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `len(self.location)`.

**Returns:** `int` — The number of nodes in this layer.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 24)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:167 (GaussianLayer.number_of_own_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:319 (GaussianLayer.log_truncated_of_non_singleton_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:322 (GaussianLayer.log_truncated_of_non_singleton_interval)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:188 (test_the_root_region_has_a_sum_unit_per_category_of_the_predicted_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:434 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:438 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:451 (test_shared_leaves_become_one_layer_with_two_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:859 (test_the_batched_pass_keeps_the_number_of_layers)` (+19 more)

#### `GaussianLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L166-L167`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L166-L167) (2 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `2 * self.number_of_nodes`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`

#### `GaussianLayer.trains_without_host_copies`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L170-L174`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L170-L174) (5 LOC)

```python
@property
def trains_without_host_copies(self) -> bool
```

**Explanation:** `Layer.trains_without_host_copies` for Gaussian layers, which do.

**Returns:** `bool` — Whether a training step through this layer copies nothing from the host to the device of its parameters, as recording the step as a CUDA graph requires.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.trains_without_host_copies`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:779 (test_every_layer_of_a_rat_spn_trains_without_host_copies)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:797 (test_a_symbolic_layer_with_a_sparse_table_does_not_train_without_host_copies)`

#### `GaussianLayer.log_likelihood_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L176-L179`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L176-L179) (4 LOC)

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
- Key calls: `self.normal_log_density`, `self.float_column`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:756 (test_a_singleton_turns_every_gaussian_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1129 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1143 (test_sampling_forward_fills_every_row_from_its_node)`

#### `GaussianLayer.cumulative_distribution_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L181-L184`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L181-L184) (4 LOC)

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
- Key calls: `self.normal_cumulative_distribution`, `self.float_column`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:307 (GaussianLayer.log_truncated_of_non_singleton_interval)`

#### `GaussianLayer.raw_moments`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L186-L210`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L186-L210) (25 LOC)

```python
def raw_moments(self, order: int) -> list[NodeValues]
```

**Explanation:** Computes raw Gaussian moments `E[X^k]` for all orders `k = 0..order` across all nodes of a `GaussianLayer` using the exact binomial-double-factorial expansion over `self.location` and `self.scale` in `self.namespace`. Returns a list of `order + 1` `NodeValues` arrays consumed by `moment_of_nodes_own` to compute arbitrary central moments.

**Contract (Docstring):** The raw moments of order `0` to `order` of every node.

.. math::

    E(X^n) = \sum_{j=0}^{\lfloor \frac{n}{2}\rfloor}
    \binom{n}{2j}\dfrac{\mu^{n-2j}\sigma^{2j}(2j)!}{j!2^j}

**Parameters:**
- `order`: `int` — The highest order to calculate.

**Returns:** `list[NodeValues]` — The raw moments of every node, one entry per order.

**Implementation Details:**
- Key calls: `range`, `self.namespace.zeros_like`, `math.floor`, `math.comb`, `math.factorial`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:220 (GaussianLayer.moment_of_nodes_own)`

#### `GaussianLayer.moment_of_nodes_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L212-L228`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L212-L228) (17 LOC)

```python
def moment_of_nodes_own(self, *, order: int, center: float, variable: Variable) -> NodeValues
```

**Explanation:** Like :meth:`~krrood.probabilistic_models.probabilistic_circuit.tensorized.input_
layer.ba se.UnivariateInputLayer.moment_of_nodes_own`, in closed form from the
raw moments of `raw_moments`.

**Parameters:**
- `order`: `int` — The order of the moment.
- `center`: `float` — The center of the moment.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `NodeValues` — The moments with shape (#nodes,).

**Implementation Details:**
- Key calls: `range`, `math.comb`, `self.namespace.zeros_like`, `self.raw_moments`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.moment_of_nodes_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:191 (MultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1047 (test_uniform_moment_is_the_difference_of_the_antiderivative)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1124 (test_samples_of_every_node_have_the_mean_of_the_node)`

#### `GaussianLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L230-L237`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L230-L237) (8 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> GaussianDistribution
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`):** Materialize one node of this layer as a univariate distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `GaussianDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `GaussianDistribution`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1567 (test_gaussian_layer_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:495 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:488 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:513 (test_a_composite_assignment_mixes_the_truncations_to_its_simple_intervals)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:550 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)` (+1 more)

#### `GaussianLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L240-L247`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L240-L247) (8 LOC)

```python
@classmethod
def from_distributions(cls, *, variable_index: int, distributions: list[GaussianDistribution]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`):** Create a layer from a list of distributions of the type of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[GaussianDistribution]` — The distributions.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Key calls: `cls`, `np.full`, `len`, `np.array`, `np.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:238 (LeavesToInputLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:308 (MultivariateLeavesToLayerConverter.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:668 (test_gaussian_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:704 (test_gaussian_layer_truncated_to_the_real_line_stays_gaussian)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:725 (test_gaussian_layer_marks_a_node_with_no_probability_left_as_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:744 (test_a_singleton_turns_every_gaussian_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:766 (test_a_composite_assignment_mixes_the_truncated_gaussians)`

#### `GaussianLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L249-L252`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L249-L252) (4 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`):** Create a layer that only holds the nodes selected by a mask.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `mask`: `NodeMask` — A boolean mask over the nodes of this layer.

**Returns:** `Self` — The reduced layer.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`

#### `GaussianLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L255-L260`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L255-L260) (6 LOC)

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
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:126 (MixtureOverFourVariables.mixed)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:195 (test_a_layer_over_several_variables_has_no_single_variable)`

#### `GaussianLayer.sample_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L262-L269`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L262-L269) (8 LOC)

```python
def sample_of_nodes(self, *, nodes: NodeIndices, variables: SortedSet) -> SampleColumn
```

**Explanation:** Like `UnivariateInputLayer.sample_of_nodes`, drawing from the Gaussians of
all nodes at once.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (#entries of `nodes`,).

**Implementation Details:**
- Key calls: `norm.rvs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1123 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1240 (test_samples_of_every_discrete_node_follow_its_distribution)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1257 (test_a_discrete_node_without_mass_samples_nothing)`

#### `GaussianLayer.apply_translation_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L271-L275`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L271-L275) (5 LOC)

```python
def apply_translation_own(self, *, translation: VariableValues) -> None
```

**Explanation:** Translate the locations of the nodes, see `Layer.apply_translation_own`.

**Parameters:**
- `translation`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.location`
- Key calls: `self.node_variable_values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own`

#### `GaussianLayer.apply_scaling_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L277-L284`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L277-L284) (8 LOC)

```python
def apply_scaling_own(self, *, scaling: VariableValues) -> None
```

**Explanation:** Scale the locations and the scales of the nodes, see
`Layer.apply_scaling_own`.

**Parameters:**
- `scaling`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.location`, `self.log_scale`
- Key calls: `self.namespace.log`, `self.node_variable_values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own`

#### `GaussianLayer.type_of_layer_truncated_to_interval`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L286-L291`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L286-L291) (6 LOC)

```python
def type_of_layer_truncated_to_interval(self, interval: SimpleInterval) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `interval`: `SimpleInterval` — A simple interval that is not a singleton.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_non_singleton_interval` returns for that interval.

**Implementation Details:**
- Key calls: `interval.as_composite_set`, `reals`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.type_of_layer_truncated_to_interval`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:316 (GaussianLayer.log_truncated_of_non_singleton_interval)`

#### `GaussianLayer.log_truncated_of_non_singleton_interval`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L293-L333`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L293-L333) (41 LOC)

```python
def log_truncated_of_non_singleton_interval(self, interval: SimpleInterval) -> LayerWithLogProbabilities
```

**Explanation:** Truncates every node of a `GaussianLayer` to a non-singleton `SimpleInterval`. Computes interval probabilities via `cumulative_distribution_of_nodes_from_column([lower, upper])` and their safe logarithms (`-inf` where probability is zero); returns a deep copy of `self` when the interval spans `reals()`, and otherwise constructs a `TruncatedGaussianLayer` tiling `[lower, upper]` and `[left, right]` across all nodes.

**Contract (Docstring):** Truncate every node to a simple interval.

Truncating to the whole real line leaves every node a Gaussian. Any other
interval turns the layer into a `TruncatedGaussianLayer` bounded by it.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval, which is not a singleton.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probability of the interval under every node.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `TruncatedGaussianLayer`, `self.node_variables.copy`, `self.location.copy`, `self.log_scale.copy`, `np.tile`, `np.array`, `int`, `self.type_of_layer_truncated_to_interval`, `copy.deepcopy` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.log_truncated_of_non_singleton_interval) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithDensity.log_truncated_of_non_singleton_interval`

### Class `TruncatedGaussianLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L337-L525`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L337-L525) | **Bases:** `HasLocationAndScale`, `ContinuousLayerWithConstrainedSupport` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 4 prod, 16 test

A layer of truncated Gaussian distributions over one continuous variable.

The location and scale are those of the untruncated Gaussian of every node.

This is the layer that truncating a `GaussianLayer` to a bounded interval
produces.

#### `TruncatedGaussianLayer.parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L350-L355`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L350-L355) (6 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.interval, self.location, self.log_scale]`.

**Returns:** `list[BackendArray]` — The supports, the locations and the logarithms of the scales of the nodes.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.HasLocationAndScale.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:206 (comparable_parameters)`

#### `TruncatedGaussianLayer.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L357-L365`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L357-L365) (9 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Replace the supports, the locations and the logarithms of the scales, see
`Layer.copy_with_parameters`.

**Parameters:**
- `parameters`: `list[BackendArray]`

**Returns:** `Self` — Returns `dataclasses.replace(self, interval=interval, location=location, log_scale=log_scale)`.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.HasLocationAndScale.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters`

#### `TruncatedGaussianLayer.validate_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L367-L369`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L367-L369) (3 LOC)

```python
def validate_own(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Key calls: `ContinuousLayerWithConstrainedSupport.validate_own`, `HasLocationAndScale.validate_own`
- Raises: `NonPositiveScaleError` (If a scale is not positive.); `ShapeMismatchError` (If there is not one scale per location.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.HasLocationAndScale.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:116 (HasLocationAndScale.validate_own)`

#### `TruncatedGaussianLayer.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L371-L380`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L371-L380) (10 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Like `HasLocationAndScale.has_equal_parameters`, comparing the supports of
the nodes too.

**Parameters:**
- `other`: `Self` — A layer that `LeafLayer.concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same location and scale.

**Implementation Details:**
- Key calls: `HasLocationAndScale.has_equal_parameters`, `ContinuousLayerWithConstrainedSupport.has_equal_parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.HasLocationAndScale.has_equal_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.has_equal_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.HasLocationAndScale.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:473 (TestEqualParametersOfEveryLeafLayerType.test_a_layer_has_the_parameters_of_its_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:482 (TestEqualParametersOfEveryLeafLayerType.test_a_changed_parameter_is_unequal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:493 (TestStackingCopiesOfLeafLayers.test_tables_of_different_types_are_unequal)`

#### `TruncatedGaussianLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L383-L384`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L383-L384) (2 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `4 * self.number_of_nodes`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`

#### `TruncatedGaussianLayer.cumulative_distribution_to_lower`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L387-L392`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L387-L392) (6 LOC)

```python
@property
def cumulative_distribution_to_lower(self) -> NodeValues
```

**Explanation:** Read-only property returning `self.normal_cumulative_distribution(self.lower)`.

**Returns:** `NodeValues` — The untruncated cumulative distribution at the lower bound of every node.

**Implementation Details:**
- Key calls: `self.normal_cumulative_distribution`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:402 (TruncatedGaussianLayer.normalizing_constant)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:425 (TruncatedGaussianLayer.cumulative_distribution_of_nodes_from_column)`

#### `TruncatedGaussianLayer.normalizing_constant`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L395-L403`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L395-L403) (9 LOC)

```python
@property
def normalizing_constant(self) -> NodeValues
```

**Explanation:** Read-only property returning `self.normal_cumulative_distribution(self.upper) - self.cumulative_distribution_to_lower`.

**Returns:** `NodeValues` — The probability of the support of every node under its untruncated Gaussian.

**Implementation Details:**
- Key calls: `self.normal_cumulative_distribution`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:411 (TruncatedGaussianLayer.log_likelihood_of_nodes_from_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:426 (TruncatedGaussianLayer.cumulative_distribution_of_nodes_from_column)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:752 (TestCopying.test_a_deep_copy_of_a_truncated_distribution_keeps_its_box)`

#### `TruncatedGaussianLayer.log_likelihood_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L405-L412`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L405-L412) (8 LOC)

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
- Key calls: `self.namespace.where`, `self.included_condition`, `np.errstate`, `self.normal_log_density`, `self.float_column`, `self.namespace.log`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1129 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1143 (test_sampling_forward_fills_every_row_from_its_node)`

#### `TruncatedGaussianLayer.cumulative_distribution_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L414-L431`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L414-L431) (18 LOC)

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
- Key calls: `self.namespace.where`, `self.namespace.minimum`, `self.namespace.maximum`, `self.normal_cumulative_distribution`, `self.namespace.asarray`, `self.float_column`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column`

#### `TruncatedGaussianLayer.sample_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L433-L446`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L433-L446) (14 LOC)

```python
def sample_of_nodes(self, *, nodes: NodeIndices, variables: SortedSet) -> SampleColumn
```

**Explanation:** Like `UnivariateInputLayer.sample_of_nodes`, drawing from the truncated
Gaussians of all nodes at once.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (#entries of `nodes`,).

**Implementation Details:**
- Key calls: `truncnorm.rvs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1123 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1240 (test_samples_of_every_discrete_node_follow_its_distribution)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1257 (test_a_discrete_node_without_mass_samples_nothing)`

#### `TruncatedGaussianLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L448-L456`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L448-L456) (9 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> TruncatedGaussianDistribution
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`):** Materialize one node of this layer as a univariate distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `TruncatedGaussianDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `TruncatedGaussianDistribution`, `self.simple_interval_of`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:495 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:488 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:513 (test_a_composite_assignment_mixes_the_truncations_to_its_simple_intervals)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:550 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:581 (test_dirac_delta_layer_agrees_with_the_scalar_truncation)`

#### `TruncatedGaussianLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L459-L480`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L459-L480) (22 LOC)

```python
@classmethod
def from_distributions(cls, *, variable_index: int, distributions: list[TruncatedGaussianDistribution]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`):** Create a layer from a list of distributions of the type of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[TruncatedGaussianDistribution]` — The distributions.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Key calls: `cls`, `np.full`, `len`, `np.array`, `int`, `np.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:238 (LeavesToInputLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:308 (MultivariateLeavesToLayerConverter.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:799 (test_truncated_gaussian_layer_agrees_with_the_scalar_truncation)`

#### `TruncatedGaussianLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L482-L493`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L482-L493) (12 LOC)

```python
def select_nodes(self, *, mask: NodeMask) -> Self
```

**Explanation:** Keep the supports, locations and scales of the selected nodes, see
`UnivariateInputLayer.select_nodes`.

**Parameters:**
- `mask`: `NodeMask`

**Returns:** `Self` — Returns `self.__class__(self.node_variables[mask], self.interval[mask], self.bounds[mask], self.location[mask], self.log_scale[mask])`.

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.select_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.select_nodes`

#### `TruncatedGaussianLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L496-L507`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L496-L507) (12 LOC)

```python
@classmethod
def concatenate(cls, *, layers: list[Self]) -> Self
```

**Explanation:** Concatenate the supports, locations and scales of the layers, see
`LeafLayer.concatenate`.

**Parameters:**
- `layers`: `list[Self]` — The layers to join.

**Returns:** `Self` — The joined layer.

**Implementation Details:**
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`

#### `TruncatedGaussianLayer.apply_translation_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L509-L515`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L509-L515) (7 LOC)

```python
def apply_translation_own(self, *, translation: VariableValues) -> None
```

**Explanation:** Translate the supports and the locations of the nodes, see
`Layer.apply_translation_own`.

**Parameters:**
- `translation`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.location`
- Key calls: `self.node_variable_values`, `super().apply_translation_own`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.apply_translation_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_translation_own`

#### `TruncatedGaussianLayer.apply_scaling_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:L517-L525`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py#L517-L525) (9 LOC)

```python
def apply_scaling_own(self, *, scaling: VariableValues) -> None
```

**Explanation:** Scale the supports, the locations and the scales of the nodes, see
`Layer.apply_scaling_own`.

**Parameters:**
- `scaling`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.location`, `self.log_scale`
- Key calls: `self.namespace.log`, `self.node_variable_values`, `super().apply_scaling_own`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.apply_scaling_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.apply_scaling_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own`
