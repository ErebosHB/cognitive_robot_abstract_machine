[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.monitors.progress_monitors`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py) (745 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 6 classes, 0 top-level functions, 31 total functions/methods (31 active, 0 test-only, 0 unreferenced)

## Overview

Implements stall detection and failure diagnosis (`NoMonitoredTaskApproachingItsGoal`, `AnyMonitoredTaskShortOfItsGoal`, `BlockedPositionLimit`, `StillProgressing`, `Stalled`, `_CancelBecauseNoProgress`). Monitors whether any active `ConvergingTask` reduces its error faster than `minimum_convergence_rate * threshold` per second, times stalls with `CountSimulationTimeSeconds`, and evaluates symbolic error Jacobians at stall time to distinguish `PositionLimitBlockedError` from general `NoProgressError`.

> **Module docstring:** Monitors that detect when the tasks of a motion stop approaching their goals, and cancel
the motion then.

## Contents

- **Classes:** [`NoMonitoredTaskApproachingItsGoal`](#class-nomonitoredtaskapproachingitsgoal) (16 methods), [`AnyMonitoredTaskShortOfItsGoal`](#class-anymonitoredtaskshortofitsgoal) (1 methods), [`BlockedPositionLimit`](#class-blockedpositionlimit) (0 methods), [`StillProgressing`](#class-stillprogressing) (12 methods), [`Stalled`](#class-stalled) (1 methods), [`_CancelBecauseNoProgress`](#class-_cancelbecausenoprogress) (1 methods)

## Classes

### Class `NoMonitoredTaskApproachingItsGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L50-L371`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L50-L371) | **Bases:** `MotionStatechartNode`, `EndedByOwner` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 13 test

Turns `True` while none of `monitored_tasks` is closing on its goal fast
enough.

A task counts as approaching its goal while its error lies below the error it had
when it last made progress, by at least `minimum_convergence_rate` times its
threshold for every second since. An error that moves without getting smaller, as
it does for an arm that collision avoidance keeps pushing back, therefore never
counts as approaching, however fast it moves.

A task that is not running has no meaningful progress, so it counts as not
approaching. That makes this node safe to combine with others, but it means the
node only says something useful about the tasks that run.

A task that has reached its goal counts as not approaching too: its error can keep
moving within the threshold for as long as it holds the goal, as a grip held while
something else moves does, and that movement is not progress. Counting it would keep
a motion whose other tasks are stuck from ever being given up on. For the same
reason, a task that leaves its goal again approaches it only once its error falls
below the error it last made progress at, so a task cycling through its goal does not
count as approaching.

One node watches every task, rather than one node per task, because a plan holds
dozens of converging tasks, most of which do not run at any one time.

> **Note:** An error also stops falling while the robot drives around an obstacle, so
    this node on its own is not evidence that a task is stuck.
    `StillProgressing` requires it to hold for a while.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `monitored_tasks` | `list[ConvergingTask]` | *(required)* | The tasks whose progress towards their goals is watched. |
| `minimum_convergence_rate` | `float` | `0.05` | Rate below which a task counts as not approaching its goal, as a fraction of the task's own threshold per second.  0.05 means the error must fall by at least 5% of that task's own success threshold every second, or the task counts as not approaching its goal. |
| `_errors_at_last_progress` | `NDArray[np.float64]` | `field(init=False, repr=False)` | Each monitored task's error when it last counted as making progress, or infinity while there is nothing to compare with yet, so that the first error measured counts as progress.  Small falls in between do not move it, so the error has to fall far enough below it for all the time since, not merely below the lowest value seen. |
| `_seconds_since_last_progress` | `NDArray[np.float64]` | `field(init=False, repr=False)` | Simulated time from each monitored task's last progress up to the previous control cycle. |
| `_errors_at_last_progress_variables` | `Vector` | `field(init=False, repr=False)` | The variables the observation reads `_errors_at_last_progress` through, updated whenever it changes. |
| `_seconds_since_last_progress_variables` | `Vector` | `field(init=False, repr=False)` | The variables the observation reads `_seconds_since_last_progress` through, updated whenever it changes. |
| `_compiled_errors` | `CompiledFunction` | `field(init=False, repr=False)` | The monitored tasks' errors, compiled once and bound to the world state, so that `on_tick` can measure them all at once. |
| `_control_dt` | `float` | `field(default=0.0, init=False, repr=False)` | Seconds between control cycles. |
| `_previous_errors` | `NDArray[np.float64]` | `field(init=False, repr=False)` | Each monitored task's error on the previous control cycle, which the observation of that cycle judged, or NaN where there was none. |

#### `NoMonitoredTaskApproachingItsGoal.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L141-L142`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L141-L142) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (MotionControlContext,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `NoMonitoredTaskApproachingItsGoal.prerequisite_nodes`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L145-L146`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L145-L146) (2 LOC)

