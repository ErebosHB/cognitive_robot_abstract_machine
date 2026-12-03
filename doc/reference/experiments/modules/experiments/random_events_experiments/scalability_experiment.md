[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.random_events_experiments.scalability_experiment`

- **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py) (760 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 8 classes, 4 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Benchmarks all six `krrood.random_events.product_algebra.Event` operations (`UNION`, `INTERSECTION`, `DIFFERENCE`, `COMPLEMENT`, `SIMPLIFY`, `MAKE_DISJOINT` via `ProductAlgebraOperation`) across three independent sweeps (`ScalabilityFactor`: number of variables, symbolic domain size, and number of simple sets). Generates mixed symbolic/continuous random events (`RandomEventFactory`), measures operation runtimes and resulting simple-set counts (`time_composite_set_operation`, `run_scalability_experiment`), prints Typst figures, and renders a normalized multi-factor log-scale Plotly summary chart (`ScalabilitySummaryPlot`).

> **Module docstring:** This module provides functions and dataclass definitions for conducting scalability
experiments with the product algebra of the random_events package.

It measures how the algebraic operations on
`krrood.random_events.product_algebra.Event` (union, intersection, difference,
complement, simplify and make_disjoint) scale along three independent factors: the
number of variables involved, the domain size of the symbolic variables involved, and
the number of simple sets an event is composed of.

## Contents

- **Top-Level Functions:** [`time_composite_set_operation`](#time_composite_set_operation), [`product_algebra_scalability_experiment`](#product_algebra_scalability_experiment), [`run_scalability_experiment`](#run_scalability_experiment), [`main`](#main)
- **Classes:** [`ProductAlgebraOperation`](#class-productalgebraoperation) (4 methods), [`RandomEventFactory`](#class-randomeventfactory) (5 methods), [`ProductAlgebraScalabilityExperimentResult`](#class-productalgebrascalabilityexperimentresult) (2 methods), [`ProductAlgebraScalabilityAggregateResult`](#class-productalgebrascalabilityaggregateresult) (0 methods), [`CompositeSetOperationMeasurement`](#class-compositesetoperationmeasurement) (0 methods), [`ScalabilityFactor`](#class-scalabilityfactor) (1 methods), [`ScalabilitySweep`](#class-scalabilitysweep) (4 methods), [`ScalabilitySummaryPlot`](#class-scalabilitysummaryplot) (1 methods)

## Top-Level Functions

### `time_composite_set_operation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L410-L422`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L410-L422) (13 LOC)

```python
def time_composite_set_operation(operation: Callable[[], AbstractCompositeSet]) -> CompositeSetOperationMeasurement
```

**Explanation:** Measure the wall-clock duration and resulting simple set count of an operation.

**Parameters:**
- `operation`: `Callable[[], AbstractCompositeSet]` — A zero-argument callable that performs one algebraic operation.

**Returns:** `CompositeSetOperationMeasurement` — The operation's duration and resulting simple set count.

**Implementation Details:**
- Key calls: `CompositeSetOperationMeasurement`, `round`, `len`, `time.perf_counter`, `operation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:175 (measure_complement)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:448 (product_algebra_scalability_experiment)`

### `product_algebra_scalability_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L425-L463`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L425-L463) (39 LOC)

```python
def product_algebra_scalability_experiment(number_of_variables: int, domain_size: int, number_of_simple_sets: int) -> ProductAlgebraScalabilityExperimentResult
```

**Explanation:** Executes one randomized scalability trial for `(number_of_variables, domain_size, number_of_simple_sets)` by generating mixed symbolic/continuous variables and two events (`event_a`, `event_b`) via `RandomEventFactory`, timing all six `ProductAlgebraOperation` methods (binding `other=event_b` for binary operations) with `time_composite_set_operation`, and returning a `ProductAlgebraScalabilityExperimentResult`.

**Contract (Docstring):** Run a single pass over all product algebra operations on freshly generated random
events and return timing and structural measurements.

**Parameters:**
- `number_of_variables`: `int` — Number of variables the events are defined over.
- `domain_size`: `int` — Number of distinct elements in the domain of every symbolic variable.
- `number_of_simple_sets`: `int` — Number of simple sets requested for each event.

**Returns:** `ProductAlgebraScalabilityExperimentResult` — Timing and structural measurements for this single run.

**Implementation Details:**
- Key calls: `ProductAlgebraScalabilityExperimentResult`, `functools.partial`, `time_composite_set_operation`, `factory.make_event`, `factory.make_variables`, `RandomEventFactory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:484 (run_scalability_experiment)`

### `run_scalability_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L466-L520`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L466-L520) (55 LOC)

```python
def run_scalability_experiment(number_of_variables: int, domain_size: int, number_of_simple_sets: int, iterations: int=10) -> ProductAlgebraScalabilityAggregateResult
```

**Explanation:** Repeats `product_algebra_scalability_experiment` `iterations` times with freshly sampled events and aggregates every operation's duration and resulting simple-set count via `MeanAndStandardDeviation.from_measurements`, while retaining unrounded mean `total_duration` and `total_resulting_simple_sets` for log-scale plotting in a `ProductAlgebraScalabilityAggregateResult`.

**Contract (Docstring):** Repeatedly run `product_algebra_scalability_experiment` with freshly sampled
random events and aggregate timing and structural measurements across all runs.

**Parameters:**
- `number_of_variables`: `int` — Number of variables the events are defined over.
- `domain_size`: `int` — Number of distinct elements in the domain of every symbolic variable.
- `number_of_simple_sets`: `int` — Number of simple sets requested for each event.
- `iterations`: `int` = `10` — Number of independent runs to aggregate.

**Returns:** `ProductAlgebraScalabilityAggregateResult` — Aggregated mean and standard deviation for all measurements.

**Implementation Details:**
- Key calls: `ProductAlgebraScalabilityAggregateResult`, `statistics.mean`, `mean_and_standard_deviation_of`, `product_algebra_scalability_experiment`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:688 (main)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:700 (main)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:710 (main)`

#### `run_scalability_experiment.<locals>.mean_and_standard_deviation_of`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L490-L498`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L490-L498) (9 LOC)

```python
def mean_and_standard_deviation_of(attribute: str) -> MeanAndStandardDeviation
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute`: `str` — Name of the `ProductAlgebraScalabilityExperimentResult` field to aggregate.

**Returns:** `MeanAndStandardDeviation` — Mean and standard deviation of that field across `results`.

**Implementation Details:**
- Key calls: `MeanAndStandardDeviation.from_measurements`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `run_scalability_experiment` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L677-L756`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L677-L756) (80 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.random_events_experiments.scalability_experiment`) that runs three independent one-factor-at-a-time sweeps around baseline `(3 vars, domain 4, 5 simple sets)`—varying variables `1..8`, domain sizes `2..32`, and simple sets `1..100`—prints three captioned Typst figures, and displays the interactive `ScalabilitySummaryPlot`.

