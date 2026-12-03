[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py) (200 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 5 classes, 0 top-level functions, 8 total functions/methods (7 active, 1 test-only, 0 unreferenced)

## Overview

Defines differentiable circuit loss functions (`Loss`, `AverageNegativeLogLikelihood`, `CrossEntropy`) and backend-independent `GradientDescent` / `GradientDescentTraining` base classes supporting learning-rate plateau scheduling.

> **Module docstring:** Training the parameters of a layered circuit by gradient descent, with a loss that is a
pure function of the parameter arrays, on any array library that a subclass of
`GradientDescent` supports.

## Contents

- **Classes:** [`Loss`](#class-loss) (1 methods), [`AverageNegativeLogLikelihood`](#class-averagenegativeloglikelihood) (1 methods), [`CrossEntropy`](#class-crossentropy) (2 methods), [`GradientDescentTraining`](#class-gradientdescenttraining) (0 methods), [`GradientDescent`](#class-gradientdescent) (4 methods)

## Classes

### Class `Loss`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L40-L52`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L40-L52) | **Bases:** `Generic[LayerType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

A scalar loss of the circuit rooted at a layer, computed on any array backend.

#### `Loss.evaluate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L46-L52`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L46-L52) (7 LOC)

```python
@abstractmethod
def evaluate(self, layer: LayerType, *arguments: BackendArray) -> BackendArray
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `layer`: `LayerType` — The root of the circuit to evaluate.
- `*arguments`: `BackendArray` — The arrays the loss is computed on, such as data and labels.

**Returns:** `BackendArray` — The scalar loss of the circuit on the arguments.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.AverageNegativeLogLikelihood.evaluate`, `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.CrossEntropy.evaluate`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:90 (JaxGradientDescent.loss_of_parameters)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:87 (TorchGradientDescent.compute_step_without_update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:106 (TorchGradientDescent.step)`

### Class `AverageNegativeLogLikelihood`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L56-L63`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L56-L63) | **Bases:** `Loss[LayerType]` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 26 test

The negative average log-likelihood of the data under the nodes of the root.

#### `AverageNegativeLogLikelihood.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L61-L63`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L61-L63) (3 LOC)

```python
def evaluate(self, layer: LayerType, data: BackendArray) -> BackendArray
```

**Explanation:** Evaluates the negative mean log-likelihood loss `-mean(layer.log_likelihood_of_nodes(events=data))` using Array API `array_namespace` dispatch so the same loss works transparently on NumPy, JAX, and PyTorch tensors.

**Parameters:**
- `layer`: `LayerType` — The root of the circuit to evaluate.
- `data`: `BackendArray`

**Returns:** `BackendArray` — The scalar loss of the circuit on the arguments.

**Implementation Details:**
- Key calls: `array_namespace(log_likelihoods).mean`, `array_namespace`, `layer.log_likelihood_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.Loss.evaluate`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/methods.py:888 (LearnSumProductNetworkByValidation.candidates)`

### Class `CrossEntropy`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L67-L117`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L67-L117) | **Bases:** `Loss[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

The average negative log-probability of the category of the predicted variable in
each row given its other values, the discriminative loss of a RAT-SPN classifier
(Peharz et al., 2019, equation 4) with the prior the circuit holds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `predicted_column` | `int` | *(required)* | The column of the predicted variable in the encoded data. |
| `number_of_categories` | `int` | *(required)* | The number of categories of the predicted variable, encoded as their positions in its domain. |

#### `CrossEntropy.from_predicted_variable`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L86-L98`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L86-L98) (13 LOC)

```python
@classmethod
def from_predicted_variable(cls, *, predicted_variable: Symbolic, variables: SortedSet) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `predicted_variable`: `Symbolic` — The symbolic variable the circuit classifies into.
- `variables`: `SortedSet` — The variables of the circuit, which include the predicted variable.

**Returns:** `Self` — The cross entropy of the predicted variable of the circuit.

**Implementation Details:**
- Key calls: `cls`, `variables.index`, `len`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:272 (test_cross_entropy_is_the_negative_log_probability_of_the_category_given_the_rest)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:289 (test_the_cross_entropy_of_a_torch_circuit_is_the_one_of_its_jax_circuit)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:310 (test_a_trained_classifying_circuit_separates_two_categories)`

#### `CrossEntropy.evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L100-L117`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L100-L117) (18 LOC)