```python
@property
def prerequisite_nodes(self) -> list[MotionStatechartNode]
```

**Explanation (Inherited from `cramph.node.StatechartNode.prerequisite_nodes`):** Nodes that must be expanded and built before this one, because this node reads
artifacts they only produce during expansion or build.

Read-only property returning `list(self.monitored_tasks)`.

**Returns:** `list[MotionStatechartNode]` — The nodes this node depends on, empty unless a subclass declares any.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.prerequisite_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.prerequisite_nodes`

#### `NoMonitoredTaskApproachingItsGoal.stalled_tasks`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L149-L159`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L149-L159) (11 LOC)

```python
@property
def stalled_tasks(self) -> list[ConvergingTask]
```

**Explanation:** Read-only property returning `[task for task, is_stalled in zip(self.monitored_tasks, stalled) if is_stalled]`.

**Returns:** `list[ConvergingTask]` — The monitored tasks that are running but did not approach their goal on the last control cycle, leaving out those that already hold it.

**Implementation Details:**
- Key calls: `zip`, `self._judged`, `self._falls_too_slowly`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:520 (StillProgressing.stalled_tasks)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:265 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/coraplex_test/test_plan/test_plan_execution.py:264 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:342 (TestStallDetection.test_stall_inside_a_sequence_names_the_stuck_step)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:391 (TestStallDetection.test_a_stall_names_only_the_stuck_task_not_one_holding_its_goal)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:809 (TestConvergenceRule.test_the_stalled_tasks_are_those_not_approaching_their_goal)`

#### `NoMonitoredTaskApproachingItsGoal.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L161-L178`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L161-L178) (18 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Register the progress this node keeps track of.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._control_dt`, `self._errors_at_last_progress`, `self._errors_at_last_progress_variables`, `self._previous_errors`, `self._seconds_since_last_progress`, `self._seconds_since_last_progress_variables`
- Key calls: `self._store_progress`, `np.full`, `len`, `np.zeros`, `self._registered_variables`, `self.context.require_extension(extension_type=MotionControlContext).qp_controller_config.control_time_step.total_seconds`, `self.context.require_extension`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `NoMonitoredTaskApproachingItsGoal.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L180-L193`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L180-L193) (14 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.min`, `sm.Vector`, `self._not_approaching`, `enumerate`, `self._compile_errors`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `NoMonitoredTaskApproachingItsGoal._not_approaching`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L195-L213`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L195-L213) (19 LOC)

```python
def _not_approaching(self, *, task: ConvergingTask, index: int) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `task`: `ConvergingTask` — One of the monitored tasks.
- `index`: `int` — Its position in `monitored_tasks`.

**Returns:** `Scalar` — Whether `task` is not approaching its goal at its current error.

**Implementation Details:**
- Key calls: `sm.trinary_logic_or`, `sm.Scalar`, `int`, `task.goal_reached_at`, `self._fell_too_little`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:188 (NoMonitoredTaskApproachingItsGoal.build_artifacts)`

#### `NoMonitoredTaskApproachingItsGoal._fell_too_little`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L215-L240`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L215-L240) (26 LOC)

```python
def _fell_too_little(self, *, error_at_last_progress: Scalar | NDArray[np.float64], error: Scalar | NDArray[np.float64], seconds_since_last_progress: Scalar | NDArray[np.float64], threshold: float | NDArray[np.float64]) -> Scalar | NDArray[np.bool_]
```

**Explanation:** Evaluates the shared convergence predicate `error_at_last_progress - error < minimum_convergence_rate * threshold * (seconds_since_last_progress + _control_dt)`. Works polymorphically on both CasADi `Scalar` expressions (inside `build_artifacts`) and NumPy arrays (inside `on_tick`) so symbolic observations and Python progress tracking cannot disagree.