**Implementation Details:**
- Key calls: `ScalabilitySummaryPlot().render(sweeps).show`, `ScalabilitySummaryPlot().render`, `ScalabilitySummaryPlot`, `ScalabilitySweep`, `print`, `TypstRenderer(simple_set_table).render_figure`, `TypstRenderer`, `TypstRenderer(domain_size_table).render_figure`, `TypstRenderer(variable_table).render_figure`, `ExperimentsTable` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:760 (<module>)`

## Classes

### Class `ProductAlgebraOperation`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L40-L75`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L40-L75) | **Bases:** `enum.Enum` | **Class references:** 5 prod, 0 test

The product algebra operations this experiment measures.

Every member's value is the `krrood.random_events.product_algebra.Event` method that performs it, which takes
a second event if `is_binary`.

#### `ProductAlgebraOperation.field_prefix`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L56-L59`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L56-L59) (4 LOC)

```python
@property
def field_prefix(self) -> str
```

**Explanation:** prefix.

**Returns:** `str` — Lowercase name of this operation, used as its dataclass field

**Implementation Details:**
- Key calls: `self.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:64 (ProductAlgebraOperation.duration_field)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:70 (ProductAlgebraOperation.resulting_simple_sets_field)`

#### `ProductAlgebraOperation.duration_field`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L62-L64`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L62-L64) (3 LOC)

