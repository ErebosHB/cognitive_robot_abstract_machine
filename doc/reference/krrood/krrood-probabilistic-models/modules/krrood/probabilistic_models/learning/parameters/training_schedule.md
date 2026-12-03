[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.training_schedule`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py) (463 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 6 classes, 0 top-level functions, 23 total functions/methods (22 active, 1 test-only, 0 unreferenced)

## Overview

Implements training stopping and batching schedules independent of array backends: `ConvergenceHistory`, `Convergence`, `LearningRatePlateau`, `MiniBatches` (with automatic `fitting_in_memory` sizing), `MiniBatchTraining`, and `PlateauScheduledTraining`. Actively used by `experiments/circuit_learning/`.

> **Module docstring:** When gradient descent stops and which rows each of its steps sees, independent of the
array backend that trains.

## Contents

- **Classes:** [`ConvergenceHistory`](#class-convergencehistory) (3 methods), [`Convergence`](#class-convergence) (3 methods), [`LearningRatePlateau`](#class-learningrateplateau) (3 methods), [`MiniBatches`](#class-minibatches) (5 methods), [`MiniBatchTraining`](#class-minibatchtraining) (5 methods), [`PlateauScheduledTraining`](#class-plateauscheduledtraining) (3 methods)

## Classes

### Class `ConvergenceHistory`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L34-L96`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L34-L96) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 8 test

The average loss of every epoch a training ran, and why it stopped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `epoch_losses` | `list[float]` | *(required)* | The average loss over the rows of each epoch, in the order they ran. |
| `converged` | `bool` | *(required)* | Whether training stopped because the loss converged rather than at a limit. |
| `duration` | `timedelta` | `timedelta()` | The wall-clock time of the epochs. |
| `epoch_durations` | `list[timedelta]` | `field(default_factory=list)` | The wall-clock time of each epoch, in the order they ran. |

#### `ConvergenceHistory.from_consecutive`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L60-L77`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L60-L77) (18 LOC)

```python
@classmethod
def from_consecutive(cls, *, histories: list[ConvergenceHistory]) -> Self
```

**Explanation:** Concatenates multiple sequential `ConvergenceHistory` records (`histories`) into a single combined history by chaining `epoch_losses` and `epoch_durations`, summing total `duration`, and setting `converged=all(h.converged for h in histories)`. Used cross-package in `experiments/circuit_learning/methods.py` for multi-stage HCLT EM training.

**Parameters:**
- `histories`: `list[ConvergenceHistory]` — The histories of trainings that ran one after another.

**Returns:** `Self` — The history of all their epochs in order, converged if every training converged.

**Implementation Details:**
- Key calls: `cls`, `all`, `sum`, `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:727 (HiddenChowLiuTreeByExpectationMaximization.learn)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:247 (test_consecutive_histories_join_their_epochs_in_order)`

#### `ConvergenceHistory.epochs`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L80-L84`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L80-L84) (5 LOC)

```python
@property
def epochs(self) -> int
```

**Explanation:** Property returning the total number of completed epochs recorded in `self.epoch_losses`. Read cross-package in `experiments/circuit_learning/measurements.py`.

**Returns:** `int` — The number of epochs training ran.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 7)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:136 (TrainingMeasurement.run)`
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:113 (test_every_phase_trains_and_raises_the_training_log_likelihood)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:125 (test_fine_tuning_raises_the_training_log_likelihood_of_the_distilled_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:147 (test_a_loss_that_stops_improving_ends_training_once_converged)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:160 (test_a_loss_that_keeps_improving_ends_training_at_the_epoch_limit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:174 (test_an_elapsed_time_limit_starts_no_further_epoch)` (+2 more)

#### `ConvergenceHistory.average_epoch_duration`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L87-L96`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L87-L96) (10 LOC)

```python
@property
def average_epoch_duration(self) -> timedelta | None
```

**Explanation:** Property computing the mean steady-state epoch runtime (`timedelta | None`) by averaging `self.epoch_durations[1:]` to exclude initial JIT/CUDA-graph compilation overhead in epoch 0 (falling back to epoch 0 alone if only one epoch ran, or `None` if empty). Used cross-package in `experiments/circuit_learning/measurements.py`.

**Returns:** `timedelta | None` — The mean duration of the epochs after the first, which also compiles the training step, the first epoch's alone if it is the only one, `None` without epochs.

