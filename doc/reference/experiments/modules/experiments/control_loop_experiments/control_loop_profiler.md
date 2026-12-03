[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.control_loop_experiments.control_loop_profiler`

- **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py) (528 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 7 classes, 0 top-level functions, 27 total functions/methods (27 active, 0 test-only, 0 unreferenced)

## Overview

Implements a non-invasive, thread-local call-tree profiler (`ControlLoopProfiler`) for Giskard's real-time control loop. Temporarily monkey-patches 15 core methods across `ControlLoop`, `WorldStateInputs`, `StatechartExecutor`, `CollisionManager`, `Statechart`, `CompiledTick`, `QPController`, `World`, `ForwardKinematicsManager`, and `ActionFeedbackPublisher` (plus `StatechartExecutor.compile`) using an `ExitStack` for guaranteed restoration, capturing inclusive and exclusive timings into JSON-serializable `CallTreeProfile` and `PhaseSamples` objects.

## Contents

- **Classes:** [`PhaseDefinition`](#class-phasedefinition) (0 methods), [`_OpenPhase`](#class-_openphase) (0 methods), [`_ThreadLocalPhaseStack`](#class-_threadlocalphasestack) (0 methods), [`PhaseSamples`](#class-phasesamples) (8 methods), [`CallTreeProfile`](#class-calltreeprofile) (7 methods), [`NoControlCycleMeasuredError`](#class-nocontrolcyclemeasurederror) (2 methods), [`ControlLoopProfiler`](#class-controlloopprofiler) (8 methods)

## Classes

### Class `PhaseDefinition`

**Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L40-L58`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L40-L58) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 18 prod, 2 test

One method whose runtime is attributed to a phase of the control cycle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner` | `type[Any]` | *(required)* | Class the method is defined on. |
| `method_name` | `str` | *(required)* | Name of the method that is replaced by a timing wrapper. |
| `phase_name` | `str` | *(required)* | Name the measurements are reported under. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_OpenPhase`

**Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L86-L104`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L86-L104) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A phase that has been entered and not yet left.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | Name of the phase. |
| `started_at` | `float` | *(required)* | Value of the performance counter when the phase was entered. |
| `time_spent_in_children` | `float` | `0.0` | Seconds the phases called by this one took together. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_ThreadLocalPhaseStack`

**Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L108-L116`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L108-L116) | **Bases:** `threading.local` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Gives every thread its own stack of entered phases.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stack` | `list[_OpenPhase]` | `field(default_factory=list)` | The phases the thread has entered and not yet left. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PhaseSamples`

**Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L120-L215`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L120-L215) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 3 test

Every measurement taken for one phase at one position in the call tree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `PhasePath` | *(required)* | Chain of phase names leading to this phase. |
| `inclusive_durations` | `list[float]` | `field(default_factory=list)` | Seconds each call took, including the phases it called. |
| `exclusive_durations` | `list[float]` | `field(default_factory=list)` | Seconds each call spent outside of the phases it called. |

#### `PhaseSamples.call_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L141-L147`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L141-L147) (7 LOC)

```python
@property
def call_count(self) -> int
```

**Explanation:** How often the phase was measured.

**Returns:** `int` — The number of measured calls.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:270 (CallTreeProfile.control_cycles)`

#### `PhaseSamples.inclusive_total`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L150-L156`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L150-L156) (7 LOC)

```python
@property
def inclusive_total(self) -> float
```

**Explanation:** Seconds all calls took together, including their children.

**Returns:** `float` — The summed inclusive duration in seconds.

**Implementation Details:**
- Key calls: `float`, `np.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 2)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:237 (PhaseBreakdownResult._rows_for)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:302 (TestPhaseAccounting.test_measured_phases_account_for_the_whole_cycle)`, `test/experiments_test/test_control_loop_benchmark.py:305 (TestPhaseAccounting.test_measured_phases_account_for_the_whole_cycle)`

#### `PhaseSamples.exclusive_total`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L159-L165`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L159-L165) (7 LOC)

