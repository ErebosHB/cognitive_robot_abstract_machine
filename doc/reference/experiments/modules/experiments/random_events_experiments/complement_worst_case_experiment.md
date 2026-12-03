[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.random_events_experiments.complement_worst_case_experiment`

- **Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py) (241 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 4 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Constructs and benchmarks an adversarial worst-case input (`disjoint_clause_event`) vs. a polynomial control (`shared_dimension_event`) for `krrood.random_events.product_algebra.Event.complement`. Demonstrates that exponential blow-up (`2**n` simple sets) arises specifically when `n` clauses own mutually disjoint private variable pairs so De Morgan CNF-to-DNF expansion cannot merge terms, whereas constraining shared dimensions stays linear (`O(n^d)` for fixed `d`), printing two captioned Typst tables.

> **Module docstring:** This module demonstrates, with a concrete constructed input, that
`krrood.random_events.product_algebra.Event.complement` can require time and
output size exponential in the number of input simple sets -- and pins down precisely
which property of the input causes that, as opposed to merely "many simple sets" or
"many variables".

Background
----------
An `krrood.random_events.product_algebra.Event` with `n` simple sets is a DNF
formula `OR_i (AND_j x_j in I_ij)`. Complementing it via De Morgan gives a CNF
`AND_i (OR_j x_j not in I_ij)`, which then has to be re-expressed as a DNF (a union
of boxes) because that is the only representation composite sets have. Re-expanding a
CNF into a DNF means picking one disjunct from every one of the `n` clauses, which
can require up to (branching factor) ** n terms in the worst case.

That worst case is only reachable when the `n` clauses are *mutually independent*
-- no two clauses share a variable, so no two candidate terms can ever merge or
subsume one another. `disjoint_clause_event` builds exactly that: `n` simple
sets, each pinning its own private pair of fresh binary variables, giving a complement
that provably needs `2 ** n` simple sets -- not an artifact of a naive algorithm, the
true minimal answer is that large.

`shared_dimension_event` is the control: the same number of clauses, but all of
them constrain the *same* two variables. Because clauses can now interact along shared
axes, later clauses split and absorb earlier clauses' leftover pieces instead of
multiplying them, and the complement stays linear in `n`. For any fixed number of
variables `d`, the arrangement complexity of `n` axis-aligned boxes in `R^d` is
bounded by `O(n ** d)` (a standard computational-geometry result), so exponential
blow-up in `n` is only reachable if the number of *independent* variables is also
allowed to grow with `n` -- which is exactly what `disjoint_clause_event` does
and `shared_dimension_event` deliberately does not.

## Contents

- **Top-Level Functions:** [`disjoint_clause_event`](#disjoint_clause_event), [`shared_dimension_event`](#shared_dimension_event), [`measure_complement`](#measure_complement), [`main`](#main)
- **Classes:** [`ComplementWorstCaseConstruction`](#class-complementworstcaseconstruction) (1 methods), [`ComplementWorstCaseExperimentResult`](#class-complementworstcaseexperimentresult) (0 methods)

## Top-Level Functions

### `disjoint_clause_event`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L78-L104`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py#L78-L104) (27 LOC)

```python
def disjoint_clause_event(number_of_clauses: int) -> Event
```

**Explanation:** Constructs an adversarial `Event` of `number_of_clauses` simple sets over `2 * number_of_clauses` fresh binary `Symbolic` variables (`{0, 1}`). Clause `i` fixes its own private variable pair `(x_{2i}, x_{2i+1})` to `(1, 1)` while leaving all other variables unconstrained, forcing De Morgan's complement into exactly `2 ** number_of_clauses` unmergeable simple sets.

**Contract (Docstring):** Build the adversarial event that forces
`krrood.random_events.product_algebra.Event.complement` into its exponential worst
case.

Creates `number_of_clauses` simple events over `2 * number_of_clauses` fresh
binary symbolic variables (domain `{0, 1}`). Clause `i` pins its own private
pair of variables `(x_2i, x_2i+1)` to `1` and leaves every other variable
unconstrained. Because every clause's variable support is disjoint from every
other clause's, De Morgan's law turns the complement into a conjunction of
`number_of_clauses` independent binary choices with no possibility of merging
terms across clauses: the minimal disjoint-box representation of the complement
requires exactly `2 ** number_of_clauses` simple sets.

**Parameters:**
- `number_of_clauses`: `int` — Number of mutually independent clauses to construct.

**Returns:** `Event` — The event whose complement is exponential in `number_of_clauses`.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `SimpleEvent.from_data`, `range`, `Symbolic`, `Set.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:193 (main)`

### `shared_dimension_event`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L107-L128`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py#L107-L128) (22 LOC)

```python
def shared_dimension_event(number_of_clauses: int) -> Event
```

**Explanation:** Build the control event: the same number of clauses as
`disjoint_clause_event`, but all clauses constrain the *same* two variables
instead of private ones.

Creates two symbolic variables `x`, `y` with a domain sized to
`number_of_clauses`, and one simple event per clause pinning `(x, y)` to the
diagonal cell `(i, i)`. Because every clause shares the same pair of dimensions,
later clauses can split and absorb earlier clauses' leftover pieces instead of
multiplying them, so the complement stays proportional to `number_of_clauses`.

**Parameters:**
- `number_of_clauses`: `int` — Number of clauses to construct, all sharing dimensions.

**Returns:** `Event` — The event whose complement stays linear in `number_of_clauses`.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `SimpleEvent.from_data`, `range`, `Symbolic`, `Set.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:204 (main)`

### `measure_complement`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L164-L182`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py#L164-L182) (19 LOC)

```python
def measure_complement(construction: ComplementWorstCaseConstruction, event: Event) -> ComplementWorstCaseExperimentResult
```

**Explanation:** Measure `krrood.random_events.product_algebra.Event.complement` on a single
event.

**Parameters:**
- `construction`: `ComplementWorstCaseConstruction` — Which construction `event` was built with.
- `event`: `Event` — The event to complement.

**Returns:** `ComplementWorstCaseExperimentResult` — The measurement, including the resulting complement's simple set count.

**Implementation Details:**
- Key calls: `ComplementWorstCaseExperimentResult`, `len`, `time_composite_set_operation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:191 (main)`, `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:202 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L185-L237`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py#L185-L237) (53 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.random_events_experiments.complement_worst_case_experiment`) that benchmarks `Event.complement` over `disjoint_clause_event(1..12)` and `shared_dimension_event(1, 2, ..., 256)` via `measure_complement`, printing two captioned Typst tables illustrating exponential vs. linear scaling.

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(shared_table).render_figure`, `TypstRenderer`, `TypstRenderer(disjoint_table).render_figure`, `ExperimentsTable`, `measure_complement`, `shared_dimension_event`, `tqdm.tqdm`, `disjoint_clause_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:241 (<module>)`

## Classes

### Class `ComplementWorstCaseConstruction`

**Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L55-L75`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py#L55-L75) | **Bases:** `enum.StrEnum` | **Class references:** 4 prod, 0 test

The two event constructions compared by this experiment.

#### `ComplementWorstCaseConstruction.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L74-L75`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py#L74-L75) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns the descriptive string value of a `ComplementWorstCaseConstruction` enum member for table rendering and logging.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ComplementWorstCaseExperimentResult`

**Source:** [`experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:L132-L161`](../../../../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py#L132-L161) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One measurement of `krrood.random_events.product_algebra.Event.complement` on
a specific construction.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `construction` | `ComplementWorstCaseConstruction` | *(required)* | Which of the two constructions this measurement was taken on. |
| `number_of_clauses` | `int` | *(required)* | Number of simple sets the measured event was built from. |
| `number_of_dimensions` | `int` | *(required)* | Number of variables the measured event is defined over. |
| `complement_simple_sets` | `int` | *(required)* | Number of simple sets in the computed complement. |
| `duration` | `float` | *(required)* | Time spent computing the complement, in seconds. |

*No methods defined directly on this class (pure data/enum/marker class).*