```python
@property
def duration_field(self) -> str
```

**Explanation:** Read-only property returning `f'{self.field_prefix}_duration'`.

**Returns:** `str` — Name of the dataclass field holding this operation's duration.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:272 (ProductAlgebraScalabilityExperimentResult.total_duration)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:453 (product_algebra_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:510 (run_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:509 (run_scalability_experiment)`

#### `ProductAlgebraOperation.resulting_simple_sets_field`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L67-L70`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L67-L70) (4 LOC)

```python
@property
def resulting_simple_sets_field(self) -> str
```

**Explanation:** simple set count.

**Returns:** `str` — Name of the dataclass field holding this operation's resulting

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:281 (ProductAlgebraScalabilityExperimentResult.total_resulting_simple_sets)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:454 (product_algebra_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:516 (run_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:515 (run_scalability_experiment)`

#### `ProductAlgebraOperation.is_binary`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L73-L75`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L73-L75) (3 LOC)

```python
@property
def is_binary(self) -> bool
```

**Explanation:** Read-only property returning `len(inspect.signature(self.value).parameters) == 2`.

**Returns:** `bool` — Whether this operation takes a second event as argument.

**Implementation Details:**
- Key calls: `len`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:450 (product_algebra_scalability_experiment)`

### Class `RandomEventFactory`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L79-L180`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L79-L180) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Generates random events over a mix of symbolic and continuous variables for the
scalability experiment.

Variables alternate between symbolic and continuous, so every generated event
involves both variable kinds regardless of `number_of_variables`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_variables` | `int` | *(required)* | How many variables an event is defined over, split between symbolic and continuous. |
| `domain_size` | `int` | *(required)* | Number of distinct elements in the domain of every symbolic variable. |
| `number_of_simple_sets` | `int` | *(required)* | Number of simple events that are unioned to form an event. |
| `continuous_variable_bounds` | `SimpleInterval` | `field(default_factory=lambda: SimpleInterval.from_data(lower=0.0, upper=100.0, left=Bound.CLOSED, right=Bound.CLOSED))` | Lower and upper bound of the universe continuous variables are sampled from. |

#### `RandomEventFactory.make_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L112-L129`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L112-L129) (18 LOC)

```python
def make_variables(self) -> list[Variable]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Variable]` — Fresh variables, one per `number_of_variables`, alternating between symbolic variables with a domain of `domain_size` distinct elements and continuous variables over the real line.

**Implementation Details:**
- Key calls: `range`, `variables.append`, `Symbolic`, `Set.from_iterable`, `Continuous`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:441 (product_algebra_scalability_experiment)`

#### `RandomEventFactory.make_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L131-L144`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L131-L144) (14 LOC)

```python
def make_event(self, variables: list[Variable]) -> Event
```

**Explanation:** Create a random event over the given variables.

**Parameters:**
- `variables`: `list[Variable]` — The variables the event is defined over.

