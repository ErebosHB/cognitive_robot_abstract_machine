[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.control_loop`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py) (159 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ControlLoop`, which executes a compiled `cramph.executor.StatechartExecutor` cycle by cycle until the motion statechart reaches an end state. Each cycle applies incoming world state updates (raising `WorldModelModifiedDuringMotionError` on structural changes), synchronizes hardware sensor inputs, checks goal cancellation and client watchdog heartbeats, ticks the statechart/QP controller, publishes hardware commands, sends feedback when changed, and paces the loop.

## Contents

- **Classes:** [`ControlLoop`](#class-controlloop) (8 methods)

## Classes

### Class `ControlLoop`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L23-L159`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L23-L159) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 9 test

Runs a compiled motion statechart until it ends.

Every cycle reads the inputs of the robot, ticks the controller and sends the
resulting velocities back to the robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `executor` | `StatechartExecutor` | *(required)* | Computes the next command from the motion statechart. |
| `action_server` | `ActionServerHandler` | *(required)* | The action server the running goal belongs to; polled for cancel requests. |
| `feedback_publisher` | `ActionFeedbackPublisher` | *(required)* | Reports the state of the motion statechart to the action client. |
| `inputs` | `WorldStateInputs` | *(required)* | Writes the state of the robot into the world at the start of every cycle. |
| `cycle_counter` | `CycleCounter` | *(required)* | Ticked at the end of every cycle, shared with the idle loop of the motion server. |
| `client_watchdog` | `ClientWatchdog` | *(required)* | Watches the client of the running goal; polled for its disconnect. |
| `world_updates` | `IncomingWorldUpdates` | *(required)* | Delivers the world updates of other processes at the start of every cycle.  State updates are applied right away; a model change would invalidate the compiled motion statechart, so it terminates the motion and is applied by the idle loop instead. |
| `command_publishers` | `list[CommandPublisher]` | `field(default_factory=list)` | Sends the computed velocities to the robot at the end of every cycle. |

#### `ControlLoop.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L76-L77`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L76-L77) (2 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** Property returning `self.executor.context.world`, providing direct access to the shared `semantic_digital_twin.world.World` instance whose state is updated each control cycle and zeroed on `stop()`.

**Returns:** `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 15, tests: 20)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:117 (ControlLoop.apply_world_updates)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:158 (ControlLoop.stop)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:159 (ControlLoop.stop)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:336 (RecordingCommandPublisher.publish)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:725 (motion_server)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:860 (TestGoalResult.test_broken_input_aborts_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:877 (TestGoalResult.test_the_reason_of_a_failure_is_reported)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:927 (TestGoalResult.test_a_failure_that_cannot_be_serialized_still_answers_the_client)` (+15 more)

#### `ControlLoop.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L79-L90`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L79-L90) (12 LOC)

```python
def run(self) -> None
```

**Explanation:** Run cycles until the motion statechart reaches an end motion.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.run_cycle`, `self.executor.statechart.is_ended`, `self.executor.pacer.sleep`
- Raises: `ClientDisconnectedError` (If the client of the goal disconnected.); `ExecutionCanceledException` (If the goal was canceled.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:256 (MotionServer.execute_goal)`

#### `ControlLoop.run_cycle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L92-L108`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L92-L108) (17 LOC)

```python
def run_cycle(self) -> None
```

**Explanation:** Synchronize the inputs, compute the next command and publish it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.cycle_counter.tick`, `self.feedback_publisher.publish_if_changed`, `self.publish_commands`, `self.executor.tick`, `self.raise_if_client_disconnected`, `self.raise_if_canceled`, `self.inputs.synchronize`, `self.apply_world_updates`
- Raises: `ClientDisconnectedError` (If the client of the goal disconnected.); `ExecutionCanceledException` (If the goal was canceled.); `WorldModelModifiedDuringMotionError` (If another process modified the world model.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:87 (ControlLoop.run)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:556 (TestRealWorldUpdatesDuringAMotion.test_a_state_update_reaches_the_running_motion)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:571 (TestRealWorldUpdatesDuringAMotion.test_a_world_that_is_being_modified_terminates_the_motion)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:691 (TestModelChangesOfTheMotionItself.test_commands_keep_being_published_while_the_motion_is_built_again)`

#### `ControlLoop.apply_world_updates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L110-L121`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L110-L121) (12 LOC)

```python
def apply_world_updates(self) -> None
```

**Explanation:** Take over the state of other processes and stop on a model change.

**Returns:** `None`

**Implementation Details:**
- Key calls: `WorldModelModifiedDuringMotionError`, `self.world_updates.apply_state_updates`
- Raises: `WorldModelModifiedDuringMotionError` (If another process modified the world model, or is in the middle of doing so.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:101 (ControlLoop.run_cycle)`

#### `ControlLoop.raise_if_canceled`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L123-L134`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L123-L134) (12 LOC)

```python
def raise_if_canceled(self) -> None
```

**Explanation:** Implementation defined in source.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ExecutionCanceledException`, `self.action_server.loginfo`, `self.action_server.is_cancel_requested`
- Raises: `ExecutionCanceledException` (If the client canceled the goal or a new goal superseded it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:103 (ControlLoop.run_cycle)`

#### `ControlLoop.raise_if_client_disconnected`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L136-L143`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L136-L143) (8 LOC)

```python
def raise_if_client_disconnected(self) -> None
```

**Explanation:** Implementation defined in source.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ClientDisconnectedError`, `self.action_server.loginfo`, `self.client_watchdog.is_client_gone`
- Raises: `ClientDisconnectedError` (If the client that sent the goal is gone.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:104 (ControlLoop.run_cycle)`

#### `ControlLoop.publish_commands`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L145-L150`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L145-L150) (6 LOC)

```python
def publish_commands(self) -> None
```

**Explanation:** Send the velocities of the current cycle to the robot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `command_publisher.publish`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:106 (ControlLoop.run_cycle)`

#### `ControlLoop.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/control_loop.py:L152-L159`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/control_loop.py#L152-L159) (8 LOC)

```python
def stop(self) -> None
```

**Explanation:** Bring the robot to a halt and clear the commanded velocities.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.notify_state_change`, `MotionControl.set_velocity_acceleration_jerk_to_zero`, `command_publisher.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:189 (MotionServer.live)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:367 (MotionServer.finish_goal)`