```python
@property
def exclusive_total(self) -> float
```

**Explanation:** Seconds all calls spent in their own code.

**Returns:** `float` — The summed exclusive duration in seconds.

**Implementation Details:**
- Key calls: `float`, `np.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/benchmark.py:228 (PhaseBreakdownResult._rows_for)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:301 (TestPhaseAccounting.test_measured_phases_account_for_the_whole_cycle)`

#### `PhaseSamples.inclusive_mean`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L168-L174`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L168-L174) (7 LOC)

```python
@property
def inclusive_mean(self) -> float
```

**Explanation:** Average seconds per call, including children.

**Returns:** `float` — The mean inclusive duration in seconds.

**Implementation Details:**
- Key calls: `float`, `np.mean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:279 (CallTreeProfile.cycles_per_second)`, `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:289 (CallTreeProfile.budget_utilization)`

#### `PhaseSamples.inclusive_maximum`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L177-L183`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L177-L183) (7 LOC)

```python
@property
def inclusive_maximum(self) -> float
```

**Explanation:** Slowest call, including children.

**Returns:** `float` — The largest inclusive duration in seconds.

**Implementation Details:**
- Key calls: `float`, `np.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/benchmark.py:128 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:234 (PhaseBreakdownResult._rows_for)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:373 (TestDeeplyNestedCascade.test_slowest_settling_stays_within_the_control_budget)`

#### `PhaseSamples.inclusive_percentile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L185-L192`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L185-L192) (8 LOC)

```python
def inclusive_percentile(self, percentile: float) -> float
```

**Explanation:** Seconds below which the given share of calls stayed.

**Parameters:**
- `percentile`: `float` — The share of calls to cover, from 0 to 100.

**Returns:** `float` — The inclusive duration at that percentile in seconds.

**Implementation Details:**
- Key calls: `float`, `np.percentile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/benchmark.py:124 (ControlLoopBenchmarkResult.from_profiles)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:231 (PhaseBreakdownResult._rows_for)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:344 (TestControlCycleBudget.test_cycle_stays_within_the_control_budget)`

#### `PhaseSamples.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L194-L200`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L194-L200) (7 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:311 (CallTreeProfile.to_json)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:83 (TestProfileSerialization.test_phases_survive_the_round_trip)`, `test/experiments_test/test_control_loop_benchmark.py:96 (TestProfileSerialization.test_phases_are_keyed_by_path_again)`

#### `PhaseSamples._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L203-L215`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L203-L215) (13 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Rebuild the samples, turning the stored path back into the tuple that keys it.

**Parameters:**
- `data`: `dict[str, Any]` — The json representation of the samples.
- `**kwargs` — Additional arguments passed down by the deserializer.

**Returns:** `Self` — The restored samples.

**Implementation Details:**
- Key calls: `cls`, `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `CallTreeProfile`

**Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L219-L333`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L219-L333) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 12 test

What one profiled motion spent its time on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scenario_name` | `str` | *(required)* | Name of the motion that was measured. |
| `control_dt` | `float` | *(required)* | Seconds one control cycle may take before the robot is commanded too late. |
| `wall_time` | `float` | *(required)* | Seconds between the start and the end of the profiled motion. |
| `compile_duration` | `float` | *(required)* | Seconds spent turning the motion statechart into a controller before the first cycle. |
| `phases` | `dict[PhasePath, PhaseSamples]` | `field(default_factory=dict)` | Measurements per phase, in the order the phases were first entered. |

#### `CallTreeProfile.control_cycle`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L251-L261`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L251-L261) (11 LOC)

```python
@property
def control_cycle(self) -> PhaseSamples
```

**Explanation:** Measurements of the whole control cycle.

**Returns:** `PhaseSamples` — The samples of the outermost phase.