```python
def evaluate(self, layer: LayerType, data: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `LayerType` — The root of the circuit to evaluate.
- `data`: `BackendArray`

**Returns:** `BackendArray` — The scalar loss of the circuit on the arguments.

**Implementation Details:**
- Key calls: `namespace.mean`, `functools.reduce`, `layer.log_likelihood_of_nodes`, `namespace.where`, `namespace.full_like`, `range`, `namespace.arange`, `array_api_compat.device`, `namespace.asarray`, `array_namespace`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.Loss.evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.Loss.evaluate`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:277 (test_cross_entropy_is_the_negative_log_probability_of_the_category_given_the_rest)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:297 (test_the_cross_entropy_of_a_torch_circuit_is_the_one_of_its_jax_circuit)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:296 (test_the_cross_entropy_of_a_torch_circuit_is_the_one_of_its_jax_circuit)`

### Class `GradientDescentTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L124-L129`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L124-L129) | **Bases:** `PlateauScheduledTraining`, `CircuitParameterTraining[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Mini-batch training of the parameters of a circuit by a `GradientDescent`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GradientDescent`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L133-L200`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L133-L200) | **Bases:** `CircuitParameterLearning[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Minimizes a loss of the circuit rooted at a layer by gradient descent, with the
array library of its subclass, on the flat list of the layer's
`circuit_parameters`, projected onto valid parameters after every step.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `loss` | `Loss[LayerType]` | *(required)* | The loss to minimize. |
| `learning_rate_plateau` | `LearningRatePlateau \| None` | `None` | The schedule of the learning rate, copied for every training, a constant learning rate if `None`. |
| `zero_probability_entries` | `list[BackendArray]` | `field(init=False)` | Where every parameter array is `-inf` before training, a log-probability or log- weight of zero probability, which training keeps. |

#### `GradientDescent.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L157-L165`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L157-L165) (9 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Record the `zero_probability_entries` of the circuit.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.zero_probability_entries`
- Key calls: `array_namespace(parameter).isinf`, `array_namespace`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__`
- Overridden by: `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescent.__post_init__`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:78 (JaxGradientDescent.__post_init__)`

#### `GradientDescent.start_training`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L168-L178`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L168-L178) (11 LOC)

```python
@abstractmethod
def start_training(self, *, arguments: tuple[BackendArray, ...], mini_batches: MiniBatches) -> GradientDescentTraining[LayerType]
```

**Explanation:** Like `CircuitParameterLearning.start_training`, with the arrays the
`loss` takes after the circuit as `arguments`.

**Parameters:**
- `arguments`: `tuple[BackendArray, ...]` — The training arrays, one row per training example each.
- `mini_batches`: `MiniBatches` — How the rows are split into the batches of every epoch.

**Returns:** `GradientDescentTraining[LayerType]` — Training that starts from the parameters of the circuit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training`
- Overridden by: `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescent.start_training`, `krrood.probabilistic_models.learning.parameters.gradient_descent.torch_gradient_descent.TorchGradientDescent.start_training`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:195 (GradientDescent.minimize)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:89 (test_a_training_that_records_its_steps_is_freed_without_the_garbage_collector)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:505 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:414 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:610 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:658 (torch_parameters_after_training)`

#### `GradientDescent.copied_learning_rate_plateau`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L180-L187`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L180-L187) (8 LOC)

```python
def copied_learning_rate_plateau(self) -> LearningRatePlateau | None
```

**Explanation:** Implementation defined in source.

**Returns:** `LearningRatePlateau | None` — A copy of `learning_rate_plateau` that no epoch was recorded in yet, `None` for a constant learning rate.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:127 (JaxGradientDescent.start_training)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:78 (TorchGradientDescent.start_training)`

#### `GradientDescent.minimize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:L189-L200`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py#L189-L200) (12 LOC)

```python
def minimize(self, *arguments: BackendArray, epochs: int) -> LayerType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*arguments`: `BackendArray` — The arrays the `loss` takes after the circuit.
- `epochs`: `int` — The number of epochs, one step on all rows each.

**Returns:** `LayerType` — The root of the trained circuit.

**Implementation Details:**
- Key calls: `training.trained_root`, `float`, `training.step_on_batch`, `progress_bar.set_postfix_str`, `tqdm.tqdm`, `range`, `self.start_training`, `MiniBatches`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:377 (LayeredProbabilisticCircuit.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:262 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:298 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:323 (test_training_a_categorical_layer_learns_the_frequencies_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:338 (test_training_a_gaussian_layer_learns_the_spread_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:365 (test_training_with_weight_decay_keeps_zero_probability_weights)`
