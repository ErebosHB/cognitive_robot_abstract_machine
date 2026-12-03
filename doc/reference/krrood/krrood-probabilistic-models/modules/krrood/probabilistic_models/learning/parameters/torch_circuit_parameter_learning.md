[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.torch_circuit_parameter_learning`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py) (357 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 7 classes, 0 top-level functions, 14 total functions/methods (13 active, 1 test-only, 0 unreferenced)

## Overview

Provides the shared PyTorch execution infrastructure (`TorchCircuitParameterLearning`, `TorchCircuitParameterTraining`, `BatchShape`, `RecordedStepKey`, `RecordedTrainingStep`, `PausedGarbageCollection`, `TorchDeviceType`), including CUDA graph capture/replay per batch shape and CUDA peak-memory probing.

> **Module docstring:** Learning the parameters of a layered circuit with torch: the parameter arrays are leaf
tensors that every step updates in place, and a step on a CUDA device may be recorded as
a CUDA graph and replayed.

## Contents

- **Classes:** [`TorchCircuitParameterLearning`](#class-torchcircuitparameterlearning) (5 methods), [`TorchCircuitParameterTraining`](#class-torchcircuitparametertraining) (2 methods), [`BatchShape`](#class-batchshape) (1 methods), [`RecordedStepKey`](#class-recordedstepkey) (0 methods), [`RecordedTrainingStep`](#class-recordedtrainingstep) (3 methods), [`PausedGarbageCollection`](#class-pausedgarbagecollection) (2 methods), [`TorchDeviceType`](#class-torchdevicetype) (1 methods)

## Classes

### Class `TorchCircuitParameterLearning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L35-L110`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L35-L110) | **Bases:** `CircuitParameterLearning[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Learns the parameters of a circuit with torch parameters, updating copies of them in
place.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `records_cuda_graphs` | `bool` | `False` | Whether training on a CUDA device records the step on batches of every shape as a CUDA graph and replays it.  A circuit with a layer that does not train without host copies takes every step one by one. |
| `parameters` | `list[torch.Tensor]` | `field(init=False)` | The leaf tensors that training updates, copies of the parameters of the circuit. |

#### `TorchCircuitParameterLearning.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L55-L63`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L55-L63) (9 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Copy the parameters of the circuit into the trained leaf tensors.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.parameters`
- Key calls: `parameter.detach().clone().requires_grad_`, `parameter.detach().clone`, `parameter.detach`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__`

#### `TorchCircuitParameterLearning.replays_recorded_steps`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L66-L79`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L66-L79) (14 LOC)

```python
@property
def replays_recorded_steps(self) -> bool
```

**Explanation:** Read-only property returning `self.records_cuda_graphs and self.parameters[0].device.type == TorchDeviceType.COMPUTE_UNIFIED_DEVICE_ARCHITECTURE and all((layer.trains_without_host_copies for layer in self.layer`.

**Returns:** `bool` — Whether steps are recorded as CUDA graphs and replayed, which needs `records_cuda_graphs`, parameters on a CUDA device and a circuit whose every layer trains without host copies.

**Implementation Details:**
- Key calls: `all`, `self.layer.all_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:108 (TorchExpectationMaximization.start_training)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:75 (TorchGradientDescent.start_training)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:64 (TorchGradientDescent.start_training)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:832 (test_a_circuit_with_a_layer_that_copies_from_the_host_takes_its_steps_one_by_one)`

#### `TorchCircuitParameterLearning.device_memory`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L81-L85`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L81-L85) (5 LOC)

```python
def device_memory(self) -> PeakTrackingMemory
```

**Explanation:** Implementation defined in source.

**Returns:** `PeakTrackingMemory` — The memory of the device the parameters of the circuit are stored on.

**Implementation Details:**
- Key calls: `HostMemory`, `TorchDeviceMemory`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.device_memory`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:108 (test_a_jax_circuit_on_the_cpu_is_trained_in_host_memory)`

#### `TorchCircuitParameterLearning.compute_step_without_update`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L88-L95`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L88-L95) (8 LOC)

```python
@abstractmethod
def compute_step_without_update(self, *, batch: tuple[torch.Tensor, ...]) -> None
```

**Explanation:** Compute everything a step on the batch computes, leaving the parameters and the
training state unchanged.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.torch_expectation_maximization.TorchExpectationMaximization.compute_step_without_update`, `krrood.probabilistic_models.learning.parameters.gradient_descent.torch_gradient_descent.TorchGradientDescent.compute_step_without_update`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:109 (TorchCircuitParameterLearning.probe_step_bytes)`

#### `TorchCircuitParameterLearning.probe_step_bytes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L97-L110`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L97-L110) (14 LOC)

```python
def probe_step_bytes(self, *, batch: tuple[torch.Tensor, ...]) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `int` — The most bytes `compute_step_without_update` had in use beyond what was in use before.

**Implementation Details:**
- Key calls: `memory.peak_bytes`, `self.compute_step_without_update`, `memory.in_use_bytes`, `memory.reset_peak`, `TorchDeviceMemory`, `UnmeasurableHostStepMemoryError`
- Raises: `UnmeasurableHostStepMemoryError` (If the parameters are on the CPU.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.probe_step_bytes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.probe_step_bytes`

### Class `TorchCircuitParameterTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L117-L170`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L117-L170) | **Bases:** `CircuitParameterTraining[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Mini-batch training by a `TorchCircuitParameterLearning`, its step on batches
of every shape replayed from a CUDA graph if it records them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning` | `TorchCircuitParameterLearning[LayerType]` | *(required)* | The learning whose parameters are updated in place. |
| `replays_recorded_steps` | `bool` | `False` | Whether steps are recorded as CUDA graphs and replayed, see `TorchCircuitParameterLearning.replays_recorded_steps`. |
| `recorded_steps` | `dict[RecordedStepKey, RecordedTrainingStep]` | `field(default_factory=dict, init=False)` | Every step on batches of every shape, if `replays_recorded_steps`. |

#### `TorchCircuitParameterTraining.take_step_or_replay`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L141-L165`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L141-L165) (25 LOC)