**Implementation Details:**
- Key calls: `NoControlCycleMeasuredError`
- Raises: `NoControlCycleMeasuredError` (If not a single cycle was measured.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 3)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:237 (PhaseBreakdownResult._rows_for)`, `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:270 (CallTreeProfile.control_cycles)`, `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:279 (CallTreeProfile.cycles_per_second)`, `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:289 (CallTreeProfile.budget_utilization)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:103 (TestProfileSerialization.test_phases_are_keyed_by_path_again)`, `test/experiments_test/test_control_loop_benchmark.py:299 (TestPhaseAccounting.test_measured_phases_account_for_the_whole_cycle)`, `test/experiments_test/test_control_loop_benchmark.py:344 (TestControlCycleBudget.test_cycle_stays_within_the_control_budget)`

#### `CallTreeProfile.control_cycles`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L264-L270`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L264-L270) (7 LOC)

```python
@property
def control_cycles(self) -> int
```

**Explanation:** How many control cycles the motion took.

**Returns:** `int` — The number of measured control cycles.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 3)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:228 (PhaseBreakdownResult._rows_for)`, `experiments/src/experiments/control_loop_experiments/benchmark.py:225 (PhaseBreakdownResult._rows_for)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:141 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:351 (TestControlCycleBudget.test_motion_is_long_enough_to_judge_the_distribution)`, `test/experiments_test/test_control_loop_runtime.py:76 (TestProfilerInstallation.test_inherited_method_is_measured_and_left_inherited)`

#### `CallTreeProfile.cycles_per_second`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L273-L279`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L273-L279) (7 LOC)

```python
@property
def cycles_per_second(self) -> float
```

**Explanation:** How many control cycles the loop manages per second of cycle time.

**Returns:** `float` — The achievable control frequency in hertz.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/benchmark.py:134 (ControlLoopBenchmarkResult.from_profiles)`

#### `CallTreeProfile.budget_utilization`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L282-L289`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L282-L289) (8 LOC)

```python
@property
def budget_utilization(self) -> float
```

**Explanation:** Share of the control budget an average cycle uses; `1.0` means the loop is
exactly fast enough.

**Returns:** `float` — The used share of the control budget.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/benchmark.py:131 (ControlLoopBenchmarkResult.from_profiles)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:135 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`

#### `CallTreeProfile.children_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L291-L302`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L291-L302) (12 LOC)

```python
def children_of(self, path: PhasePath) -> list[PhaseSamples]
```

**Explanation:** The phases that were called directly by the phase at the given path.

**Parameters:**
- `path`: `PhasePath` — Chain of phase names leading to the parent phase.

**Returns:** `list[PhaseSamples]` — The samples of every phase one level below that path.

**Implementation Details:**
- Key calls: `self.phases.values`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:242 (PhaseBreakdownResult._rows_for)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:300 (TestPhaseAccounting.test_measured_phases_account_for_the_whole_cycle)`

#### `CallTreeProfile.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L304-L312`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L304-L312) (9 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `samples.to_json`, `self.phases.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/benchmark.py:402 (measure_one_scenario)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:83 (TestProfileSerialization.test_phases_survive_the_round_trip)`, `test/experiments_test/test_control_loop_benchmark.py:96 (TestProfileSerialization.test_phases_are_keyed_by_path_again)`

#### `CallTreeProfile._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L315-L333`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L315-L333) (19 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Rebuild a profile, keying the phases by the path each one carries.

The phases are stored as a list because their keys are paths, which json cannot
represent.

**Parameters:**
- `data`: `dict[str, Any]` — The json representation of the profile.
- `**kwargs` — Additional arguments passed down by the deserializer.

**Returns:** `Self` — The restored profile.

**Implementation Details:**
- Key calls: `cls`, `PhaseSamples.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `NoControlCycleMeasuredError`

**Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L337-L348`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L337-L348) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Raised when a profile is read that never saw a control cycle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scenario_name` | `str` | *(required)* |  |

#### `NoControlCycleMeasuredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L344-L345`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L344-L345) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoControlCycleMeasuredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L347-L348`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L347-L348) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ControlLoopProfiler`

**Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L355-L528`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L355-L528) | **Bases:** `AbstractContextManager` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Measures where the control loop spends its time, without changing it.

