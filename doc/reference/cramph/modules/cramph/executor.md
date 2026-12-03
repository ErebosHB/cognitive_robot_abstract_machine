[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.executor`

- **Source:** [`cramph/src/cramph/executor.py`](../../../../../cramph/src/cramph/executor.py) (557 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 10 classes, 0 top-level functions, 42 total functions/methods (40 active, 1 test-only, 1 unreferenced)

## Overview

Provides the execution loop, loop-pacing strategies, and lifecycle extension hooks for running a compiled `Statechart`. Defines the `Pacer` hierarchy (`NoPacing`, `ScheduledPacer`, `RealTimePacer`, `SimulationPacer`, `SteppedSimulationPacer` for lockstep `MujocoSim` stepping with standstill waiting), `ExecutorExtension` / `TickingExecutorExtension` hooks (`extend_context`, `after_compile`, `before_recompile`, `after_recompile`, `before_tick`, `after_tick`, `after_run`), and the `Executor` / `StatechartExecutor` classes. Cross-package executors in `giskardpy` and `coraplex` subclass `Executor` or `StatechartExecutor` and register domain extensions (QP solvers, collision checks, visualizers).

## Contents

- **Classes:** [`Pacer`](#class-pacer) (3 methods), [`NoPacing`](#class-nopacing) (2 methods), [`ScheduledPacer`](#class-scheduledpacer) (2 methods), [`RealTimePacer`](#class-realtimepacer) (1 methods), [`SimulationPacer`](#class-simulationpacer) (2 methods), [`SteppedSimulationPacer`](#class-steppedsimulationpacer) (2 methods), [`ExecutorExtension`](#class-executorextension) (3 methods), [`TickingExecutorExtension`](#class-tickingexecutorextension) (4 methods), [`Executor`](#class-executor) (8 methods), [`StatechartExecutor`](#class-statechartexecutor) (15 methods)

## Classes

### Class `Pacer`

**Source:** [`cramph/src/cramph/executor.py:L29-L61`](../../../../../cramph/src/cramph/executor.py#L29-L61) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 2 test

Decides how long a loop waits between two cycles.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_frequency` | `float \| None` | `field(default=None, init=False)` | Frequency of the loop in hertz, set by whoever runs the loop; None until then. |

#### `Pacer.pace_ticks_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L39-L47`](../../../../../cramph/src/cramph/executor.py#L39-L47) (9 LOC)

```python
def pace_ticks_of(self, *, context: StatechartContext) -> None
```

**Explanation:** Sets `target_frequency` to one cycle per tick of `context`.

**Parameters:**
- `context`: `StatechartContext` — The context whose ticks this pacer paces.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.target_frequency`
- Key calls: `context.require_tick_duration`
- Raises: `TickDurationUnknownError` (If `context` does not know how long a tick lasts.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.executor.NoPacing.pace_ticks_of`
- Intra-package callers: `cramph/src/cramph/executor.py:417 (StatechartExecutor.__post_init__)`

#### `Pacer.sleep`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L50-L53`](../../../../../cramph/src/cramph/executor.py#L50-L53) (4 LOC)

```python
@abstractmethod
def sleep(self) -> None
```

**Explanation:** Abstract method invoked once per execution cycle by `StatechartExecutor.tick_until_end` (and cross-package execution loops) to wait until the next cycle may begin. Concrete subclasses either return immediately (`NoPacing`), sleep to maintain a wall-clock or scaled schedule (`ScheduledPacer`), or advance a lockstep physics engine (`SteppedSimulationPacer`).

**Contract (Docstring):** Wait until the loop may start its next cycle.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.executor.NoPacing.sleep`, `cramph.executor.ScheduledPacer.sleep`, `cramph.executor.SteppedSimulationPacer.sleep`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:518 (SimulatedPlanExecutor._run)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:90 (ControlLoop.run)`
- Intra-package callers: `cramph/src/cramph/executor.py:543 (StatechartExecutor.tick_until_end)`

#### `Pacer.wait_for_standstill`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L55-L61`](../../../../../cramph/src/cramph/executor.py#L55-L61) (7 LOC)

```python
def wait_for_standstill(self) -> None
```

**Explanation:** Hook invoked after a run or before a transition when a caller needs the physical world to settle to the last commanded target. Returns immediately by default for non-physics pacers; overridden by `SteppedSimulationPacer` to step `MujocoSim` until all servo actuators drop below `standstill_velocity`.

**Contract (Docstring):** Wait until the world has caught up with what the loop commanded.

Nothing to wait for unless the loop drives a physics in lockstep.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 5)
- Overridden by: `cramph.executor.SteppedSimulationPacer.wait_for_standstill`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:524 (SimulatedPlanExecutor._run)`
- Test references: `test/cramph_test/test_executor/test_pacer.py:273 (test_waiting_ends_once_the_slowest_joint_has_stopped_moving)`, `test/cramph_test/test_executor/test_pacer.py:284 (test_a_robot_that_never_stops_moving_is_waited_for_only_so_long)`, `test/cramph_test/test_executor/test_pacer.py:297 (test_a_simulation_without_servos_is_not_stepped_at_all)`, `test/cramph_test/test_executor/test_pacer.py:326 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:88 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)`

### Class `NoPacing`

**Source:** [`cramph/src/cramph/executor.py:L65-L77`](../../../../../cramph/src/cramph/executor.py#L65-L77) | **Bases:** `Pacer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 10 test

Lets a loop run as fast as the hardware allows.

