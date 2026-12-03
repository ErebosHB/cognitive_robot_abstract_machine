[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py) (391 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 9 classes, 0 top-level functions, 19 total functions/methods (18 active, 1 test-only, 0 unreferenced)

## Overview

Provides the shared JAX execution infrastructure (`JaxTrainingState`, `JaxCircuitParameterLearning`, `CompiledStep`, `JaxCircuitParameterTraining`, `BatchSplitDevices`, `BatchSplitAxis`, `CompilerVariable`, `CompilerOption`, `JaxPlatform`) supporting multi-device data-parallel batch sharding, JIT compilation per batch shape, and XLA flag helpers.

> **Module docstring:** Learning the parameters of a layered circuit with jax: one compiled step per batch,
whose rows are split across the devices of the parameters' platform.

## Contents

- **Classes:** [`JaxTrainingState`](#class-jaxtrainingstate) (0 methods), [`JaxCircuitParameterLearning`](#class-jaxcircuitparameterlearning) (9 methods), [`CompiledStep`](#class-compiledstep) (2 methods), [`JaxCircuitParameterTraining`](#class-jaxcircuitparametertraining) (4 methods), [`BatchSplitDevices`](#class-batchsplitdevices) (3 methods), [`BatchSplitAxis`](#class-batchsplitaxis) (0 methods), [`CompilerVariable`](#class-compilervariable) (0 methods), [`CompilerOption`](#class-compileroption) (1 methods), [`JaxPlatform`](#class-jaxplatform) (0 methods)

## Classes

### Class `JaxTrainingState`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L40-L54`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L40-L54) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 0 test

The values every compiled step of a jax training reads and returns; a subclass adds
what its learning carries from step to step and registers itself as a pytree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameters` | `list[jax.Array]` | *(required)* | The parameter arrays of the circuit, in the order of its `circuit_parameters`. |
| `loss` | `jax.Array` | *(required)* | The loss of the last batch before its step. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JaxCircuitParameterLearning`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L61-L153`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L61-L153) | **Bases:** `CircuitParameterLearning[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Learns the parameters of a circuit with jax parameters by one compiled step per
batch on every device of the parameters' platform.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `initial_parameters` | `list[jax.Array]` | `field(init=False)` | The parameter arrays of the circuit before training. |

#### `JaxCircuitParameterLearning.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L72-L77`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L72-L77) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Record the parameters before training.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.initial_parameters`
- Key calls: `list`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__`
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximization.__post_init__`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescent.__post_init__`

#### `JaxCircuitParameterLearning.step`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L80-L89`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L80-L89) (10 LOC)

```python
@abstractmethod
def step(self, *, state: JaxTrainingState, batch: tuple[jax.Array, ...]) -> JaxTrainingState
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `state`: `JaxTrainingState` — The training state before the step.
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `JaxTrainingState` — The training state after one step on the batch, with the loss of the batch before the step.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximization.step`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescent.step`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:143 (JaxCircuitParameterLearning.probe_step_bytes)`

#### `JaxCircuitParameterLearning.initial_state`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L92-L96`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L92-L96) (5 LOC)

```python
@abstractmethod
def initial_state(self) -> JaxTrainingState
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `JaxTrainingState` — The training state before the first step.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximization.initial_state`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescent.initial_state`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:144 (JaxCircuitParameterLearning.probe_step_bytes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:240 (JaxCircuitParameterTraining.__post_init__)`

#### `JaxCircuitParameterLearning.loss_before_any_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L98-L103`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L98-L103) (6 LOC)

```python
def loss_before_any_step(self) -> jax.Array
```

**Explanation:** Implementation defined in source.

**Returns:** `jax.Array` — The loss of a state no step has reported a loss to, not a number in the floating point type of the parameters.

**Implementation Details:**
- Key calls: `jnp.full`, `jnp.result_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:157 (JaxExpectationMaximization.initial_state)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:138 (JaxGradientDescent.initial_state)`

#### `JaxCircuitParameterLearning.parameter_device`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L106-L111`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L106-L111) (6 LOC)

```python
@property
def parameter_device(self) -> jax.Device
```

**Explanation:** Read-only property returning `device`.

**Returns:** `jax.Device` — The device the parameters of the circuit are stored on.

**Implementation Details:**
- Key calls: `self.initial_parameters[0].devices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:119 (JaxCircuitParameterLearning.training_devices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:132 (JaxCircuitParameterLearning.device_memory)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:282 (JaxCircuitParameterTraining.trained_root)`

#### `JaxCircuitParameterLearning.training_devices`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L114-L119`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L114-L119) (6 LOC)

```python
@property
def training_devices(self) -> list[jax.Device]
```

**Explanation:** Read-only property returning `jax.devices(self.parameter_device.platform)`.

**Returns:** `list[jax.Device]` — The devices of the platform of the parameters, which every step computes on.

**Implementation Details:**
- Key calls: `jax.devices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:126 (JaxCircuitParameterLearning.largest_even_batch_size)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:242 (JaxCircuitParameterTraining.__post_init__)`

#### `JaxCircuitParameterLearning.largest_even_batch_size`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L121-L129`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L121-L129) (9 LOC)

```python
def largest_even_batch_size(self, *, rows: int) -> int
```

**Explanation:** A multiple of the number of `training_devices`, see
`CircuitParameterLearning.largest_even_batch_size`.

**Parameters:**
- `rows`: `int` — The most rows a batch may have.

**Returns:** `int` — The most rows of at most `rows` that a step splits evenly across the devices it computes on, `rows` itself on one device.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.largest_even_batch_size) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.largest_even_batch_size`

#### `JaxCircuitParameterLearning.device_memory`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L131-L135`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L131-L135) (5 LOC)