```python
def take_step_or_replay(self, *, step: MethodType, batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation:** Executes a PyTorch training `step` on `batch`, transparently capturing and replaying it via CUDA graphs when `self.replays_recorded_steps` is enabled. Keys each `RecordedTrainingStep` by `(step.__func__, BatchShape.from_batch(batch))` (using the unbound function to avoid reference cycles) so batches of recurring shapes replay with minimal Python/CUDA launch overhead.

**Contract (Docstring):** Take a step on a batch, replayed from its recording for batches of its shape if
`replays_recorded_steps`.

**Parameters:**
- `step`: `MethodType` — The step operation by operation, a method of this training called with `batch=` and returning the loss of the batch before the step, a scalar tensor without a gradient on the device of the parameters.
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `torch.Tensor` — The loss of the batch before the step.

**Implementation Details:**
- Key calls: `self.recorded_steps[key].take`, `RecordedTrainingStep`, `RecordedStepKey`, `BatchShape.from_batch`, `step`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:174 (TorchExpectationMaximizationTraining.accumulate_statistics)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/torch_expectation_maximization.py:179 (TorchExpectationMaximizationTraining.accumulate_statistics_and_update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/torch_gradient_descent.py:154 (TorchGradientDescentTraining.step_on_batch)`

#### `TorchCircuitParameterTraining.trained_root`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L167-L170`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L167-L170) (4 LOC)

```python
def trained_root(self) -> LayerType
```

**Explanation:** Implementation defined in source.

**Returns:** `LayerType` — The root of a copy of the circuit with the parameters after the last step.

**Implementation Details:**
- Key calls: `self.learning.layer.copy_with_circuit_parameters`, `parameter.detach`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterTraining.trained_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterTraining.trained_root`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:515 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`

### Class `BatchShape`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L177-L193`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L177-L193) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

The shapes of the arrays of a batch, which a recorded step only takes batches of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `array_shapes` | `tuple[torch.Size, ...]` | *(required)* | The shape of every array of the batch, in the order of the batch. |

#### `BatchShape.from_batch`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L188-L193`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L188-L193) (6 LOC)

```python
@classmethod
def from_batch(cls, *, batch: tuple[torch.Tensor, ...]) -> BatchShape
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array.

**Returns:** `BatchShape` — The shape of `batch`.

**Implementation Details:**
- Key calls: `cls`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:161 (TorchCircuitParameterTraining.take_step_or_replay)`

### Class `RecordedStepKey`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L197-L211`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L197-L211) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

Which step, on batches of which shape, a recording replays.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `step_function` | `Callable[..., torch.Tensor]` | *(required)* | The function of the method that takes the step operation by operation, unbound from the training. |
| `batch_shape` | `BatchShape` | *(required)* | The shape of the batches it takes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RecordedTrainingStep`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L215-L302`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L215-L302) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The training step on batches of one shape, taken operation by operation for
`warm_up_steps` steps, then recorded as a CUDA graph and replayed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `warm_up_steps` | `int` | `3` | The steps taken operation by operation before the step is recorded, which lets torch and the optimizer create their lazily created state. |
| `steps_taken` | `int` | `0` | The steps taken operation by operation so far. |
| `graph` | `torch.cuda.CUDAGraph \| None` | `None` | The recorded step, `None` before it is recorded. |
| `batch` | `tuple[torch.Tensor, ...]` | `()` | The arrays the recorded step reads its batch from. |
| `loss` | `torch.Tensor \| None` | `None` | The tensor the recorded step writes the loss of its batch to. |

#### `RecordedTrainingStep.take`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L247-L267`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L247-L267) (21 LOC)

