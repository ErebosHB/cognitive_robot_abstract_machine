[Master Index](../../../README.md) / [Package Guide (`giskardpy`)](../../README.md)

# Module `giskardpy.motion_control`

- **Source:** [`giskardpy/src/giskardpy/motion_control.py`](../../../../../giskardpy/src/giskardpy/motion_control.py) (277 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Implements the two `cramph.executor.TickingExecutorExtension` classes that bridge `cramph` statechart execution with `giskardpy`'s QP motion controller: `MotionControl` (compiles all `MotionStatechartNode` constraints into a single `QPController`, triggers collision checks before ticks, enforces braking/hold-still during recompilation, applies QP control commands to `World`, and zeroes derivatives after run) and `WorldStateTrajectoryRecording` (records post-tick `WorldState` trajectories into `WorldStateTrajectoryPlotter`).

> **Module docstring:** The executor extensions that turn a motion statechart into commands and record what it
did.

## Contents

- **Classes:** [`MotionControl`](#class-motioncontrol) (11 methods), [`WorldStateTrajectoryRecording`](#class-worldstatetrajectoryrecording) (4 methods)

## Classes

### Class `MotionControl`

**Source:** [`giskardpy/src/giskardpy/motion_control.py:L30-L216`](../../../../../giskardpy/src/giskardpy/motion_control.py#L30-L216) | **Bases:** `TickingExecutorExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 50 test

Turns the constraints of the motion statechart nodes into commands and applies them
to the world after every tick.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `qp_controller_config` | `QPControllerConfig` | `field(default_factory=QPControllerConfig.create_with_simulation_defaults)` | The configuration of the QP controller, whose control time step is the duration of one tick. |
| `speed_at_rest` | `float` | `0.001` | The fastest a degree of freedom may move for the robot to count as at rest. |
| `qp_controller` | `QPController \| None` | `field(default=None, init=False)` | The controller computing the commands, None while no node adds constraints. |
| `_holding_still` | `bool` | `field(default=False, init=False)` | Whether the statechart asked in this tick to hold still, so the commands follow no node of it and the controller brings the robot to rest. |
| `_compiled_world_state_data` | `np.ndarray \| None` | `field(default=None, init=False)` | The world state array the motion statechart was compiled against.  The compiled updaters read it through a memory view, so it must stay the very same array for as long as they are in use. |

#### `MotionControl.extend_context`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L69-L77`](../../../../../giskardpy/src/giskardpy/motion_control.py#L69-L77) (9 LOC)

```python
def extend_context(self, *, context: StatechartContext) -> None
```

**Explanation (Inherited from `cramph.executor.ExecutorExtension.extend_context`):** Called once when the executor is created, before a `StatechartExecutor`
lets its pacer read the tick duration of `context`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `context`: `StatechartContext` — The context handed to every node of the executed statecharts.

**Returns:** `None`

**Implementation Details:**
- Key calls: `context.set_tick_duration`, `self.qp_controller_config.control_time_step.total_seconds`, `context.add_extension`, `MotionControlContext`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Overrides: `cramph.executor.ExecutorExtension.extend_context`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:127 (GiskardClientExecutor.__post_init__)`
- Test references: `test/coraplex_test/test_perception.py:792 (build_perception_task)`, `test/giskardpy_test/motion_control_context.py:36 (create_context_with_motion_control)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:43 (test_motion_control_ticks_at_the_control_rate)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:55 (test_motion_control_hands_its_controller_configuration_to_the_nodes)`, `test/giskardpy_test/test_motion_statechart/test_motion_control.py:74 (test_motion_control_rejects_a_context_ticking_at_another_rate)`

#### `MotionControl.before_recompile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L79-L94`](../../../../../giskardpy/src/giskardpy/motion_control.py#L79-L94) (16 LOC)

```python
def before_recompile(self, *, executor: StatechartExecutor) -> bool
```

**Explanation:** Stop following the statechart for this tick, so the controller slows the robot
down within its limits, since no command is computed while the statechart blocks
its tick.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `bool` — Whether every degree of freedom the controller commands is at rest.

**Implementation Details:**
- Mutates state: `self._holding_still`
- Key calls: `all`, `abs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.TickingExecutorExtension.before_recompile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `cramph.executor.TickingExecutorExtension.before_recompile`
- Test references: `test/giskardpy_test/test_motion_statechart/test_moving_a_branch.py:260 (test_a_degree_of_freedom_the_controller_does_not_command_leaves_the_robot_at_rest)`, `test/giskardpy_test/test_motion_statechart/test_moving_a_branch.py:287 (test_the_speed_at_rest_given_to_a_motion_control_decides_when_the_robot_is_at_rest)`, `test/giskardpy_test/test_motion_statechart/test_moving_a_branch.py:290 (test_the_speed_at_rest_given_to_a_motion_control_decides_when_the_robot_is_at_rest)`

#### `MotionControl.after_compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L96-L101`](../../../../../giskardpy/src/giskardpy/motion_control.py#L96-L101) (6 LOC)

```python
def after_compile(self, *, executor: StatechartExecutor) -> None
```

**Explanation (Inherited from `cramph.executor.ExecutorExtension.after_compile`):** Called once the statechart is compiled, before its first tick.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_world_state_data`, `self._holding_still`
- Key calls: `world.collision_manager.update_collision_matrix`, `self._compile_qp_controller`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_compile`

#### `MotionControl.before_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L103-L109`](../../../../../giskardpy/src/giskardpy/motion_control.py#L103-L109) (7 LOC)

```python
def before_tick(self, *, executor: StatechartExecutor) -> None
```

**Explanation (Inherited from `cramph.executor.TickingExecutorExtension.before_tick`):** Called at the start of every tick, before the tick count is advanced.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._holding_still`
- Key calls: `executor.context.require_extension`, `executor.context.world.collision_manager.compute_collisions`, `self._raise_if_world_state_array_was_replaced`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.TickingExecutorExtension.before_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.TickingExecutorExtension.before_tick`

#### `MotionControl.after_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L111-L124`](../../../../../giskardpy/src/giskardpy/motion_control.py#L111-L124) (14 LOC)

```python
def after_tick(self, *, executor: StatechartExecutor) -> None
```

**Explanation (Inherited from `cramph.executor.TickingExecutorExtension.after_tick`):** Called at the end of every tick, after the statechart was ticked.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.apply_control_commands`, `self.qp_controller.config.control_time_step.total_seconds`, `self.qp_controller.compute_command`, `self._life_cycle_state_followed`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.TickingExecutorExtension.after_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.TickingExecutorExtension.after_tick`

#### `MotionControl._life_cycle_state_followed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L126-L135`](../../../../../giskardpy/src/giskardpy/motion_control.py#L126-L135) (10 LOC)

```python
def _life_cycle_state_followed(self, *, executor: StatechartExecutor) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `executor`: `StatechartExecutor`

**Returns:** `np.ndarray` — The life cycle state the commands follow: the statechart's own, or, while holding still, one in which no node runs, so no constraint of the statechart applies.

**Implementation Details:**
- Key calls: `np.full_like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_control.py:117 (MotionControl.after_tick)`

#### `MotionControl.after_run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L137-L138`](../../../../../giskardpy/src/giskardpy/motion_control.py#L137-L138) (2 LOC)

```python
def after_run(self, *, executor: StatechartExecutor) -> None
```

**Explanation (Inherited from `cramph.executor.ExecutorExtension.after_run`):** Called once a run stops, see `Executor.finish_run`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.set_velocity_acceleration_jerk_to_zero`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_run`

#### `MotionControl.set_velocity_acceleration_jerk_to_zero`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L141-L149`](../../../../../giskardpy/src/giskardpy/motion_control.py#L141-L149) (9 LOC)

```python
@staticmethod
def set_velocity_acceleration_jerk_to_zero(*, world: World) -> None
```

**Explanation:** Zeroes all entries of `world.state.velocities`, `world.state.accelerations`, and `world.state.jerks` in place. Called in `MotionControl.after_run`, `ControlLoop.stop`, and cross-package by `coraplex` (`SimulatedPlanExecutor._run`) to ensure no residual commanded derivatives persist after a motion finishes or stops.

**Contract (Docstring):** Clear all commanded derivatives of the world state.

**Parameters:**
- `world`: `World` — The world whose commanded derivatives are cleared.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:526 (SimulatedPlanExecutor._run)`, `coraplex/src/coraplex/plans/executors.py:520 (SimulatedPlanExecutor._run)`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:158 (ControlLoop.stop)`, `giskardpy/src/giskardpy/motion_control.py:138 (MotionControl.after_run)`
- Test references: `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:86 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:175 (_peak_acceleration_of_a_joint_goal)`

#### `MotionControl._raise_if_world_state_array_was_replaced`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L151-L167`](../../../../../giskardpy/src/giskardpy/motion_control.py#L151-L167) (17 LOC)

```python
def _raise_if_world_state_array_was_replaced(self, *, world: World) -> None
```

**Explanation:** Ensures the world still holds the state array the motion statechart compiled
against.

**Parameters:**
- `world`: `World` — The world the motion statechart was compiled against.

**Returns:** `None`

**Implementation Details:**
- Key calls: `WorldStateArrayReplacedError`
- Raises: `WorldStateArrayReplacedError` (If the world replaced its state array, which leaves the compiled updaters reading a detached copy of the state.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_control.py:105 (MotionControl.before_tick)`

#### `MotionControl._compile_qp_controller`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L169-L196`](../../../../../giskardpy/src/giskardpy/motion_control.py#L169-L196) (28 LOC)

```python
def _compile_qp_controller(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Sorts `world.active_degrees_of_freedom` by their column index in `world.state._index` and merges all `MotionStatechartNode` constraint collections via `_combine_constraint_collections_of_nodes`. If no constraints exist, sets `self.qp_controller = None`; otherwise instantiates a `QPController` parameterized by `world.state.get_variables()`, statechart life-cycle symbols, and `float_variable_data.variables`.

**Contract (Docstring):** Builds `qp_controller` from the constraints of the compiled statechart.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor whose statechart was compiled.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.qp_controller`
- Key calls: `QPController`, `world.state.get_variables`, `executor.statechart.life_cycle_state.life_cycle_symbols`, `len`, `self._combine_constraint_collections_of_nodes`, `sorted`
- Raises: `EmptyProblemException` (If the constraints do not depend on any degree of freedom.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_control.py:100 (MotionControl.after_compile)`

#### `MotionControl._combine_constraint_collections_of_nodes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L199-L216`](../../../../../giskardpy/src/giskardpy/motion_control.py#L199-L216) (18 LOC)

```python
@staticmethod
def _combine_constraint_collections_of_nodes(*, executor: StatechartExecutor) -> ConstraintCollection
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor whose statechart was compiled.

**Returns:** `ConstraintCollection` — The constraint collections of all motion nodes, merged into one, with each node's constraints prefixed by its `cramph.node.StatechartNode.unique_name`.

**Implementation Details:**
- Key calls: `executor.statechart.get_nodes_by_type`, `combined_constraint_collection.merge`, `ConstraintCollection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_control.py:182 (MotionControl._compile_qp_controller)`

### Class `WorldStateTrajectoryRecording`

**Source:** [`giskardpy/src/giskardpy/motion_control.py:L223-L277`](../../../../../giskardpy/src/giskardpy/motion_control.py#L223-L277) | **Bases:** `TickingExecutorExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 20 test

Records the world state every tick left behind.

> **Note:** List it after `MotionControl`, so it records the state after the
    commands of the tick were applied.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plotter` | `WorldStateTrajectoryPlotter` | `field(default_factory=WorldStateTrajectoryPlotter)` | Holds the recorded trajectory and plots it. |
| `appends_every_tick` | `bool` | `True` | Whether every tick appends its world state; while off, the trajectory keeps only the state it started with. |

#### `WorldStateTrajectoryRecording.start_trajectory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L244-L249`](../../../../../giskardpy/src/giskardpy/motion_control.py#L244-L249) (6 LOC)

```python
def start_trajectory(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Drops the recorded trajectory and starts a new one with the current world state,
whether or not `appends_every_tick` is on.

**Parameters:**
- `executor`: `StatechartExecutor`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.plotter.reset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:242 (MotionServer.execute_goal)`, `giskardpy/src/giskardpy/motion_control.py:255 (WorldStateTrajectoryRecording.after_compile)`

#### `WorldStateTrajectoryRecording.after_compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L251-L255`](../../../../../giskardpy/src/giskardpy/motion_control.py#L251-L255) (5 LOC)

```python
def after_compile(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Starts a new trajectory, see `start_trajectory`.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.start_trajectory`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_compile`

#### `WorldStateTrajectoryRecording.after_recompile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L257-L260`](../../../../../giskardpy/src/giskardpy/motion_control.py#L257-L260) (4 LOC)

```python
def after_recompile(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Keeps the recorded trajectory, unlike `after_compile`.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.TickingExecutorExtension.after_recompile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.TickingExecutorExtension.after_recompile`

#### `WorldStateTrajectoryRecording.after_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_control.py:L262-L277`](../../../../../giskardpy/src/giskardpy/motion_control.py#L262-L277) (16 LOC)

```python
def after_tick(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Appends the world state to the recorded trajectory.

> **Note:** A trajectory holds one set of degrees of freedom, so a world whose
    degrees of freedom changed starts the trajectory anew.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `trajectory.append`, `trajectory.adopt_world_model_of`, `trajectory.records_degrees_of_freedom_of`, `self.plotter.reset`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.TickingExecutorExtension.after_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.TickingExecutorExtension.after_tick`