**Contract (Docstring):** The rule deciding whether an error fell by too little to count as progress, for
symbolic expressions as well as numpy arrays, so that the observation and
`on_tick` cannot disagree on it.

**Parameters:**
- `error_at_last_progress`: `Scalar | NDArray[np.float64]` — The error when the task last made progress.
- `error`: `Scalar | NDArray[np.float64]` — The error now.
- `seconds_since_last_progress`: `Scalar | NDArray[np.float64]` — Simulated time from the last progress up to the previous control cycle.
- `threshold`: `float | NDArray[np.float64]` — The task's threshold.

**Returns:** `Scalar | NDArray[np.bool_]` — Whether the error fell by less than the minimum rate requires.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:205 (NoMonitoredTaskApproachingItsGoal._not_approaching)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:249 (NoMonitoredTaskApproachingItsGoal._falls_too_slowly)`

#### `NoMonitoredTaskApproachingItsGoal._falls_too_slowly`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L242-L255`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L242-L255) (14 LOC)

```python
def _falls_too_slowly(self, *, errors: NDArray[np.float64]) -> NDArray[np.bool_]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `errors`: `NDArray[np.float64]` — An error per monitored task, NaN where there is none.

**Returns:** `NDArray[np.bool_]` — Per monitored task, whether the error is known and fell by too little since the task last made progress.

**Implementation Details:**
- Key calls: `np.isnan`, `np.errstate`, `self._fell_too_little`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:154 (NoMonitoredTaskApproachingItsGoal.stalled_tasks)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:339 (NoMonitoredTaskApproachingItsGoal.on_tick)`

#### `NoMonitoredTaskApproachingItsGoal._registered_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L257-L271`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L257-L271) (15 LOC)

```python
def _registered_variables(self, *, name: str) -> Vector
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — What the variables hold.

**Returns:** `Vector` — One new variable of this node per monitored task, registered with that data.

**Implementation Details:**
- Key calls: `self.context.float_variable_data.register_expression`, `Vector`, `FloatVariable`, `range`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:169 (NoMonitoredTaskApproachingItsGoal.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:172 (NoMonitoredTaskApproachingItsGoal.set_up)`

#### `NoMonitoredTaskApproachingItsGoal._compile_errors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L273-L292`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L273-L292) (20 LOC)

```python
def _compile_errors(self) -> None
```

**Explanation:** Compile the monitored tasks' errors against the world's positions and the float
variable data, reading both in place.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_errors`
- Key calls: `self.context.float_variable_data.bind_argument`, `self._compiled_errors.bind_args_to_memory_view`, `Vector([task.error_signal for task in self.monitored_tasks]).compile`, `Vector`, `VariableParameters.from_lists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:183 (NoMonitoredTaskApproachingItsGoal.build_artifacts)`

#### `NoMonitoredTaskApproachingItsGoal._running`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L294-L304`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L294-L304) (11 LOC)

```python
def _running(self) -> NDArray[np.bool_]
```

**Explanation:** Implementation defined in source.

**Returns:** `NDArray[np.bool_]` — Per monitored task, whether it runs.

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:311 (NoMonitoredTaskApproachingItsGoal._judged)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:344 (NoMonitoredTaskApproachingItsGoal.on_tick)`

#### `NoMonitoredTaskApproachingItsGoal._judged`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L306-L317`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L306-L317) (12 LOC)

```python
def _judged(self) -> NDArray[np.bool_]
```

**Explanation:** Implementation defined in source.

**Returns:** `NDArray[np.bool_]` — Per monitored task, whether it runs and has not reached its goal, the only tasks whose progress is judged.

