[Master Index](../../../README.md) / [Package Guide (`experiments`)](../../README.md)

# Module `experiments.experiment_definitions`

- **Source:** [`experiments/src/experiments/experiment_definitions.py`](../../../../../experiments/src/experiments/experiment_definitions.py) (434 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 10 classes, 0 top-level functions, 21 total functions/methods (21 active, 0 test-only, 0 unreferenced)

## Overview

Shared scientific reporting and measurement primitives used across nearly every benchmark in `experiments`. Provides unit-aware statistics (`Unit`, `MeanAndStandardDeviation`, `IncompatibleUnitConversionError`), confidence-interval volume/percentage bounds (`VolumeBound`, `PercentageBound`), recursive dataclass-introspected tabular rows (`ExperimentResult`, `ExperimentsTable` with flat JSON manifest export), and Typst `#table`/`#figure` generation (`TypstRenderer`).

## Contents

- **Classes:** [`Unit`](#class-unit) (0 methods), [`IncompatibleUnitConversionError`](#class-incompatibleunitconversionerror) (2 methods), [`MeanAndStandardDeviation`](#class-meanandstandarddeviation) (3 methods), [`VolumeBound`](#class-volumebound) (1 methods), [`PercentageBound`](#class-percentagebound) (2 methods), [`ExperimentResult`](#class-experimentresult) (4 methods), [`RowsOfDifferingTypes`](#class-rowsofdifferingtypes) (0 methods), [`RowIsNotAnExperimentResult`](#class-rowisnotanexperimentresult) (0 methods), [`ExperimentsTable`](#class-experimentstable) (5 methods), [`TypstRenderer`](#class-typstrenderer) (4 methods)

## Classes

### Class `Unit`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L24-L31`](../../../../../experiments/src/experiments/experiment_definitions.py#L24-L31) | **Bases:** `StrEnum` | **Class references:** 37 prod, 14 test

The physical unit a `MeanAndStandardDeviation` is expressed in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IncompatibleUnitConversionError`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L41-L64`](../../../../../experiments/src/experiments/experiment_definitions.py#L41-L64) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Raised when a `MeanAndStandardDeviation` is converted to or from a unit that
has no known conversion factor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source_unit` | `Unit` | *(required)* | The unit the value was expressed in. |
| `target_unit` | `Unit` | *(required)* | The unit conversion was requested to. |

#### `IncompatibleUnitConversionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L57-L61`](../../../../../experiments/src/experiments/experiment_definitions.py#L57-L61) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `IncompatibleUnitConversionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L63-L64`](../../../../../experiments/src/experiments/experiment_definitions.py#L63-L64) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MeanAndStandardDeviation`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L68-L123`](../../../../../experiments/src/experiments/experiment_definitions.py#L68-L123) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 21 test

Class that represents a mean and standard deviation for tables that will be directly
rendered as mean +- standard deviation.

Use this in experiment results when you want to render a mean +- standard deviation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mean` | `float` | *(required)* | The mean of the measurements. |
| `standard_deviation` | `float` | *(required)* | The standard deviation of the measurements. |
| `unit` | `Unit` | `Unit.NONE` | The physical unit `mean` and `standard_deviation` are expressed in. |

#### `MeanAndStandardDeviation.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L91-L93`](../../../../../experiments/src/experiments/experiment_definitions.py#L91-L93) (3 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats a `MeanAndStandardDeviation` measurement for human-readable tables as `<mean> ± <std>` (both rounded to 2 decimals) followed by the unit suffix when `self.unit` is not `Unit.NONE`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `round`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MeanAndStandardDeviation.from_measurements`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L96-L104`](../../../../../experiments/src/experiments/experiment_definitions.py#L96-L104) (9 LOC)

```python
@classmethod
def from_measurements(cls, measurements: list[float], unit: Unit=Unit.NONE) -> MeanAndStandardDeviation
```

**Explanation:** Constructs a `MeanAndStandardDeviation` from a list of raw numeric `measurements` and optional physical `unit`. Uses `statistics.mean` rounded to 2 decimals and sample standard deviation (`statistics.stdev` rounded to 4 decimals, or `0.0` when fewer than 2 samples are given); called 30+ times across benchmark suites in `experiments`.

**Parameters:**
- `measurements`: `list[float]`
- `unit`: `Unit` = `Unit.NONE`

**Returns:** `MeanAndStandardDeviation`

**Implementation Details:**
- Key calls: `cls`, `round`, `statistics.mean`, `len`, `statistics.stdev`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (30 sites) (cross-pkg: 0, intra-pkg: 30, dynamic: 0, tests: 9)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:369 (QueryMeasurement.conditioning_speeds)`, `experiments/src/experiments/circuit_learning/measurements.py:396 (QueryMeasurement.truncation_speeds)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:136 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:133 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:130 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:127 (ControlLoopBenchmarkResult.from_profiles)` (+24 more)
- Test references: `test/experiments_test/test_control_loop_benchmark.py:132 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:135 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:138 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:141 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:159 (TestRepetitionAggregation.test_maximum_of_every_repetition_is_kept)` (+4 more)

#### `MeanAndStandardDeviation.to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L106-L123`](../../../../../experiments/src/experiments/experiment_definitions.py#L106-L123) (18 LOC)

```python
def to(self, unit: Unit) -> MeanAndStandardDeviation
```

**Explanation:** Convert this value to another unit.

**Parameters:**
- `unit`: `Unit` — The unit to convert to.

**Returns:** `MeanAndStandardDeviation` — Returns `MeanAndStandardDeviation(mean=round(self.mean * factor, 2), standard_deviation=round(self.standard_deviation * factor, 4), unit=unit)`.

**Implementation Details:**
- Key calls: `MeanAndStandardDeviation`, `round`, `IncompatibleUnitConversionError`
- Raises: `IncompatibleUnitConversionError` (If either the current or the requested unit has no known conversion factor.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 5)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:136 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:127 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:123 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:120 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:319 (run_ab_comparison)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:512 (GraphOfConvexSetsFreespaceBenchmark.run)` (+4 more)
- Test references: `test/experiments_test/test_control_loop_benchmark.py:132 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:138 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:159 (TestRepetitionAggregation.test_maximum_of_every_repetition_is_kept)`, `test/experiments_test/test_experiment_definitions.py:123 (test_converting_seconds_to_milliseconds_scales_by_a_thousand)`, `test/experiments_test/test_experiment_definitions.py:134 (test_converting_an_untagged_value_is_rejected)`

### Class `VolumeBound`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L127-L137`](../../../../../experiments/src/experiments/experiment_definitions.py#L127-L137) | **Bases:** `Bounds[float]` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 8 test

A `Bounds` interval known to contain some volume, for tables that report a
bounded estimate instead of a single point value.

Use this in experiment results whenever the true volume cannot be measured exactly
(e.g. it was estimated by sampling) but valid lower and/or upper bounds can be.

#### `VolumeBound.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L136-L137`](../../../../../experiments/src/experiments/experiment_definitions.py#L136-L137) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats a `VolumeBound` confidence interval as `[<lower>, <upper>]` with both endpoints rounded to 4 decimal places for compact display in Typst and Markdown tables.

**Returns:** `str`

**Implementation Details:**
- Key calls: `round`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `PercentageBound`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L141-L170`](../../../../../experiments/src/experiments/experiment_definitions.py#L141-L170) | **Bases:** `Bounds[float]` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

A `Bounds` interval, in percent, bounding the ratio of two
`VolumeBound` quantities.

Use this to express one bounded volume as a share of another (e.g. how much of the
true free volume a covering is known to reach) without collapsing either bound into
a single, falsely precise point estimate.

#### `PercentageBound.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L151-L152`](../../../../../experiments/src/experiments/experiment_definitions.py#L151-L152) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats a `PercentageBound` confidence interval as `[<lower>%, <upper>%]` with both percentage endpoints rounded to 2 decimal places.

**Returns:** `str`

**Implementation Details:**
- Key calls: `round`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PercentageBound.ratio_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L155-L170`](../../../../../experiments/src/experiments/experiment_definitions.py#L155-L170) (16 LOC)

```python
@classmethod
def ratio_of(cls, numerator: VolumeBound, denominator: VolumeBound) -> PercentageBound
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `numerator`: `VolumeBound` — Bound on the covered quantity.
- `denominator`: `VolumeBound` — Bound on the reference quantity.

**Returns:** `PercentageBound` — A percentage bound on `numerator / denominator`, clipped to `[0, 100]`. The worst case for each end is used: the lower end pairs the smallest numerator with the largest denominator, and vice versa for the upper end.

**Implementation Details:**
- Key calls: `cls`, `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:483 (GraphOfConvexSetsFreespaceBenchmark.run)`
- Test references: `test/experiments_test/test_experiment_definitions.py:144 (test_ratio_of_pairs_worst_case_ends)`, `test/experiments_test/test_experiment_definitions.py:156 (test_ratio_of_clips_at_one_hundred_percent)`, `test/experiments_test/test_experiment_definitions.py:164 (test_ratio_of_a_fully_covered_exact_match_is_exactly_one_hundred_percent)`

### Class `ExperimentResult`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L174-L236`](../../../../../experiments/src/experiments/experiment_definitions.py#L174-L236) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 3 test

Class for results from experiments.

Use this when you want to create a table of results (measurements) from experiments
for scientific articles.

This class is like a single row in a table of experiments.

Assumptions made here are that there are only built in like fields or one-to-one
relationships with other ExperimentResult classes.

#### `ExperimentResult.introspector`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L188-L189`](../../../../../experiments/src/experiments/experiment_definitions.py#L188-L189) (2 LOC)

```python
@classmethod
def introspector(cls) -> AttributeIntrospector
```

**Explanation:** Returns the `DataclassOnlyIntrospector` instance used by `recursive_fields` and `get_column_values` to discover dataclass fields on `ExperimentResult` subclasses.

**Returns:** `AttributeIntrospector`

**Implementation Details:**
- Key calls: `DataclassOnlyIntrospector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:202 (ExperimentResult.recursive_fields)`, `experiments/src/experiments/experiment_definitions.py:227 (ExperimentResult.get_column_values)`

#### `ExperimentResult.recursive_fields`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L192-L210`](../../../../../experiments/src/experiments/experiment_definitions.py#L192-L210) (19 LOC)

```python
@classmethod
def recursive_fields(cls) -> list[DiscoveredAttribute]
```

**Explanation:** > **Note:** A field annotated with anything other than a class, such as a measurement
    that may be absent, reports a value of its own and is therefore a column.

**Returns:** `list[DiscoveredAttribute]` — One attribute per column of the row, with the attributes of a result held by this one taking the place of the field holding it.

**Implementation Details:**
- Key calls: `cls.introspector().discover`, `cls.introspector`, `isinstance`, `issubclass`, `result.extend`, `resolved_type.recursive_fields`, `result.append`, `get_type_hints_of_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:214 (ExperimentResult.get_column_names)`

#### `ExperimentResult.get_column_names`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L213-L214`](../../../../../experiments/src/experiments/experiment_definitions.py#L213-L214) (2 LOC)

```python
@classmethod
def get_column_names(cls) -> list[str]
```

**Explanation:** Returns the flattened list of table column header names for an `ExperimentResult` subclass by extracting `field_.field.name` across `cls.recursive_fields()` (recursively inlining nested `ExperimentResult` fields).

**Returns:** `list[str]`

**Implementation Details:**
- Key calls: `cls.recursive_fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:422 (_markdown_ab_table)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:177 (TestRepetitionAggregation.test_every_measurement_becomes_a_column)`, `test/experiments_test/test_experiment_definitions.py:178 (test_quantity_that_may_be_unestablished_is_a_column)`, `test/experiments_test/test_experiment_definitions.py:207 (test_result_reported_within_another_contributes_its_own_columns)`

#### `ExperimentResult.get_column_values`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L216-L236`](../../../../../experiments/src/experiments/experiment_definitions.py#L216-L236) (21 LOC)

```python
def get_column_values(self) -> list[Any]
```

**Explanation:** > **Note:** The values are recursed the same way `recursive_fields` recurses the
    columns, since a nested result's values live on the nested result and not on the
    row holding it.

**Returns:** `list[Any]` — One value per column of the row, with a result held by this one contributing its own values in place of the field holding it.

**Implementation Details:**
- Key calls: `self.introspector().discover`, `self.introspector`, `type`, `getattr`, `isinstance`, `issubclass`, `values.extend`, `value.get_column_values`, `values.append`, `get_type_hints_of_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:383 (TypstRenderer.render_row)`

### Class `RowsOfDifferingTypes`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L239-L244`](../../../../../experiments/src/experiments/experiment_definitions.py#L239-L244) | **Bases:** `Exception` | **Class references:** 1 prod, 2 test

Raised when a table is built over rows of more than one type, since a table's
columns come from its row type and rows of different types have no common set of
columns.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RowIsNotAnExperimentResult`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L247-L251`](../../../../../experiments/src/experiments/experiment_definitions.py#L247-L251) | **Bases:** `Exception` | **Class references:** 1 prod, 2 test

Raised when a table is built over rows that are not experiment results, which have
no columns to present.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExperimentsTable`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L255-L335`](../../../../../experiments/src/experiments/experiment_definitions.py#L255-L335) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 13 test

A collection of experiments ready to be presented as a table in a scientific
article.

This class assumes that all rows in the table have the same type and are a subclass
of ExperimentResult.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `experiments` | `list[ExperimentResult]` | *(required)* | The list of experiments to be presented in the table. |

#### `ExperimentsTable.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L269-L282`](../../../../../experiments/src/experiments/experiment_definitions.py#L269-L282) (14 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates structural homogeneity of `self.experiments` upon construction. Allows empty tables, but raises `RowsOfDifferingTypes` if rows span more than one concrete class and `RowIsNotAnExperimentResult` if the single row class does not subclass `ExperimentResult`.

**Implementation Details:**
- Key calls: `issubclass`, `RowIsNotAnExperimentResult`, `len`, `RowsOfDifferingTypes`, `', '.join`, `sorted`, `type`
- Raises: `RowIsNotAnExperimentResult`; `RowsOfDifferingTypes`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ExperimentsTable.row_class`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L285-L288`](../../../../../experiments/src/experiments/experiment_definitions.py#L285-L288) (4 LOC)

```python
@property
def row_class(self) -> type[ExperimentResult] | None
```

**Explanation:** Returns the concrete `ExperimentResult` subclass shared by all rows in `self.experiments`, or `None` when the table is empty.

**Returns:** `type[ExperimentResult] | None`

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:390 (TypstRenderer.render_table)`

#### `ExperimentsTable.write_manifest`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L290-L302`](../../../../../experiments/src/experiments/experiment_definitions.py#L290-L302) (13 LOC)

```python
def write_manifest(self, output_directory: pathlib.Path, file_name: str) -> pathlib.Path
```

**Explanation:** Records the rows as JSON alongside the table presenting them.

**Parameters:**
- `output_directory`: `pathlib.Path` — Directory the manifest is written to.
- `file_name`: `str` — Name of the manifest file.

**Returns:** `pathlib.Path` — Path the manifest was written to.

**Implementation Details:**
- Key calls: `manifest_path.write_text`, `json.dumps`, `self.as_json_rows`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:491 (main)`
- Test references: `test/experiments_test/test_experiment_definitions.py:272 (test_manifest_records_every_row_in_a_readable_form)`, `test/experiments_test/test_experiment_definitions.py:304 (test_manifest_records_a_nested_result_flat)`, `test/experiments_test/test_experiment_definitions.py:319 (test_manifest_keeps_an_unestablished_measurement_distinguishable)`, `test/experiments_test/test_experiment_definitions.py:344 (test_manifest_records_a_measurement_reported_as_a_spread)`, `test/experiments_test/test_experiment_definitions.py:379 (test_manifest_records_several_measurements_of_one_column)`

#### `ExperimentsTable.as_json_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L304-L317`](../../../../../experiments/src/experiments/experiment_definitions.py#L304-L317) (14 LOC)

```python
def as_json_rows(self) -> list[dict[str, Any]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[dict[str, Any]]` — One entry per row, holding the same columns the table presents, so that a result reported within another is recorded flat rather than nested.

**Implementation Details:**
- Key calls: `self.as_json_value`, `zip`, `row.recursive_fields`, `row.get_column_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:301 (ExperimentsTable.write_manifest)`

#### `ExperimentsTable.as_json_value`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L320-L335`](../../../../../experiments/src/experiments/experiment_definitions.py#L320-L335) (16 LOC)

```python
@classmethod
def as_json_value(cls, value: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value that may contain enum members or nested results, neither of which `json` can serialise on its own.

**Returns:** `Any` — The value with every enum member replaced by its name and every nested result replaced by its fields.

**Implementation Details:**
- Recursive implementation.
- Key calls: `is_dataclass`, `isinstance`, `cls.as_json_value`, `asdict`, `value.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:311 (ExperimentsTable.as_json_rows)`

### Class `TypstRenderer`

**Source:** [`experiments/src/experiments/experiment_definitions.py:L339-L434`](../../../../../experiments/src/experiments/experiment_definitions.py#L339-L434) | **Decorators:** `@dataclass` | **Class references:** 45 prod, 3 test

Represents a renderer for converting an ExperimentsTable into Typst markup.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `experiments_table` | `ExperimentsTable` | *(required)* | The experiments to render. |
| `reported_decimals` | `int` | `2` | Number of decimals a measured quantity is reported to. |
| `absent_measurement` | `str` | `'--'` | What is written where an experiment established no value. |

#### `TypstRenderer.render_cell`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L359-L376`](../../../../../experiments/src/experiments/experiment_definitions.py#L359-L376) (18 LOC)

```python
def render_cell(self, value: Any) -> str
```

**Explanation:** Renders a single value as a reader of the table should see it.

A value the experiment holds as a name is written as that name, a measured
quantity is written at the precision the table reports, and a measurement the
experiment did not establish is marked absent rather than written as a number.

**Parameters:**
- `value`: `Any` — One value of a row.

**Returns:** `str` — The Typst cell content for it.

**Implementation Details:**
- Key calls: `str`, `isinstance`, `value.name.replace('_', ' ').title`, `value.name.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:383 (TypstRenderer.render_row)`

#### `TypstRenderer.render_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L378-L384`](../../../../../experiments/src/experiments/experiment_definitions.py#L378-L384) (7 LOC)

```python
def render_row(self, row: ExperimentResult) -> str
```

**Explanation:** Renders the cells of a single row in Typst format.

**Parameters:**
- `row`: `ExperimentResult`

**Returns:** `str` — Returns `', '.join([f'[{self.render_cell(value)}]' for value in row.get_column_values()])`.

**Implementation Details:**
- Key calls: `', '.join`, `self.render_cell`, `row.get_column_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/experiment_definitions.py:408 (TypstRenderer.render_table)`

#### `TypstRenderer.render_table`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L386-L422`](../../../../../experiments/src/experiments/experiment_definitions.py#L386-L422) (37 LOC)

```python
def render_table(self) -> str
```

**Explanation:** Serializes `self.experiments_table` into a Typst `#table(...)` markup block with centered alignment and bold title-cased headers derived from `row_class.get_column_names()`. Returns `#table()` for empty tables; otherwise renders every row via `self.render_row(row)` and joins header and data cells into a copy-ready Typst block.

**Contract (Docstring):** Renders the entire ExperimentsTable into a valid Typst #table markup string.

**Returns:** `str`

**Implementation Details:**
- Key calls: `',\n  '.join`, `rows_content.append`, `self.render_row`, `', '.join`, `name.replace('_', ' ').title`, `name.replace`, `len`, `row_class.get_column_names`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:526 (main)`, `experiments/src/experiments/experiment_definitions.py:434 (TypstRenderer.render_figure)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:770 (main)`, `experiments/src/experiments/ormatic_experiments/maintainability.py:176 (main)`, `experiments/src/experiments/ormatic_experiments/reliability.py:373 (main)`, `experiments/src/experiments/ormatic_experiments/scalability.py:414 (main)` (+1 more)
- Test references: `test/experiments_test/test_experiment_definitions.py:84 (rendered)`, `test/experiments_test/test_experiment_definitions.py:249 (test_table_presented_to_a_reader_carries_its_caption)`

#### `TypstRenderer.render_figure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/experiment_definitions.py:L424-L434`](../../../../../experiments/src/experiments/experiment_definitions.py#L424-L434) (11 LOC)

```python
def render_figure(self, caption: str) -> str
```

**Explanation:** Renders the table wrapped in a Typst #figure with a caption.

Use this instead of `render_table` whenever the table is presented to a
reader, so every table in a document explains what it shows.

**Parameters:**
- `caption`: `str` — Caption text describing what the table shows.

**Returns:** `str` — Typst markup for a captioned figure.

**Implementation Details:**
- Key calls: `self.render_table`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (22 sites) (cross-pkg: 0, intra-pkg: 22, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:341 (BenchmarkMultiRun.render_figure)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:397 (measure_one_scenario)`, `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:322 (main)`, `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:252 (main)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:459 (main)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:613 (main)` (+16 more)
- Test references: `test/experiments_test/test_experiment_definitions.py:247 (test_table_presented_to_a_reader_carries_its_caption)`