**Implementation Details:**
- Key calls: `sum`, `timedelta`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:142 (TrainingMeasurement.run)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:205 (test_the_average_epoch_duration_leaves_out_the_first_epoch)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:216 (test_a_single_epoch_is_its_own_average_duration)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:224 (test_no_epoch_has_no_average_duration)`

### Class `Convergence`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L100-L184`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L100-L184) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 23 test

Stops training once the average loss of an epoch improved by less than
`tolerance` for `patience` epochs in a row, or after
`maximum_epochs` or `maximum_duration`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tolerance` | `float` | `0.001` | The improvement of the average loss below which an epoch counts as not improving. |
| `patience` | `int` | `3` | The number of epochs in a row that must improve by less than `tolerance`. |
| `maximum_epochs` | `int` | `1000` | The number of epochs after which training stops without having converged. |
| `maximum_duration` | `timedelta \| None` | `None` | The wall-clock time after which no further epoch starts, no limit if `None`. |

#### `Convergence.has_converged`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L127-L139`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L127-L139) (13 LOC)

```python
def has_converged(self, *, epoch_losses: list[float]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `epoch_losses`: `list[float]` — The average loss of every epoch so far.

**Returns:** `bool` — Whether each of the last `patience` epochs improved the loss by less than `tolerance`.

**Implementation Details:**
- Key calls: `all`, `zip`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:165 (Convergence.history_until_converged)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:121 (test_small_improvements_for_the_patience_converge)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:128 (test_one_large_improvement_within_the_patience_has_not_converged)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:135 (test_fewer_epochs_than_the_patience_have_not_converged)`

#### `Convergence.history_until_converged`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L141-L177`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L141-L177) (37 LOC)

```python
def history_until_converged(self, *, training: MiniBatchTraining) -> ConvergenceHistory
```

**Explanation:** Drives the epoch loop of a `MiniBatchTraining` object until `self.maximum_epochs` or `self.is_out_of_time` triggers, or until both `training.has_settled()` and `self.has_converged(epoch_losses)` become true. Records per-epoch average loss via `train_one_epoch()`, calls `finish_epoch()`, times every epoch with `time.perf_counter()`, and returns a `ConvergenceHistory`. Called cross-package in `experiments/circuit_learning/methods.py`.

**Parameters:**
- `training`: `MiniBatchTraining` — The training to run epoch by epoch.

**Returns:** `ConvergenceHistory` — The losses of the epochs trained until convergence or the epoch limit.

**Implementation Details:**
- Key calls: `ConvergenceHistory`, `elapsed`, `len`, `self.is_out_of_time`, `time.perf_counter`, `epoch_losses.append`, `training.train_one_epoch`, `training.finish_epoch`, `epoch_durations.append`, `timedelta` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 7)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:561 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:332 (test_an_epoch_of_training_is_one_iteration_of_learn)`, `test/krrood_probabilistic_models_test/test_learning/test_expectation_maximization.py:345 (test_training_on_iris_converges)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:142 (test_a_loss_that_stops_improving_ends_training_once_converged)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:155 (test_a_loss_that_keeps_improving_ends_training_at_the_epoch_limit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:169 (test_an_elapsed_time_limit_starts_no_further_epoch)` (+2 more)

##### `Convergence.history_until_converged.<locals>.elapsed`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L152-L156`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L152-L156) (5 LOC)

```python
def elapsed() -> timedelta
```

**Explanation:** Implementation defined in source.

**Returns:** `timedelta` — The time since training started.

**Implementation Details:**
- Key calls: `timedelta`, `time.perf_counter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `history_until_converged` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Convergence.is_out_of_time`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L179-L184`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L179-L184) (6 LOC)

```python
def is_out_of_time(self, *, elapsed: timedelta) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `elapsed`: `timedelta` — The time training has taken so far.

**Returns:** `bool` — Whether `maximum_duration` has passed.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:158 (Convergence.history_until_converged)`

### Class `LearningRatePlateau`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L191-L267`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L191-L267) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 9 test

