[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py) (107 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract generic mixin `HasParameterArrays[ArrayType, FloatingPointType]` inherited by layers and parameter containers whose numeric queries run on whatever Array API backend owns their `parameters`. Caches backend `namespace`, `floating_point_type`, and `device`, keeps structural arrays on NumPy host memory, and exposes `host_copy` (cross-package active in `experiments/circuit_learning/evaluation.py`) to transfer PyTorch, CuPy, JAX, or NumPy arrays back to host NumPy arrays.

> **Module docstring:** The parameter arrays of a part of a layered circuit and the array backend they belong
to.

## Contents

- **Classes:** [`HasParameterArrays`](#class-hasparameterarrays) (6 methods)

## Classes

### Class `HasParameterArrays`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:L36-L107`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py#L36-L107) | **Bases:** `Generic[ArrayType, FloatingPointType]`, `SubClassSafeGeneric`, `DataclassDeepcopyMixin`, `ABC` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 14 prod, 14 test

Base class for the parts of a layered circuit whose numeric queries compute with the
array backend of their parameters.

Everything else it stores is structure, numpy on the host. A deep copy copies only
the constructor fields, so it looks up the backend anew. Annotate a part of one
backend as, for instance, `HasParameterArrays[jax.Array]`.

#### `HasParameterArrays.parameters`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:L53-L58`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py#L53-L58) (6 LOC)

```python
@property
@abstractmethod
def parameters(self) -> list[ArrayType]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[ArrayType]` — The parameter arrays, the only arrays an array backend may replace. All of them belong to one backend.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 8)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:75 (HasParameterArrays.floating_point_type)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:83 (HasParameterArrays.device)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:107 (HasParameterArrays.namespace)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:107 (DiscreteLayer.parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:68 (parameters_shifted)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:81 (test_circuit_parameters_hold_the_parameters_of_every_layer_once)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:80 (test_circuit_parameters_hold_the_parameters_of_every_layer_once)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:136 (test_converting_to_jax_and_back_keeps_the_log_likelihood)` (+3 more)

#### `HasParameterArrays.copy_with_parameters`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:L61-L67`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py#L61-L67) (7 LOC)

```python
@abstractmethod
def copy_with_parameters(self, *, parameters: list[ArrayType]) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `parameters`: `list[ArrayType]` — Arrays of one backend in the order and with the shapes of `parameters`.

**Returns:** `Self` — A copy of this part with these parameter arrays, sharing its structure.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer.SumLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.binomial_layer.BinomialLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.continuous_layer_with_density.ContinuousLayerWithConstrainedSupport.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.dirac_delta_layer.DiracDeltaLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.discrete_layer.DiscreteLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.gaussian_layer.TruncatedGaussianLayer.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.DenseProbabilityTable.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.probability_table.SparseProbabilityTable.copy_with_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:111 (DiscreteLayer.copy_with_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:110 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:117 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:260 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:293 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)` (+1 more)

#### `HasParameterArrays.floating_point_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:L70-L75`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py#L70-L75) (6 LOC)

```python
@functools.cached_property
def floating_point_type(self) -> FloatingPointType
```

**Explanation:** Cached property returning `self.namespace.result_type(*self.parameters)`.

**Returns:** `FloatingPointType` — The floating point type of the parameters, which the numeric queries compute in.

**Implementation Details:**
- Key calls: `self.namespace.result_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 2, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:178 (UnivariateInputLayer.float_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:284 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:324 (UnivariateInputLayer.moment_of_nodes_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:598 (AbstractContinuousLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:604 (AbstractContinuousLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:214 (BinomialLayer.backend_array)` (+4 more)
- Test references: `test/experiments_test/circuit_learning_test/test_settings.py:95 (test_block_edges_are_stored_as_block_edge_matrices)`

#### `HasParameterArrays.device`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:L78-L83`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py#L78-L83) (6 LOC)

```python
@functools.cached_property
def device(self) -> Any
```

**Explanation:** Cached property returning `array_api_compat.device(self.parameters[0])`.

**Returns:** `Any` — The device of the parameters, which the arrays a numeric query creates are placed on.

**Implementation Details:**
- Key calls: `array_api_compat.device`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (19 sites) (cross-pkg: 0, intra-pkg: 19, dynamic: 22, tests: 16)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:178 (UnivariateInputLayer.float_column)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:285 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:293 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:324 (UnivariateInputLayer.moment_of_nodes_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:598 (AbstractContinuousLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:605 (AbstractContinuousLayer.probability_of_simple_event_of_nodes)` (+13 more)
- Test references: `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:139 (test_the_autoencoder_trains_on_the_device_of_the_setting)`, `test/experiments_test/circuit_learning_test/test_settings.py:94 (test_block_edges_are_stored_as_block_edge_matrices)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:158 (test_autoencoder_inputs_are_on_the_torch_device_of_the_distillation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:56 (test_torch_tensors_are_indexed_with_one_copy_on_their_device)`, `test/robokudo_test/test_zero_shot_classification/test_clip_annotator.py:67 (DeviceRecordingEncoding.to)` (+11 more)

#### `HasParameterArrays.host_copy`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:L86-L95`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py#L86-L95) (10 LOC)

```python
@staticmethod
def host_copy(array: ArrayType) -> np.ndarray
```

**Explanation:** Converts a `BackendArray` from any supported backend and device into a host `numpy.ndarray`: calls `array.detach().cpu().numpy()` for PyTorch tensors, `array.get()` for CuPy arrays, and `np.asarray(array)` for NumPy/JAX arrays. Actively used both internally (serialization, `to_namespace`) and cross-package in `experiments/circuit_learning/evaluation.py`.

**Parameters:**
- `array`: `ArrayType` — An array of any backend, on any device.

**Returns:** `np.ndarray` — The values of the array as a numpy array.

**Implementation Details:**
- Key calls: `np.asarray`, `is_cupy_array`, `array.get`, `is_torch_array`, `array.detach().cpu().numpy`, `array.detach().cpu`, `array.detach`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 11, dynamic: 0, tests: 10)
- Cross-package callers: `experiments/src/experiments/circuit_learning/evaluation.py:81 (ChunkedLogLikelihoodEvaluation.compute_chunk_log_likelihoods)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py:39 (BackendArrayType.process_bind_param)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:68 (BackendArrayJSONSerializer.to_json)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:119 (BinomialLayer.validate_own)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:350 (BinomialLayer.sample_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:384 (BinomialLayer.log_truncated_to_successes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:417 (BinomialLayer.node_distribution)` (+5 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:201 (comparable_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:474 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:471 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:468 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:463 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)` (+5 more)

#### `HasParameterArrays.namespace`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:L98-L107`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py#L98-L107) (10 LOC)

```python
@functools.cached_property
def namespace(self) -> ModuleType
```

**Explanation:** > **Note:**
    It is looked up once per object. Parameters replaced by arrays of another
    backend need a new object, such as one `dataclasses.replace` makes.

**Returns:** `ModuleType` — The Array API namespace of the backend of the parameters, which the numeric queries compute with.

**Implementation Details:**
- Key calls: `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (83 sites) (cross-pkg: 0, intra-pkg: 83, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/has_parameter_arrays.py:75 (HasParameterArrays.floating_point_type)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:422 (SumLayer.normalized_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:421 (SumLayer.normalized_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:441 (SumLayer._weighted_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:474 (SumLayer.log_weighted_sum)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:512 (SumLayer.probability_of_simple_event_of_nodes)` (+77 more)
