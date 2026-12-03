[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.random_events_experiments.task_condition_survey.set_kind_survey`

- **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py) (505 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 9 classes, 2 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Aggregates static condition surveys across RoboCasa, ManiSkill, and RLBench (`SetKindSurvey`, `SurveyedDataset`, `PredicateGeometry` and suite-specific `PredicateGeometryVocabulary` subclasses, `main`). Tallies `ConditionKind` frequencies (`DISCRETE`, `CONTINUOUS`, `HYBRID`, `UNDETERMINED`), counts first-order quantified tasks, computes mean DNF simple-set sizes via `ConditionEventTranslator`, estimates analytic single-box IoU fidelity (`1.0` for symbolic/axis-aligned, `pi/6` for 3D balls, `pi/4` for 2D discs), writes `set_kind_frequencies.json`, and prints a Typst figure.

> **Module docstring:** This module surveys which kinds of set occur in a dataset's task conditions, how often,
and what representing them as a random event costs and captures.

One row per dataset and kind of set, giving the number of conditions of that kind, the
percentage of the dataset's conditions they are, how many of them are first order, the
average number of simple sets their representation needs, and the average intersection
over union between that representation and the region a condition's predicates really
describe.

A condition quantifying over the objects a scene provides is first order, and the
product algebra is propositional, so such a condition is counted and reported but never
translated: what it costs to represent would otherwise be decided by how many objects
the survey chose to instantiate it over.

The intersection over union follows from the shape a predicate describes. A predicate
over a finite set of states, and one bounding a quantity per axis, are both represented
exactly. A predicate thresholding a Euclidean distance is a ball, which no *single* axis-aligned
box captures exactly: in three dimensions a ball fills `pi / 6` of the box bounding it,
and in the horizontal plane a disc fills `pi / 4` of its bounding square. Spending more
than one box captures more of it, and
`experiments.random_events_experiments.curved_region_approximation` measures how much
more, so the fidelity reported here is what one box per predicate buys and not a limit.

## Contents

- **Top-Level Functions:** [`stated_conditions`](#stated_conditions), [`main`](#main)
- **Classes:** [`PredicateGeometry`](#class-predicategeometry) (1 methods), [`GeometryMarker`](#class-geometrymarker) (1 methods), [`PredicateGeometryVocabulary`](#class-predicategeometryvocabulary) (1 methods), [`RoboCasaPredicateGeometry`](#class-robocasapredicategeometry) (0 methods), [`ManiSkillPredicateGeometry`](#class-maniskillpredicategeometry) (0 methods), [`RLBenchPredicateGeometry`](#class-rlbenchpredicategeometry) (0 methods), [`SetKindFrequency`](#class-setkindfrequency) (0 methods), [`SurveyedDataset`](#class-surveyeddataset) (0 methods), [`SetKindSurvey`](#class-setkindsurvey) (5 methods)

## Top-Level Functions

### `stated_conditions`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L446-L456`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L446-L456) (11 LOC)

```python
def stated_conditions(reader: TaskConditionReader) -> dict[str, StatedTaskCondition]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reader`: `TaskConditionReader` — Reads one suite's conditions.

**Returns:** `dict[str, StatedTaskCondition]` — The conditions of that suite that were read in full and state at least one proposition, which are the ones a kind can be established for.

**Implementation Details:**
- Key calls: `reader.conditions().items`, `reader.conditions`, `condition.is_fully_read`, `condition.propositions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:483 (main)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:476 (main)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:469 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L459-L501`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L459-L501) (43 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.random_events_experiments.task_condition_survey.set_kind_survey`) that statically surveys installed RoboCasa, ManiSkill, and RLBench task trees, filters to fully-read conditions via `stated_conditions`, writes `set_kind_survey_output/set_kind_frequencies.json`, and prints the summary table as a Typst figure.

**Contract (Docstring):** Surveys every installed suite and prints the table, recording the rows alongside it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(table).render_figure`, `TypstRenderer`, `table.write_manifest`, `ExperimentsTable`, `SetKindSurvey(datasets=datasets).run`, `SetKindSurvey`, `SurveyedDataset`, `stated_conditions`, `RoboCasaConditionSurvey.for_installed_robocasa` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:505 (<module>)`

## Classes

### Class `PredicateGeometry`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L65-L108`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L65-L108) | **Bases:** `enum.Enum` | **Class references:** 24 prod, 14 test