Divides the learning rate by `factor` whenever the average loss of an epoch
has not improved relatively by `relative_tolerance` on the best loss for
`patience` epochs, as `torch.optim.lr_scheduler.ReduceLROnPlateau`
does.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `factor` | `float` | `0.1` | The factor the learning rate is multiplied by at every reduction. |
| `patience` | `int` | `10` | The number of epochs without improvement after which the learning rate is reduced. |
| `relative_tolerance` | `float` | `0.0001` | The improvement on the best loss, relative to its magnitude, below which an epoch counts as not improving. |
| `reductions_until_settled` | `int` | `3` | The number of reductions after which training may stop. |
| `best_loss` | `float` | `field(default=math.inf, init=False)` | The lowest average loss of an epoch so far. |
| `epochs_without_improvement` | `int` | `field(default=0, init=False)` | The number of epochs since the best loss, or since the last reduction. |
| `reductions` | `int` | `field(default=0, init=False)` | The number of reductions so far. |

#### `LearningRatePlateau.scale`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L236-L240`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L236-L240) (5 LOC)

```python
@property
def scale(self) -> float
```

**Explanation:** Read-only property returning `self.factor ** self.reductions`.

**Returns:** `float` — The factor the initial learning rate is multiplied by now.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:455 (PlateauScheduledTraining.finish_epoch)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:268 (test_a_plateau_reduces_the_learning_rate_after_the_patience)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:270 (test_a_plateau_reduces_the_learning_rate_after_the_patience)`

#### `LearningRatePlateau.is_settled`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L243-L248`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L243-L248) (6 LOC)

```python
@property
def is_settled(self) -> bool
```

**Explanation:** Read-only property returning `self.reductions >= self.reductions_until_settled`.

**Returns:** `bool` — Whether the learning rate was reduced often enough for training to stop.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:462 (PlateauScheduledTraining.has_settled)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:281 (test_a_plateau_settles_after_its_reductions)`

#### `LearningRatePlateau.record`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L250-L267`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L250-L267) (18 LOC)

```python
def record(self, *, average_loss: float) -> None
```

**Explanation:** Count an epoch, reducing the learning rate if the loss stopped improving.

**Parameters:**
- `average_loss`: `float` — The average loss of the epoch.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.best_loss`, `self.epochs_without_improvement`, `self.reductions`
- Key calls: `math.isinf`, `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:454 (PlateauScheduledTraining.finish_epoch)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:126 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:143 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:267 (test_a_plateau_reduces_the_learning_rate_after_the_patience)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:269 (test_a_plateau_reduces_the_learning_rate_after_the_patience)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:280 (test_a_plateau_settles_after_its_reductions)` (+1 more)

### Class `MiniBatches`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L274-L358`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L274-L358) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 20 prod, 38 test

Splits the rows of the training arrays into shuffled mini-batches, anew every epoch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `batch_size` | `int \| None` | `None` | The number of rows of every batch but the last, all rows if `None`. |
| `seed` | `int` | `69` | The seed of the shuffling. |
| `random_number_generator` | `np.random.Generator` | `field(init=False, repr=False)` | The generator that shuffles the rows of every epoch. |

#### `MiniBatches.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L294-L298`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L294-L298) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Seed `random_number_generator` with `seed`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.random_number_generator`
- Key calls: `np.random.default_rng`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MiniBatches.fitting_in_memory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L301-L319`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L301-L319) (19 LOC)

```python
@classmethod
def fitting_in_memory(cls, *, memory: DeviceMemory, step_memory: StepMemory, seed: int=69) -> Self
```

**Explanation:** Factory classmethod that automatically chooses the largest mini-batch size fitting within `memory.free_bytes()` according to an empirically probed `step_memory`. Calls `step_memory.rows_fitting_in(free_bytes=free_bytes)`, raises `NotEnoughMemoryError` if fewer than 1 row fits, and otherwise returns `MiniBatches(batch_size=batch_size, seed=seed)`. Called cross-package in `experiments/circuit_learning/methods.py`.

**Parameters:**
- `memory`: `DeviceMemory` — The memory of the device that trains.
- `step_memory`: `StepMemory` — The memory one training step allocates.
- `seed`: `int` = `69` — The seed of the shuffling.

**Returns:** `Self` — Mini-batches of the most rows whose steps fit in the free memory.

**Implementation Details:**
- Key calls: `cls`, `NotEnoughMemoryError`, `step_memory.rows_fitting_in`, `memory.free_bytes`
- Raises: `NotEnoughMemoryError` (If not even a step on one row fits.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:211 (TrainingContext.rows_per_step)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:74 (test_the_batches_fitting_in_memory_have_the_most_rows_that_fit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:87 (test_no_batch_fits_when_the_fixed_part_exceeds_the_free_memory)`

