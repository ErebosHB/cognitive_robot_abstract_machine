[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.gradient_descent.torch_gradient_descent`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py) (163 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements PyTorch gradient descent via `TorchGradientDescent` and `TorchGradientDescentTraining`, optimizing leaf parameter tensors with a PyTorch optimizer (capturable when CUDA-graph replay is enabled), masking structural zero-probability entries to `-inf`, and projecting parameters after each step.

> **Module docstring:** Training the parameters of a tensorized circuit with torch: the parameter arrays are
leaf tensors of a torch optimizer and the loss is differentiated by autograd.

## Contents

- **Classes:** [`TorchGradientDescent`](#class-torchgradientdescent) (3 methods), [`TorchGradientDescentTraining`](#class-torchgradientdescenttraining) (3 methods)

## Classes

### Class `TorchGradientDescent`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L33-L122`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L33-L122) | **Bases:** `GradientDescent[LayerType]`, `TorchCircuitParameterLearning[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Gradient descent with torch, one optimizer step per batch, after which the
parameters are projected onto valid parameters with
`projected_circuit_parameters`.

A recorded step needs an optimizer that accepts `capturable`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning_rate` | `float` | `0.001` | The learning rate of the optimizer. |
| `optimizer_type` | `type[torch.optim.Optimizer]` | `torch.optim.Adam` | The torch optimizer to use. |

#### `TorchGradientDescent.start_training`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L54-L79`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L54-L79) (26 LOC)

```python
def start_training(self, *, arguments: tuple[torch.Tensor, ...], mini_batches: MiniBatches) -> TorchGradientDescentTraining[LayerType]
```

**Explanation:** Initializes a `TorchGradientDescentTraining` session for `arguments` and `mini_batches`. Instantiates `self.optimizer_type` over `self.parameters` — passing a device-resident scalar `lr` tensor with `capturable=True` whenever `self.replays_recorded_steps` (CUDA graphs) is enabled, or a plain float `lr` otherwise — together with a fresh copy of the learning-rate plateau scheduler.

**Inherited Contract (`krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.start_training`):** Like `CircuitParameterLearning.start_training`, with the arrays the
`loss` takes after the circuit as `arguments`.

**Parameters:**
- `arguments`: `tuple[torch.Tensor, ...]`
- `mini_batches`: `MiniBatches`

**Returns:** `TorchGradientDescentTraining[LayerType]`

**Implementation Details:**
- Key calls: `TorchGradientDescentTraining`, `self.optimizer_type`, `torch.tensor`, `self.copied_learning_rate_plateau`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.start_training, krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.learning.parameters.gradient_descent.gradient_descent.GradientDescent.start_training`, `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:89 (test_a_training_that_records_its_steps_is_freed_without_the_garbage_collector)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:505 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:414 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:610 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:658 (torch_parameters_after_training)`

#### `TorchGradientDescent.compute_step_without_update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L81-L91`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L81-L91) (11 LOC)

```python
def compute_step_without_update(self, *, batch: tuple[torch.Tensor, ...]) -> None
```

**Explanation:** The loss and its gradient on the batch, see
`TorchCircuitParameterLearning.compute_step_without_update`; the gradient
is discarded afterwards.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.loss.evaluate(self.layer.copy_with_circuit_parameters(parameters=self.parameters), *batch).backward`, `self.loss.evaluate`, `self.layer.copy_with_circuit_parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.compute_step_without_update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning.TorchCircuitParameterLearning.compute_step_without_update`

#### `TorchGradientDescent.step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L93-L122`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L93-L122) (30 LOC)

```python
def step(self, *, optimizer: torch.optim.Optimizer, arguments: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation:** Performs a single projected gradient-descent optimization step in PyTorch on `arguments`. Zeros gradients, evaluates `self.loss.evaluate` on `self.layer` rebound with `self.parameters`, runs `loss.backward()` and `optimizer.step()`, then under `torch.no_grad()` restores structural `-inf` masks on `self.zero_probability_entries` and copies back `projected_circuit_parameters`, returning `loss.detach()`.

**Contract (Docstring):** Update the parameters by one optimizer step and project them onto valid
parameters.

**Parameters:**
- `optimizer`: `torch.optim.Optimizer` — The optimizer of `parameters`.
- `arguments`: `tuple[torch.Tensor, ...]` — The tensors the `loss` takes after the circuit.

**Returns:** `torch.Tensor` — The loss of the parameters before the step, a scalar tensor without a gradient on the device of the parameters.

**Implementation Details:**
- Key calls: `loss.detach`, `torch.no_grad`, `zip`, `parameter.masked_fill_`, `self.layer.projected_circuit_parameters`, `parameter.copy_`, `optimizer.step`, `loss.backward`, `self.loss.evaluate`, `self.layer.copy_with_circuit_parameters` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:151 (TorchGradientDescentTraining.take_step)`

### Class `TorchGradientDescentTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L129-L163`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L129-L163) | **Bases:** `GradientDescentTraining[LayerType]`, `TorchCircuitParameterTraining[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Mini-batch training by `TorchGradientDescent`, one optimizer step per batch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning` | `TorchGradientDescent[LayerType]` | *(required)* | The gradient descent whose parameters are updated. |
| `optimizer` | `torch.optim.Optimizer` | *(required)* | The optimizer of the parameters of `learning`. |

#### `TorchGradientDescentTraining.take_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L146-L151`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L146-L151) (6 LOC)

```python
def take_step(self, *, batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `torch.Tensor` — The loss of the batch before one optimizer step on it.

**Implementation Details:**
- Key calls: `self.learning.step`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:154 (TorchGradientDescentTraining.step_on_batch)`

#### `TorchGradientDescentTraining.step_on_batch`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L153-L154`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L153-L154) (2 LOC)

```python
def step_on_batch(self, *, batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`):** Update the parameters by one step on a batch.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `torch.Tensor` — The loss of the batch before the step, a float or a scalar array of the backend that may still be computed on its device.

**Implementation Details:**
- Key calls: `self.take_step_or_replay`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_batch`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:512 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:617 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:669 (torch_parameters_after_training)`

#### `TorchGradientDescentTraining.scale_learning_rate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:L156-L163`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py#L156-L163) (8 LOC)

```python
def scale_learning_rate(self, *, scale: float) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scale`: `float` — The factor the initial learning rate is multiplied by from now.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `group['lr'].fill_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.PlateauScheduledTraining.scale_learning_rate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.PlateauScheduledTraining.scale_learning_rate`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:418 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:664 (torch_parameters_after_training)`