```python
def device_memory(self) -> DeviceMemory
```

**Explanation:** Implementation defined in source.

**Returns:** `DeviceMemory` — The memory of the device the parameters of the circuit are stored on.

**Implementation Details:**
- Key calls: `JaxDeviceMemory`, `HostMemory`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.device_memory`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:108 (test_a_jax_circuit_on_the_cpu_is_trained_in_host_memory)`

#### `JaxCircuitParameterLearning.probe_step_bytes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L137-L153`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L137-L153) (17 LOC)

```python
def probe_step_bytes(self, *, batch: tuple[jax.Array, ...]) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `int` — The bytes the step compiled for this batch allocates, as XLA reports them: its batch, its temporaries and its new state.

**Implementation Details:**
- Key calls: `sum`, `jax.jit(self.step).lower(state=self.initial_state(), batch=batch).compile().memory_analysis`, `jax.jit(self.step).lower(state=self.initial_state(), batch=batch).compile`, `jax.jit(self.step).lower`, `jax.jit`, `self.initial_state`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.probe_step_bytes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.probe_step_bytes`

### Class `CompiledStep`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L160-L207`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L160-L207) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 0 test

A step of a jax training, compiled once for batches of every shape and once for
every number of rows it gathers from the training arrays itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `on_batch` | `Callable[..., JaxTrainingState]` | *(required)* | The step on a batch, called with `state=` and `batch=`. |
| `on_rows` | `Callable[..., JaxTrainingState]` | *(required)* | The step on the rows the indices pick out of the training arrays, called with `state=`, `rows=` and `arguments=`. |

#### `CompiledStep.from_step`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L178-L187`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L178-L187) (10 LOC)

```python
@classmethod
def from_step(cls, *, step: Callable[..., JaxTrainingState]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `Callable[..., JaxTrainingState]` — A function of the training state and a batch, such as `JaxCircuitParameterLearning.step`.

**Returns:** `Self` — That step compiled.

**Implementation Details:**
- Key calls: `cls`, `jax.jit`, `functools.partial`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:212 (JaxExpectationMaximizationTraining.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:213 (JaxExpectationMaximizationTraining.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:176 (JaxGradientDescentTraining.__post_init__)`