**Returns:** `Event` — An event composed of `number_of_simple_sets` random simple events.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `self._make_simple_event`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:442 (product_algebra_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:443 (product_algebra_scalability_experiment)`

#### `RandomEventFactory._make_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L146-L161`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L146-L161) (16 LOC)

```python
def _make_simple_event(self, variables: list[Variable]) -> SimpleEvent
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `list[Variable]` — The variables the simple event is defined over.

**Returns:** `SimpleEvent` — A simple event that assigns every symbolic variable a random, non-empty subset of its domain and every continuous variable a random bounded interval.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `isinstance`, `self._make_symbolic_value`, `self._make_continuous_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:141 (RandomEventFactory.make_event)`

#### `RandomEventFactory._make_symbolic_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L163-L170`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L163-L170) (8 LOC)

```python
def _make_symbolic_value(self, variable: Symbolic) -> list[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Symbolic` — The symbolic variable to sample a value for.

**Returns:** `list[int]` — A random, non-empty subset of the variable's domain elements.

**Implementation Details:**
- Key calls: `random.sample`, `list`, `random.randint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:155 (RandomEventFactory._make_simple_event)`

#### `RandomEventFactory._make_continuous_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L172-L180`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L172-L180) (9 LOC)

```python
def _make_continuous_value(self) -> Interval
```

**Explanation:** Implementation defined in source.

**Returns:** `Interval` — A random bounded interval within `continuous_variable_bounds`.

**Implementation Details:**
- Key calls: `closed`, `random.uniform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:157 (RandomEventFactory._make_simple_event)`

### Class `ProductAlgebraScalabilityExperimentResult`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L184-L283`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L184-L283) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raw measurements from a single pass over all product algebra operations.

All durations are in seconds. Resulting simple set counts reflect the actual events
produced, which is not necessarily equal to the number of simple sets that were
requested, since equal simple events collapse into one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_variables` | `int` | *(required)* | Number of variables the measured events are defined over. |
| `domain_size` | `int` | *(required)* | Number of distinct elements in the domain of every symbolic variable. |
| `number_of_simple_sets` | `int` | *(required)* | Number of simple sets requested when constructing the measured events. |
| `union_duration` | `float` | *(required)* | Time spent computing the union of two random events. |
| `union_resulting_simple_sets` | `int` | *(required)* | Number of simple sets in the result of the union. |
| `intersection_duration` | `float` | *(required)* | Time spent computing the intersection of two random events. |
| `intersection_resulting_simple_sets` | `int` | *(required)* | Number of simple sets in the result of the intersection. |
| `difference_duration` | `float` | *(required)* | Time spent computing the difference of two random events. |
| `difference_resulting_simple_sets` | `int` | *(required)* | Number of simple sets in the result of the difference. |
| `complement_duration` | `float` | *(required)* | Time spent computing the complement of a random event. |
| `complement_resulting_simple_sets` | `int` | *(required)* | Number of simple sets in the result of the complement. |
| `simplify_duration` | `float` | *(required)* | Time spent simplifying a random event. |
| `simplify_resulting_simple_sets` | `int` | *(required)* | Number of simple sets in the result of the simplification. |
| `make_disjoint_duration` | `float` | *(required)* | Time spent making a random event disjoint. |
| `make_disjoint_resulting_simple_sets` | `int` | *(required)* | Number of simple sets in the result of making the event disjoint. |

#### `ProductAlgebraScalabilityExperimentResult.total_duration`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L269-L274`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L269-L274) (6 LOC)

```python
@property
def total_duration(self) -> float
```

**Explanation:** Read-only property returning `sum((getattr(self, operation.duration_field) for operation in ProductAlgebraOperation))`.

**Returns:** `float` — Sum of every operation's duration for this run.

