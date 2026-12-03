[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py) (201 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements JAX-compiled gradient descent for layered circuits via `TrainingState`, `JaxGradientDescent`, and `JaxGradientDescentTraining` using `optax` optimizers (defaulting to Adam at `1e-3`) with post-step parameter projection onto valid probabilistic manifolds.

> **Module docstring:** Training the parameters of a layered circuit by gradient descent with jax: the loss is a
pure function of the parameter arrays, so that `jax.grad` and `jax.jit`
apply.

## Contents

- **Classes:** [`TrainingState`](#class-trainingstate) (0 methods), [`JaxGradientDescent`](#class-jaxgradientdescent) (5 methods), [`JaxGradientDescentTraining`](#class-jaxgradientdescenttraining) (4 methods)

## Classes

### Class `TrainingState`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L44-L52`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L44-L52) | **Bases:** `JaxTrainingState` | **Decorators:** `@jax.tree_util.register_dataclass`, `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

The values one compiled gradient descent step reads and returns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `optimizer_state` | `optax.OptState` | *(required)* | The state of the optimizer after the last step. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JaxGradientDescent`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L59-L139`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L59-L139) | **Bases:** `GradientDescent[LayerType]`, `JaxCircuitParameterLearning[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 19 test

Gradient descent with jax, one compiled step per batch.

A circuit with torch parameters is trained the same way by
`krrood.probabilistic_models.learning.parameters.gradient_descent.torch_gradient_descent.TorchGradientDescent`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `optimizer` | `optax.GradientTransformation \| None` | `None` | The optimizer to use, Adam with a learning rate of 1e-3 if `None`. |

#### `JaxGradientDescent.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L74-L80`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L74-L80) (7 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Default the optimizer and record the parameters before training.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.optimizer`
- Key calls: `optax.adam`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.__post_init__, krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.__post_init__`, `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__`, `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.__post_init__`

#### `JaxGradientDescent.loss_of_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L82-L92`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L82-L92) (11 LOC)

```python
def loss_of_parameters(self, *, parameters: list[jax.Array], arguments: tuple[jax.Array, ...]) -> jax.Array
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[jax.Array]` — Arrays in the order of `initial_parameters`.
- `arguments`: `tuple[jax.Array, ...]` — The arrays the `loss` takes after the circuit.

**Returns:** `jax.Array` — The `loss` of the circuit with these parameter arrays.

**Implementation Details:**
- Key calls: `self.loss.evaluate`, `self.layer.copy_with_circuit_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:98 (JaxGradientDescent.step)`

#### `JaxGradientDescent.step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L94-L115`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L94-L115) (22 LOC)

```python
def step(self, *, state: TrainingState, batch: tuple[jax.Array, ...]) -> TrainingState
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `state`: `TrainingState` — The training state before the step.
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `TrainingState` — The training state after one step on the batch, with the loss of the batch before the step.

**Implementation Details:**
- Key calls: `TrainingState`, `self.layer.projected_circuit_parameters`, `jnp.where`, `zip`, `optax.apply_updates`, `self.optimizer.update`, `jax.value_and_grad(lambda parameters: self.loss_of_parameters(parameters=parameters, arguments=batch))`, `jax.value_and_grad`, `self.loss_of_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.step`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:176 (JaxGradientDescentTraining.__post_init__)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:667 (torch_parameters_after_training)`

#### `JaxGradientDescent.start_training`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L117-L128`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L117-L128) (12 LOC)

```python
def start_training(self, *, arguments: tuple[jax.Array, ...], mini_batches: MiniBatches) -> JaxGradientDescentTraining[LayerType]
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.start_training`):** Like `CircuitParameterLearning.start_training`, with the arrays the
`loss` takes after the circuit as `arguments`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `arguments`: `tuple[jax.Array, ...]`
- `mini_batches`: `MiniBatches`

**Returns:** `JaxGradientDescentTraining[LayerType]` — Returns `JaxGradientDescentTraining(arguments=arguments, mini_batches=mini_batches, learning=self, learning_rate_plateau=self.copied_learning_rate_plateau())`.