#### `NoPacing.pace_ticks_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L70-L74`](../../../../../cramph/src/cramph/executor.py#L70-L74) (5 LOC)

```python
def pace_ticks_of(self, *, context: StatechartContext) -> None
```

**Explanation:** Does nothing, since this pacer never waits.

**Parameters:**
- `context`: `StatechartContext` — The context whose ticks this pacer paces.

**Returns:** `None`

**Implementation Details:**
- Raises: `TickDurationUnknownError` (If `context` does not know how long a tick lasts.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Pacer.pace_ticks_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Pacer.pace_ticks_of`

#### `NoPacing.sleep`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L76-L77`](../../../../../cramph/src/cramph/executor.py#L76-L77) (2 LOC)

```python
def sleep(self) -> None
```

**Explanation (Inherited from `cramph.executor.Pacer.sleep`):** Wait until the loop may start its next cycle.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Pacer.sleep) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.executor.Pacer.sleep`
- Test references: `test/cramph_test/test_executor/test_pacer.py:68 (test_no_pacing_does_not_wait)`

### Class `ScheduledPacer`

**Source:** [`cramph/src/cramph/executor.py:L81-L111`](../../../../../cramph/src/cramph/executor.py#L81-L111) | **Bases:** `Pacer`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Holds a loop at a fixed cycle duration by sleeping until the next slot.

A cycle that overruns its slot is not compensated by a shorter following one; the
schedule simply skips to the next slot after the current time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_next_target_time` | `float \| None` | `field(default=None, init=False)` | Point in time the next cycle may start at, None until the first sleep. |

#### `ScheduledPacer.cycle_duration`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L96-L99`](../../../../../cramph/src/cramph/executor.py#L96-L99) (4 LOC)

```python
@property
@abstractmethod
def cycle_duration(self) -> float
```