**Implementation Details:**
- Key calls: `self._running`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:154 (NoMonitoredTaskApproachingItsGoal.stalled_tasks)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:337 (NoMonitoredTaskApproachingItsGoal.on_tick)`

#### `NoMonitoredTaskApproachingItsGoal.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L319-L321`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L319-L321) (3 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._store_progress`, `self._forget_progress`, `np.ones`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.on_start`
- Test references: `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:749 (TestConvergenceRule.test_a_restarted_task_is_judged_afresh)`

#### `NoMonitoredTaskApproachingItsGoal.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L323-L346`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L323-L346) (24 LOC)

```python
def on_tick(self) -> None
```

**Explanation:** Move each task's error at the last progress forward once it made progress on the
previous control cycle, count the time while it did not, and forget both for the
tasks that no longer run.

A tick calls this before it observes anything, so what it reads of the monitored
tasks is how the previous control cycle ended, and the errors that cycle judged
are the ones remembered from it.

**Returns:** `None` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `self._store_progress`, `self._forget_progress`, `self._running`, `self._falls_too_slowly`, `np.isnan`, `self._judged`, `errors.copy`, `np.asarray(self._compiled_errors.evaluate(), dtype=float).reshape`, `np.asarray`, `self._compiled_errors.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

#### `NoMonitoredTaskApproachingItsGoal._forget_progress`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L348-L356`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L348-L356) (9 LOC)

```python
def _forget_progress(self, *, tasks: NDArray[np.bool_]) -> None
```

**Explanation:** Start judging the progress of `tasks` afresh, from their next measured errors.

**Parameters:**
- `tasks`: `NDArray[np.bool_]` — Per monitored task, whether to forget its progress.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:320 (NoMonitoredTaskApproachingItsGoal.on_start)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:344 (NoMonitoredTaskApproachingItsGoal.on_tick)`

#### `NoMonitoredTaskApproachingItsGoal._store_progress`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L358-L371`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L358-L371) (14 LOC)

```python
def _store_progress(self) -> None
```

**Explanation:** Copy `_errors_at_last_progress` and `_seconds_since_last_progress`
into the float variable data the observation reads.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.float_variable_data.set_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:178 (NoMonitoredTaskApproachingItsGoal.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:321 (NoMonitoredTaskApproachingItsGoal.on_start)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:345 (NoMonitoredTaskApproachingItsGoal.on_tick)`

### Class `AnyMonitoredTaskShortOfItsGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L375-L412`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L375-L412) | **Bases:** `MotionStatechartNode`, `EndedByOwner` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 5 test

Turns `True` while at least one of `monitored_tasks` is running and has not
reached its goal.

Without this, a set of tasks that have all finished, or have not started, would read
as "nothing is approaching its goal" and be mistaken for a stall.

A task that reached its goal counts as finished even while it is still running:
nothing ends a task for arriving, so it would otherwise keep this true for the rest
of the motion and make the first wait after the last goal was reached a stall.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `monitored_tasks` | `list[ConvergingTask]` | *(required)* | The tasks whose life cycle states and goals are watched. |

#### `AnyMonitoredTaskShortOfItsGoal.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L393-L412`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L393-L412) (20 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Each task contributes `0` or `1`, so their maximum is `1` exactly when at
least one of them is still short of its goal.

That also stays correct for a single task, unlike an n-ary or.

**Returns:** `NodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.max`, `sm.Vector`, `sm.Scalar`, `int`, `sm.logic_not`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `BlockedPositionLimit`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L419-L438`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L419-L438) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 5 test

A position limit that a degree of freedom lies at while a task's error would fall by
moving it further, past the limit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degree_of_freedom` | `DegreeOfFreedom` | *(required)* | The degree of freedom lying at the limit. |
| `side` | `PositionLimitSide` | *(required)* | Which of its two position limits it lies at. |
| `task` | `ConvergingTask` | *(required)* | The task whose error would fall by moving past the limit. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StillProgressing`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L445-L688`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L445-L688) | **Bases:** `GiskardTickedNode`, `EndedByOwner`, `CompositeNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 30 test

Turns `False` once nothing under `monitored_node` has approached its goal
for `timeout`.

Wire `cancel_motion` to abort a motion that is no longer making progress, or
the negation of its observation to a node's fail condition to give up on that node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `monitored_node` | `StatechartNode` | *(required)* | The task or goal whose progress is watched. |
| `timeout` | `timedelta` | `timedelta(seconds=5)` | Simulated time without progress after which this turns `False`. |
| `minimum_convergence_rate` | `float` | `0.05` | Rate below which a task counts as not approaching its goal, as a fraction of that task's own threshold per second. |

#### `StillProgressing.prerequisite_nodes`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L471-L478`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L471-L478) (8 LOC)

```python
@property
def prerequisite_nodes(self) -> list[StatechartNode]
```

**Explanation:** See `cramph.node.StatechartNode.prerequisite_nodes`.