Entering the profiler replaces the methods of the control cycle by timing wrappers
and leaving it puts the originals back. Only calls that happen inside a control
cycle of the thread that runs the loop are measured, so the idle loop of the motion
server does not pollute the result.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scenario_name` | `str` | *(required)* | Name the resulting profile is reported under. |
| `control_dt` | `float` | *(required)* | Seconds one control cycle may take, used to judge the measurements. |
| `phase_definitions` | `tuple[PhaseDefinition, ...]` | `CONTROL_CYCLE_PHASES` | The methods that are measured. |
| `phases` | `dict[PhasePath, PhaseSamples]` | `field(init=False, default_factory=dict)` | Measurements collected so far. |
| `compile_duration` | `float` | `field(init=False, default=0.0)` | Seconds the last `cramph.executor.StatechartExecutor.compile` took. |
| `_open_phases` | `_ThreadLocalPhaseStack` | `field(init=False, default_factory=lambda: _ThreadLocalPhaseStack())` | The phases each thread has entered and not yet left. |
| `_started_at` | `float` | `field(init=False, default=0.0)` | Value of the performance counter when the profiler was entered. |
| `_wall_time` | `float` | `field(init=False, default=0.0)` | Seconds the profiler was active. |
| `_exit_stack` | `ExitStack` | `field(init=False, default_factory=ExitStack)` | Undoes every replaced method when the profiler is left. |

#### `ControlLoopProfiler.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L413-L418`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L413-L418) (6 LOC)

```python
def __enter__(self) -> ControlLoopProfiler
```

**Explanation:** Activates the control-loop profiler by wrapping every method in `self.phase_definitions` via `_install_phase` and wrapping `StatechartExecutor.compile` via `_install_compile_measurement`, then records the starting `time.perf_counter()` timestamp and returns `self`.

**Returns:** `ControlLoopProfiler`

**Implementation Details:**
- Mutates state: `self._started_at`
- Key calls: `time.perf_counter`, `self._install_compile_measurement`, `self._install_phase`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ControlLoopProfiler.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L420-L422`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L420-L422) (3 LOC)

```python
def __exit__(self, exception_type, exception, traceback) -> None
```

**Explanation:** Finalizes the profiling session by recording total elapsed `_wall_time` and closing `self._exit_stack`, which deterministically restores every monkey-patched class attribute (or deletes newly shadowed inherited attributes) back to its original state.

**Parameters:**
- `exception_type`
- `exception`
- `traceback`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._wall_time`
- Key calls: `self._exit_stack.close`, `time.perf_counter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ControlLoopProfiler.profile`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L425-L437`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L425-L437) (13 LOC)

```python
@property
def profile(self) -> CallTreeProfile
```

**Explanation:** Everything that was measured while the profiler was active.

**Returns:** `CallTreeProfile` — The profile of the measured motion.

**Implementation Details:**
- Key calls: `CallTreeProfile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `experiments/src/experiments/control_loop_experiments/scenarios.py:779 (ScenarioRunner.run)`
- Test references: `test/experiments_test/test_control_loop_runtime.py:76 (TestProfilerInstallation.test_inherited_method_is_measured_and_left_inherited)`

#### `ControlLoopProfiler._install_phase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L439-L466`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L439-L466) (28 LOC)

```python
def _install_phase(self, definition: PhaseDefinition) -> None
```

**Explanation:** Replaces `definition.owner.<method_name>` with a timing wrapper (`timed`) registered via `_replace_method` for automatic teardown. Captures the original method and whether the phase is the root `control_cycle` gate so calls outside an active control cycle are bypassed without recording.

**Contract (Docstring):** Replace the method of the definition by a wrapper that times it.

**Parameters:**
- `definition`: `PhaseDefinition` — The method to measure and the phase it is reported under.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._replace_method`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:415 (ControlLoopProfiler.__enter__)`

##### `ControlLoopProfiler._install_phase.<locals>.timed`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L448-L464`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L448-L464) (17 LOC)