**Implementation Details:**
- Key calls: `JaxGradientDescentTraining`, `self.copied_learning_rate_plateau`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.start_training, krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 12)
- Overrides: `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.start_training`, `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/split_batch_training.py:61 (train_on_split_batches)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:89 (test_a_training_that_records_its_steps_is_freed_without_the_garbage_collector)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:505 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:344 (test_a_plateau_needs_an_optimizer_whose_learning_rate_can_change)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:365 (test_every_gradient_descent_training_records_epochs_in_its_own_plateau)` (+7 more)

#### `JaxGradientDescent.initial_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L130-L139`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L130-L139) (10 LOC)

```python
def initial_state(self) -> TrainingState
```

**Explanation:** Implementation defined in source.

**Returns:** `TrainingState` — The state before the first step: the parameters before training and a fresh optimizer state.

**Implementation Details:**
- Key calls: `TrainingState`, `self.optimizer.init`, `self.loss_before_any_step`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.initial_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.initial_state`

### Class `JaxGradientDescentTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L146-L201`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L146-L201) | **Bases:** `GradientDescentTraining[LayerType]`, `JaxCircuitParameterTraining[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Mini-batch training by `JaxGradientDescent`, one compiled step per batch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning` | `JaxGradientDescent[LayerType]` | *(required)* | The gradient descent whose steps are taken. |
| `compiled_step` | `CompiledStep` | `field(init=False)` | `JaxGradientDescent.step`, compiled. |
| `initial_learning_rate` | `jax.Array \| None` | `field(init=False, default=None)` | The learning rate before any reduction, `None` without a schedule. |

#### `JaxGradientDescentTraining.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L168-L186`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L168-L186) (19 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Compile the step.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.compiled_step`, `self.initial_learning_rate`
- Key calls: `isinstance`, `UnscheduledOptimizerError`, `CompiledStep.from_step`, `super().__post_init__`, `super`
- Raises: `UnscheduledOptimizerError` (If a schedule is given for an optimizer whose learning rate cannot be changed.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterTraining.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterTraining.__post_init__`

#### `JaxGradientDescentTraining.scale_learning_rate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L188-L191`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L188-L191) (4 LOC)

```python
def scale_learning_rate(self, *, scale: float) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scale`: `float` — The factor the initial learning rate is multiplied by from now.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.PlateauScheduledTraining.scale_learning_rate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.PlateauScheduledTraining.scale_learning_rate`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:388 (test_jax_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:418 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:664 (torch_parameters_after_training)`

#### `JaxGradientDescentTraining.step_on_batch`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L193-L194`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L193-L194) (2 LOC)

```python
def step_on_batch(self, *, batch: tuple[jax.Array, ...]) -> jax.Array
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`):** Update the parameters by one step on a batch.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `jax.Array` — The loss of the batch before the step, a float or a scalar array of the backend that may still be computed on its device.

**Implementation Details:**
- Key calls: `self.take_compiled_step`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:512 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:550 (test_a_jax_step_on_rows_learns_what_a_step_on_the_batch_of_those_rows_learns.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:595 (test_a_jax_step_reports_its_loss_as_a_jax_array)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:617 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:669 (torch_parameters_after_training)`

#### `JaxGradientDescentTraining.step_on_rows`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:L196-L201`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py#L196-L201) (6 LOC)

```python
def step_on_rows(self, *, rows: SampleRows) -> jax.Array
```

**Explanation:** On a single training device, the rows are gathered by the compiled step itself,
see `MiniBatchTraining.step_on_rows`.

**Parameters:**
- `rows`: `SampleRows` — The indices of the rows of the batch.

**Returns:** `jax.Array` — The loss of the batch before the step.

**Implementation Details:**
- Key calls: `self.take_compiled_step_on_rows`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_rows) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_rows`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:510 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:518 (test_a_step_on_rows_steps_on_the_batch_of_those_rows_of_every_argument)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:548 (test_a_jax_step_on_rows_learns_what_a_step_on_the_batch_of_those_rows_learns.trained_parameters)`
