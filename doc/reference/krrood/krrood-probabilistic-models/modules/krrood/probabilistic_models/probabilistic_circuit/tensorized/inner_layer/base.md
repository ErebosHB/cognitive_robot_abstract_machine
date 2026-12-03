[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py) (994 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 77 total functions/methods (74 active, 1 test-only, 2 unreferenced)

## Overview

Defines the core layer hierarchy of tensorized circuits: `Layer` (abstract interface for all layers, managing topological `all_layers` traversal, parameter flattening/projection/JIT-safe `copy_with_circuit_parameters`, two-pass DAG `prune`, variable remapping, normalization, and all numeric/structural query contracts), `InnerLayer` (base for layers owning `child_layers` and an `EdgeMatrix`, providing `column_offsets`, `inner_layer_edges`, `node_scopes`, and `store_edges_as`), and `LeafLayer` (base for childless input layers defining `concatenate` and `has_equal_parameters`).

> **Module docstring:** The layers of a layered probabilistic circuit and their shared behaviour.

## Contents

- **Classes:** [`Layer`](#class-layer) (56 methods), [`InnerLayer`](#class-innerlayer) (15 methods), [`LeafLayer`](#class-leaflayer) (6 methods)

## Classes

### Class `Layer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L70-L767`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L70-L767) | **Bases:** `DataclassDeepcopyMixin`, `Interface` | **Class references:** 50 prod, 7 test

Abstract base class for the layers of a layered probabilistic circuit.

A layer groups nodes that have the same scope and stores their parameters in arrays,
so that every query is evaluated for all nodes of the layer at once. Variables are
referred to by their index in the variables of the circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child_layers` | `list[Layer]` | *(required)* | The layers that the nodes of this layer point to. |

#### `Layer.variables`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L88-L92`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L88-L92) (5 LOC)

```python
@property
@abstractmethod
def variables(self) -> VariableIndices
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `VariableIndices` — The sorted indices of the variables in the scope of this layer.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 99, tests: 2)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.variables`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.variables`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.variables`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:978 (LayeredProbabilisticCircuit._variables_of_layer)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:169 (conditioned_on)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:172 (conditioned_on)`

#### `Layer.number_of_nodes`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L96-L100`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L96-L100) (5 LOC)

```python
@property
@abstractmethod
def number_of_nodes(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The number of nodes in this layer.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (20 sites) (cross-pkg: 0, intra-pkg: 20, dynamic: 34, tests: 6)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.number_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.number_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.number_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.number_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.number_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.number_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:301 (Layer.log_normalization_constants)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:309 (Layer.nodes_with_components)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:321 (Layer.component_supports)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:433 (Layer.is_decomposable_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:454 (Layer.is_deterministic_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:596 (Layer.prune)` (+14 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:117 (test_hidden_chow_liu_tree_has_one_mixture_of_the_hidden_states_at_its_root)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:430 (test_layer_types_of_a_uniform_mixture)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1268 (test_normalize_makes_the_weights_sum_to_one)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:209 (TestStackingConditionedCopies.test_layers_that_conditioning_leaves_unchanged_are_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:216 (TestStackingConditionedCopies.test_equal_copies_are_one_shared_copy)` (+1 more)

#### `Layer.number_of_parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L103-L107`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L103-L107) (5 LOC)

```python
@property
def number_of_parameters(self) -> int
```

**Explanation:** Read-only property returning `sum((layer.number_of_own_parameters for layer in self.all_layers()))`.

**Returns:** `int` — The number of parameters of the circuit rooted at this layer.

**Implementation Details:**
- Key calls: `sum`, `self.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:201 (LayeredProbabilisticCircuit.number_of_parameters)`

#### `Layer.number_of_own_parameters`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L111-L115`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L111-L115) (5 LOC)

```python
@property
@abstractmethod
def number_of_own_parameters(self) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.number_of_own_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.number_of_own_parameters` (+2 more)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:107 (Layer.number_of_parameters)`

#### `Layer.trains_without_host_copies`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L118-L124`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L118-L124) (7 LOC)

```python
@property
def trains_without_host_copies(self) -> bool
```

**Explanation:** Read-only property returning `False`.

**Returns:** `bool` — Whether a training step through this layer copies nothing from the host to the device of its parameters, as recording the step as a CUDA graph requires.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.trains_without_host_copies`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.trains_without_host_copies`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.trains_without_host_copies`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.trains_without_host_copies`

#### `Layer.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L126-L134`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L126-L134) (9 LOC)

```python
def validate(self)
```

**Explanation:** Check that the parameter arrays of this layer and all its descendants have
consistent shapes.

**Implementation Details:**
- Key calls: `self.all_layers`, `layer.validate_own`
- Raises: `ShapeMismatchError` (If a shape is inconsistent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:221 (LayeredProbabilisticCircuit.validate)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1550 (test_validate_detects_a_shape_mismatch)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:206 (test_a_layer_with_unsorted_node_variables_is_invalid)`

#### `Layer.validate_own`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L137-L143`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L137-L143) (7 LOC)

```python
@abstractmethod
def validate_own(self)
```

**Explanation:** Check the shapes of the parameters stored in this layer alone.

