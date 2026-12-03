[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py) (202 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Defines the backend-agnostic mini-batch parameter learning abstractions `TrainingRun`, `CircuitParameterTraining`, and `CircuitParameterLearning`. Coordinates device-even batch sizing (`largest_even_batch_size`), empirical memory probing (`step_memory`), and epoch-level training loops (`minimize_until_converged`) shared by both JAX and PyTorch EM and gradient-descent trainers.

> **Module docstring:** Learning the parameters of a layered circuit with a fixed structure on mini-batches, on
any array library that a subclass supports.

## Contents

- **Classes:** [`TrainingRun`](#class-trainingrun) (0 methods), [`CircuitParameterTraining`](#class-circuitparametertraining) (1 methods), [`CircuitParameterLearning`](#class-circuitparameterlearning) (8 methods)

## Classes

### Class `TrainingRun`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L40-L53`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L40-L53) | **Bases:** `Generic[LayerType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A circuit trained until convergence, with the losses of the epochs it took.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `trained_root` | `LayerType` | *(required)* | The root of the trained circuit. |
| `history` | `ConvergenceHistory` | *(required)* | The average loss of every epoch and whether training converged. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CircuitParameterTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L57-L76`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L57-L76) | **Bases:** `MiniBatchTraining`, `Generic[LayerType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 0 test

Mini-batch training of the parameters of a circuit by a
`CircuitParameterLearning`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning` | `CircuitParameterLearning[LayerType]` | *(required)* | The learning whose steps are taken and whose circuit is trained. |

#### `CircuitParameterTraining.trained_root`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L71-L76`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L71-L76) (6 LOC)

```python
@abstractmethod
def trained_root(self) -> LayerType
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `LayerType` — The root of a copy of the circuit with the parameters after the last step.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Overridden by: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterTraining.trained_root`, `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterTraining.trained_root`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:162 (CircuitParameterLearning.minimize_until_converged)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:200 (GradientDescent.minimize)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/split_batch_expectation_maximization.py:53 (main)`, `test/krrood_probabilistic_models_test/test_tensorized/split_batch_training.py:65 (train_on_split_batches)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:515 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`

### Class `CircuitParameterLearning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L83-L202`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L83-L202) | **Bases:** `Generic[LayerType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 0 test

Learns the parameters of the circuit rooted at a layer on mini-batches of training
arrays, with the array library of its subclass; the structure stays unchanged.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `LayerType` | *(required)* | The root of the circuit to train, which is left unchanged. |

#### `CircuitParameterLearning.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L94-L98`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L94-L98) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Prepare nothing; a subclass that records something of the circuit before
training extends it.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximization.__post_init__`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximization.__post_init__`, `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.__post_init__`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescent.__post_init__`, `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.__post_init__`, `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.__post_init__`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/tensorized_expectation_maximization.py:108 (TensorizedExpectationMaximization.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:161 (GradientDescent.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:76 (JaxCircuitParameterLearning.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:59 (TorchCircuitParameterLearning.__post_init__)`

#### `CircuitParameterLearning.start_training`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L101-L112`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L101-L112) (12 LOC)

```python
@abstractmethod
def start_training(self, *, arguments: tuple[BackendArray, ...], mini_batches: MiniBatches) -> CircuitParameterTraining[LayerType]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `arguments`: `tuple[BackendArray, ...]` — The training arrays, one row per training example each.
- `mini_batches`: `MiniBatches` — How the rows are split into the batches of every epoch.

**Returns:** `CircuitParameterTraining[LayerType]` — Training that starts from the parameters of the circuit.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximization.start_training`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.torch_expectation_maximization.TorchExpectationMaximization.start_training`, `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.start_training`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescent.start_training`, `krrood.probabilistic_models.learning.parameters.gradient_descent.torch_gradient_descent.TorchGradientDescent.start_training`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:155 (CircuitParameterLearning.minimize_until_converged)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:89 (test_a_training_that_records_its_steps_is_freed_without_the_garbage_collector)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:505 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:414 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:610 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:658 (torch_parameters_after_training)`

#### `CircuitParameterLearning.device_memory`

- **Kind:** `abstractmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L115-L119`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L115-L119) (5 LOC)

```python
@abstractmethod
def device_memory(self) -> DeviceMemory
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `DeviceMemory` — The memory of the device the parameters of the circuit are stored on.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.device_memory`, `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.device_memory`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:108 (test_a_jax_circuit_on_the_cpu_is_trained_in_host_memory)`

#### `CircuitParameterLearning.largest_even_batch_size`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L121-L127`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L121-L127) (7 LOC)

```python
def largest_even_batch_size(self, *, rows: int) -> int
```

**Explanation:** Returns the largest batch size at most `rows` that divides evenly across all training devices; on single-device backends this base implementation returns `rows` unchanged (overridden for multi-device sharding in JAX). Called by `experiments/circuit_learning/methods.py` (`TrainingContext.train_until_converged`).

**Parameters:**
- `rows`: `int` — The most rows a batch may have.

**Returns:** `int` — The most rows of at most `rows` that a step splits evenly across the devices it computes on, `rows` itself on one device.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.largest_even_batch_size`
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:236 (TrainingContext.train_until_converged)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/split_batch_training.py:70 (train_on_split_batches)`

#### `CircuitParameterLearning.probe_step_bytes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L130-L136`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L130-L136) (7 LOC)

```python
@abstractmethod
def probe_step_bytes(self, *, batch: tuple[BackendArray, ...]) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `batch`: `tuple[BackendArray, ...]` — The same rows of every training array.

**Returns:** `int` — The bytes one step on the batch allocates beyond what is in use before it; the parameters stay unchanged.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.probe_step_bytes`, `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.probe_step_bytes`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:199 (CircuitParameterLearning.measure_step)`

#### `CircuitParameterLearning.minimize_until_converged`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L138-L162`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L138-L162) (25 LOC)

```python
def minimize_until_converged(self, *arguments: BackendArray, convergence: Convergence | None=None, mini_batches: MiniBatches | None=None) -> TrainingRun[LayerType]
```

**Explanation:** High-level training entry point that runs mini-batch parameter optimization over `arguments` until `convergence` criteria are met. It initializes a stateful session via `self.start_training` (defaulting to single-batch `MiniBatches()`), executes epochs through `Convergence.history_until_converged`, and returns a `TrainingRun` containing `training.trained_root()` and the recorded `ConvergenceHistory`. Actively called cross-package in `experiments/circuit_learning/methods.py`.

**Contract (Docstring):** Train on shuffled mini-batches, one step per batch, until the average loss of an
epoch converges.

**Parameters:**
- `*arguments`: `BackendArray` — The training arrays, one row per training example each.
- `convergence`: `Convergence | None` = `None` — When training stops, `Convergence` with its defaults if `None`.
- `mini_batches`: `MiniBatches | None` = `None` — How the rows are split into the batches of every epoch, `MiniBatches` with its defaults, one batch of all rows, if `None`.

**Returns:** `TrainingRun[LayerType]` — The trained circuit and the losses of its epochs.

**Implementation Details:**
- Key calls: `TrainingRun`, `training.trained_root`, `(Convergence() if convergence is None else convergence).history_until_converged`, `Convergence`, `self.start_training`, `MiniBatches`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 8)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:239 (TrainingContext.train_until_converged)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:260 (test_full_batch_iterations_learn_the_parameters_of_host_expectation_maximization)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:299 (test_the_loss_of_an_epoch_is_the_negative_average_log_likelihood_before_it)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:330 (test_rows_impossible_under_the_circuit_are_left_out_as_by_the_host)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:378 (test_an_update_after_as_many_batches_as_an_epoch_has_is_a_full_batch_update.parameters_after_two_epochs)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:419 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update.root_after_one_update)` (+3 more)

#### `CircuitParameterLearning.step_memory`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L164-L187`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L164-L187) (24 LOC)