**Returns:** `list[StatechartNode]` — `monitored_node`, whose converging tasks this node only finds once it expanded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.prerequisite_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.prerequisite_nodes`

#### `StillProgressing.monitored_tasks`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L481-L487`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L481-L487) (7 LOC)

```python
@property
def monitored_tasks(self) -> list[ConvergingTask]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ConvergingTask]` — The converging tasks watched by this node, in the order they were found.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (17 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 17, tests: 6)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:146 (NoMonitoredTaskApproachingItsGoal.prerequisite_nodes)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:157 (NoMonitoredTaskApproachingItsGoal.stalled_tasks)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:175 (NoMonitoredTaskApproachingItsGoal.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:176 (NoMonitoredTaskApproachingItsGoal.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:177 (NoMonitoredTaskApproachingItsGoal.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:181 (NoMonitoredTaskApproachingItsGoal.build_artifacts)` (+11 more)
- Test references: `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:399 (test_a_drive_chosen_while_running_is_watched_for_stalling_as_it_is_driven)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:174 (TestHoldPose.test_a_held_pose_is_not_watched_for_progress)`, `test/giskardpy_test/test_motion_statechart/test_node_rebuild.py:48 (test_a_monitor_watching_tasks_watches_those_built_anew_that_are_not_left_out)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:337 (TestStallDetection.test_stall_inside_a_sequence_names_the_stuck_step)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:535 (TestStallDetection.test_one_monitor_watches_every_task_beneath_the_watched_node)` (+1 more)

#### `StillProgressing._not_approaching`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L490-L502`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L490-L502) (13 LOC)

```python
@property
def _not_approaching(self) -> NoMonitoredTaskApproachingItsGoal | None
```

**Explanation:** Read-only property returning `next((node for node in self.nodes if isinstance(node, NoMonitoredTaskApproachingItsGoal)), None)`.

**Returns:** `NoMonitoredTaskApproachingItsGoal | None` — The child watching every converging task found under `monitored_node`, or None if nothing converges beneath it.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:485 (StillProgressing.monitored_tasks)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:487 (StillProgressing.monitored_tasks)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:518 (StillProgressing.stalled_tasks)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:520 (StillProgressing.stalled_tasks)`

#### `StillProgressing._timer`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L505-L510`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L505-L510) (6 LOC)

```python
@property
def _timer(self) -> CountSimulationTimeSeconds
```

**Explanation:** Read-only property returning `self.nodes[0]`.

**Returns:** `CountSimulationTimeSeconds` — The child counting how long every monitored task has been failing to approach its goal.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:672 (StillProgressing.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:707 (Stalled.build_artifacts)`

#### `StillProgressing.stalled_tasks`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L513-L520`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L513-L520) (8 LOC)

```python
@property
def stalled_tasks(self) -> list[ConvergingTask]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ConvergingTask]` — The monitored tasks that are running but not currently approaching their goal, leaving out those that already hold it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:538 (StillProgressing.find_blocked_position_limits)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:739 (_CancelBecauseNoProgress.create_exception)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:744 (_CancelBecauseNoProgress.create_exception)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:265 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/coraplex_test/test_plan/test_plan_execution.py:264 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:342 (TestStallDetection.test_stall_inside_a_sequence_names_the_stuck_step)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:391 (TestStallDetection.test_a_stall_names_only_the_stuck_task_not_one_holding_its_goal)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:809 (TestConvergenceRule.test_the_stalled_tasks_are_those_not_approaching_their_goal)`

#### `StillProgressing.find_blocked_position_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L522-L573`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L522-L573) (52 LOC)

```python
def find_blocked_position_limits(self, *, range_fraction: float=0.001, negligible_slope_fraction: float=0.001) -> list[BlockedPositionLimit]
```

**Explanation:** Identifies all hardware-interfaced DOFs currently sitting within `range_fraction` of a lower or upper position limit, evaluates the error Jacobian of `self.stalled_tasks` via `_error_slopes`, filters out negligible slopes (`<= negligible_slope_fraction * max_row_abs`), and returns a `BlockedPositionLimit` wherever `slope * side < 0` (meaning moving further past the limit would reduce the stalled task's error).

**Contract (Docstring):** Find the position limits that the stalled tasks drive the degrees of freedom
with a hardware interface into, at the world's current state.

**Parameters:**
- `range_fraction`: `float` = `0.001` — See `DegreeOfFreedomLimits.reached_position_limits`.
- `negligible_slope_fraction`: `float` = `0.001` — Fraction of a task's steepest error slope at or below which a slope counts as zero.

**Returns:** `list[BlockedPositionLimit]` — Per stalled task, every limit a degree of freedom lies at whose crossing would make the task's error fall.

**Implementation Details:**
- Key calls: `BlockedPositionLimit`, `zip`, `reached_limits.get`, `abs`, `np.abs(slopes).max`, `np.abs`, `self._error_slopes`, `degree_of_freedom.limits.reached_position_limits`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:735 (_CancelBecauseNoProgress.create_exception)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_wound_up_joints.py:165 (test_a_slope_no_steeper_than_the_negligible_fraction_does_not_block)`

#### `StillProgressing._error_slopes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L575-L605`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L575-L605) (31 LOC)

```python
def _error_slopes(self, *, tasks: list[ConvergingTask], degrees_of_freedom: list[DegreeOfFreedom]) -> NDArray[np.float64]
```

**Explanation:** Builds and compiles the symbolic Jacobian of `sm.Vector([task.error_signal for task in tasks])` with respect to the position symbols of `degrees_of_freedom` against world positions and `float_variable_data`, evaluates it at the current world state, and returns a `(len(tasks), len(degrees_of_freedom))` NumPy float array.

**Parameters:**
- `tasks`: `list[ConvergingTask]` — Tasks of this node.
- `degrees_of_freedom`: `list[DegreeOfFreedom]` — Degrees of freedom of the world this node runs in.

**Returns:** `NDArray[np.float64]` — The derivative of each task's error, one row per task, with respect to the position of each of `degrees_of_freedom`, one column each, at the world's current state.

**Implementation Details:**
- Key calls: `np.asarray(jacobian(world.state.positions, float_variable_data.data), dtype=float).reshape`, `np.asarray`, `jacobian`, `len`, `sm.Vector([task.error_signal for task in tasks]).jacobian(variables=[degree_of_freedom.variables.position for degree_of_`, `sm.Vector([task.error_signal for task in tasks]).jacobian`, `sm.Vector`, `VariableParameters.from_lists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:557 (StillProgressing.find_blocked_position_limits)`

#### `StillProgressing.cancel_motion`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L607-L615`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L607-L615) (9 LOC)

```python
def cancel_motion(self) -> CancelStatechart
```

**Explanation:** Creates and returns a `_CancelBecauseNoProgress` terminal cancellation node wired with `start_condition = self.observes_false` so the motion statechart aborts with `PositionLimitBlockedError` or `NoProgressError` if progress stalls past `self.timeout`.

**Returns:** `CancelStatechart` — A node that aborts the motion with a `giskardpy.motion_statechart.exceptions.NoProgressError` once this node turns `False`.

**Implementation Details:**
- Key calls: `_CancelBecauseNoProgress`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/executors.py:303 (PlanExecutor._add_stall_detection)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_json_parsing.py:256 (test_nested_sequence_goal_json_round_trip_compilation)`, `test/giskardpy_test/test_motion_statechart/test_node_json_round_trips.py:239 (_still_progressing_cancelling_the_motion)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:685 (test_pointing_lowers_the_torso_when_the_head_cannot_tilt_far_enough)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:164 (TestStallDetection.test_stall_cancels_the_motion)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:198 (TestStallDetection.test_a_task_jittering_in_place_stalls)` (+5 more)

#### `StillProgressing.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L617-L631`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L617-L631) (15 LOC)

```python
def expand(self) -> None
```

**Explanation (Inherited from `cramph.node.CompositeNode.expand`):** Instantiate child nodes, add them to this node, and wire their life cycle transition conditions.

Called once, when this node joins a statechart, after
`adopt_handed_children`.

> **Warning:** Nodes have not been built yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sm.logic_or`, `Scalar.const_false`, `sm.logic_and`, `Scalar.const_true`, `self._expand_stall_detection`, `self._find_converging_tasks`, `self._add_child_to_statechart`, `CountSimulationTimeSeconds`, `self.timeout.total_seconds`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `StillProgressing._expand_stall_detection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L633-L660`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L633-L660) (28 LOC)

