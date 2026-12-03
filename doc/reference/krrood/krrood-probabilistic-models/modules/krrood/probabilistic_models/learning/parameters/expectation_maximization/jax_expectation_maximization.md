[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py) (241 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements JAX-compiled tensorized EM via `ExpectationMaximizationState`, `JaxExpectationMaximization`, and `JaxExpectationMaximizationTraining`. Automatically registers layer `SufficientStatistics` types as JAX PyTrees and runs JIT-compiled E-step accumulation and M-step parameter updates across batches and devices.

> **Module docstring:** Expectation maximization of the parameters of a layered circuit with jax: one compiled
step accumulates the statistics of a batch, one compiled update maximizes.

## Contents

- **Classes:** [`ExpectationMaximizationState`](#class-expectationmaximizationstate) (0 methods), [`JaxExpectationMaximization`](#class-jaxexpectationmaximization) (8 methods), [`JaxExpectationMaximizationTraining`](#class-jaxexpectationmaximizationtraining) (5 methods)

## Classes

### Class `ExpectationMaximizationState`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L43-L52`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L43-L52) | **Bases:** `JaxTrainingState` | **Decorators:** `@jax.tree_util.register_dataclass`, `@dataclass(kw_only=True)` | **Class references:** 11 prod, 0 test

The values one compiled step of expectation maximization reads and returns, its loss
the negative average log-likelihood of the last batch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statistics` | `list[SufficientStatistics]` | *(required)* | The sufficient statistics of every learned layer since the last update. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JaxExpectationMaximization`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L59-L171`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L59-L171) | **Bases:** `TensorizedExpectationMaximization[LayerType]`, `JaxCircuitParameterLearning[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Expectation maximization with jax, one compiled step per batch.

#### `JaxExpectationMaximization.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L66-L74`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L66-L74) (9 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Make the statistics of every learned layer a jax pytree.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.zero_statistics`, `jax.tree_util.tree_leaves`, `self.register_as_pytree`, `type`, `super().__post_init__`, `super`
- Raises: `UnsupportedLayerError` (If a layer of the circuit has parameters that expectation maximization cannot learn.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximization.__post_init__, krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximization.__post_init__`, `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.__post_init__`, `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.__post_init__`

#### `JaxExpectationMaximization.register_as_pytree`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L77-L87`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L77-L87) (11 LOC)

```python
@staticmethod
def register_as_pytree(*, statistics_type: type[SufficientStatistics]) -> None
```

**Explanation:** Let jax trace and place statistics of a type as the list of their arrays.

**Parameters:**
- `statistics_type`: `type[SufficientStatistics]` — A type of statistics that jax does not know yet.

**Returns:** `None`

**Implementation Details:**
- Key calls: `jax.tree_util.register_pytree_node`, `statistics_type.from_arrays`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:74 (JaxExpectationMaximization.__post_init__)`

#### `JaxExpectationMaximization.zero_node_counts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L89-L98`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L89-L98) (10 LOC)

```python
def zero_node_counts(self) -> list[jax.Array]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[jax.Array]` — A zero for every node of every learned layer, in the floating point type of the parameters.

**Implementation Details:**
- Key calls: `jnp.zeros`, `self.learned_layers`, `jnp.result_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximization.zero_node_counts`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:109 (JaxExpectationMaximization.step)`

#### `JaxExpectationMaximization.step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L100-L122`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L100-L122) (23 LOC)

```python
def step(self, *, state: ExpectationMaximizationState, batch: tuple[jax.Array, ...]) -> ExpectationMaximizationState
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `state`: `ExpectationMaximizationState` — The training state before the step.
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `ExpectationMaximizationState` — The training state after one step on the batch, with the loss of the batch before the step.

**Implementation Details:**
- Key calls: `ExpectationMaximizationState`, `accumulated.added`, `zip`, `self.statistics_from_gradients`, `jax.value_and_grad(lambda parameters, node_offsets: self.total_log_likelihood(parameters=parameters, node_offsets=node_o`, `jax.value_and_grad`, `self.total_log_likelihood`, `self.zero_node_counts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.step`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:147 (JaxExpectationMaximization.step_and_update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:212 (JaxExpectationMaximizationTraining.__post_init__)`

#### `JaxExpectationMaximization.update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L124-L137`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L124-L137) (14 LOC)

```python
def update(self, *, state: ExpectationMaximizationState) -> ExpectationMaximizationState
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `state`: `ExpectationMaximizationState` — The state after the last step.

**Returns:** `ExpectationMaximizationState` — The state with the maximized parameters and no statistics.

**Implementation Details:**
- Key calls: `ExpectationMaximizationState`, `self.maximized_circuit_parameters`, `jax.tree.map`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:147 (JaxExpectationMaximization.step_and_update)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:216 (JaxExpectationMaximizationTraining.__post_init__)`

#### `JaxExpectationMaximization.step_and_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L139-L147`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L139-L147) (9 LOC)

```python
def step_and_update(self, *, state: ExpectationMaximizationState, batch: tuple[jax.Array, ...]) -> ExpectationMaximizationState
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `state`: `ExpectationMaximizationState` — The state before the step.
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `ExpectationMaximizationState` — The state after `step` on the batch and `update`.

**Implementation Details:**
- Key calls: `self.update`, `self.step`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:214 (JaxExpectationMaximizationTraining.__post_init__)`

#### `JaxExpectationMaximization.initial_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L149-L158`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L149-L158) (10 LOC)

```python
def initial_state(self) -> ExpectationMaximizationState
```

**Explanation:** Implementation defined in source.

**Returns:** `ExpectationMaximizationState` — The state before the first step: the parameters before training and no statistics.

**Implementation Details:**
- Key calls: `ExpectationMaximizationState`, `self.zero_statistics`, `self.loss_before_any_step`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.initial_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterLearning.initial_state`

#### `JaxExpectationMaximization.start_training`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L160-L171`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L160-L171) (12 LOC)

```python
def start_training(self, *, arguments: tuple[jax.Array, ...], mini_batches: MiniBatches) -> JaxExpectationMaximizationTraining[LayerType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `tuple[jax.Array, ...]` — The training arrays, one row per training example each.
- `mini_batches`: `MiniBatches` — How the rows are split into the batches of every epoch.

**Returns:** `JaxExpectationMaximizationTraining[LayerType]` — Training that starts from the parameters of the circuit.

**Implementation Details:**
- Key calls: `JaxExpectationMaximizationTraining`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.learning.parameters.circuit_parameter_learning.CircuitParameterLearning.start_training`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/split_batch_expectation_maximization.py:47 (main)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:89 (test_a_training_that_records_its_steps_is_freed_without_the_garbage_collector)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:505 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:414 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:610 (test_a_torch_step_reports_its_loss_as_a_tensor)` (+1 more)

### Class `JaxExpectationMaximizationTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L178-L241`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L178-L241) | **Bases:** `TensorizedExpectationMaximizationTraining[LayerType]`, `JaxCircuitParameterTraining[LayerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Mini-batch training by `JaxExpectationMaximization`, one compiled step per
batch and one compiled update.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning` | `JaxExpectationMaximization[LayerType]` | *(required)* | The expectation maximization whose steps are taken. |
| `compiled_step` | `CompiledStep` | `field(init=False)` | `JaxExpectationMaximization.step`, compiled. |
| `compiled_step_and_update` | `CompiledStep` | `field(init=False)` | `JaxExpectationMaximization.step_and_update`, compiled. |
| `compiled_update` | `Callable[..., ExpectationMaximizationState]` | `field(init=False)` | `JaxExpectationMaximization.update`, compiled. |

#### `JaxExpectationMaximizationTraining.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L207-L216`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L207-L216) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Compile the steps and the update.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.compiled_step`, `self.compiled_step_and_update`, `self.compiled_update`
- Key calls: `jax.jit`, `CompiledStep.from_step`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterTraining.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.jax_circuit_parameter_learning.JaxCircuitParameterTraining.__post_init__`

#### `JaxExpectationMaximizationTraining.accumulate_statistics`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L218-L219`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L218-L219) (2 LOC)

```python
def accumulate_statistics(self, *, batch: tuple[jax.Array, ...]) -> jax.Array
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics`):** Add the sufficient statistics of a batch to those since the last update.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `jax.Array` — The negative average log-likelihood of the rows of the batch, a scalar array of the backend.

**Implementation Details:**
- Key calls: `self.take_compiled_step`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics`

#### `JaxExpectationMaximizationTraining.accumulate_statistics_and_update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L221-L224`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L221-L224) (4 LOC)

```python
def accumulate_statistics_and_update(self, *, batch: tuple[jax.Array, ...]) -> jax.Array
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics_and_update`):** Add the sufficient statistics of a batch and update the parameters from all
statistics since the last update, starting to accumulate anew.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `batch`: `tuple[jax.Array, ...]` — The same rows of every training array.

**Returns:** `jax.Array` — The negative average log-likelihood of the rows of the batch before the update, a scalar array of the backend.

**Implementation Details:**
- Key calls: `self.take_compiled_step`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics_and_update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.accumulate_statistics_and_update`

#### `JaxExpectationMaximizationTraining.step_on_rows`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L226-L238`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L226-L238) (13 LOC)

```python
def step_on_rows(self, *, rows: SampleRows) -> jax.Array
```

**Explanation:** On a single training device, the rows are gathered by the compiled step itself,
see `MiniBatchTraining.step_on_rows`.

**Parameters:**
- `rows`: `SampleRows` — The indices of the rows of the batch.

**Returns:** `jax.Array` — The loss of the batch before the step.

**Implementation Details:**
- Key calls: `self.take_compiled_step_on_rows`, `self.count_batch_toward_update`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_rows) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.step_on_rows`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:510 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:518 (test_a_step_on_rows_steps_on_the_batch_of_those_rows_of_every_argument)`

#### `JaxExpectationMaximizationTraining.update_parameters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py:L240-L241`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/jax_expectation_maximization.py#L240-L241) (2 LOC)

```python
def update_parameters(self) -> None
```

**Explanation (Inherited from `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.update_parameters`):** Update the parameters from the statistics since the last update and start
accumulating anew.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.state`
- Key calls: `self.compiled_update`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.update_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.update_parameters`