The shape of the region a predicate describes, which decides how much of it an axis-
aligned representation captures.

#### `PredicateGeometry.intersection_over_union`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L97-L108`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L97-L108) (12 LOC)

```python
@property
def intersection_over_union(self) -> float | None
```

**Explanation:** Read-only property returning `{PredicateGeometry.SYMBOLIC: 1.0, PredicateGeometry.AXIS_ALIGNED: 1.0, PredicateGeometry.EUCLIDEAN_BALL: math.pi / 6.0, PredicateGeometry.EUCLIDEAN_DISC: math.pi / 4.0, PredicateGe`.

**Returns:** `float | None` — The fraction of the region's axis-aligned representation that the region itself fills, or `None` when the shape was not established.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:435 (SetKindSurvey.average_fidelity)`
- Test references: `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:82 (test_predicate_over_a_finite_domain_is_represented_exactly)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:95 (test_threshold_on_a_three_dimensional_distance_is_a_ball)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:108 (test_threshold_on_a_horizontal_distance_is_a_disc)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:121 (test_bound_taken_per_axis_is_represented_exactly)`

### Class `GeometryMarker`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L112-L133`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L112-L133) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 25 prod, 2 test

Source text a suite writes, and the shape a predicate written with it describes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source_text` | `str` | *(required)* | The text this marker is recognised by. |
| `geometry` | `PredicateGeometry` | *(required)* | The shape a predicate written with it describes. |

#### `GeometryMarker.marks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L127-L133`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L127-L133) (7 LOC)

```python
def marks(self, written_as: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `written_as`: `str` — The part of a proposition this marker is about, as the task writes it.

**Returns:** `bool` — Whether the marker occurs in it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:173 (PredicateGeometryVocabulary.geometry_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:176 (PredicateGeometryVocabulary.geometry_of)`
- Test references: `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:70 (test_marker_marks_the_text_it_occurs_in)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:71 (test_marker_marks_the_text_it_occurs_in)`

### Class `PredicateGeometryVocabulary`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L137-L178`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L137-L178) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 2 test

Establishes the shape each predicate describes, from what it is applied under.

A suite takes its measures over its own quantities, so a suite supplies its own
markers. Establishing no shape is the honest default: a predicate whose shape is not
stated is left out of the fidelity average rather than assigned one it was not shown
to have.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes_by_application` | `tuple[GeometryMarker, ...]` | `()` | Shape assigned by what a measure was applied to, consulted before the measure's own name because slicing a position changes the dimension of the region it describes. |
| `shapes_by_measure` | `tuple[GeometryMarker, ...]` | `()` | Shape assigned by the name a measure is taken under, consulted in order. |

#### `PredicateGeometryVocabulary.geometry_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L158-L178`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L158-L178) (21 LOC)

```python
def geometry_of(self, proposition: StatedProposition) -> PredicateGeometry
```

**Explanation:** What the measure was applied to decides first, since the same measure taken over a
whole position and over a slice of one describes regions of different dimension.
Each set of markers is matched only against the part of the proposition it is about,
so a marker naming a measure cannot be matched by an object's name.

**Parameters:**
- `proposition`: `StatedProposition` — A proposition a condition states.

**Returns:** `PredicateGeometry` — The shape of the region it describes.

**Implementation Details:**
- Key calls: `marker.marks`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:435 (SetKindSurvey.average_fidelity)`
- Test references: `test/experiments_test/test_task_condition_survey/test_mani_skill_condition_survey.py:153 (shape_of)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:79 (test_predicate_over_a_finite_domain_is_represented_exactly)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:90 (test_threshold_on_a_three_dimensional_distance_is_a_ball)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:103 (test_threshold_on_a_horizontal_distance_is_a_disc)`, `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:116 (test_bound_taken_per_axis_is_represented_exactly)` (+3 more)

### Class `RoboCasaPredicateGeometry`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L182-L201`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L182-L201) | **Bases:** `PredicateGeometryVocabulary` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 7 test

Establishes the shape each predicate RoboCasa applies describes.

Every distance RoboCasa thresholds inside a condition is taken in the horizontal
plane except the two gripper clearances, which are taken in space.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes_by_measure` | `tuple[GeometryMarker, ...]` | `(GeometryMarker('gripper_obj_far', PredicateGeometry.EUCLIDEAN_BALL), GeometryMarker('gripper_fxtr_far', PredicateGeometry.EUCLIDEAN_BALL), GeometryMarker('norm', PredicateGeometry.EUCLIDEAN_DISC), GeometryMarker('bbox_min_dist', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('abs', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('min', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('max', PredicateGeometry.AXIS_ALIGNED))` | Shape assigned by the name a measure is taken under, consulted in order. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ManiSkillPredicateGeometry`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L205-L235`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L205-L235) | **Bases:** `PredicateGeometryVocabulary` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Establishes the shape each predicate ManiSkill applies describes.

ManiSkill takes a distance both over a whole position and over a position sliced to
its first two axes, so the shape follows from what the measure was applied to rather
than from the measure's name alone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes_by_application` | `tuple[GeometryMarker, ...]` | `(GeometryMarker(':2]', PredicateGeometry.EUCLIDEAN_DISC), GeometryMarker(':1]', PredicateGeometry.AXIS_ALIGNED))` | A distance taken over a position sliced to two axes is a distance in a plane, and one sliced to a single axis is a bound on that axis. |
| `shapes_by_measure` | `tuple[GeometryMarker, ...]` | `(GeometryMarker('is_static', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('norm', PredicateGeometry.EUCLIDEAN_BALL), GeometryMarker('abs', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('max', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('min', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('qpos', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('qvel', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('pose.p', PredicateGeometry.AXIS_ALIGNED))` | Shape assigned by the name a measure is taken under, consulted in order. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RLBenchPredicateGeometry`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L239-L253`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L239-L253) | **Bases:** `PredicateGeometryVocabulary` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Establishes the shape each condition RLBench registers describes.

Its continuous conditions bound one coordinate each: a joint's displacement is a
bound on a single axis, while a deviation from a path is a distance in space.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes_by_measure` | `tuple[GeometryMarker, ...]` | `(GeometryMarker('JointCondition', PredicateGeometry.AXIS_ALIGNED), GeometryMarker('FollowCondition', PredicateGeometry.EUCLIDEAN_BALL))` | Shape assigned to each of the suite's continuous conditions. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SetKindFrequency`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L260-L300`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L260-L300) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

How often one kind of set occurs in one dataset, and what representing it costs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dataset` | `str` | *(required)* | Dataset the conditions were read from. |
| `set_kind` | `ConditionKind` | *(required)* | Kind of set the conditions describe. |
| `condition_count` | `int` | *(required)* | Number of conditions describing a set of that kind. |
| `percentage` | `float` | *(required)* | Percentage of the dataset's conditions that describe a set of that kind. |
| `first_order_condition_count` | `int` | *(required)* | Number of those conditions that quantify over the objects a scene provides, and so state something no propositional representation captures. |
| `average_simple_sets` | `float \| None` | *(required)* | Average number of simple sets the random event representing such a condition needs, taken over the conditions that are propositional, or `None` when all of them quantify. |
| `average_intersection_over_union` | `float \| None` | *(required)* | Average, over the predicates these conditions apply, of the fraction of a predicate's axis-aligned representation that the region it describes fills, or `None` when none of those predicates has an established shape. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SurveyedDataset`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L304-L333`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L304-L333) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 4 test

One dataset's conditions, together with what its own predicates describe.

Two datasets name their predicates differently and take their measures over
different quantities, so the shape a predicate describes is established per dataset
rather than once for all of them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | Name the dataset is reported under. |
| `conditions` | `dict[str, StatedTaskCondition]` | *(required)* | The condition each of its tasks states, keyed by the name of the class defining the task.  A key is the name read out of the suite's source rather than a member of an enumeration of tasks, since which tasks a suite defines is settled by the version of it that happens to be installed. |
| `geometry` | `PredicateGeometryVocabulary` | `field(default_factory=PredicateGeometryVocabulary)` | Establishes the shape each of its predicates describes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SetKindSurvey`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L337-L440`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L337-L440) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 4 test

Counts the kinds of set occurring in each of a number of datasets, and measures what
representing them costs and captures.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `datasets` | `list[SurveyedDataset]` | *(required)* | The datasets to survey, reported in the order given. |

#### `SetKindSurvey.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L348-L357`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L348-L357) (10 LOC)

```python
def run(self) -> list[SetKindFrequency]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[SetKindFrequency]` — One entry per dataset and kind of set, most frequent first within each dataset.

**Implementation Details:**
- Key calls: `self.frequencies_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:490 (main)`
- Test references: `test/experiments_test/test_task_condition_survey/test_set_kind_survey.py:205 (test_datasets_are_surveyed_separately)`

#### `SetKindSurvey.frequencies_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L359-L386`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L359-L386) (28 LOC)

```python
def frequencies_of(self, dataset: SurveyedDataset) -> list[SetKindFrequency]
```

**Explanation:** Groups all `StatedTaskCondition` objects in `dataset` by their `ConditionKind` and produces one `SetKindFrequency` row per kind sorted by descending frequency. Computes percentage share, first-order quantified count, mean DNF simple-set count over propositional conditions (`average_simple_sets`), and mean single-box geometric IoU fidelity (`average_fidelity`).

**Parameters:**
- `dataset`: `SurveyedDataset` — A dataset's conditions and the shapes its predicates describe.

**Returns:** `list[SetKindFrequency]` — One entry per kind of set occurring in that dataset.

**Implementation Details:**
- Key calls: `SetKindFrequency`, `len`, `self.first_order`, `self.average_simple_sets`, `self.average_fidelity`, `sorted`, `by_kind.items`, `sum`, `by_kind.values`, `dataset.conditions.values` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:356 (SetKindSurvey.run)`

#### `SetKindSurvey.first_order`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L389-L396`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L389-L396) (8 LOC)

```python
@staticmethod
def first_order(conditions: list[StatedTaskCondition]) -> list[StatedTaskCondition]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `conditions`: `list[StatedTaskCondition]` — Conditions of one kind.

**Returns:** `list[StatedTaskCondition]` — Those of them that quantify over the objects a scene provides.

**Implementation Details:**
- Key calls: `condition.quantifications`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:377 (SetKindSurvey.frequencies_of)`

#### `SetKindSurvey.average_simple_sets`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L398-L419`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L398-L419) (22 LOC)

```python
def average_simple_sets(self, conditions: list[StatedTaskCondition]) -> float | None
```

**Explanation:** A quantified condition is left out rather than instantiated over a chosen number
of objects, since the number chosen would then decide the cost reported.

**Parameters:**
- `conditions`: `list[StatedTaskCondition]` — Conditions of one kind.

**Returns:** `float | None` — The average number of simple sets their representations need, or `None` when every one of them quantifies.

**Implementation Details:**
- Key calls: `float`, `statistics.mean`, `translator.simple_set_count`, `condition.quantifications`, `ConditionEventTranslator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:378 (SetKindSurvey.frequencies_of)`

#### `SetKindSurvey.average_fidelity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:L421-L440`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py#L421-L440) (20 LOC)

```python
def average_fidelity(self, conditions: list[StatedTaskCondition], geometry: PredicateGeometryVocabulary) -> float | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `conditions`: `list[StatedTaskCondition]` — Conditions of one kind.
- `geometry`: `PredicateGeometryVocabulary` — Establishes the shape each of the dataset's predicates describes.

**Returns:** `float | None` — The average, over the propositions they state, of how much of a proposition's axis-aligned representation the region it describes fills, or `None` when none of them has an established shape.

**Implementation Details:**
- Key calls: `statistics.mean`, `geometry.geometry_of`, `condition.propositions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:379 (SetKindSurvey.frequencies_of)`