```python
def _expand_stall_detection(self, *, monitored_tasks: list[ConvergingTask]) -> list[MotionStatechartNode]
```

**Explanation:** If `monitored_tasks` is non-empty, instantiates and adds both a `NoMonitoredTaskApproachingItsGoal` node and an `AnyMonitoredTaskShortOfItsGoal` node as children of `StillProgressing`, returning them so `expand()` gates the stall countdown timer on both being true (and returns `[]` when no converging tasks exist beneath `monitored_node`).

**Contract (Docstring):** Adds one monitor watching every converging task, next to one observing whether
any of them is still short of its goal.

A node with nothing converging beneath it has nothing that could approach a
goal, so it counts as stalled for as long as it runs and `timeout` alone
decides when it is given up on. That makes this node safe to point at anything,
including a node built entirely from monitors.

**Parameters:**
- `monitored_tasks`: `list[ConvergingTask]` — The converging tasks found under `monitored_node`.

**Returns:** `list[MotionStatechartNode]` — The monitors that all observe True while nothing beneath the monitored node is approaching its goal, none if nothing converges beneath it.

**Implementation Details:**
- Key calls: `self._add_children_to_statechart`, `AnyMonitoredTaskShortOfItsGoal`, `NoMonitoredTaskApproachingItsGoal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:622 (StillProgressing.expand)`