**Explanation:** How many seconds one cycle should take.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.executor.RealTimePacer.cycle_duration`, `cramph.executor.SimulationPacer.cycle_duration`
- Intra-package callers: `cramph/src/cramph/executor.py:102 (ScheduledPacer.sleep)`

#### `ScheduledPacer.sleep`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L101-L111`](../../../../../cramph/src/cramph/executor.py#L101-L111) (11 LOC)

```python
def sleep(self) -> None
```

**Explanation:** Implements fixed-period monotonic scheduling using `self.cycle_duration`: initializes `_next_target_time = now + cycle_duration` on first call, sleeps for `sleep_time = _next_target_time - now` when positive, and advances `_next_target_time` in multiples of `cycle_duration` strictly past `now` so overrun cycles skip missed slots rather than causing catch-up bursts. Used by `RealTimePacer`, `SimulationPacer`, and cross-package control loops.

**Inherited Contract (`cramph.executor.Pacer.sleep`):** Wait until the loop may start its next cycle.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._next_target_time`
- Key calls: `time.sleep`, `time.monotonic`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `cramph.executor.Pacer.sleep`
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:184 (MotionServer.live)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:309 (MotionServer.wait_for_required_world_updates)`
- Test references: `test/cramph_test/test_executor/test_pacer.py:40 (test_simulation_pacer_timing_real_time)`, `test/cramph_test/test_executor/test_pacer.py:49 (test_simulation_pacer_timing_2x)`, `test/cramph_test/test_executor/test_pacer.py:59 (test_simulation_pacer_timing_halfx)`, `test/cramph_test/test_executor/test_pacer.py:81 (test_real_time_pacer_holds_the_target_frequency)`

### Class `RealTimePacer`

**Source:** [`cramph/src/cramph/executor.py:L115-L122`](../../../../../cramph/src/cramph/executor.py#L115-L122) | **Bases:** `ScheduledPacer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 16 test

Holds a loop at its target frequency in wall clock time.

#### `RealTimePacer.cycle_duration`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L121-L122`](../../../../../cramph/src/cramph/executor.py#L121-L122) (2 LOC)

```python
@property
def cycle_duration(self) -> float
```

**Explanation (Inherited from `cramph.executor.ScheduledPacer.cycle_duration`):** How many seconds one cycle should take.

Read-only property returning `1 / self.target_frequency`.

**Returns:** `float` — Returns `1 / self.target_frequency`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ScheduledPacer.cycle_duration) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.executor.ScheduledPacer.cycle_duration`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:331 (TestControlLoopPacing.test_the_control_loop_is_paced_at_one_cycle_per_control_time_step)`

### Class `SimulationPacer`

**Source:** [`cramph/src/cramph/executor.py:L126-L143`](../../../../../cramph/src/cramph/executor.py#L126-L143) | **Bases:** `ScheduledPacer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 19 test

Runs a loop at a multiple of its target frequency to speed up or slow down a
simulation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `real_time_factor` | `float` | `1.0` | How much faster than real time the loop runs; `2.0` is twice as fast. |

#### `SimulationPacer.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`cramph/src/cramph/executor.py:L137-L139`](../../../../../cramph/src/cramph/executor.py#L137-L139) (3 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validates at dataclass initialization that `self.real_time_factor > 0`, raising `NonPositiveRealTimeFactorError(real_time_factor=self.real_time_factor)` if zero or negative so `cycle_duration` (`1 / (target_frequency * real_time_factor)`) cannot divide by zero or go negative.

**Returns:** `None`

**Implementation Details:**
- Key calls: `NonPositiveRealTimeFactorError`
- Raises: `NonPositiveRealTimeFactorError`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SimulationPacer.cycle_duration`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L142-L143`](../../../../../cramph/src/cramph/executor.py#L142-L143) (2 LOC)

```python
@property
def cycle_duration(self) -> float
```

**Explanation (Inherited from `cramph.executor.ScheduledPacer.cycle_duration`):** How many seconds one cycle should take.

Read-only property returning `1 / (self.target_frequency * self.real_time_factor)`.

**Returns:** `float` — Returns `1 / (self.target_frequency * self.real_time_factor)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ScheduledPacer.cycle_duration) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ScheduledPacer.cycle_duration`

### Class `SteppedSimulationPacer`

**Source:** [`cramph/src/cramph/executor.py:L147-L210`](../../../../../cramph/src/cramph/executor.py#L147-L210) | **Bases:** `Pacer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 8 test

Holds a loop by stepping a physically simulated world one cycle forward between two
ticks, so a controller ticking against the world runs in lockstep with its physics.

Every tick's command lands in the world state, the simulation's servos take it as
their set point, and the physics advances one cycle before the next tick reads the
world back.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulation` | `MujocoSim` | *(required)* | The simulation to step; it has to be started with `semantic_digital_twin.adapters.multi_sim.MujocoSim.start_stepped_simulation` already. |
| `standstill_velocity` | `float` | `0.01` | The joint velocity, in radians or metres per second, below which a joint counts as no longer moving. |
| `standstill_time_limit` | `timedelta` | `field(default=timedelta(seconds=10))` | The simulated time the robot is given to come to a standstill. |

#### `SteppedSimulationPacer.sleep`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L175-L176`](../../../../../cramph/src/cramph/executor.py#L175-L176) (2 LOC)

```python
def sleep(self) -> None
```

**Explanation (Inherited from `cramph.executor.Pacer.sleep`):** Wait until the loop may start its next cycle.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.simulation.step_simulation`, `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Pacer.sleep`
- Intra-package callers: `cramph/src/cramph/executor.py:198 (SteppedSimulationPacer.wait_for_standstill)`

#### `SteppedSimulationPacer.wait_for_standstill`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L178-L210`](../../../../../cramph/src/cramph/executor.py#L178-L210) (33 LOC)

```python
def wait_for_standstill(self) -> None
```

**Explanation:** Reads all actuator names from `self.simulation.world.actuators` (returning early if none exist) and steps the MuJoCo simulation via `self.sleep()` up to `standstill_time_limit * target_frequency` steps. After each step, compares current vs. previous actuator lengths from `simulator.get_actuators_lengths`, returning as soon as the maximum single-step displacement falls below `standstill_velocity / target_frequency` or logging a warning if the time limit expires.

**Contract (Docstring):** Step the physics until no servo-driven joint is moving any more, or
`standstill_time_limit` passes.

A controller stops ticking once its command satisfies it, which is before the
joints have got there. A joint held up by something it has run into counts as
stopped too.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.warning`, `range`, `int`, `self.standstill_time_limit.total_seconds`, `self.sleep`, `simulator.get_actuators_lengths`, `max`, `abs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Pacer.wait_for_standstill) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `cramph.executor.Pacer.wait_for_standstill`
- Test references: `test/cramph_test/test_executor/test_pacer.py:273 (test_waiting_ends_once_the_slowest_joint_has_stopped_moving)`, `test/cramph_test/test_executor/test_pacer.py:284 (test_a_robot_that_never_stops_moving_is_waited_for_only_so_long)`, `test/cramph_test/test_executor/test_pacer.py:297 (test_a_simulation_without_servos_is_not_stepped_at_all)`, `test/cramph_test/test_executor/test_pacer.py:326 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:88 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)`

### Class `ExecutorExtension`

**Source:** [`cramph/src/cramph/executor.py:L214-L245`](../../../../../cramph/src/cramph/executor.py#L214-L245) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 20 prod, 12 test

Adds behaviour to an `Executor` around creating it, compiling a statechart
and ending a run.

Every stage does nothing unless an extension overrides it.

#### `ExecutorExtension.extend_context`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L222-L229`](../../../../../cramph/src/cramph/executor.py#L222-L229) (8 LOC)

```python
def extend_context(self, *, context: StatechartContext) -> None
```

**Explanation:** Called once when the executor is created, before a `StatechartExecutor`
lets its pacer read the tick duration of `context`.

**Parameters:**
- `context`: `StatechartContext` — The context handed to every node of the executed statecharts.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `cramph.run_start_positions.RunStartPositionRecording.extend_context`, `giskardpy.motion_control.MotionControl.extend_context`, `giskardpy.motion_statechart.ros_context.RosNodeAccess.extend_context`, `segmind.episode_segmenter.EpisodeSegmentation.extend_context`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:338 (Executor.__post_init__)`
- Test references: `test/giskardpy_test/motion_control_context.py:36 (create_context_with_motion_control)`

#### `ExecutorExtension.after_compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L231-L237`](../../../../../cramph/src/cramph/executor.py#L231-L237) (7 LOC)

```python
def after_compile(self, *, executor: Executor) -> None
```

**Explanation:** Called once the statechart is compiled, before its first tick.

**Parameters:**
- `executor`: `Executor` — The executor this extension belongs to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `cramph.run_start_positions.RunStartPositionRecording.after_compile`, `cramph.visualization.WorldVisualization.after_compile`, `giskardpy.motion_control.MotionControl.after_compile`, `giskardpy.motion_control.WorldStateTrajectoryRecording.after_compile`, `giskardpy.motion_statechart.debug_expression_publisher.DebugExpressionPublishing.after_compile`, `segmind.episode_segmenter.EpisodeSegmentation.after_compile`
- Intra-package callers: `cramph/src/cramph/executor.py:274 (TickingExecutorExtension.after_recompile)`

#### `ExecutorExtension.after_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L239-L245`](../../../../../cramph/src/cramph/executor.py#L239-L245) (7 LOC)

```python
def after_run(self, *, executor: Executor) -> None
```

**Explanation:** Called once a run stops, see `Executor.finish_run`.

**Parameters:**
- `executor`: `Executor` — The executor this extension belongs to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.run_start_positions.RunStartPositionRecording.after_run`, `cramph.visualization.WorldVisualization.after_run`, `giskardpy.motion_control.MotionControl.after_run`, `giskardpy.motion_statechart.debug_expression_publisher.DebugExpressionPublishing.after_run`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:397 (Executor.finish_run)`

### Class `TickingExecutorExtension`

**Source:** [`cramph/src/cramph/executor.py:L249-L290`](../../../../../cramph/src/cramph/executor.py#L249-L290) | **Bases:** `ExecutorExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 21 test

Adds behaviour to a `StatechartExecutor` around every tick and every
recompile, besides the stages of `ExecutorExtension`.

#### `TickingExecutorExtension.before_recompile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L255-L264`](../../../../../cramph/src/cramph/executor.py#L255-L264) (10 LOC)

```python
def before_recompile(self, *, executor: StatechartExecutor) -> bool
```

**Explanation:** Called before a statechart that already compiled compiles again, or before a
node of it chooses its child, either of which blocks the tick. The statechart
keeps ticking, calling this every tick, until every extension is at rest.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `bool` — Whether what this extension drives is at rest; it is unless overridden.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `giskardpy.motion_control.MotionControl.before_recompile`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:279 (StatechartCompiler._hold_still)`, `cramph/src/cramph/executor.py:497 (StatechartExecutor.before_recompile)`

#### `TickingExecutorExtension.after_recompile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L266-L274`](../../../../../cramph/src/cramph/executor.py#L266-L274) (9 LOC)

```python
def after_recompile(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Called every time a statechart that already compiled compiled again, which keeps
its state, its history and the tick count. Does what `after_compile` does
unless overridden.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.after_compile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overridden by: `giskardpy.motion_control.WorldStateTrajectoryRecording.after_recompile`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:154 (StatechartCompiler.compile)`, `cramph/src/cramph/executor.py:510 (StatechartExecutor.after_recompile)`
- Test references: `test/coraplex_test/test_optional_visualization.py:134 (test_a_recompile_does_not_restart_the_visualization)`

#### `TickingExecutorExtension.before_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L276-L282`](../../../../../cramph/src/cramph/executor.py#L276-L282) (7 LOC)

```python
def before_tick(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Called at the start of every tick, before the tick count is advanced.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.run_start_positions.RunStartPositionRecording.before_tick`, `giskardpy.motion_control.MotionControl.before_tick`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:518 (StatechartExecutor.tick)`

#### `TickingExecutorExtension.after_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L284-L290`](../../../../../cramph/src/cramph/executor.py#L284-L290) (7 LOC)

```python
def after_tick(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Called at the end of every tick, after the statechart was ticked.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `giskardpy.motion_control.MotionControl.after_tick`, `giskardpy.motion_control.WorldStateTrajectoryRecording.after_tick`, `giskardpy.motion_statechart.debug_expression_publisher.DebugExpressionPublishing.after_tick`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:522 (StatechartExecutor.tick)`

### Class `Executor`

**Source:** [`cramph/src/cramph/executor.py:L300-L397`](../../../../../cramph/src/cramph/executor.py#L300-L397) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 7 test

Executes a statechart built in its `context`: `compile` takes the
statechart, and `execute` runs it until it ended.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `StatechartContext` | *(required)* | The context handed to every node of the statechart. |
| `extensions` | `list[ExecutorExtension]` | `field(default_factory=list, kw_only=True)` | Add behaviour around compiling and running, called in the order they are listed. |
| `statechart` | `Statechart \| None` | `field(init=False, default=None)` | The statechart that is executed, set by `compile`. |

#### `Executor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L322-L338`](../../../../../cramph/src/cramph/executor.py#L322-L338) (17 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes executor dependencies by calling `self.context.ensure_extension` for every `default_context_extensions()` item, appending each `default_executor_extensions()` item whose exact type is not already in `self.extensions`, and invoking `extension.extend_context(context=self.context)` on every registered extension in order. Ensures subclasses like `giskardpy` and `coraplex` executors automatically populate required context services before compilation.

**Contract (Docstring):** Adds the `default_context_extensions` to `context` and the
`default_executor_extensions` to `extensions`, keeping any extension
of the same type that is already there, and lets every extension extend
`context`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `extension.extend_context`, `self.default_executor_extensions`, `any`, `type`, `self.extensions.append`, `self.default_context_extensions`, `self.context.ensure_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.garmi_franka_grippers.RealGarmiPlanExecutor.__post_init__`, `coraplex.griplink_grippers.RealDAiSyPlanExecutor.__post_init__`, `coraplex.plans.executors.PlanExecutor.__post_init__`, `coraplex.plans.executors.SimulatedPlanExecutor.__post_init__`, `coraplex.plans.executors.PhysicallySimulatedPlanExecutor.__post_init__`, `cramph.executor.StatechartExecutor.__post_init__`, `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.__post_init__`, `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutorNode.__post_init__`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:225 (PlanExecutor.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:116 (GiskardClientExecutor.__post_init__)`
- Intra-package callers: `cramph/src/cramph/executor.py:416 (StatechartExecutor.__post_init__)`

#### `Executor.default_context_extensions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L341-L345`](../../../../../cramph/src/cramph/executor.py#L341-L345) (5 LOC)

```python
@abstractmethod
def default_context_extensions(self) -> list[ContextExtension]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[ContextExtension]` — The context extensions `context` holds unless one of the same type was supplied.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.executors.PlanExecutor.default_context_extensions`, `cramph.executor.StatechartExecutor.default_context_extensions`, `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.default_context_extensions`
- Intra-package callers: `cramph/src/cramph/executor.py:329 (Executor.__post_init__)`

#### `Executor.default_executor_extensions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L348-L352`](../../../../../cramph/src/cramph/executor.py#L348-L352) (5 LOC)

```python
@abstractmethod
def default_executor_extensions(self) -> list[ExecutorExtension]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[ExecutorExtension]` — The executor extensions appended to `extensions` unless one of the same type was supplied.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.executors.PlanExecutor.default_executor_extensions`, `coraplex.plans.executors.SimulatedPlanExecutor.default_executor_extensions`, `cramph.executor.StatechartExecutor.default_executor_extensions`, `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.default_executor_extensions`
- Intra-package callers: `cramph/src/cramph/executor.py:331 (Executor.__post_init__)`

#### `Executor.require_extension`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/executor.py:L354-L365`](../../../../../cramph/src/cramph/executor.py#L354-L365) (12 LOC)

```python
def require_extension(self, *, extension_type: type[GenericExecutorExtension]) -> GenericExecutorExtension
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `extension_type`: `type[GenericExecutorExtension]` — The exact type of the requested extension.

**Returns:** `GenericExecutorExtension` — The first extension in `extensions` of `extension_type`.

**Implementation Details:**
- Key calls: `MissingExecutorExtensionError`, `type`
- Raises: `MissingExecutorExtensionError` (If no extension is of `extension_type`.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (36 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 36)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:859 (test_a_trial_publishes_its_copy_while_debugging)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:880 (test_a_trial_publishes_its_copy_apart_from_the_world_it_copies)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:904 (test_a_trial_copy_is_drawn_see_through)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:928 (test_a_trial_publishes_nothing_without_debugging)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1041 (test_a_trial_stops_publishing_its_copy_once_the_candidate_has_run)` (+31 more)

#### `Executor.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L367-L377`](../../../../../cramph/src/cramph/executor.py#L367-L377) (11 LOC)

```python
def compile(self, *, statechart: Statechart) -> None
```

**Explanation:** Validates that `statechart.context is self.context` (raising `StatechartOfDifferentContextError` otherwise) and binds `self.statechart = statechart`. Forms the base contract extended by `StatechartExecutor.compile` and remote/ROS executors in `giskardpy` and `coraplex`.

**Contract (Docstring):** Takes `statechart` as the one `execute` runs.

**Parameters:**
- `statechart`: `Statechart` — The statechart to execute.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.statechart`
- Key calls: `StatechartOfDifferentContextError`
- Raises: `StatechartOfDifferentContextError` (If `statechart` was not built in `context`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.executors.PlanExecutor.compile`, `coraplex.plans.executors.SimulatedPlanExecutor.compile`, `coraplex.plans.executors.RealRobotPlanExecutor.compile`, `cramph.executor.StatechartExecutor.compile`, `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.compile`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:254 (PlanExecutor.prepare)`, `coraplex/src/coraplex/plans/executors.py:313 (PlanExecutor.compile)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:186 (GiskardClientExecutor.compile)`
- Intra-package callers: `cramph/src/cramph/executor.py:479 (StatechartExecutor.compile)`

#### `Executor._notify_compiled`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L379-L384`](../../../../../cramph/src/cramph/executor.py#L379-L384) (6 LOC)

```python
def _notify_compiled(self) -> None
```

**Explanation:** Iterates through `self.extensions` in registration order and invokes `extension.after_compile(executor=self)` so extensions (such as QP controllers, visualizers, or ROS publishers) can initialize against the freshly compiled statechart before the first tick.

**Contract (Docstring):** Tell every extension that `statechart` is compiled.

**Returns:** `None`

**Implementation Details:**
- Key calls: `extension.after_compile`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:659 (RealRobotPlanExecutor.compile)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:187 (GiskardClientExecutor.compile)`
- Intra-package callers: `cramph/src/cramph/executor.py:484 (StatechartExecutor.compile)`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:276 (ExecutorRunningWithoutTicks.compile)`

#### `Executor.execute`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/executor.py:L387-L390`](../../../../../cramph/src/cramph/executor.py#L387-L390) (4 LOC)

```python
@abstractmethod
def execute(self) -> None
```

**Explanation:** Runs the compiled statechart until it ended.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overridden by: `coraplex.plans.executors.PlanExecutor.execute`, `cramph.executor.StatechartExecutor.execute`, `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.execute`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:397 (test_an_executor_that_does_not_tick_calls_the_stages_around_its_run)`

#### `Executor.finish_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L392-L397`](../../../../../cramph/src/cramph/executor.py#L392-L397) (6 LOC)

```python
def finish_run(self) -> None
```

**Explanation:** Iterates through `self.extensions` in order and invokes `extension.after_run(executor=self)` to flush logs, stop hardware/simulators, or tear down visualization state whenever a run terminates (normally or via exception). Overridden by `StatechartExecutor.finish_run` to also clean up nodes and context.

**Contract (Docstring):** Tell every extension that the run stopped, however it stopped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `extension.after_run`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 0, tests: 6)
- Overridden by: `cramph.executor.StatechartExecutor.finish_run`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:529 (SimulatedPlanExecutor._run)`, `coraplex/src/coraplex/plans/executors.py:674 (RealRobotPlanExecutor._run)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:237 (GiskardClientExecutor.execute)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:351 (GiskardClientExecutor.get_result)`
- Intra-package callers: `cramph/src/cramph/executor.py:555 (StatechartExecutor.finish_run)`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:279 (ExecutorRunningWithoutTicks.execute)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:544 (test_switched_off_publishing_neither_collects_nor_publishes)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:557 (test_the_end_of_a_run_deletes_the_markers)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:686 (test_finishing_a_run_after_publishing_raised_releases_the_visualizations)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:745 (test_a_statechart_compiled_after_publishing_raised_publishes_again)` (+1 more)

### Class `StatechartExecutor`

**Source:** [`cramph/src/cramph/executor.py:L401-L557`](../../../../../cramph/src/cramph/executor.py#L401-L557) | **Bases:** `Executor`, `RecompileCallback` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 49 prod, 50 test

Compiles a statechart and ticks it, counting the ticks.

A statechart it runs may take new nodes while it runs, see
`cramph.statechart.Statechart.modify`, and builds its nodes again when the
kinematic structure of its world changes; the extensions then compile again.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pacer` | `Pacer` | `field(default_factory=NoPacing, kw_only=True)` | Paces the loop that ticks this executor. |

#### `StatechartExecutor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L415-L418`](../../../../../cramph/src/cramph/executor.py#L415-L418) (4 LOC)

```python
def __post_init__(self) -> None
```

**Explanation (Inherited from `cramph.executor.Executor.__post_init__`):** Adds the `default_context_extensions` to `context` and the
`default_executor_extensions` to `extensions`, keeping any extension
of the same type that is already there, and lets every extension extend
`context`.

Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._create_tick_variable`, `self.pacer.pace_ticks_of`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.__post_init__`
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor.__post_init__`, `coraplex.plans.executors.PhysicallySimulatedPlanExecutor.__post_init__`

#### `StatechartExecutor.default_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L420-L421`](../../../../../cramph/src/cramph/executor.py#L420-L421) (2 LOC)

```python
def default_context_extensions(self) -> list[ContextExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ContextExtension]` — The context extensions `context` holds unless one of the same type was supplied.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.default_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.default_context_extensions`

#### `StatechartExecutor.default_executor_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/executor.py:L423-L424`](../../../../../cramph/src/cramph/executor.py#L423-L424) (2 LOC)

```python
def default_executor_extensions(self) -> list[ExecutorExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ExecutorExtension]` — The executor extensions appended to `extensions` unless one of the same type was supplied.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.default_executor_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.default_executor_extensions`
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor.default_executor_extensions`

#### `StatechartExecutor.ticking_extensions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L427-L436`](../../../../../cramph/src/cramph/executor.py#L427-L436) (10 LOC)

```python
@property
def ticking_extensions(self) -> list[TickingExecutorExtension]
```

**Explanation:** Read-only property returning `[extension for extension in self.extensions if isinstance(extension, TickingExecutorExtension)]`.

**Returns:** `list[TickingExecutorExtension]` — The extensions in `extensions` that act around every tick and every recompile, in the order they are listed.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/executor.py:498 (StatechartExecutor.before_recompile)`, `cramph/src/cramph/executor.py:509 (StatechartExecutor.after_recompile)`, `cramph/src/cramph/executor.py:516 (StatechartExecutor.tick)`

#### `StatechartExecutor._create_tick_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L438-L445`](../../../../../cramph/src/cramph/executor.py#L438-L445) (8 LOC)

```python
def _create_tick_variable(self) -> None
```

**Explanation:** Registers the variable counting the ticks in the context.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.float_variable_data.register_expression`, `FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/executor.py:418 (StatechartExecutor.__post_init__)`

#### `StatechartExecutor.time`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L448-L452`](../../../../../cramph/src/cramph/executor.py#L448-L452) (5 LOC)

```python
@property
def time(self) -> float
```

**Explanation:** Computes elapsed execution time in seconds as `self.tick_count * self.context.require_tick_duration()`. Raises `TickDurationUnknownError` if the context has no fixed `tick_duration`; used across `giskardpy`, `coraplex`, and benchmarks to measure simulated or control time.

**Returns:** `float` — How many seconds the ticks run so far stand for.

**Implementation Details:**
- Key calls: `self.context.require_tick_duration`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:513 (SimulatedPlanExecutor._run)`, `giskardpy/src/giskardpy/motion_control.py:249 (WorldStateTrajectoryRecording.start_trajectory)`, `giskardpy/src/giskardpy/motion_control.py:274 (WorldStateTrajectoryRecording.after_tick)`, `giskardpy/src/giskardpy/motion_control.py:277 (WorldStateTrajectoryRecording.after_tick)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:1264 (test_counting)`, `test/cramph_test/test_statechart/test_statechart_executor.py:131 (test_simulation_time_is_counted_in_tick_durations)`, `test/cramph_test/test_statechart/test_statechart_executor.py:160 (test_time_is_unknown_without_a_tick_duration)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:260 (run_pose_goal)`

#### `StatechartExecutor.tick_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L455-L459`](../../../../../cramph/src/cramph/executor.py#L455-L459) (5 LOC)

```python
@property
def tick_count(self) -> int
```

**Explanation:** Returns `self.context.tick_count`, exposing the current integer tick counter synchronized with `context.tick_variable` in `float_variable_data`. Read throughout `cramph`, `giskardpy`, and `coraplex` to track cycle progress.

**Returns:** `int` — The number of ticks run since `compile`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 4, dynamic: 0, tests: 41)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:183 (ActionFeedbackPublisher.create_states)`, `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:295 (DebugExpressionPublishing.after_tick)`, `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:299 (DebugExpressionPublishing.after_tick)`
- Intra-package callers: `cramph/src/cramph/executor.py:452 (StatechartExecutor.time)`, `cramph/src/cramph/executor.py:480 (StatechartExecutor.compile)`, `cramph/src/cramph/executor.py:519 (StatechartExecutor.tick)`, `cramph/src/cramph/run_start_positions.py:143 (RunStartPositionRecording._record_started_runs)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:355 (test_a_simulated_plan_waits_for_its_pacer_after_every_tick)`, `test/coraplex_test/test_plan/test_plan_execution.py:531 (test_a_physically_simulated_plan_steps_the_physics_one_control_period_per_tick)`, `test/cramph_test/test_orm/test_orm.py:181 (TestStatechartSurvivesRoundTrip.test_state_history_is_read_back.history)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:317 (test_choosing_keeps_the_state_and_history_of_the_nodes_already_there)`, `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:193 (test_x_axis_units_ticks_vs_seconds)` (+36 more)

#### `StatechartExecutor.tick_count[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L462-L465`](../../../../../cramph/src/cramph/executor.py#L462-L465) (4 LOC)

```python
@tick_count.setter
def tick_count(self, value: int) -> None
```

**Explanation:** Writes `value` into `self.context.float_variable_data` for `self.context.tick_variable`, keeping both Python readers and symbolic expressions (such as `CheckTickCount`) synchronized with the executor's tick counter.

**Parameters:**
- `value`: `int`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.float_variable_data.set_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 4, dynamic: 0, tests: 41)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:183 (ActionFeedbackPublisher.create_states)`, `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:295 (DebugExpressionPublishing.after_tick)`, `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:299 (DebugExpressionPublishing.after_tick)`
- Intra-package callers: `cramph/src/cramph/executor.py:452 (StatechartExecutor.time)`, `cramph/src/cramph/executor.py:480 (StatechartExecutor.compile)`, `cramph/src/cramph/executor.py:519 (StatechartExecutor.tick)`, `cramph/src/cramph/run_start_positions.py:143 (RunStartPositionRecording._record_started_runs)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:355 (test_a_simulated_plan_waits_for_its_pacer_after_every_tick)`, `test/coraplex_test/test_plan/test_plan_execution.py:531 (test_a_physically_simulated_plan_steps_the_physics_one_control_period_per_tick)`, `test/cramph_test/test_orm/test_orm.py:181 (TestStatechartSurvivesRoundTrip.test_state_history_is_read_back.history)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:317 (test_choosing_keeps_the_state_and_history_of_the_nodes_already_there)`, `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:193 (test_x_axis_units_ticks_vs_seconds)` (+36 more)

#### `StatechartExecutor.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L467-L488`](../../../../../cramph/src/cramph/executor.py#L467-L488) (22 LOC)

```python
def compile(self, *, statechart: Statechart) -> None
```

**Explanation:** Binds `statechart` via `super().compile`, resets `self.tick_count = 0`, compiles the statechart via `statechart.compiler.compile()`, and registers `self` as a `RecompileCallback` on the compiler. Then notifies extensions via `_notify_compiled()` and executes the initial tick (`statechart.tick()`) so constant-true nodes start immediately, calling `self.finish_run()` before re-raising on any `BaseException`.

**Contract (Docstring):** Compiles `statechart` and ticks it once, so that nodes whose start condition is
constant true start immediately.

A run that raises while it starts is finished, see `finish_run`, before
the exception propagates.

**Parameters:**
- `statechart`: `Statechart` — The statechart to execute.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.tick_count`
- Key calls: `self._notify_compiled`, `self.statechart.tick`, `self.finish_run`, `self.statechart.compiler.add_recompile_callback`, `self.statechart.compiler.compile`, `super().compile`, `super`
- Raises: `StatechartOfDifferentContextError` (If `statechart` was not built in `context`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 352)
- Overrides: `cramph.executor.Executor.compile`
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor.compile`
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/control_loop_profiler.py:472 (ControlLoopProfiler._install_compile_measurement)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:330 (MotionServer.compile_goal)`, `segmind/src/segmind/event_segmentation.py:91 (Segmind.__post_init__)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:166 (_run_until)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:281 (test_an_action_whose_body_its_owner_decides_waits_while_the_body_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:329 (test_a_parallel_action_waits_while_a_step_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:584 (test_an_action_keeps_its_collision_allowances_in_force_while_it_runs)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:621 (test_a_reset_action_takes_its_collision_allowances_out)` (+347 more)

#### `StatechartExecutor.before_recompile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L490-L500`](../../../../../cramph/src/cramph/executor.py#L490-L500) (11 LOC)

```python
def before_recompile(self) -> bool
```

**Explanation:** Tell every extension that the statechart is about to block its tick.

**Returns:** `bool` — Whether every extension is at rest.

**Implementation Details:**
- Key calls: `all`, `extension.before_recompile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.compiler.RecompileCallback.before_recompile`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:279 (StatechartCompiler._hold_still)`

#### `StatechartExecutor.after_recompile`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L502-L510`](../../../../../cramph/src/cramph/executor.py#L502-L510) (9 LOC)

```python
def after_recompile(self) -> None
```

**Explanation:** Implements `RecompileCallback.after_recompile` by notifying every `TickingExecutorExtension` in `self.ticking_extensions` via `extension.after_recompile(executor=self)` without resetting `tick_count`. Allows extensions such as `giskardpy`'s QP controller to rebuild matrices for newly added nodes or changed kinematic structures mid-run.

**Contract (Docstring):** Let every extension compile again, so what it builds from the nodes covers every
node of the statechart.

The tick count is not restarted.

**Returns:** `None`

**Implementation Details:**
- Key calls: `extension.after_recompile`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `cramph.compiler.RecompileCallback.after_recompile`
- Overridden by: `coraplex.plans.executors.SimulatedPlanExecutor.after_recompile`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:488 (SimulatedPlanExecutor.after_recompile)`
- Test references: `test/coraplex_test/test_optional_visualization.py:134 (test_a_recompile_does_not_restart_the_visualization)`

#### `StatechartExecutor.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/executor.py:L512-L522`](../../../../../cramph/src/cramph/executor.py#L512-L522) (11 LOC)

```python
def tick(self) -> None
```

**Explanation:** Executes one full executor cycle: calls `extension.before_tick(executor=self)` on all `ticking_extensions`, increments `self.tick_count` by 1, advances the statechart via `self.statechart.tick()`, and calls `extension.after_tick(executor=self)` on all `ticking_extensions` in order.

**Contract (Docstring):** Advances the statechart by one tick.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.tick_count`
- Key calls: `extension.after_tick`, `self.statechart.tick`, `extension.before_tick`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 364)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:517 (SimulatedPlanExecutor._run)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:105 (ControlLoop.run_cycle)`, `segmind/src/segmind/event_segmentation.py:216 (Segmind.tick)`
- Intra-package callers: `cramph/src/cramph/executor.py:542 (StatechartExecutor.tick_until_end)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:284 (test_an_action_whose_body_its_owner_decides_waits_while_the_body_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:332 (test_a_parallel_action_waits_while_a_step_is_away)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:586 (test_an_action_keeps_its_collision_allowances_in_force_while_it_runs)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:625 (test_a_reset_action_takes_its_collision_allowances_out)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2605 (allowances_while_reattaching)` (+359 more)

#### `StatechartExecutor.execute`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/executor.py:L524-L528`](../../../../../cramph/src/cramph/executor.py#L524-L528) (5 LOC)

```python
def execute(self) -> None
```

**Explanation:** Ticks the compiled statechart until it ended, see `tick_until_end`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.tick_until_end`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 29)
- Overrides: `cramph.executor.Executor.execute`
- Test references: `test/coraplex_test/test_optional_visualization.py:115 (test_a_visualization_shows_the_world_of_its_executor_while_it_runs)`, `test/coraplex_test/test_optional_visualization.py:137 (test_a_recompile_does_not_restart_the_visualization)`, `test/coraplex_test/test_optional_visualization.py:147 (test_one_visualization_shows_each_run_of_sequential_executors)`, `test/coraplex_test/test_optional_visualization.py:211 (test_rviz_publishes_through_its_node_while_its_executor_runs)`, `test/coraplex_test/test_plan/test_plan_execution.py:109 (test_executing_before_compiling_is_refused)` (+24 more)

#### `StatechartExecutor.tick_until_end`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L530-L548`](../../../../../cramph/src/cramph/executor.py#L530-L548) (19 LOC)

```python
def tick_until_end(self, *, timeout: int=1000) -> None
```

**Explanation:** Calls tick until
`cramph.statechart.Statechart.is_ended`
returns True.

**Parameters:**
- `timeout`: `int` = `1000` — Max number of ticks to perform.

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `self.tick`, `self.pacer.sleep`, `self.statechart.is_ended`, `TickLimitReachedError`, `self.finish_run`
- Raises: `TickLimitReachedError` (If the statechart has not ended after `timeout` ticks.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 200)
- Intra-package callers: `cramph/src/cramph/executor.py:528 (StatechartExecutor.execute)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:167 (_run_until)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:648 (test_an_aborted_run_takes_the_collision_allowances_of_a_running_action_out)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2400 (test_a_carry_runs_where_the_statechart_was_received)`, `test/coraplex_test/test_plan/test_plan_statechart.py:465 (GiskardTickingTheGoalUntilItEnded.execute)`, `test/coraplex_test/test_visualization_lifecycle.py:85 (test_a_failed_run_still_stops_the_visualization)` (+195 more)

#### `StatechartExecutor.finish_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/executor.py:L550-L557`](../../../../../cramph/src/cramph/executor.py#L550-L557) (8 LOC)

```python
def finish_run(self) -> None
```

**Explanation:** Does what `Executor.finish_run` does, then cleans up the nodes and the
context.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.context.cleanup`, `self.statechart.cleanup_nodes`, `super().finish_run`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Overrides: `cramph.executor.Executor.finish_run`
- Intra-package callers: `cramph/src/cramph/executor.py:487 (StatechartExecutor.compile)`, `cramph/src/cramph/executor.py:548 (StatechartExecutor.tick_until_end)`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:279 (ExecutorRunningWithoutTicks.execute)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:544 (test_switched_off_publishing_neither_collects_nor_publishes)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:557 (test_the_end_of_a_run_deletes_the_markers)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:686 (test_finishing_a_run_after_publishing_raised_releases_the_visualizations)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:745 (test_a_statechart_compiled_after_publishing_raised_publishes_again)` (+1 more)
