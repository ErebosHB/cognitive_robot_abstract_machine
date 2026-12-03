[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.expectation_maximization.torch_expectation_maximization`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py) (192 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements PyTorch tensorized EM via `BatchStatistics`, `TorchExpectationMaximization`, and `TorchExpectationMaximizationTraining`. Differentiates `total_log_likelihood` with PyTorch autograd and accumulates sufficient statistics in place so each mini-batch step is compatible with CUDA graph capture and replay.

> **Module docstring:** Expectation maximization of the parameters of a layered circuit with torch: autograd
gives the statistics of a batch, which accumulate in place so that a step can be
recorded as a CUDA graph.

## Contents

- **Classes:** [`BatchStatistics`](#class-batchstatistics) (0 methods), [`TorchExpectationMaximization`](#class-torchexpectationmaximization) (4 methods), [`TorchExpectationMaximizationTraining`](#class-torchexpectationmaximizationtraining) (6 methods)

## Classes

### Class `BatchStatistics`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L36-L49`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L36-L49) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

What one autograd pass learns about the rows of a batch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `total_log_likelihood` | `torch.Tensor` | *(required)* | The sum of the log-likelihoods of the rows, without a gradient. |
| `statistics` | `list[SufficientStatistics]` | *(required)* | The sufficient statistics of every learned layer on the rows. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TorchExpectationMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L56-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L56-L110) | **Bases:** `TensorizedExpectationMaximization[LayerType]`, `TorchCircuitParameterLearning[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Expectation maximization with torch, one autograd pass per batch.

#### `TorchExpectationMaximization.zero_node_counts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L64-L72`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L64-L72) (9 LOC)

```python
def zero_node_counts(self) -> list[torch.Tensor]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[torch.Tensor]` — A zero for every node of every learned layer, on the device and in the floating point type of the parameters.

**Implementation Details:**
- Key calls: `torch.zeros`, `self.learned_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximization.zero_node_counts`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:79 (TorchExpectationMaximization.batch_statistics)`

#### `TorchExpectationMaximization.batch_statistics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L74-L92`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L74-L92) (19 LOC)

```python
def batch_statistics(self, *, data: torch.Tensor) -> BatchStatistics
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `torch.Tensor` — The rows of a batch.

**Returns:** `BatchStatistics` — What the circuit with the current parameters learns about the rows.

**Implementation Details:**
- Key calls: `torch.no_grad`, `BatchStatistics`, `total.detach`, `self.statistics_from_gradients`, `parameter.detach`, `list`, `len`, `torch.autograd.grad`, `self.total_log_likelihood`, `counts.requires_grad_` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:96 (TorchExpectationMaximization.compute_step_without_update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:154 (TorchExpectationMaximizationTraining.take_step)`

#### `TorchExpectationMaximization.compute_step_without_update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L94-L96`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L94-L96) (3 LOC)

```python
def compute_step_without_update(self, *, batch: tuple[torch.Tensor, ...]) -> None
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.compute_step_without_update`):** Compute everything a step on the batch computes, leaving the parameters and the
training state unchanged.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.batch_statistics`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.compute_step_without_update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.compute_step_without_update`

#### `TorchExpectationMaximization.start_training`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L98-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L98-L110) (13 LOC)

```python
def start_training(self, *, arguments: tuple[torch.Tensor, ...], mini_batches: MiniBatches) -> TorchExpectationMaximizationTraining[LayerType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `tuple[torch.Tensor, ...]` — The training arrays, one row per training example each.
- `mini_batches`: `MiniBatches` — How the rows are split into the batches of every epoch.

**Returns:** `TorchExpectationMaximizationTraining[LayerType]` — Training that starts from the parameters of the circuit.

**Implementation Details:**
- Key calls: `TorchExpectationMaximizationTraining`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:89 (test_a_training_that_records_its_steps_is_freed_without_the_garbage_collector)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:505 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:414 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:610 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:658 (torch_parameters_after_training)`

### Class `TorchExpectationMaximizationTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L117-L192`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L117-L192) | **Bases:** `TensorizedExpectationMaximizationTraining[LayerType]`, `TorchCircuitParameterTraining[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Mini-batch training by `TorchExpectationMaximization`, its statistics and
parameters updated in place.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning` | `TorchExpectationMaximization[LayerType]` | *(required)* | The expectation maximization whose parameters are updated. |
| `statistics` | `list[SufficientStatistics]` | `field(init=False)` | The sufficient statistics of every learned layer since the last update. |

#### `TorchExpectationMaximizationTraining.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L136-L145`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L136-L145) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Start without statistics.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.statistics`
- Key calls: `torch.no_grad`, `self.learning.zero_statistics`, `parameter.detach`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TorchExpectationMaximizationTraining.take_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L147-L161`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L147-L161) (15 LOC)

```python
def take_step(self, *, batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `torch.Tensor` — The loss of the batch, whose statistics are added to `statistics`.

**Implementation Details:**
- Key calls: `torch.no_grad`, `zip`, `accumulated_array.add_`, `self.learning.batch_statistics`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:169 (TorchExpectationMaximizationTraining.take_step_and_update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:174 (TorchExpectationMaximizationTraining.accumulate_statistics)`

#### `TorchExpectationMaximizationTraining.take_step_and_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L163-L171`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L163-L171) (9 LOC)

```python
def take_step_and_update(self, *, batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `torch.Tensor` — The loss of `take_step` on the batch, after which the parameters are updated.

**Implementation Details:**
- Key calls: `self.update_parameters`, `self.take_step`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:179 (TorchExpectationMaximizationTraining.accumulate_statistics_and_update)`

#### `TorchExpectationMaximizationTraining.accumulate_statistics`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L173-L174`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L173-L174) (2 LOC)

```python
def accumulate_statistics(self, *, batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics`):** Add the sufficient statistics of a batch to those since the last update.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `torch.Tensor` — The negative average log-likelihood of the rows of the batch, a scalar array of the backend.

**Implementation Details:**
- Key calls: `self.take_step_or_replay`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics`

#### `TorchExpectationMaximizationTraining.accumulate_statistics_and_update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L176-L179`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L176-L179) (4 LOC)

```python
def accumulate_statistics_and_update(self, *, batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics_and_update`):** Add the sufficient statistics of a batch and update the parameters from all
statistics since the last update, starting to accumulate anew.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `torch.Tensor` — The negative average log-likelihood of the rows of the batch before the update, a scalar array of the backend.

**Implementation Details:**
- Key calls: `self.take_step_or_replay`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics_and_update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics_and_update`

#### `TorchExpectationMaximizationTraining.update_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:L181-L192`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py#L181-L192) (12 LOC)

```python
def update_parameters(self) -> None
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.update_parameters`):** Update the parameters from the statistics since the last update and start
accumulating anew.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `torch.no_grad`, `self.learning.maximized_circuit_parameters`, `parameter.detach`, `zip`, `parameter.copy_`, `array.zero_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.update_parameters`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:170 (TorchExpectationMaximizationTraining.take_step_and_update)`
