[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.step_memory`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py) (82 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ProbeMeasurement` and `StepMemory`, which fit a linear memory model (`fixed_bytes + bytes_per_row * rows`) from two batch-size probes (`from_two_probes`) to compute the maximum mini-batch size fitting within a device's free memory (`rows_fitting_in`).

> **Module docstring:** How much memory one training step needs beyond what is already in use, so that mini-
batches can be sized to fit the free memory of a device.

## Contents

- **Classes:** [`ProbeMeasurement`](#class-probemeasurement) (0 methods), [`StepMemory`](#class-stepmemory) (2 methods)

## Classes

### Class `ProbeMeasurement`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py:L21-L34`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py#L21-L34) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 7 test

The memory one training step needed on a batch of a given number of rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rows` | `int` | *(required)* | The number of rows of the batch. |
| `step_bytes` | `int` | *(required)* | The bytes the step allocated beyond what was in use before it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StepMemory`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py:L38-L82`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py#L38-L82) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 7 test

The memory one training step allocates beyond what is already in use, as a fixed
part and a part that grows with the rows of the batch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fixed_bytes` | `float` | *(required)* | The bytes a step allocates whatever the size of its batch. |
| `bytes_per_row` | `float` | *(required)* | The bytes a step allocates for every row of its batch. |

#### `StepMemory.from_two_probes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py:L55-L75`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py#L55-L75) (21 LOC)

```python
@classmethod
def from_two_probes(cls, *, smaller: ProbeMeasurement, larger: ProbeMeasurement) -> StepMemory
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `smaller`: `ProbeMeasurement` — The step on the batch with fewer rows.
- `larger`: `ProbeMeasurement` — The step on the batch with more rows.

**Returns:** `StepMemory` — The line through both measurements.

**Implementation Details:**
- Key calls: `cls`, `UnmeasurableStepMemoryError`
- Raises: `UnmeasurableStepMemoryError` (If the larger batch did not need more memory.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/circuit_parameter_learning.py:187 (CircuitParameterLearning.step_memory)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:46 (test_two_probes_give_the_line_through_both)`, `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:60 (test_probes_without_more_memory_for_more_rows_measure_nothing)`, `test/krrood_probabilistic_models_test/test_tensorized/test_step_memory.py:168 (test_memory_that_shrinks_from_the_smallest_batches_is_probed_on_larger_ones)`

#### `StepMemory.rows_fitting_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py:L77-L82`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/step_memory.py#L77-L82) (6 LOC)

```python
def rows_fitting_in(self, *, free_bytes: int) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `free_bytes`: `int` — The memory a step may allocate.

**Returns:** `int` — The most rows a batch can have for its step to fit.

**Implementation Details:**
- Key calls: `math.floor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/training_schedule.py:312 (MiniBatches.fitting_in_memory)`