**Implementation Details:**
- Key calls: `sum`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/ormatic_experiments/scalability.py:317 (run_scalability_experiment)`, `experiments/src/experiments/ormatic_experiments/scalability.py:348 (plot_scalability)`, `experiments/src/experiments/ormatic_experiments/scalability.py:350 (plot_scalability)`, `experiments/src/experiments/ormatic_experiments/scalability.py:353 (plot_scalability)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:504 (run_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:585 (ScalabilitySweep.total_durations)`
- Test references: `test/experiments_test/test_scalability.py:29 (test_experiment_timings_are_non_negative)`

#### `ProductAlgebraScalabilityExperimentResult.total_resulting_simple_sets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L277-L283`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L277-L283) (7 LOC)

```python
@property
def total_resulting_simple_sets(self) -> int
```

**Explanation:** run.

**Returns:** `int` — Sum of every operation's resulting simple set count for this

**Implementation Details:**
- Key calls: `sum`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:506 (run_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:591 (ScalabilitySweep.total_resulting_simple_sets)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:625 (ScalabilitySummaryPlot.render)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:637 (ScalabilitySummaryPlot.render)`

### Class `ProductAlgebraScalabilityAggregateResult`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L287-L390`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L287-L390) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Aggregated statistics over multiple product algebra measurement runs at a fixed
number of variables, domain size and number of simple sets.

Every duration and simple-set-count field is a `MeanAndStandardDeviation`
computed across all iterations of `run_scalability_experiment`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_variables` | `int` | *(required)* | Number of variables the measured events are defined over. |
| `domain_size` | `int` | *(required)* | Number of distinct elements in the domain of every symbolic variable. |
| `number_of_simple_sets` | `int` | *(required)* | Number of simple sets requested when constructing the measured events. |
| `total_duration` | `float` | *(required)* | Mean, across iterations, of the summed duration (s) of every `ProductAlgebraOperation`.  Kept at full precision, unlike the per-operation `MeanAndStandardDeviation` fields below, so it stays visible on a log-scale scalability plot even when individual operations run in microseconds. |
| `total_resulting_simple_sets` | `float` | *(required)* | Mean, across iterations, of the summed resulting simple set count of every `ProductAlgebraOperation`. |
| `union_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over union duration (s) across iterations. |
| `union_resulting_simple_sets` | `MeanAndStandardDeviation` | *(required)* | Statistics over the number of simple sets in the union result across iterations. |
| `intersection_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over intersection duration (s) across iterations. |
| `intersection_resulting_simple_sets` | `MeanAndStandardDeviation` | *(required)* | Statistics over the number of simple sets in the intersection result across iterations. |
| `difference_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over difference duration (s) across iterations. |
| `difference_resulting_simple_sets` | `MeanAndStandardDeviation` | *(required)* | Statistics over the number of simple sets in the difference result across iterations. |
| `complement_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over complement duration (s) across iterations. |
| `complement_resulting_simple_sets` | `MeanAndStandardDeviation` | *(required)* | Statistics over the number of simple sets in the complement result across iterations. |
| `simplify_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over simplification duration (s) across iterations. |
| `simplify_resulting_simple_sets` | `MeanAndStandardDeviation` | *(required)* | Statistics over the number of simple sets in the simplification result across iterations. |
| `make_disjoint_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over make-disjoint duration (s) across iterations. |
| `make_disjoint_resulting_simple_sets` | `MeanAndStandardDeviation` | *(required)* | Statistics over the number of simple sets in the make-disjoint result across iterations. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CompositeSetOperationMeasurement`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L394-L407`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L394-L407) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Wall-clock duration and resulting simple set count of a single algebraic operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `duration` | `float` | *(required)* | Time spent performing the operation, in seconds. |
| `resulting_simple_sets` | `int` | *(required)* | Number of simple sets in the operation's result. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ScalabilityFactor`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L523-L552`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L523-L552) | **Bases:** `enum.Enum` | **Class references:** 4 prod, 0 test

The independent factors that the scalability experiment sweeps, one per
`ScalabilitySweep`.

Every member carries the configuration field it varies, its legend label and its
plot color, so a sweep never needs to look either up by a separate string key.

#### `ScalabilityFactor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L540-L552`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L540-L552) (13 LOC)

```python
def __init__(self, x_attribute: str, label: str, color: str)
```

**Explanation:** Initializes each `ScalabilityFactor` enum member with its result dataclass field name (`x_attribute`), human-readable legend `label`, and hex `color` used by `ScalabilitySummaryPlot`.

**Parameters:**
- `x_attribute`: `str`
- `label`: `str`
- `color`: `str`

**Implementation Details:**
- Mutates state: `self.color`, `self.label`, `self.x_attribute`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ScalabilitySweep`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L556-L591`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L556-L591) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Aggregate results produced by varying a single factor, ready to be summarized
alongside sweeps of the other factors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `factor` | `ScalabilityFactor` | *(required)* | The factor that was varied across the table's rows. |
| `table` | `ExperimentsTable` | *(required)* | Aggregate results, one row per value the factor was swept over. |

#### `ScalabilitySweep.rows`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L573-L575`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L573-L575) (3 LOC)