```python
def step_memory(self, *arguments: BackendArray, probe_rows: int=64) -> StepMemory
```

**Explanation:** Empirically estimates the per-step memory footprint (`StepMemory`) of training on `arguments` by probing progressively doubled batch sizes starting at `min(probe_rows, number_of_rows // 2)`. It advances `(smaller, larger)` via `self.measure_step` until `larger.step_bytes > smaller.step_bytes` (or all rows are reached) and fits the linear model via `StepMemory.from_two_probes`, enabling automatic OOM-safe batch sizing in `experiments/circuit_learning/methods.py`.

**Parameters:**
- `*arguments`: `BackendArray` — The training arrays, one row per training example each.
- `probe_rows`: `int` = `64` — The rows of the smallest batch a step is measured on; every further batch has twice the rows of the one before.

**Returns:** `StepMemory` — The line through the first two consecutive batches whose larger one needs more memory.

**Implementation Details:**
- Key calls: `StepMemory.from_two_probes`, `self.measure_step`, `max`, `min`
- Raises: `UnmeasurableStepMemoryError` (If no batch of up to all rows needs more memory than the one before it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 7)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:208 (TrainingContext.rows_per_step)`
- Test references: `test/experiments_test/circuit_learning_test/test_training_context.py:77 (context_fitting_rows)`, `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:120 (test_a_compiled_jax_step_needs_memory_for_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:165 (test_memory_that_shrinks_from_the_smallest_batches_is_probed_on_larger_ones)`, `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:190 (test_memory_that_never_grows_up_to_all_rows_is_unmeasurable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:233 (test_the_memory_of_a_torch_step_on_the_cpu_cannot_be_measured)` (+2 more)

#### `CircuitParameterLearning.measure_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:L189-L202`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py#L189-L202) (14 LOC)

```python
def measure_step(self, *, arguments: tuple[BackendArray, ...], rows: int) -> ProbeMeasurement
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `tuple[BackendArray, ...]` — The training arrays, one row per training example each.
- `rows`: `int` — The number of leading rows of every array the step is measured on.

**Returns:** `ProbeMeasurement` — The memory of a step on those rows.

**Implementation Details:**
- Key calls: `ProbeMeasurement`, `self.probe_step_bytes`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:175 (CircuitParameterLearning.step_memory)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:178 (CircuitParameterLearning.step_memory)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:185 (CircuitParameterLearning.step_memory)`
