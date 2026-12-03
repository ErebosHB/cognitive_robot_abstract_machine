[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py) (261 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 21 total functions/methods (20 active, 0 test-only, 1 unreferenced)

## Overview

Implements `DiracDeltaLayer` (`AbstractContinuousLayer`) storing continuous point-mass `location`, `density_cap`, and equality `tolerance` arrays. Evaluates tolerance-window log-likelihoods (`log(density_cap)` inside window, `-inf` outside), step-function CDFs, closed-form moments (`order 0 -> 1`, `order 1 -> location - center`, higher orders `0`), constant sampling at `location`, tolerance-aware interval containment for truncation/probability, and translation/scaling.

> **Module docstring:** Input layers whose nodes each put all probability on one value of a continuous variable.

## Contents

- **Classes:** [`DiracDeltaLayer`](#class-diracdeltalayer) (21 methods)

## Classes

### Class `DiracDeltaLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L47-L261`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L47-L261) | **Bases:** `AbstractContinuousLayer` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 12 prod, 20 test

A layer of Dirac delta distributions over one continuous variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `location` | `NodeValues` | *(required)* | The location of every node. |
| `density_cap` | `NodeValues` | *(required)* | The value that replaces the infinite density of every node. |
| `tolerance` | `float` | `1e-06` | The tolerance with which a value is considered equal to the location. |

#### `DiracDeltaLayer.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L68-L69`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L68-L69) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `len(self.location)`.

**Returns:** `int` — The number of nodes in this layer.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 23)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:73 (DiracDeltaLayer.number_of_own_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:190 (DiracDeltaLayer.contains)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:245 (DiracDeltaLayer.log_conditional_of_value)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:434 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:438 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:451 (test_shared_leaves_become_one_layer_with_two_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:859 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:924 (test_truncation_removes_the_impossible_nodes)` (+18 more)

#### `DiracDeltaLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L72-L73`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L72-L73) (2 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `2 * self.number_of_nodes`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`

#### `DiracDeltaLayer.parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L76-L77`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L76-L77) (2 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.location, self.density_cap]`.

**Returns:** `list[BackendArray]` — The parameter arrays, the only arrays an array backend may replace. All of them belong to one backend.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters`

#### `DiracDeltaLayer.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L79-L81`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L79-L81) (3 LOC)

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
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters`

#### `DiracDeltaLayer.validate_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L83-L90`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L83-L90) (8 LOC)

```python
def validate_own(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ShapeMismatchError`, `super().validate_own`, `super`
- Raises: `ShapeMismatchError` (If there is not one density cap per location, in addition to what `Layer.validate_own` raises.); `UnsortedNodeVariablesError` (If the nodes are not sorted by variable.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`

#### `DiracDeltaLayer.node_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L92-L100`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L92-L100) (9 LOC)

```python
def node_distribution(self, *, index: int, variable: Variable) -> DiracDeltaDistribution
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`):** Materialize one node of this layer as a univariate distribution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `index`: `int` — The index of the node.
- `variable`: `Variable` — The variable of the node.

**Returns:** `DiracDeltaDistribution` — The distribution of that node.

**Implementation Details:**
- Key calls: `DiracDeltaDistribution`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_distribution`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:495 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:488 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:513 (test_a_composite_assignment_mixes_the_truncations_to_its_simple_intervals)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:550 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:581 (test_dirac_delta_layer_agrees_with_the_scalar_truncation)`

#### `DiracDeltaLayer.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L103-L111`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L103-L111) (9 LOC)

```python
@classmethod
def from_distributions(cls, *, variable_index: int, distributions: list[DiracDeltaDistribution]) -> Self
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`):** Create a layer from a list of distributions of the type of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variable_index`: `int` — The index of the variable of the distributions.
- `distributions`: `list[DiracDeltaDistribution]` — The distributions.

**Returns:** `Self` — The layer, every node over that variable.

**Implementation Details:**
- Key calls: `cls`, `np.full`, `len`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.from_distributions`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:149 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:744 (LayeredProbabilisticCircuit.point_masses_layer)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:316 (dirac_delta_layer_with_density_cap)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:523 (test_only_the_given_nodes_multiply_the_attached_child_layer)`

#### `DiracDeltaLayer.select_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L113-L119`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L113-L119) (7 LOC)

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

#### `DiracDeltaLayer.concatenate`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L122-L128`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L122-L128) (7 LOC)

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
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.concatenate`

#### `DiracDeltaLayer.has_equal_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L130-L133`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L130-L133) (4 LOC)

```python
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A layer that `concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same parameters.

**Implementation Details:**
- Key calls: `np.array_equal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.has_equal_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:473 (TestEqualParametersOfEveryLeafLayerType.test_a_layer_has_the_parameters_of_its_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:482 (TestEqualParametersOfEveryLeafLayerType.test_a_changed_parameter_is_unequal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:493 (TestStackingCopiesOfLeafLayers.test_tables_of_different_types_are_unequal)`

#### `DiracDeltaLayer.log_likelihood_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L135-L145`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L135-L145) (11 LOC)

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
- Key calls: `np.errstate`, `self.namespace.where`, `self.namespace.log`, `self.namespace.abs`, `self.float_column`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes_from_column`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:242 (DiracDeltaLayer.log_conditional_of_value)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1129 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1143 (test_sampling_forward_fills_every_row_from_its_node)`

#### `DiracDeltaLayer.cumulative_distribution_of_nodes_from_column`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L147-L151`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L147-L151) (5 LOC)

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
- Key calls: `self.namespace.astype`, `self.float_column`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes_from_column`

#### `DiracDeltaLayer.moment_of_nodes_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L153-L165`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L153-L165) (13 LOC)

```python
def moment_of_nodes_own(self, *, order: int, center: float, variable: Variable) -> NodeValues
```

**Explanation:** Like :meth:`~krrood.probabilistic_models.probabilistic_circuit.tensorized.input_
layer.ba se.UnivariateInputLayer.moment_of_nodes_own`, in closed form: all the
mass of a node lies at its location.

**Parameters:**
- `order`: `int` — The order of the moment.
- `center`: `float` — The center of the moment.
- `variable`: `Variable` — The variable of this layer.

**Returns:** `NodeValues` — The moments with shape (#nodes,).

**Implementation Details:**
- Key calls: `self.namespace.zeros_like`, `self.namespace.ones_like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.moment_of_nodes_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:191 (MultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1047 (test_uniform_moment_is_the_difference_of_the_antiderivative)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1124 (test_samples_of_every_node_have_the_mean_of_the_node)`

#### `DiracDeltaLayer.sample_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L167-L174`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L167-L174) (8 LOC)

```python
def sample_of_nodes(self, *, nodes: NodeIndices, variables: SortedSet) -> SampleColumn
```

**Explanation:** Like `UnivariateInputLayer.sample_of_nodes`, every sample being the
location of its node.

**Parameters:**
- `nodes`: `NodeIndices` — The node to draw each sample from.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `SampleColumn` — The samples with shape (#entries of `nodes`,).

**Implementation Details:**
- Key calls: `self.location[nodes].astype`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1123 (test_samples_of_every_node_have_the_mean_of_the_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1240 (test_samples_of_every_discrete_node_follow_its_distribution)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1257 (test_a_discrete_node_without_mass_samples_nothing)`

#### `DiracDeltaLayer.type_of_truncated_layer`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L176-L179`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L176-L179) (4 LOC)

```python
def type_of_truncated_layer(self, *, assignment: Interval, singleton_allowed: bool) -> type[Layer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `Interval` — The assignment of the variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `type[Layer]` — The type of the layer `log_truncated_of_assignment` returns for that assignment.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.type_of_truncated_layer`

#### `DiracDeltaLayer.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L181-L204`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L181-L204) (24 LOC)

```python
def contains(self, assignment: Interval) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `assignment`: `Interval` — The assignment of the variable of this layer.

**Returns:** `NodeMask` — Whether the assignment reaches the mass of every node, up to `tolerance`.

**Implementation Details:**
- Key calls: `self.namespace.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:217 (DiracDeltaLayer.log_truncated_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:238 (DiracDeltaLayer.probability_of_simple_event_of_nodes)`

#### `DiracDeltaLayer.log_truncated_of_assignment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L206-L218`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L206-L218) (13 LOC)

```python
def log_truncated_of_assignment(self, *, assignment: Interval, variable: Variable, singleton_allowed: bool) -> LayerWithLogProbabilities
```

**Explanation:** Truncating a Dirac delta either keeps it unchanged or makes it impossible, so
the whole layer is truncated by testing which locations the assignment contains.

See `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`
for the parameters and the result.

**Parameters:**
- `assignment`: `Interval` — The assignment of the variable of this layer.
- `variable`: `Variable` — The variable of this layer.
- `singleton_allowed`: `bool` — Whether singletons are allowed.

**Returns:** `LayerWithLogProbabilities` — The truncated layer, with as many nodes as this one, and the log- probabilities of its nodes.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `copy.deepcopy`, `np.where`, `self.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_assignment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:439 (UnivariateInputLayer.log_truncated_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:201 (test_a_truncated_layer_holds_the_truncated_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:226 (test_a_truncated_layer_keeps_the_success_probabilities_as_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:240 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:243 (test_truncating_twice_restricts_to_both_assignments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:319 (test_selected_and_concatenated_truncated_layers_keep_their_nodes)` (+4 more)

#### `DiracDeltaLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L221-L239`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L221-L239) (19 LOC)

```python
@memoized
def probability_of_simple_event_of_nodes(self, *, event: SimpleEvent, variables: SortedSet, cache: QueryCache | None=None) -> NodeValues
```

**Explanation:** Like `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.probability_of_simple_event_of_nodes`, but a
node has probability one if the event reaches its location up to
`tolerance` and zero otherwise.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeValues` — The probabilities with shape (#nodes,).

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.namespace.astype`, `self.contains`, `super().probability_of_simple_event_of_nodes`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.probability_of_simple_event_of_nodes, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:436 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:433 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:546 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:600 (test_dirac_delta_layer_contains_a_location_an_interval_cannot_hold_exactly)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:613 (test_dirac_delta_layer_excludes_a_location_outside_its_tolerance)`

#### `DiracDeltaLayer.log_conditional_of_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L241-L249`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L241-L249) (9 LOC)

```python
def log_conditional_of_value(self, *, value: float) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`):** Condition every node of a layer over one variable on a value of its variable at
once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `float` — The value.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer, with as many nodes as this one, and the log- likelihoods of the value under its nodes.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `self.__class__`, `self.node_variables.copy`, `np.full`, `float`, `self.density_cap.copy`, `self.log_likelihood_of_nodes_from_column`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_value`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:518 (UnivariateInputLayer.log_conditional_of_point)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:261 (test_conditioning_on_a_value_keeps_only_that_value)`

#### `DiracDeltaLayer.apply_translation_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L251-L255`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L251-L255) (5 LOC)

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

#### `DiracDeltaLayer.apply_scaling_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py:L257-L261`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/dirac_delta_layer.py#L257-L261) (5 LOC)

```python
def apply_scaling_own(self, *, scaling: VariableValues) -> None
```

**Explanation:** Scale the locations of the nodes, see `Layer.apply_scaling_own`.

**Parameters:**
- `scaling`: `VariableValues`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.location`
- Key calls: `self.node_variable_values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.apply_scaling_own`