#### `MiniBatches.row_indices_of_epoch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L321-L330`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L321-L330) (10 LOC)

```python
def row_indices_of_epoch(self, *, number_of_rows: int) -> Iterator[SampleRows]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `number_of_rows`: `int` — The number of rows of every training array.

**Returns:** `Iterator[SampleRows]` — The indices of the rows of every batch of one epoch, together every row once.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `range`, `self.random_number_generator.permutation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:339 (MiniBatches.batches_of_epoch)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:422 (MiniBatchTraining.train_one_epoch)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:495 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:478 (test_the_row_indices_of_an_epoch_select_the_rows_of_its_batches)`

#### `MiniBatches.batches_of_epoch`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L332-L340`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L332-L340) (9 LOC)

```python
def batches_of_epoch(self, *, arguments: tuple[BackendArray, ...]) -> Iterator[tuple[BackendArray, ...]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `tuple[BackendArray, ...]` — The training arrays, one row per training example each.

**Returns:** `Iterator[tuple[BackendArray, ...]]` — The batches of one epoch, each holding the same rows of every array.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.row_indices_of_epoch`, `self.selected_rows`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:436 (test_the_batches_of_an_epoch_hold_every_row_once)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:450 (test_the_batches_keep_the_rows_of_all_arguments_together)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:463 (test_without_a_batch_size_an_epoch_is_one_batch_of_every_row)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:481 (test_the_row_indices_of_an_epoch_select_the_rows_of_its_batches)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:665 (torch_parameters_after_training)`

#### `MiniBatches.selected_rows`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L343-L358`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L343-L358) (16 LOC)

```python
@staticmethod
def selected_rows(*, arguments: tuple[BackendArray, ...], rows: SampleRows) -> tuple[BackendArray, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `tuple[BackendArray, ...]` — The training arrays, one row per training example each.
- `rows`: `SampleRows` — The indices of some rows.

**Returns:** `tuple[BackendArray, ...]` — Those rows of every array, in the order of the indices.

**Implementation Details:**
- Key calls: `tuple`, `array_namespace(argument).take`, `array_namespace`, `array_namespace(argument).asarray`, `device`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/jax_circuit_parameter_learning.py:272 (JaxCircuitParameterTraining.take_compiled_step_on_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:340 (MiniBatches.batches_of_epoch)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:399 (MiniBatchTraining.step_on_rows)`

### Class `MiniBatchTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L365-L426`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L365-L426) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 3 test

Training that updates parameters once per mini-batch of the training arrays.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `arguments` | `tuple[BackendArray, ...]` | *(required)* | The training arrays, one row per training example each. |
| `mini_batches` | `MiniBatches` | *(required)* | How the rows of `arguments` are split into the batches of every epoch. |

#### `MiniBatchTraining.step_on_batch`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L381-L388`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L381-L388) (8 LOC)

```python
@abstractmethod
def step_on_batch(self, *, batch: tuple[BackendArray, ...]) -> float | BackendArray
```

**Explanation:** Update the parameters by one step on a batch.

**Parameters:**
- `batch`: `tuple[BackendArray, ...]` — The same rows of every training array.