```python
def take(self, *, step: Callable[..., torch.Tensor], batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `Callable[..., torch.Tensor]` — The step operation by operation, called with `batch=` and returning the loss of the batch before the step.
- `batch`: `tuple[torch.Tensor, ...]` — The same rows of every training array, of the shape of this step.

**Returns:** `torch.Tensor` — The loss of the batch before the step.

**Implementation Details:**
- Mutates state: `self.steps_taken`
- Key calls: `self.loss.clone`, `self.graph.replay`, `zip`, `recorded.copy_`, `self.record`, `self.take_on_side_stream`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 10, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:206 (CompiledStep.step_on_gathered_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:165 (TorchCircuitParameterTraining.take_step_or_replay)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:352 (MiniBatches.selected_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1201 (BlockEdgeMatrix.stored_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/binomial_layer.py:257 (BinomialLayer.entries_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:187 (DiscreteLayer.state_indices_of)` (+4 more)
- Test references: `test/cramph_test/test_statechart/test_statements_grounded_together.py:86 (test_a_statement_goes_on_with_the_candidates_read_before_its_own)`

#### `RecordedTrainingStep.take_on_side_stream`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L270-L286`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L270-L286) (17 LOC)

```python
@staticmethod
def take_on_side_stream(*, step: Callable[..., torch.Tensor], batch: tuple[torch.Tensor, ...]) -> torch.Tensor
```

**Explanation:** Take the step operation by operation on a stream of its own, as recording a CUDA
graph needs of the steps before it.

**Parameters:**
- `step`: `Callable[..., torch.Tensor]`
- `batch`: `tuple[torch.Tensor, ...]`

**Returns:** `torch.Tensor` — The loss of the batch before the step.

**Implementation Details:**
- Key calls: `torch.cuda.current_stream().wait_stream`, `torch.cuda.current_stream`, `torch.cuda.stream`, `step`, `side_stream.wait_stream`, `torch.cuda.Stream`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:261 (RecordedTrainingStep.take)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:125 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`

#### `RecordedTrainingStep.record`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L288-L302`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L288-L302) (15 LOC)

```python
def record(self, *, step: Callable[..., torch.Tensor], batch: tuple[torch.Tensor, ...]) -> None
```

**Explanation:** Record the step on copies of the arrays of a batch as `graph`, without
taking it.

**Parameters:**
- `step`: `Callable[..., torch.Tensor]`
- `batch`: `tuple[torch.Tensor, ...]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.batch`, `self.graph`, `self.loss`
- Key calls: `PausedGarbageCollection`, `torch.cuda.graph`, `step`, `torch.cuda.CUDAGraph`, `tuple`, `array.clone`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:263 (RecordedTrainingStep.take)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:126 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:143 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/living_worlds.py:209 (LivingWorlds.create_and_record)`

### Class `PausedGarbageCollection`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L306-L335`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L306-L335) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Keeps the garbage collector from running automatically inside the context, and lets
it run afterwards if it did before.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `was_enabled` | `bool` | `field(default=False, init=False)` | Whether the garbage collector ran automatically before the context was entered. |

#### `PausedGarbageCollection.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L317-L323`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L317-L323) (7 LOC)

```python
def __enter__(self) -> PausedGarbageCollection
```

**Explanation:** Stop the garbage collector from running automatically.

**Returns:** `PausedGarbageCollection` — Returns `self`.

**Implementation Details:**
- Mutates state: `self.was_enabled`
- Key calls: `gc.disable`, `gc.isenabled`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PausedGarbageCollection.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L325-L335`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L325-L335) (11 LOC)

```python
def __exit__(self, exception_type: type[BaseException] | None, exception: BaseException | None, traceback: TracebackType | None) -> None
```

**Explanation:** Let the garbage collector run automatically again if it did before.

**Parameters:**
- `exception_type`: `type[BaseException] | None`
- `exception`: `BaseException | None`
- `traceback`: `TracebackType | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `gc.enable`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `TorchDeviceType`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L341-L357`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L341-L357) | **Bases:** `StrEnum` | **Class references:** 9 prod, 5 test

The types of torch devices that are told apart.

#### `TorchDeviceType.from_device`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py:L350-L357`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/torch_circuit_parameter_learning.py#L350-L357) (8 LOC)

```python
@classmethod
def from_device(cls, *, device: Device) -> Self
```

**Explanation:** Maps the framework-level `Device` enum to `TorchDeviceType`, returning `COMPUTE_UNIFIED_DEVICE_ARCHITECTURE` (`cuda`) for `Device.GRAPHICS_PROCESSOR` and `CENTRAL_PROCESSOR` (`cpu`) otherwise. Called cross-package in `experiments/circuit_learning/settings.py`.

**Parameters:**
- `device`: `Device` — A kind of device.

**Returns:** `Self` — The torch device type of that kind of device.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/circuit_learning/settings.py:200 (ComputationSetting.device_object)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:330 (LatentVariableDistillation.autoencoder_inputs)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:146 (test_every_device_has_the_torch_device_type_of_its_kind)`, `test/krrood_probabilistic_models_test/test_learning/test_latent_variable_distillation/test_latent_variable_distillation.py:158 (test_autoencoder_inputs_are_on_the_torch_device_of_the_distillation)`