#### `CompiledStep.step_on_gathered_rows`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L190-L207`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L190-L207) (18 LOC)

```python
@staticmethod
def step_on_gathered_rows(*, step: Callable[..., JaxTrainingState], state: JaxTrainingState, rows: jax.Array, arguments: tuple[jax.Array, ...]) -> JaxTrainingState
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `Callable[..., JaxTrainingState]` — A function of the training state and a batch.
- `state`: `JaxTrainingState` — The training state before the step.
- `rows`: `jax.Array` — The indices of the rows of the batch.
- `arguments`: `tuple[jax.Array, ...]` — The training arrays, one row per training example each.

**Returns:** `JaxTrainingState` — The training state after the step on those rows.

**Implementation Details:**
- Key calls: `step`, `tuple`, `jnp.take`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:186 (CompiledStep.from_step)`

### Class `JaxCircuitParameterTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L214-L284`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L214-L284) | **Bases:** `CircuitParameterTraining[LayerType]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Mini-batch training by a `JaxCircuitParameterLearning`, whose state is copied
to every training device and whose batches are split across them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning` | `JaxCircuitParameterLearning[LayerType]` | *(required)* | The learning whose compiled steps are taken. |
| `state` | `JaxTrainingState` | `field(init=False)` | The state after the last step. |
| `batch_split_devices` | `BatchSplitDevices \| None` | `field(init=False, default=None)` | The `JaxCircuitParameterLearning.training_devices` that the rows of a batch are split across and the state is copied to, `None` if there is only one. |

#### `JaxCircuitParameterTraining.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L236-L245`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L236-L245) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Start from the state before training, copied to every training device.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.batch_split_devices`, `self.state`
- Key calls: `self.batch_split_devices.replicated`, `BatchSplitDevices.from_devices`, `self.learning.initial_state`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximizationTraining.__post_init__`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescentTraining.__post_init__`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:211 (JaxExpectationMaximizationTraining.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:175 (JaxGradientDescentTraining.__post_init__)`

#### `JaxCircuitParameterTraining.take_compiled_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L247-L258`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L247-L258) (12 LOC)

```python
def take_compiled_step(self, *, step: CompiledStep, batch: tuple[jax.Array, ...]) -> jax.Array
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `CompiledStep` — The compiled step to take.
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `jax.Array` — The loss of the batch before the step.

**Implementation Details:**
- Mutates state: `self.state`
- Key calls: `step.on_batch`, `self.batch_split_devices.placed_batch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:219 (JaxExpectationMaximizationTraining.accumulate_statistics)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:224 (JaxExpectationMaximizationTraining.accumulate_statistics_and_update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:194 (JaxGradientDescentTraining.step_on_batch)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:270 (JaxCircuitParameterTraining.take_compiled_step_on_rows)`

#### `JaxCircuitParameterTraining.take_compiled_step_on_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L260-L277`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L260-L277) (18 LOC)

```python
def take_compiled_step_on_rows(self, *, step: CompiledStep, rows: SampleRows) -> jax.Array
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `CompiledStep` — The compiled step to take.
- `rows`: `SampleRows` — The indices of the rows of the batch, gathered by the compiled step itself on a single training device.

**Returns:** `jax.Array` — The loss of the batch before the step.

**Implementation Details:**
- Mutates state: `self.state`
- Key calls: `step.on_rows`, `self.take_compiled_step`, `self.mini_batches.selected_rows`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:231 (JaxExpectationMaximizationTraining.step_on_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/jax_gradient_descent.py:201 (JaxGradientDescentTraining.step_on_rows)`

#### `JaxCircuitParameterTraining.trained_root`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L279-L284`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L279-L284) (6 LOC)

```python
def trained_root(self) -> LayerType
```

**Explanation:** Implementation defined in source.

**Returns:** `LayerType` — The root of a copy of the circuit with the parameters after the last step.

**Implementation Details:**
- Key calls: `self.learning.layer.copy_with_circuit_parameters`, `jax.device_put`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterTraining.trained_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterTraining.trained_root`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:515 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`

### Class `BatchSplitDevices`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L291-L331`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L291-L331) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The devices that the rows of every batch are split across and the training state is
copied to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mesh` | `Mesh` | *(required)* | The devices, arranged along the axis `BatchSplitAxis.ROWS`. |

#### `BatchSplitDevices.from_devices`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L303-L310`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L303-L310) (8 LOC)