**Returns:** `float | BackendArray` — The loss of the batch before the step, a float or a scalar array of the backend that may still be computed on its device.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.expectation_maximization.ExpectationMaximizationTraining.step_on_batch`, `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.step_on_batch`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescentTraining.step_on_batch`, `krrood.probabilistic_models.learning.parameters.gradient_descent.torch_gradient_descent.TorchGradientDescentTraining.step_on_batch`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/gradient_descent/gradient_descent.py:198 (GradientDescent.minimize)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:398 (MiniBatchTraining.step_on_rows)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:512 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:617 (test_a_torch_step_reports_its_loss_as_a_tensor)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:669 (torch_parameters_after_training)`

#### `MiniBatchTraining.step_on_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L390-L400`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L390-L400) (11 LOC)

```python
def step_on_rows(self, *, rows: SampleRows) -> float | BackendArray
```

**Explanation:** Update the parameters by one step on the batch of some rows of every training
array, see `step_on_batch`.

**Parameters:**
- `rows`: `SampleRows` — The indices of the rows of the batch.

**Returns:** `float | BackendArray` — The loss of the batch before the step.

**Implementation Details:**
- Key calls: `self.step_on_batch`, `self.mini_batches.selected_rows`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.jax_expectation_maximization.JaxExpectationMaximizationTraining.step_on_rows`, `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescentTraining.step_on_rows`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:425 (MiniBatchTraining.train_one_epoch)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:510 (test_steps_on_rows_learn_what_steps_on_the_batches_of_those_rows_learn.trained_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:518 (test_a_step_on_rows_steps_on_the_batch_of_those_rows_of_every_argument)`

#### `MiniBatchTraining.finish_epoch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L402-L407`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L402-L407) (6 LOC)

```python
def finish_epoch(self, *, average_loss: float) -> None
```

**Explanation:** React to the end of an epoch, nothing by default.

**Parameters:**
- `average_loss`: `float` — The average loss of the epoch.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.expectation_maximization.tensorized_expectation_maximization.TensorizedExpectationMaximizationTraining.finish_epoch`, `krrood.probabilistic_models.learning.parameters.training_schedule.PlateauScheduledTraining.finish_epoch`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:163 (Convergence.history_until_converged)`

#### `MiniBatchTraining.has_settled`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L409-L413`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L409-L413) (5 LOC)

```python
def has_settled(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the training's own schedule lets it stop, always by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.learning.parameters.training_schedule.PlateauScheduledTraining.has_settled`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:165 (Convergence.history_until_converged)`

#### `MiniBatchTraining.train_one_epoch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L415-L426`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L415-L426) (12 LOC)

```python
def train_one_epoch(self) -> float
```

**Explanation:** Take one step on every batch of an epoch.

**Returns:** `float` — The average loss over the rows of the epoch.

**Implementation Details:**
- Key calls: `float`, `self.mini_batches.row_indices_of_epoch`, `self.step_on_rows`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:162 (Convergence.history_until_converged)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/split_batch_expectation_maximization.py:52 (main)`, `test/krrood_probabilistic_models_test/test_tensorized/split_batch_training.py:64 (train_on_split_batches)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:96 (test_a_training_that_records_its_steps_is_freed_without_the_garbage_collector)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:574 (test_an_epoch_averages_the_losses_of_its_batches_over_their_rows)`

### Class `PlateauScheduledTraining`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L430-L463`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L430-L463) | **Bases:** `MiniBatchTraining`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Mini-batch training whose learning rate a `LearningRatePlateau` reduces, and
which stops only once the plateau has settled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning_rate_plateau` | `LearningRatePlateau \| None` | `None` | The schedule of the learning rate, a constant learning rate if `None`. |

#### `PlateauScheduledTraining.scale_learning_rate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L442-L445`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L442-L445) (4 LOC)

```python
@abstractmethod
def scale_learning_rate(self, *, scale: float) -> None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `scale`: `float` — The factor the initial learning rate is multiplied by from now.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.learning.parameters.gradient_descent.jax_gradient_descent.JaxGradientDescentTraining.scale_learning_rate`, `krrood.probabilistic_models.learning.parameters.gradient_descent.torch_gradient_descent.TorchGradientDescentTraining.scale_learning_rate`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:455 (PlateauScheduledTraining.finish_epoch)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:418 (test_torch_training_scales_the_learning_rate_of_its_optimizer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:664 (torch_parameters_after_training)`

#### `PlateauScheduledTraining.finish_epoch`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L447-L455`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L447-L455) (9 LOC)

```python
def finish_epoch(self, *, average_loss: float) -> None
```

**Explanation:** Record the loss in the plateau and scale the learning rate as it says, see
`MiniBatchTraining.finish_epoch`.

**Parameters:**
- `average_loss`: `float` — The average loss of the epoch.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.scale_learning_rate`, `self.learning_rate_plateau.record`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.finish_epoch) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.finish_epoch`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_training_until_convergence.py:366 (test_every_gradient_descent_training_records_epochs_in_its_own_plateau)`

#### `PlateauScheduledTraining.has_settled`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:L457-L463`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py#L457-L463) (7 LOC)

```python
def has_settled(self) -> bool
```

**Explanation:** Whether the plateau has settled, see `MiniBatchTraining.has_settled`.

**Returns:** `bool` — Whether the training's own schedule lets it stop, always by default.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.has_settled) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.learning.parameters.training_schedule.MiniBatchTraining.has_settled`