**Implementation Details:**
- Raises: `NotImplementedError`; `ShapeMismatchError` (If a shape is inconsistent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.validate_own` (+3 more)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:134 (Layer.validate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:116 (HasLocationAndScale.validate_own)`

#### `Layer.all_layers`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L145-L152`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L145-L152) (8 LOC)

```python
def all_layers(self) -> list[Layer]
```

**Explanation:** Returns every unique `Layer` in the DAG rooted at `self` ordered so every parent strictly precedes all of its children. Runs a visited-set depth-first postorder traversal via `_append_in_postorder` (keyed by `id(layer)`) and reverses the list, ensuring shared child layers are visited only after all parents. Actively used cross-package in `experiments/circuit_learning/measurements.py`.

**Returns:** `list[Layer]` — Every layer of the circuit rooted here, each exactly once, and every layer after all of its parents.

**Implementation Details:**
- Key calls: `self._append_in_postorder`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 18, dynamic: 1, tests: 11)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:149 (TrainingMeasurement.run)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:120 (TensorizedExpectationMaximization.learned_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:192 (LayerFolding.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:204 (LayerFolding.layer_groups)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:107 (Layer.number_of_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:133 (Layer.validate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:229 (Layer.circuit_parameters)` (+12 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:422 (test_a_circuit_of_binomial_leaves_converts_to_binomial_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:67 (parameters_shifted)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:305 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:360 (test_training_with_weight_decay_keeps_zero_probability_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:900 (test_all_layers_reports_a_shared_layer_once)` (+6 more)

#### `Layer._append_in_postorder`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L154-L171`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L154-L171) (18 LOC)

```python
def _append_in_postorder(self, result: list[Layer], visited: set)
```

**Explanation:** Append the layers of the circuit rooted here to `result`, every layer after
all of its descendants and each exactly once.

Reversed, this order has every layer after all of its parents, which a breadth-
first or a pre-order traversal does not guarantee for a layer that several
parents share.

**Parameters:**
- `result`: `list[Layer]` — The list to append to.
- `visited`: `set` — The ids of the layers already visited.

**Implementation Details:**
- Key calls: `result.append`, `child_layer._append_in_postorder`, `visited.add`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:151 (Layer.all_layers)`

#### `Layer.all_layers_with_depth`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L173-L182`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L173-L182) (10 LOC)

```python
def all_layers_with_depth(self, depth: int=0) -> list[LayerWithDepth]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `depth`: `int` = `0` — The depth to report for this layer.

**Returns:** `list[LayerWithDepth]` — Every layer of the circuit rooted here with its depth. Layers that are reachable along several paths appear once per path.

**Implementation Details:**
- Key calls: `result.extend`, `child_layer.all_layers_with_depth`, `LayerWithDepth`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:914 (test_all_layers_with_depth_pairs_every_layer_with_its_depth)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:924 (test_all_layers_with_depth_reports_a_shared_layer_once_per_path)`

#### `Layer.parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L187-L192`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L187-L192) (6 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[]`.

**Returns:** `list[BackendArray]` — The parameter arrays stored in this layer alone, none for a layer without parameters.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 8)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:120 (TensorizedExpectationMaximization.learned_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:229 (Layer.circuit_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:244 (Layer.parameters_by_layer)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:68 (parameters_shifted)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:81 (test_circuit_parameters_hold_the_parameters_of_every_layer_once)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:80 (test_circuit_parameters_hold_the_parameters_of_every_layer_once)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:136 (test_converting_to_jax_and_back_keeps_the_log_likelihood)` (+3 more)

#### `Layer.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L194-L200`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L194-L200) (7 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `parameters`.

**Returns:** `Self` — This layer, since a layer without parameters has nothing to replace.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 6)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.copy_with_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:284 (SumLayerMaximization.maximized_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:287 (Layer.copy_with_circuit_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:110 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:117 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:260 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:293 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)` (+1 more)

#### `Layer.projected_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L202-L211`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L202-L211) (10 LOC)

```python
def projected_parameters(self, *, parameters: list[BackendArray]) -> list[BackendArray]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `parameters`, for instance after a step of gradient descent.

**Returns:** `list[BackendArray]` — The closest arrays that are valid parameters of this layer, the arrays themselves for a layer whose parameters are not constrained.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.projected_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.projected_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:263 (Layer.projected_circuit_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:120 (DiscreteLayer.projected_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:383 (test_projected_success_probabilities_are_probabilities)`

#### `Layer.copy_with_child_layers`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L214-L220`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L214-L220) (7 LOC)

```python
@abstractmethod
def copy_with_child_layers(self, child_layers: list[Layer]) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `child_layers`: `list[Layer]` — Layers in the place of `child_layers`, with the same nodes.

**Returns:** `Self` — A copy of this layer that points to these child layers.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.copy_with_child_layers`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.copy_with_child_layers`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:284 (Layer.copy_with_circuit_parameters)`

#### `Layer.circuit_parameters`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L223-L230`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L223-L230) (8 LOC)

```python
@property
def circuit_parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[parameter for layer in self.all_layers() for parameter in layer.parameters]`.

**Returns:** `list[BackendArray]` — The parameter arrays of every layer of the circuit rooted here, the layers in the order of `all_layers`.

**Implementation Details:**
- Key calls: `self.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:63 (CompiledLogLikelihood.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:310 (LayeredProbabilisticCircuit.parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/split_batch_expectation_maximization.py:53 (main)`, `test/krrood_probabilistic_models_test/test_tensorized/split_batch_training.py:65 (train_on_split_batches)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:370 (test_training_with_weight_decay_keeps_zero_probability_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:559 (torch_parameters_after_learning)`

#### `Layer.parameters_by_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L232-L247`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L232-L247) (16 LOC)

```python
def parameters_by_layer(self, *, parameters: list[BackendArray]) -> list[list[BackendArray]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `circuit_parameters`.

**Returns:** `list[list[BackendArray]]` — The arrays of every layer, the layers in the order of `all_layers`.

**Implementation Details:**
- Key calls: `self.all_layers`, `len`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:261 (Layer.projected_circuit_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:279 (Layer.copy_with_circuit_parameters)`

#### `Layer.projected_circuit_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L249-L264`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L249-L264) (16 LOC)

```python
def projected_circuit_parameters(self, *, parameters: list[BackendArray]) -> list[BackendArray]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `circuit_parameters`.

**Returns:** `list[BackendArray]` — The arrays with those of every layer replaced by its `projected_parameters`.

**Implementation Details:**
- Key calls: `zip`, `self.all_layers`, `self.parameters_by_layer`, `layer.projected_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:112 (JaxGradientDescent.step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:117 (TorchGradientDescent.step)`

#### `Layer.copy_with_circuit_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L266-L290`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L266-L290) (25 LOC)

```python
def copy_with_circuit_parameters(self, *, parameters: list[BackendArray]) -> Layer
```

**Explanation:** Reconstructs a shallow structural copy of the layer DAG rooted at `self` with replacement `parameters` (ordered matching `self.circuit_parameters`) while preserving DAG sharing of multi-parent layers. Traverses `reversed(self.all_layers())` bottom-up, invoking `copy_with_child_layers` and `copy_with_parameters` on each layer so JAX `jit` tracers can swap parameter arrays without mutating the original circuit.

**Contract (Docstring):** Copy the circuit rooted here with other parameter arrays, keeping every layer
that several parents share shared. It runs under `jax.jit`.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays in the order and with the shapes of `circuit_parameters`.

**Returns:** `Layer` — The root of the copy.

**Implementation Details:**
- Key calls: `id`, `reversed`, `layer.copy_with_child_layers`, `copy_of_layer.copy_with_parameters`, `zip`, `self.parameters_by_layer`, `self.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 8, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:54 (CompiledLogLikelihood.log_likelihood_under_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:321 (LayeredProbabilisticCircuit.copy_with_parameters)`

#### `Layer.log_normalization_constants`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L295-L301`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L295-L301) (7 LOC)

```python
@property
def log_normalization_constants(self) -> NodeValues
```

**Explanation:** Read-only property returning `np.zeros(self.number_of_nodes)`.

**Returns:** `NodeValues` — Zero for every node, shape (#nodes,), since a layer without weights has nothing to normalize. A layer that mixes answers what each node's weights sum to.

**Implementation Details:**
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.log_normalization_constants`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:924 (LayeredProbabilisticCircuit._unnormalized_mixtures_of_layer)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1268 (test_normalize_makes_the_weights_sum_to_one)`

#### `Layer.nodes_with_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L303-L309`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L303-L309) (7 LOC)

```python
def nodes_with_components(self) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeMask` — One flag per node of this layer, all unset, since a layer that does not mix has no node that mixes. A layer that mixes sets the flag of every node that does.

**Implementation Details:**
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.nodes_with_components`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:921 (LayeredProbabilisticCircuit._unnormalized_mixtures_of_layer)`

#### `Layer.component_supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L311-L321`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L311-L321) (11 LOC)

```python
def component_supports(self, variables: SortedSet, cache: QueryCache | None=None) -> list[NodeComponentSupports]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `list[NodeComponentSupports]` — No components for any node of this layer, since a layer that does not mix has none to describe. A layer that mixes answers what every component of every node models.

**Implementation Details:**
- Key calls: `NodeComponentSupports`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.component_supports`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:961 (LayeredProbabilisticCircuit._mixtures_of_layer_over)`

#### `Layer.log_likelihood_of_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L324-L334`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L324-L334) (11 LOC)

```python
@abstractmethod
def log_likelihood_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation:** Abstract query method computing the `(batch_size, number_of_nodes)` log-likelihood array for every node of this layer on `events` using an optional shared `QueryCache`. Implemented across all inner and input layers using Array API operations; actively called cross-package in `experiments/circuit_learning/evaluation.py`.

**Contract (Docstring):** Calculate the log-likelihood of every node of this layer.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The log-likelihoods with shape (#events, #nodes).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 3, tests: 6)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.log_likelihood_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.log_likelihood_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.log_likelihood_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.log_likelihood_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.log_likelihood_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.log_likelihood_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.log_likelihood_of_nodes`
- Cross-package callers: `experiments/src/experiments/circuit_learning/evaluation.py:82 (ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/jax_log_likelihood.py:55 (CompiledLogLikelihood.log_likelihood_under_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:409 (LayeredProbabilisticCircuit.log_likelihood)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:269 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:301 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:819 (test_truncated_gaussian_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:187 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:192 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)` (+1 more)

#### `Layer.cumulative_distribution_of_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L337-L347`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L337-L347) (11 LOC)

```python
@abstractmethod
def cumulative_distribution_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation:** Calculate the cumulative distribution function of every node of this layer.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The values with shape (#events, #nodes).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.IntegerLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.cumulative_distribution_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.cumulative_distribution_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:415 (LayeredProbabilisticCircuit.cumulative_distribution_function)`

#### `Layer.probability_of_simple_event_of_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L350-L365`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L350-L365) (16 LOC)

```python
@abstractmethod
def probability_of_simple_event_of_nodes(self, *, event: SimpleEvent, variables: SortedSet, cache: QueryCache | None=None) -> NodeValues
```

**Explanation:** Calculate the probability of a simple event for every node of this layer.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeValues` — The probabilities with shape (#nodes,).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.AbstractContinuousLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.probability_of_simple_event_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.probability_of_simple_event_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:421 (LayeredProbabilisticCircuit.probability_of_simple_event)`

#### `Layer.support_of_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L368-L378`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L368-L378) (11 LOC)

```python
@abstractmethod
def support_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> list[Event]
```

**Explanation:** Calculate the support of every node of this layer.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `list[Event]` — One event per node.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.support_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.support_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.support_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.support_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:429 (LayeredProbabilisticCircuit.support)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1279 (test_the_support_of_a_sum_does_not_alter_the_support_of_its_children)`

#### `Layer.log_mode_of_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L381-L391`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L381-L391) (11 LOC)

```python
@abstractmethod
def log_mode_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> tuple[list[Event], NodeValues]
```

**Explanation:** Calculate the mode of every node of this layer.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `tuple[list[Event], NodeValues]` — One event per node and the log-likelihoods of the modes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.log_mode_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.log_mode_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_mode_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.log_mode_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.log_mode_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:435 (LayeredProbabilisticCircuit.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1287 (test_the_mode_of_a_product_fills_in_the_variables_of_the_other_factors)`

#### `Layer.moment_of_nodes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L394-L408`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L394-L408) (15 LOC)

```python
@abstractmethod
def moment_of_nodes(self, query: MomentQuery, variables: SortedSet, cache: QueryCache | None=None) -> NodeVariableValues
```

**Explanation:** Calculate the moment of every node of this layer.

**Parameters:**
- `query`: `MomentQuery` — The order and center of the moment.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeVariableValues` — The moments with shape (#nodes, #variables of the circuit).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 5)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.moment_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.moment_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.moment_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.moment_of_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.moment_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:452 (LayeredProbabilisticCircuit.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:163 (test_moments_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:225 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:222 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:451 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:450 (test_moment_of_nodes_on_every_backend)`

#### `Layer.sample_forward`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L411-L424`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L411-L424) (14 LOC)

```python
@abstractmethod
def sample_forward(self, assignment: ForwardSampleAssignment, samples: SampleArray, variables: SortedSet)
```

**Explanation:** Route the sample rows that the parents of this layer assigned to its nodes.

**Parameters:**
- `assignment`: `ForwardSampleAssignment` — The rows assigned to every node of every layer so far.
- `samples`: `SampleArray` — The array the input layers write their samples into.
- `variables`: `SortedSet` — The variables of the circuit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.sample_forward`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.sample_forward`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.sample_forward`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.sample_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:448 (LayeredProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1141 (test_sampling_forward_fills_every_row_from_its_node)`

#### `Layer.is_decomposable_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L426-L433`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L426-L433) (8 LOC)

```python
def is_decomposable_of_nodes(self) -> NodeMask
```

**Explanation:** Only a product node can violate decomposability, so every other layer reports
all of its nodes as decomposable.

**Returns:** `NodeMask` — Whether every node of this layer is decomposable, shape (#nodes,).

**Implementation Details:**
- Key calls: `np.ones`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.is_decomposable_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:440 (Layer.is_decomposable)`

#### `Layer.is_decomposable`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L435-L441`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L435-L441) (7 LOC)

```python
def is_decomposable(self) -> bool
```

**Explanation:** Checks whether every layer in the circuit DAG rooted at `self` satisfies decomposability by asserting `layer.is_decomposable_of_nodes().all()` over `self.all_layers()`. Only `ProductLayer` nodes can return `False`; actively used cross-package in `experiments/circuit_learning/measurements.py`.

**Returns:** `bool` — Whether every node of the circuit rooted here is decomposable.

**Implementation Details:**
- Key calls: `all`, `layer.is_decomposable_of_nodes().all`, `layer.is_decomposable_of_nodes`, `self.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 6)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:480 (QueryMeasurement.exact_queries)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:475 (LayeredProbabilisticCircuit.is_decomposable)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:215 (test_distilled_circuit_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:884 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:378 (test_classification_circuit_predicts_a_distribution_over_the_target)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:227 (test_decomposability_is_decided_per_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1327 (test_conversion_of_a_learned_circuit_is_valid)` (+1 more)

#### `Layer.is_deterministic_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L443-L454`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L443-L454) (12 LOC)

```python
def is_deterministic_of_nodes(self, variables: SortedSet, cache: QueryCache) -> NodeMask
```

**Explanation:** Only a sum node can violate determinism, so every other layer reports all of its
nodes as deterministic.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache` — The shared cache of the supports computed so far.

**Returns:** `NodeMask` — Whether every node of this layer is deterministic, shape (#nodes,).

**Implementation Details:**
- Key calls: `np.ones`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.is_deterministic_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:463 (Layer.is_deterministic)`

#### `Layer.is_deterministic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L456-L465`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L456-L465) (10 LOC)

```python
def is_deterministic(self, variables: SortedSet) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `bool` — Whether every node of the circuit rooted here is deterministic.

**Implementation Details:**
- Key calls: `all`, `layer.is_deterministic_of_nodes(variables, cache).all`, `layer.is_deterministic_of_nodes`, `self.all_layers`, `QueryCache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:468 (LayeredProbabilisticCircuit.is_deterministic)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:275 (test_fitted_distribution_is_deterministic)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:885 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:905 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:906 (test_edges_between_columns_preserve_decomposability_but_break_determinism)`, `test/krrood_probabilistic_models_test/test_rx/test_product_unit.py:73 (test_is_deterministic)` (+2 more)

#### `Layer.log_truncated_of_simple_event`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L470-L490`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L470-L490) (21 LOC)

```python
@abstractmethod
def log_truncated_of_simple_event(self, event: SimpleEvent, query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation:** Truncate every node of this layer to a simple event.

The returned layer has exactly as many nodes, in the same order, as this layer,
so that the edges of the parents stay valid. Nodes that became impossible are
reported with a log-probability of `-inf` and are removed by the following
`prune` pass.

**Parameters:**
- `event`: `SimpleEvent` — The simple event to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation, which records the log- probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.log_truncated_of_simple_event`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.log_truncated_of_simple_event`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_simple_event`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_simple_event`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:562 (LayeredProbabilisticCircuit.truncated_root_of_simple_event)`

#### `Layer.can_truncate_in_one_batch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L492-L504`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L492-L504) (13 LOC)

```python
def can_truncate_in_one_batch(self, events: list[SimpleEvent], query: StructuralQuery) -> bool
```

**Explanation:** Only an input layer can change its type when it is truncated, so every other
layer can be truncated in one batch.

**Parameters:**
- `events`: `list[SimpleEvent]` — The simple events to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation.

**Returns:** `bool` — Whether `log_truncated_of_simple_events` can truncate this layer to all the events at once.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.can_truncate_in_one_batch`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.can_truncate_in_one_batch`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:589 (LayeredProbabilisticCircuit.can_truncate_in_one_batch)`

#### `Layer.log_truncated_of_simple_events`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L507-L531`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L507-L531) (25 LOC)

```python
@abstractmethod
def log_truncated_of_simple_events(self, events: list[SimpleEvent], query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation:** Abstract structural query truncating a layer simultaneously to `K = len(events)` simple events without increasing layer depth, placing node `i` truncated to event `k` at index `k * number_of_nodes + i`. Valid when `can_truncate_in_one_batch` holds across the DAG and records node log-probabilities in `query.log_probabilities` for subsequent pruning.

**Contract (Docstring):** Truncate this layer to several simple events at once.

The result holds one copy of every node per event: the node `i` truncated to the
`k`-th event sits at index `k * self.number_of_nodes + i`. Truncating to an
event with many simple sets this way keeps the number of *layers* constant and
grows the parameter blocks instead, where truncating once per simple set and
mixing the results produces one set of layers per simple set and takes the layered
representation apart.

Only valid if `can_truncate_in_one_batch` holds for every layer below.

**Parameters:**
- `events`: `list[SimpleEvent]` — The simple events to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation, which records the log-probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.log_truncated_of_simple_events`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.log_truncated_of_simple_events`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_truncated_of_simple_events`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_truncated_of_simple_events`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:612 (LayeredProbabilisticCircuit.truncated_root_of_simple_events)`

#### `Layer.log_conditional_of_point`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L534-L551`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L534-L551) (18 LOC)

```python
@abstractmethod
def log_conditional_of_point(self, point: PartialPointType, query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation:** Condition every node of this layer on a partial point.

See `log_truncated_of_simple_event` for the contract of the result.

**Parameters:**
- `point`: `PartialPointType` — The partial point.
- `query`: `StructuralQuery` — The arguments of the conditioning, which records the log- probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer and the log-probabilities of its nodes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.log_conditional_of_point`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.log_conditional_of_point`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.log_conditional_of_point`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.log_conditional_of_point`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:681 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1019 (LayeredProbabilisticCircuit.condition_on_point_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:167 (conditioned_on)`

#### `Layer.required_child_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L553-L563`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L553-L563) (11 LOC)

```python
def required_child_nodes(self, alive: NodeMask, log_probabilities: LogProbabilitiesOfLayers) -> list[tuple[Layer, NodeMask]]
```

**Explanation:** Determine which nodes of the direct children a set of live nodes still needs.

**Parameters:**
- `alive`: `NodeMask` — The live nodes of this layer.
- `log_probabilities`: `LogProbabilitiesOfLayers` — The log-probabilities of the structural query.

**Returns:** `list[tuple[Layer, NodeMask]]` — One `(child layer, mask)` pair per child layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.required_child_nodes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.required_child_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:603 (Layer.prune)`

#### `Layer.rebuild`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L566-L579`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L566-L579) (14 LOC)

```python
@abstractmethod
def rebuild(self, needed: dict[int, NodeMask], rebuilt: dict[int, Layer | None]) -> Layer | None
```

**Explanation:** Create the pruned version of this layer.

**Parameters:**
- `needed`: `dict[int, NodeMask]` — The live node mask of every layer, keyed by layer id.
- `rebuilt`: `dict[int, Layer | None]` — The already pruned child layers, keyed by the id of the original layer. A value of `None` marks a layer that lost all of its nodes.

**Returns:** `Layer | None` — The pruned layer, or `None` if no node survives.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.rebuild`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.rebuild`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.rebuild`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.rebuild`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:613 (Layer.prune)`

#### `Layer.prune`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L581-L615`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L581-L615) (35 LOC)

```python
def prune(self, log_probabilities: LogProbabilitiesOfLayers) -> Layer | None
```

**Explanation:** Eliminates all impossible (`-np.inf`) and unreachable nodes from the DAG rooted at `self` in two linear passes over `self.all_layers()`. First propagates boolean liveness masks top-down from the root by combining `needed[id(layer)]` with `log_probabilities.alive_nodes_of(layer)` and unioning `required_child_nodes` across all parents; then rebuilds surviving layers bottom-up via `layer.rebuild(needed, rebuilt)`, returning `None` if the root dies.

**Contract (Docstring):** Remove every impossible and every unreachable node of the circuit rooted here.

The pass first propagates liveness downwards, parents before children, so that a
layer shared by several parents is pruned once against the union of what its
parents need, and then rebuilds the layers bottom-up.

**Parameters:**
- `log_probabilities`: `LogProbabilitiesOfLayers` — The log-probabilities of the structural query that created this circuit.

**Returns:** `Layer | None` — The pruned circuit, or `None` if the root became impossible.

**Implementation Details:**
- Key calls: `id`, `reversed`, `layer.rebuild`, `needed.get`, `np.zeros`, `log_probabilities.alive_nodes_of`, `layer.required_child_nodes`, `np.ones`, `self.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:570 (LayeredProbabilisticCircuit.truncated_root_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:638 (LayeredProbabilisticCircuit.truncated_root_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:689 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1024 (LayeredProbabilisticCircuit.condition_on_point_in_place)`

#### `Layer.node_scopes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L618-L626`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L618-L626) (9 LOC)

```python
@abstractmethod
def node_scopes(self, *, width: int, cache: QueryCache | None=None) -> NodeVariableMask
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `width`: `int` — The number of variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `NodeVariableMask` — Whether every node of this layer has every variable in its scope.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.node_scopes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.node_scopes`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.node_scopes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:637 (Layer.nodes_over)`

#### `Layer.nodes_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L628-L637`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L628-L637) (10 LOC)

```python
def nodes_over(self, *, kept: VariableMask, cache: QueryCache | None=None) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `kept`: `VariableMask` — The variables of the circuit to keep.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `NodeMask` — Whether the scope of every node of this layer meets the kept variables, which are the nodes `marginal` keeps.

**Implementation Details:**
- Key calls: `self.node_scopes(width=len(kept), cache=cache)[:, kept].any`, `self.node_scopes`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:593 (ProductLayer.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:902 (SumLayer.marginal)`

#### `Layer.marginal`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L640-L654`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L640-L654) (15 LOC)

```python
@abstractmethod
def marginal(self, kept: VariableMask, cache: QueryCache | None=None) -> Layer | None
```

**Explanation:** Restrict this layer to a subset of the variables.

A node over none of the kept variables marginalizes to one: it is removed, and
the edges of the parents to it are dropped.

**Parameters:**
- `kept`: `VariableMask` — The variables of the circuit to keep.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `Layer | None` — The marginal of the nodes of `nodes_over`, in their order, or `None` if no node is over a kept variable.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.marginal`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.marginal`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.marginal`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.marginal`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:803 (LayeredProbabilisticCircuit.restrict_to_variables_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1050 (LayeredProbabilisticCircuit.remove_variables_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:173 (conditioned_on)`

#### `Layer.remap_variables`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L657-L664`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L657-L664) (8 LOC)

```python
@abstractmethod
def remap_variables(self, remap: VariableIndices, cache: QueryCache | None=None)
```

**Explanation:** Rewrite the variable indices of this layer in-place.

**Parameters:**
- `remap`: `VariableIndices` — An array that maps the old variable index to the new one.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.remap_variables`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.base.UnivariateInputLayer.remap_variables`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.remap_variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:758 (LayeredProbabilisticCircuit.restore_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:810 (LayeredProbabilisticCircuit.restrict_to_variables_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:860 (LayeredProbabilisticCircuit.update_variables)`

#### `Layer.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L666-L677`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L666-L677) (12 LOC)

```python
def simplify(self, cache: QueryCache | None=None) -> Layer
```

**Explanation:** Remove layers that have no effect on the represented distribution.

This collapses the identity sum and product layers that the structural queries
introduce. Nested layers of the same type are left alone: merging them would
have to fuse the parameter blocks of layers with different numbers of nodes.

**Parameters:**
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `Layer` — The simplified layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 1)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.simplify`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.simplify`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:574 (LayeredProbabilisticCircuit.truncated_root_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:642 (LayeredProbabilisticCircuit.truncated_root_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:832 (LayeredProbabilisticCircuit.simplify)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:176 (test_a_structural_query_of_a_jax_circuit_raises)`

#### `Layer.normalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L679-L684`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L679-L684) (6 LOC)

```python
def normalize(self)
```

**Explanation:** Normalize the weights of every sum layer of the circuit rooted here in-place.

**Implementation Details:**
- Key calls: `self.all_layers`, `layer.normalize_own`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:544 (LayeredProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:575 (LayeredProbabilisticCircuit.truncated_root_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:643 (LayeredProbabilisticCircuit.truncated_root_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:713 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:841 (LayeredProbabilisticCircuit.normalize)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:114 (LayeredProducts.stacked_copies)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:185 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:189 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`

#### `Layer.normalize_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L686-L689`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L686-L689) (4 LOC)

```python
def normalize_own(self)
```

**Explanation:** Normalize the parameters stored in this layer alone in-place.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.normalize_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.normalize_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:684 (Layer.normalize)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1093 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `Layer.apply_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L691-L698`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L691-L698) (8 LOC)

```python
def apply_translation(self, *, translation: VariableValues) -> None
```

**Explanation:** Translate the circuit rooted here in-place.

**Parameters:**
- `translation`: `VariableValues` — The translation per variable of the circuit.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.all_layers`, `layer.apply_translation_own`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:891 (LayeredProbabilisticCircuit.apply_translation)`

#### `Layer.apply_translation_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L700-L703`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L700-L703) (4 LOC)

```python
def apply_translation_own(self, *, translation: VariableValues) -> None
```

**Explanation:** Translate the parameters of this layer alone in-place.

**Parameters:**
- `translation`: `VariableValues`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.apply_translation_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.apply_translation_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:698 (Layer.apply_translation)`

#### `Layer.apply_scaling`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L705-L712`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L705-L712) (8 LOC)

```python
def apply_scaling(self, *, scaling: VariableValues) -> None
```

**Explanation:** Scale the circuit rooted here in-place.

**Parameters:**
- `scaling`: `VariableValues` — The scaling per variable of the circuit.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.all_layers`, `layer.apply_scaling_own`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:900 (LayeredProbabilisticCircuit.apply_scaling)`

#### `Layer.apply_scaling_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L714-L717`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L714-L717) (4 LOC)

```python
def apply_scaling_own(self, *, scaling: VariableValues) -> None
```

**Explanation:** Scale the parameters of this layer alone in-place.

**Parameters:**
- `scaling`: `VariableValues`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.apply_scaling_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.apply_scaling_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.apply_scaling_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.apply_scaling_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.apply_scaling_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.apply_scaling_own`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:712 (Layer.apply_scaling)`

#### `Layer.nodes_with_child_in`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L722-L728`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L722-L728) (7 LOC)

```python
@abstractmethod
def nodes_with_child_in(self, nodes_of_layers: dict[int, NodeMask]) -> NodeMask
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `nodes_of_layers`: `dict[int, NodeMask]` — Nodes of the layers below this layer, by the id of the layer. Every child layer must be a key.

**Returns:** `NodeMask` — The nodes of this layer that have one of these nodes as a child.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.nodes_with_child_in`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.nodes_with_child_in`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1036 (LayeredProbabilisticCircuit.lowest_product_nodes_over)`

#### `Layer.products_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L730-L735`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L730-L735) (6 LOC)

```python
def products_over(self, variables: VariableIndices) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `VariableIndices` — Indices of variables.

**Returns:** `NodeMask` — The product nodes of this layer that model all of the variables.

**Implementation Details:**
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.products_over`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1037 (LayeredProbabilisticCircuit.lowest_product_nodes_over)`

#### `Layer.mixture_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L737-L742`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L737-L742) (6 LOC)

```python
def mixture_components(self) -> list[tuple[Layer, int]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[tuple[Layer, int]]` — The child layer and node of every component this layer mixes, if it is a single sum node, otherwise nothing.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.mixture_components`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1063 (LayeredProbabilisticCircuit.root_mixture_components)`

#### `Layer.reset_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L744-L749`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L744-L749) (6 LOC)

```python
def reset_variables(self)
```

**Explanation:** Drop the cached scope of this layer so that it is recomputed on the next access.

A layer that caches no scope has nothing to drop.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.reset_variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:215 (LayeredProbabilisticCircuit.reset_scopes)`

#### `Layer.stacked`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L753-L764`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L753-L764) (12 LOC)

```python
@classmethod
@abstractmethod
def stacked(cls, copies: list[Self], stacked_child_layers: list[StackedLayer]) -> StackedLayer
```

**Explanation:** Join the copies of this layer from aligned copies of a layer graph into one
layer.

**Parameters:**
- `copies`: `list[Self]` — The copies of this layer, one per copy of the graph.
- `stacked_child_layers`: `list[StackedLayer]` — The stacked copies of every child layer.

**Returns:** `StackedLayer` — The copies as one layer.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.stacked`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.LeafLayer.stacked`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:200 (AlignedCopiesStacker.stack_unseen)`

#### `Layer.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L766-L767`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L766-L767) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats a concise layer identifier `f'{self.__class__.__name__}({self.number_of_nodes})'` for debugging and error messages.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `InnerLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L771-L944`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L771-L944) | **Bases:** `Layer`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 15 prod, 5 test

Abstract base class for the layers that have child layers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child_layers` | `list[Layer]` | *(required)* | The child layers of this layer.  The list is not copied. |
| `edges` | `EdgeMatrix` | *(required)* | The edges from the nodes of this layer to the nodes of its child layers.  The columns are the nodes of the child layers in order: the node `j` of the `i`-th child layer is the column `column_offsets[i] + j`. |
| `_variables_cache` | `VariableIndices \| None` | `field(default=None, init=False, repr=False)` | Cached indices of the variables in the scope of this layer. |

#### `InnerLayer.number_of_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L799-L800`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L799-L800) (2 LOC)

```python
@property
def number_of_nodes(self) -> int
```

**Explanation:** Read-only property returning `self.edges.shape.number_of_rows`.

**Returns:** `int` — The number of nodes in this layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (28 sites) (cross-pkg: 0, intra-pkg: 28, dynamic: 26, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_nodes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:84 (SumLayerToSumUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:107 (ProductLayerToProductUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:804 (InnerLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:862 (InnerLayer.node_scopes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:942 (InnerLayer.nodes_with_child_in)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:155 (ProductLayer.with_edges)` (+22 more)

#### `InnerLayer.validate_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L802-L808`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L802-L808) (7 LOC)

```python
def validate_own(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`):** Check the shapes of the parameters stored in this layer alone.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `ShapeMismatchError`, `MatrixShape2D`
- Raises: `ShapeMismatchError` (If a shape is inconsistent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.validate_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:299 (SumLayer.validate_own)`

#### `InnerLayer.reset_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L810-L811`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L810-L811) (2 LOC)

```python
def reset_variables(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.reset_variables`):** Drop the cached scope of this layer so that it is recomputed on the next access.

A layer that caches no scope has nothing to drop.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self._variables_cache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.reset_variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:835 (InnerLayer.remap_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:190 (ProductLayer.attach_child_layer)`

#### `InnerLayer.copy_with_child_layers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L813-L814`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L813-L814) (2 LOC)

```python
def copy_with_child_layers(self, child_layers: list[Layer]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_layers`: `list[Layer]` — Layers in the place of `child_layers`, with the same nodes.

**Returns:** `Self` — A copy of this layer that points to these child layers.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_child_layers`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:284 (Layer.copy_with_circuit_parameters)`

#### `InnerLayer.column_offsets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L817-L829`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L817-L829) (13 LOC)

```python
@property
def column_offsets(self) -> npt.NDArray[np.int64]
```

**Explanation:** Read-only property returning `np.concatenate([[0], np.cumsum([child_layer.number_of_nodes for child_layer in self.child_layers])]).astype(np.int64)`.

**Returns:** `npt.NDArray[np.int64]` — The first column of every child layer, followed by the number of columns, where the columns are the nodes of all child layers in order.

**Implementation Details:**
- Key calls: `np.concatenate([[0], np.cumsum([child_layer.number_of_nodes for child_layer in self.child_layers])]).astype`, `np.concatenate`, `np.cumsum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:805 (InnerLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:855 (InnerLayer.scopes_of_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:921 (InnerLayer.inner_layer_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:750 (SumLayer.log_truncated_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:759 (SumLayer.log_truncated_of_simple_events)`

#### `InnerLayer.remap_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L832-L835`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L832-L835) (4 LOC)

```python
@memoized
def remap_variables(self, remap: VariableIndices, cache: QueryCache | None=None)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.remap_variables`):** Rewrite the variable indices of this layer in-place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `remap`: `VariableIndices` — An array that maps the old variable index to the new one.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Implementation Details:**
- Key calls: `self.reset_variables`, `child_layer.remap_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.remap_variables`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:166 (LayeredProducts.conditioned_copy_factors)`

#### `InnerLayer.scopes_of_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L837-L856`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L837-L856) (20 LOC)

```python
def scopes_of_edges(self, *, width: int, cache: QueryCache | None=None) -> NodeVariableMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `width`: `int` — The number of variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `NodeVariableMask` — The scope of the child node of every edge, shape (#edges, width), the edges in the order of `inner_layer_edges`.

**Implementation Details:**
- Key calls: `np.concatenate`, `child_layer.node_scopes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:866 (InnerLayer.node_scopes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:233 (ProductLayer.is_decomposable_of_nodes)`

#### `InnerLayer.node_scopes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L859-L868`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L859-L868) (10 LOC)

```python
@memoized
def node_scopes(self, *, width: int, cache: QueryCache | None=None) -> NodeVariableMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `width`: `int` — The number of variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `NodeVariableMask` — Whether every node of this layer has every variable in its scope.

**Implementation Details:**
- Key calls: `np.logical_or.at`, `self.scopes_of_edges`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.node_scopes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:246 (ProductLayer.products_over)`

#### `InnerLayer.stacked`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L871-L874`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L871-L874) (4 LOC)

```python
@classmethod
def stacked(cls, copies: list[Self], stacked_child_layers: list[StackedLayer]) -> StackedLayer
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.stacked`):** Join the copies of this layer from aligned copies of a layer graph into one
layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `copies`: `list[Self]` — The copies of this layer, one per copy of the graph.
- `stacked_child_layers`: `list[StackedLayer]` — The stacked copies of every child layer.

**Returns:** `StackedLayer` — The copies as one layer.

**Implementation Details:**
- Key calls: `StackedLayer.of_inner_layer_copies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.stacked`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:200 (AlignedCopiesStacker.stack_unseen)`

#### `InnerLayer.has_equal_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L876-L886`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L876-L886) (11 LOC)

```python
def has_equal_edges(self, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A layer of the same type and shape.

**Returns:** `bool` — Whether both layers have the same edges, with the same weights.

**Implementation Details:**
- Key calls: `np.array_equal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.has_equal_edges`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:349 (SumLayer.has_equal_edges)`

#### `InnerLayer.store_edges_as`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L888-L899`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L888-L899) (12 LOC)

```python
def store_edges_as(self, edge_matrix_type: type[EdgeMatrix])
```

**Explanation:** Store the edges of this layer in a matrix of the given type, in place.

**Parameters:**
- `edge_matrix_type`: `type[EdgeMatrix]` — The type of edge matrix, for instance `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix` for a layer whose nodes are connected to most child nodes.

**Implementation Details:**
- Mutates state: `self.edges`
- Key calls: `self.__dict__.pop`, `edge_matrix_type.from_edge_positions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.store_edges_as`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:372 (SumLayer.store_edges_as)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:102 (MixtureOfProductsCase.circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:295 (test_storing_the_edges_in_another_matrix_keeps_the_log_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:116 (RandomSumProductNetworkCase.layered)`

#### `InnerLayer.with_edges`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L902-L913`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L902-L913) (12 LOC)

```python
@abstractmethod
def with_edges(self, child_layers: list[Layer], edges: InnerLayerEdges, copies: list[Self]) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers of the new layer.
- `edges`: `InnerLayerEdges` — The edges of the new layer, those of every copy as one block in the order of `copies`.
- `copies`: `list[Self]` — The layers whose edges are joined, this one among them, which give the weights of the edges.

**Returns:** `Self` — A layer of this type with these edges and one block of nodes per copy.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer.ProductLayer.with_edges`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.with_edges`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:100 (StackedLayer.of_inner_layer_copies)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:123 (StackedLayer.of_inner_layer_copies)`

#### `InnerLayer.inner_layer_edges`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L916-L926`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L916-L926) (11 LOC)

```python
@functools.cached_property
def inner_layer_edges(self) -> InnerLayerEdges
```

**Explanation:** Cached property returning `InnerLayerEdges(self.edges.rows, child_layer_indices, columns - offsets[child_layer_indices])`.

**Returns:** `InnerLayerEdges` — Every edge from a node of this layer to a node of one of its child layers, in the order of `edges`.

**Implementation Details:**
- Key calls: `InnerLayerEdges`, `np.searchsorted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (21 sites) (cross-pkg: 0, intra-pkg: 21, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:133 (FoldedChildLayers.edges_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:846 (InnerLayer.scopes_of_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:865 (InnerLayer.node_scopes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:881 (InnerLayer.has_equal_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:899 (InnerLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:932 (InnerLayer.iterate_edges)` (+15 more)

#### `InnerLayer.iterate_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L928-L932`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L928-L932) (5 LOC)

```python
def iterate_edges(self) -> Iterator[InnerLayerEdge]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[InnerLayerEdge]` — Yields every edge of `inner_layer_edges` one by one.

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:89 (SumLayerToSumUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:112 (ProductLayerToProductUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:327 (ProductLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:351 (ProductLayer.log_mode_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:390 (ProductLayer.sample_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:322 (SumLayer.component_supports)` (+3 more)

#### `InnerLayer.nodes_with_child_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L934-L944`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L934-L944) (11 LOC)

```python
def nodes_with_child_in(self, nodes_of_layers: dict[int, NodeMask]) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes_of_layers`: `dict[int, NodeMask]` — Nodes of the layers below this layer, by the id of the layer. Every child layer must be a key.

**Returns:** `NodeMask` — The nodes of this layer that have one of these nodes as a child.

**Implementation Details:**
- Key calls: `np.zeros`, `enumerate`, `id`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.nodes_with_child_in`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1036 (LayeredProbabilisticCircuit.lowest_product_nodes_over)`

### Class `LeafLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L948-L994`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L948-L994) | **Bases:** `Layer`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 8 prod, 2 test

Abstract base class for the layers without child layers, which hold the input
distributions of a layered circuit.

#### `LeafLayer.child_layers`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L955-L959`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L955-L959) (5 LOC)

```python
@property
def child_layers(self) -> list[Layer]
```

**Explanation:** Read-only property returning `[]`.

**Returns:** `list[Layer]` — An empty list. A leaf layer has no child layers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (57 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 57, tests: 16)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:87 (SumLayerToSumUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:110 (ProductLayerToProductUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:91 (CopiesNotAlignedError.misaligned_copies)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/exceptions.py:109 (CopiesNotAlignedError.structure_of_copy)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:136 (FoldedChildLayers.edges_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:194 (LayerFolding.__post_init__)` (+51 more)
- Test references: `test/krrood_probabilistic_models_test/test_orm/test_layered_circuit_storage.py:105 (test_a_layer_with_several_parents_is_stored_once)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:187 (test_the_root_region_has_a_sum_unit_per_category_of_the_predicted_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:94 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:95 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:96 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)` (+11 more)

#### `LeafLayer.copy_with_child_layers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L961-L962`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L961-L962) (2 LOC)

```python
def copy_with_child_layers(self, child_layers: list[Layer]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_layers`: `list[Layer]` — Layers in the place of `child_layers`, with the same nodes.

**Returns:** `Self` — A copy of this layer that points to these child layers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_child_layers`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:284 (Layer.copy_with_circuit_parameters)`

#### `LeafLayer.stacked`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L965-L968`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L965-L968) (4 LOC)

```python
@classmethod
def stacked(cls, copies: list[Self], stacked_child_layers: list[StackedLayer]) -> StackedLayer
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.stacked`):** Join the copies of this layer from aligned copies of a layer graph into one
layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `copies`: `list[Self]` — The copies of this layer, one per copy of the graph.
- `stacked_child_layers`: `list[StackedLayer]` — The stacked copies of every child layer.

**Returns:** `StackedLayer` — The copies as one layer.

**Implementation Details:**
- Key calls: `StackedLayer.from_leaf_layer_copies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.stacked`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:200 (AlignedCopiesStacker.stack_unseen)`

#### `LeafLayer.nodes_with_child_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L970-L971`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L970-L971) (2 LOC)

```python
def nodes_with_child_in(self, nodes_of_layers: dict[int, NodeMask]) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `nodes_of_layers`: `dict[int, NodeMask]` — Nodes of the layers below this layer, by the id of the layer. Every child layer must be a key.

**Returns:** `NodeMask` — The nodes of this layer that have one of these nodes as a child.

**Implementation Details:**
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.nodes_with_child_in`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1036 (LayeredProbabilisticCircuit.lowest_product_nodes_over)`

#### `LeafLayer.concatenate`

- **Kind:** `abstract_classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L975-L986`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L975-L986) (12 LOC)

```python
@classmethod
@abstractmethod
def concatenate(cls, *, layers: list[Self]) -> Self
```

**Explanation:** Join layers of this type over the same variables into one layer, the nodes of
`layers[k]` as one contiguous block.

Only layers that were truncated from the same layer are concatenated, which is
why the parameters that all nodes share may be taken from the first one.

**Parameters:**
- `layers`: `list[Self]` — The layers to join.

**Returns:** `Self` — The joined layer.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.GaussianLayer.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.concatenate`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_layer.MultivariateGaussianLayer.concatenate` (+1 more)

#### `LeafLayer.has_equal_parameters`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:L989-L994`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py#L989-L994) (6 LOC)

```python
@abstractmethod
def has_equal_parameters(self, *, other: Self) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `other`: `Self` — A layer that `concatenate` may join with this one.

**Returns:** `bool` — Whether every node of both layers has the same parameters.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.TruncatedBinomialLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.base.AbstractMultivariateGaussianLayer.has_equal_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.truncated_multivariate_gaussian_layer.TruncatedMultivariateGaussianLayer.has_equal_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:82 (StackedLayer.from_leaf_layer_copies)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:473 (TestEqualParametersOfEveryLeafLayerType.test_a_layer_has_the_parameters_of_its_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:482 (TestEqualParametersOfEveryLeafLayerType.test_a_changed_parameter_is_unequal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:493 (TestStackingCopiesOfLeafLayers.test_tables_of_different_types_are_unequal)`