```python
@classmethod
def from_devices(cls, *, devices: list[jax.Device]) -> Self | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `devices`: `list[jax.Device]` — The devices every step computes on.

**Returns:** `Self | None` — Those devices, `None` if there is only one, which needs no split.

**Implementation Details:**
- Key calls: `cls`, `Mesh`, `np.array`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:241 (JaxCircuitParameterTraining.__post_init__)`

#### `BatchSplitDevices.replicated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L312-L317`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L312-L317) (6 LOC)

```python
def replicated(self, *, state: TrainingStateType) -> TrainingStateType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `state`: `TrainingStateType` — A pytree of arrays.

**Returns:** `TrainingStateType` — The pytree with a copy of every array on every device.

**Implementation Details:**
- Key calls: `jax.device_put`, `NamedSharding`, `PartitionSpec`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:245 (JaxCircuitParameterTraining.__post_init__)`

#### `BatchSplitDevices.placed_batch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L319-L331`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L319-L331) (13 LOC)

```python
def placed_batch(self, *, batch: tuple[jax.Array, ...]) -> tuple[jax.Array, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `tuple[jax.Array, ...]` — The batch split by rows across the devices if they split the rows evenly, whole on every one of them otherwise.

**Implementation Details:**
- Key calls: `jax.device_put`, `NamedSharding`, `PartitionSpec`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:256 (JaxCircuitParameterTraining.take_compiled_step)`

### Class `BatchSplitAxis`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L334-L342`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L334-L342) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The named axes of the arrangement of devices that training splits batches across.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CompilerVariable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L348-L356`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L348-L356) | **Bases:** `StrEnum` | **Class references:** 2 prod, 4 test

The environment variables that configure the compilers of a process.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CompilerOption`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L359-L380`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L359-L380) | **Bases:** `StrEnum` | **Class references:** 3 prod, 5 test

The options of the XLA compiler a process is given.

#### `CompilerOption.to_flag`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L374-L380`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L374-L380) (7 LOC)

```python
def to_flag(self, *, value: int) -> str
```

**Explanation:** Formats a `CompilerOption` enum entry with an integer `value` as `'<option>=<value>'` for inclusion in the `XLA_FLAGS` (`ACCELERATED_LINEAR_ALGEBRA_OPTIONS`) environment variable.

**Parameters:**
- `value`: `int` — The value of this option.

**Returns:** `str` — This option set to `value`, as one of the options in `CompilerVariable.ACCELERATED_LINEAR_ALGEBRA_OPTIONS`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/runner.py:443 (BenchmarkRunner.run_environment)`, `experiments/src/experiments/circuit_learning/runner.py:448 (BenchmarkRunner.run_environment)`
- Test references: `test/experiments_test/circuit_learning_test/test_runner.py:117 (test_a_run_on_processor_cores_gets_a_jax_device_per_power_of_two_cores)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:868 (split_batch_training)`

### Class `JaxPlatform`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:L386-L391`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py#L386-L391) | **Bases:** `StrEnum` | **Class references:** 1 prod, 2 test

The platforms of jax devices that are told apart.

*No methods defined directly on this class (pure data/enum/marker class).*
