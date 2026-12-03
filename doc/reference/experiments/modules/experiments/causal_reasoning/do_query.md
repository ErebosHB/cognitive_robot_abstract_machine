[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.causal_reasoning.do_query`

- **Source:** [`experiments/src/experiments/causal_reasoning/do_query.py`](../../../../../../experiments/src/experiments/causal_reasoning/do_query.py) (76 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (1 active, 1 test-only, 0 unreferenced)

## Overview

Defines domain-agnostic immutable result types (`CauseRegion` and `DoQueryAnswer`) for reporting interventional `do()` query outcomes on probabilistic circuits. Each `CauseRegion` pairs the observational conditional probability with the backdoor-adjusted interventional probability for a single cause support region, computing their signed difference via `shift_from_adjusting`, while `DoQueryAnswer` aggregates all regions and surfaces confounder impact via `largest_shift_from_adjusting`.

> **Module docstring:** What asking a do() question of a circuit yields, whatever the question was about.

A question marks one cause and one effect, and the effect is read off every region of
the cause twice: once by conditioning alone and once with backdoor adjustment. These are
the types that hold the two answers side by side.

## Contents

- **Classes:** [`CauseRegion`](#class-causeregion) (1 methods), [`DoQueryAnswer`](#class-doqueryanswer) (1 methods)

## Classes

### Class `CauseRegion`

**Source:** [`experiments/src/experiments/causal_reasoning/do_query.py:L15-L46`](../../../../../../experiments/src/experiments/causal_reasoning/do_query.py#L15-L46) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 0 test

One region of the cause, with how likely the effect is on it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `str` | *(required)* | The values of the cause this region covers. |
| `probability` | `float` | *(required)* | How much of the training population the region accounts for. |
| `conditioned_probability` | `float` | *(required)* | How likely the effect is given the region, read off the circuit with no adjustment. |
| `adjusted_probability` | `float` | *(required)* | How likely the effect is under an intervention setting the cause to the region, adjusted for the question's confounders. |

#### `CauseRegion.shift_from_adjusting`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/causal_reasoning/do_query.py:L42-L46`](../../../../../../experiments/src/experiments/causal_reasoning/do_query.py#L42-L46) (5 LOC)

```python
@property
def shift_from_adjusting(self) -> float
```

**Explanation:** How far adjusting moves the answer away from plain conditioning.

**Returns:** `float` — Returns `self.adjusted_probability - self.conditioned_probability`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/causal_reasoning/do_query.py:76 (DoQueryAnswer.largest_shift_from_adjusting)`
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:207 (test_the_shift_from_adjusting_is_the_distance_between_the_two_answers)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:211 (test_the_shift_from_adjusting_is_the_distance_between_the_two_answers)`

### Class `DoQueryAnswer`

**Source:** [`experiments/src/experiments/causal_reasoning/do_query.py:L50-L76`](../../../../../../experiments/src/experiments/causal_reasoning/do_query.py#L50-L76) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 0 test

What one question yielded on one fitted circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `asked` | `str` | *(required)* | The question, in words. |
| `training_example_count` | `int` | *(required)* | How many examples the circuit was fitted on. |
| `regions` | `tuple[CauseRegion, ...]` | *(required)* | One entry per region of the cause the grounded circuit's support covers. |

#### `DoQueryAnswer.largest_shift_from_adjusting`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/causal_reasoning/do_query.py:L71-L76`](../../../../../../experiments/src/experiments/causal_reasoning/do_query.py#L71-L76) (6 LOC)

```python
@property
def largest_shift_from_adjusting(self) -> float
```

**Explanation:** The largest distance between a conditioned and an adjusted answer over the
regions: how much the confounders mattered at all.

**Returns:** `float` — Returns `max((abs(region.shift_from_adjusting) for region in self.regions))`.

**Implementation Details:**
- Key calls: `max`, `abs`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/causal_reasoning_test/test_do_query.py:210 (test_the_shift_from_adjusting_is_the_distance_between_the_two_answers)`, `test/experiments_test/causal_reasoning_test/test_do_query.py:231 (test_adjusting_for_nothing_leaves_the_conditioned_answer_alone)`