```python
def timed(instance: Any, *args: Any, **kwargs: Any) -> Any
```

**Explanation:** Thread-local timing wrapper installed on each instrumented control-loop method. Immediately delegates to `original` if the current thread's phase stack is empty and this phase is not `control_cycle`; otherwise pushes an `_OpenPhase`, records the full `PhasePath` tuple, executes `original` in a `try/finally`, pops the phase, records inclusive and child-subtracted exclusive durations via `_record`, and adds the elapsed duration to the parent phase's `time_spent_in_children`.

**Parameters:**
- `instance`: `Any`
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `original`, `open_phases.pop`, `time.perf_counter`, `self._record`, `open_phases.append`, `tuple`, `_OpenPhase`, `self._open_phases_of_current_thread`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_install_phase` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ControlLoopProfiler._install_compile_measurement`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L468-L481`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L468-L481) (14 LOC)

```python
def _install_compile_measurement(self) -> None
```

**Explanation:** Measure how long the controller of a goal takes to build.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._replace_method`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:416 (ControlLoopProfiler.__enter__)`

##### `ControlLoopProfiler._install_compile_measurement.<locals>.timed`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L474-L479`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L474-L479) (6 LOC)

```python
def timed(instance: StatechartExecutor, *args: Any, **kwargs: Any) -> Any
```

**Explanation:** Timing wrapper installed on `StatechartExecutor.compile` that measures controller compilation latency around `original(instance, *args, **kwargs)` using `time.perf_counter()` and stores the latest duration in `self.compile_duration`.

**Parameters:**
- `instance`: `StatechartExecutor`
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `Any`

**Implementation Details:**
- Mutates state: `self.compile_duration`
- Key calls: `original`, `time.perf_counter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_install_compile_measurement` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ControlLoopProfiler._replace_method`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L483-L506`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L483-L506) (24 LOC)

```python
def _replace_method(self, owner: type[Any], method_name: str, original: Callable[..., Any], replacement: Callable[..., Any]) -> None
```

**Explanation:** Put the replacement on the class and restore the original when the profiler is
left.

A method the owner inherited is removed again instead of assigned back, so
profiling never turns an inherited method into an own one.

**Parameters:**
- `owner`: `type[Any]` — Class the method is looked up on.
- `method_name`: `str` — Name of the method that is replaced.
- `original`: `Callable[..., Any]` — The method as it was before profiling.
- `replacement`: `Callable[..., Any]` — The method that is installed instead.

**Returns:** `None`

**Implementation Details:**
- Key calls: `setattr`, `self._exit_stack.callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:466 (ControlLoopProfiler._install_phase)`, `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:481 (ControlLoopProfiler._install_compile_measurement)`

#### `ControlLoopProfiler._open_phases_of_current_thread`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L508-L514`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L508-L514) (7 LOC)

```python
def _open_phases_of_current_thread(self) -> list[_OpenPhase]
```

**Explanation:** The phases the calling thread has entered and not yet left.

**Returns:** `list[_OpenPhase]` — The phase stack of the calling thread.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:449 (ControlLoopProfiler._install_phase.timed)`

#### `ControlLoopProfiler._record`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:L516-L528`](../../../../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py#L516-L528) (13 LOC)

```python
def _record(self, path: PhasePath, inclusive: float, exclusive: float) -> None
```

**Explanation:** Remember one measurement of the phase at the given path.

**Parameters:**
- `path`: `PhasePath` — Chain of phase names leading to the measured phase.
- `inclusive`: `float` — Seconds the call took, including the phases it called.
- `exclusive`: `float` — Seconds the call spent outside of the phases it called.

**Returns:** `None`

**Implementation Details:**
- Key calls: `samples.exclusive_durations.append`, `samples.inclusive_durations.append`, `PhaseSamples`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:462 (ControlLoopProfiler._install_phase.timed)`