#### `StillProgressing.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L662-L672`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L662-L672) (11 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** The timer only reaches what it counts once progress has stalled for
`timeout`, so every other reading of it means this node has not given up
yet. Nothing but this node ending ends the timer, so its live observation is
there for as long as this node observes anything.

The timer says nothing until it starts, which counts as not having reached what
it counts.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.logic_not`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
- Overridden by: `giskardpy.motion_statechart.monitors.progress_monitors.Stalled.build_artifacts`

#### `StillProgressing._find_converging_tasks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L674-L688`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L674-L688) (15 LOC)

```python
def _find_converging_tasks(self, *, node: StatechartNode) -> list[ConvergingTask]
```

**Explanation:** Collect every converging task at or below `node`.

**Parameters:**
- `node`: `StatechartNode` — The node to search.

**Returns:** `list[ConvergingTask]` — The converging tasks found, depth first.

**Implementation Details:**
- Recursive implementation.
- Key calls: `tasks.extend`, `self._find_converging_tasks`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:623 (StillProgressing.expand)`

### Class `Stalled`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L692-L707`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L692-L707) | **Bases:** `StillProgressing` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 9 test

Turns `True` once nothing under `monitored_node` has approached its goal for
`timeout`.

The same measurement as `StillProgressing`, said the way a failure monitor is
read: it observes the thing that goes wrong, not the thing that goes right, so a node
choosing its child can give up on that child once it fires.

#### `Stalled.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L702-L707`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L702-L707) (6 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** The timer reaches what it counts once progress has stalled for `timeout`,
which is exactly when this node has something to report.

**Returns:** `NodeArtifacts` — Returns `NodeArtifacts(observation=self._timer.observes_true)`.

**Implementation Details:**
- Key calls: `NodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.monitors.progress_monitors.StillProgressing.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `_CancelBecauseNoProgress`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L711-L745`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L711-L745) | **Bases:** `CancelStatechart` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 2 test

Cancels the motion by raising an error naming the tasks that stopped approaching
their goals.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `progress_monitor` | `StillProgressing` | *(required)* | The monitor that detected the stall. |
| `exception` | `Exception` | `field(init=False, default=Exception)` | Set to `init=False`, because this class creates its own exception once it knows which tasks are stalled. |

#### `_CancelBecauseNoProgress.create_exception`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:L728-L745`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py#L728-L745) (18 LOC)

```python
def create_exception(self) -> NoProgressError
```

**Explanation:** Implementation defined in source.

**Returns:** `NoProgressError` — An error naming the tasks that are stalled when this node starts, see `cramph.node.CancelStatechart.create_exception`, and the position limits blocking them if any do, see `StillProgressing.find_blocked_position_limits`.

**Implementation Details:**
- Key calls: `NoProgressError`, `PositionLimitBlockedError`, `self.progress_monitor.find_blocked_position_limits`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CancelStatechart.create_exception) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CancelStatechart.create_exception`