```python
@property
def rows(self) -> list[ProductAlgebraScalabilityAggregateResult]
```

**Explanation:** Read-only property returning `self.table.experiments`.

**Returns:** `list[ProductAlgebraScalabilityAggregateResult]` — The table's rows, typed as aggregate scalability results.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:580 (ScalabilitySweep.swept_values)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:585 (ScalabilitySweep.total_durations)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:591 (ScalabilitySweep.total_resulting_simple_sets)`

#### `ScalabilitySweep.swept_values`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L578-L580`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L578-L580) (3 LOC)

```python
@property
def swept_values(self) -> list[int]
```

**Explanation:** Read-only property returning `[getattr(row, self.factor.x_attribute) for row in self.rows]`.

**Returns:** `list[int]` — The actual configuration values the factor was swept over.

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:630 (ScalabilitySummaryPlot.render)`

#### `ScalabilitySweep.total_durations`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L583-L585`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L583-L585) (3 LOC)

```python
@property
def total_durations(self) -> list[float]
```

**Explanation:** Read-only property returning `[row.total_duration for row in self.rows]`.

**Returns:** `list[float]` — Per-row mean of the summed duration across all operations.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:636 (ScalabilitySummaryPlot.render)`

#### `ScalabilitySweep.total_resulting_simple_sets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L588-L591`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L588-L591) (4 LOC)

```python
@property
def total_resulting_simple_sets(self) -> list[float]
```

**Explanation:** operations.

**Returns:** `list[float]` — Per-row mean of the summed resulting simple set count across all

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:506 (run_scalability_experiment)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:625 (ScalabilitySummaryPlot.render)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:637 (ScalabilitySummaryPlot.render)`

### Class `ScalabilitySummaryPlot`

**Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L595-L674`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L595-L674) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Renders every scalability sweep into a single summary figure.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `marker_size_range` | `SimpleInterval` | `field(default_factory=lambda: SimpleInterval.from_data(lower=8, upper=40, left=Bound.CLOSED, right=Bound.CLOSED))` | Minimum and maximum marker diameter (px) used to encode resulting simple set counts. |

#### `ScalabilitySummaryPlot.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/scalability_experiment.py:L609-L674`](../../../../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py#L609-L674) (66 LOC)

```python
def render(self, sweeps: list[ScalabilitySweep]) -> go.Figure
```

**Explanation:** Renders all `ScalabilitySweep` curves onto a single log-y Plotly `go.Figure` by normalizing each factor's swept parameter range onto `[0, 1]`, scaling scatter marker diameters between `marker_size_range.lower` and `upper` proportional to `sqrt(size / max_resulting_simple_sets)`, and attaching custom hover tooltips with exact parameter values, durations, and simple-set counts.

**Contract (Docstring):** Summarize every scalability sweep in a single figure.

Each sweep's swept values are normalised to a shared `[0, 1]` "fraction of
range" x-axis, so factors with very different natural ranges (a handful of
variables vs. up to a hundred simple sets) can be compared directly. The y-axis
is the total duration summed over every `ProductAlgebraOperation`, on a
log scale since durations span microseconds to seconds. Marker size encodes the
total resulting simple set count, so structural growth stays visible without a
second axis.

**Parameters:**
- `sweeps`: `list[ScalabilitySweep]` — The scalability sweeps to summarize, one per varied factor.

**Returns:** `go.Figure` — A single Plotly figure summarizing all sweeps.

**Implementation Details:**
- Key calls: `fig.update_yaxes`, `fig.update_xaxes`, `fig.update_layout`, `dict`, `len`, `range`, `max`, `math.sqrt`, `fig.add_trace`, `go.Scatter` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:756 (main)`
