[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.motion_server`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py) (435 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements `MotionServer`, which owns Giskard's idle loop and complete per-goal lifecycle (`run_idle_cycle`, `execute_goal`, `wait_for_required_world_updates`, `compile_goal`, `finish_goal`). While idle it applies deferred world updates and hardware inputs; on accepting a goal it waits for client world synchronization, parses and compiles the statechart, hands off to `ControlLoop`, stops the robot in `finally`, optionally writes trajectory plots, cleans up nodes, and always returns a serialized outcome/error to the action client.

> **Module docstring:** The server that accepts motion goals over ROS, runs them in the control loop of Giskard
and answers each of them.

## Contents

- **Classes:** [`MotionServer`](#class-motionserver) (14 methods)

## Classes

### Class `MotionServer`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L61-L435`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L61-L435) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 3 test

The goal lifecycle of Giskard.

While idle, the server keeps the world in sync with the outside and waits for a
goal. An accepted goal is parsed, executed by the control loop and always answered,
even if it fails.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `executor` | `StatechartExecutor` | *(required)* | Compiles and ticks the motion statecharts of incoming goals. |
| `action_server` | `ActionServerHandler` | *(required)* | Receives goals and returns their results. |
| `control_loop` | `ControlLoop` | *(required)* | Executes a compiled motion statechart. |
| `client_watchdog` | `ClientWatchdog` | *(required)* | Watches the client of the running goal, so that a motion nobody waits for any more is stopped instead of run to its end. |
| `world_updates` | `IncomingWorldUpdates` | *(required)* | Applies the world updates of other processes that the control loop could not. |
| `outgoing_world_updates` | `OutgoingWorldUpdates` | *(required)* | Tells which changes of this world the running goal published to the other processes. |
| `feedback_publisher` | `ActionFeedbackPublisher` | *(required)* | Reports the state of the motion statechart to the action client. |
| `inputs` | `WorldStateInputs` | *(required)* | Writes the state of the robot into the world while waiting for a goal. |
| `cycle_counter` | `CycleCounter` | *(required)* | Ticked once per idle cycle and, through the control loop, once per control cycle. |
| `debug_expression_publishing` | `DebugExpressionPublishing` | *(required)* | The extension of `executor` that publishes the debug expressions of a goal that asks for them. |
| `trajectory_recording` | `WorldStateTrajectoryRecording` | *(required)* | The extension of `executor` that records the trajectory of a goal that asks for its plot. |
| `plot_directory` | `RunPlotDirectory` | `field(default_factory=lambda: PlotArchive().start_run())` | Where the debug plots of the goals this server runs are written, apart from those of every other server. |
| `idle_frequency` | `float` | `20.0` | Frequency in hertz at which the idle loop runs. |
| `world_update_timeout` | `float` | `30.0` | Seconds a goal waits for the change of the world it was built on. |
| `idle_pacer` | `RealTimePacer` | `field(init=False)` | Paces the idle loop to `idle_frequency`. |
| `_background_thread` | `Thread \| None` | `field(init=False, default=None, repr=False)` | The thread running `live`, if it was started with `start_in_background`. |
| `_stop_requested` | `Event` | `field(init=False, default_factory=Event, repr=False)` | Set by `stop` to make `live` return after its current idle cycle. |

#### `MotionServer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L161-L163`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L161-L163) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Instantiates `self.idle_pacer` as a `RealTimePacer` configured with `target_frequency = self.idle_frequency` to pace idle-loop iterations and world-update polling.

**Implementation Details:**
- Mutates state: `self.idle_pacer`
- Key calls: `RealTimePacer`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MotionServer.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L166-L167`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L166-L167) (2 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** Property exposing `self.executor.context.world`, the authoritative `World` instance owned by the motion server thread.

**Returns:** `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 14, tests: 19)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:222 (MotionServer.run_idle_cycle)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:318 (MotionServer.compile_goal)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:320 (MotionServer.compile_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:336 (RecordingCommandPublisher.publish)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:725 (motion_server)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:860 (TestGoalResult.test_broken_input_aborts_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:877 (TestGoalResult.test_the_reason_of_a_failure_is_reported)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:927 (TestGoalResult.test_a_failure_that_cannot_be_serialized_still_answers_the_client)` (+14 more)

#### `MotionServer.live`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L171-L190`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L171-L190) (20 LOC)

```python
def live(self) -> None
```

**Explanation:** Run the idle loop until ROS shuts down or `stop` is called.

A KeyboardInterrupt is raised when the process is asked to shut down (see
`giskardpy.middleware.ros2.graceful_shutdown.GracefulShutdownSignals`),
whether that happens while idle or while a goal is running. Either way the robot
is stopped before the interrupt is allowed to propagate further.

**Returns:** `None`

**Implementation Details:**
- Key calls: `rclpy.ok`, `self._stop_requested.is_set`, `self.run_idle_cycle`, `self.idle_pacer.sleep`, `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `self.control_loop.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:425 (Giskard.live)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:197 (MotionServer.start_in_background)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1440 (TestRobotIsStoppedOnInterrupt.test_the_robot_is_stopped_when_interrupted_while_idle)`

#### `MotionServer.start_in_background`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L192-L198`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L192-L198) (7 LOC)

```python
def start_in_background(self) -> None
```

**Explanation:** Run `live` on a new background thread.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._background_thread`
- Key calls: `self._background_thread.start`, `Thread`, `self._stop_requested.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:53 (GiskardTester.__post_init__)`

#### `MotionServer.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L200-L215`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L200-L215) (16 LOC)

```python
def stop(self, *, timeout: float=2.0) -> None
```

**Explanation:** Make a background `live` loop return and wait for it to finish.

Does nothing if `start_in_background` was never called.

**Parameters:**
- `timeout`: `float` = `2.0` — Seconds to wait for the loop to notice and exit.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._background_thread`
- Key calls: `self._background_thread.is_alive`, `MotionServerThreadStillRunningError`, `self._background_thread.join`, `self._stop_requested.set`
- Raises: `MotionServerThreadStillRunningError` (If it has not stopped by then.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:103 (GiskardTester.close)`

#### `MotionServer.run_idle_cycle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L217-L230`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L217-L230) (14 LOC)

```python
def run_idle_cycle(self) -> None
```

**Explanation:** Apply everything that happened outside of Giskard and execute a goal if one is
waiting.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.execute_goal`, `self.action_server.accept_goal`, `self.action_server.has_goal`, `self.cycle_counter.tick`, `self.inputs.synchronize_and_announce`, `self.world_updates.apply_all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 66)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:183 (MotionServer.live)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:256 (test_a_child_the_client_chooses_runs_and_the_goal_succeeds)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:275 (test_the_feedback_names_the_nodes_waiting_for_a_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:291 (test_no_child_left_fails_the_node)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:320 (test_a_child_out_of_step_with_the_statechart_aborts_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:347 (test_a_choice_for_another_goal_is_not_taken)` (+61 more)

#### `MotionServer.execute_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L234-L265`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L234-L265) (32 LOC)

```python
def execute_goal(self) -> None
```

**Explanation:** Runs the complete execution pipeline for the currently accepted action goal: clears `executor.statechart`, resets `trajectory_recording` and `outgoing_world_updates`, deserializes the `MotionGoal`, registers the client with `client_watchdog`, waits for `required_position` world updates, compiles the statechart, and runs `control_loop.run()`. Captures any raised exception (suppressing stack traces for `DataclassException` instances with `print_stack_trace=False`) and guarantees `finish_goal(...)` runs in `finally`.

**Contract (Docstring):** Execute the accepted goal and answer the client, whatever happens.

A goal that fails before its statechart compiled reports no states and has no
trajectory to plot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `MotionGoal.from_json`, `json.loads`, `self.client_watchdog.watch`, `self.wait_for_required_world_updates`, `self.compile_goal`, `self.control_loop.run`, `isinstance`, `traceback.print_exc`, `self.finish_goal`, `DebugOutput` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:230 (MotionServer.run_idle_cycle)`

#### `MotionServer.wait_for_required_world_updates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L267-L309`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L267-L309) (43 LOC)

```python
def wait_for_required_world_updates(self, *, required_position: StreamPosition | None) -> None
```

**Explanation:** Polls `world_updates.apply_all()` at `idle_pacer` intervals until Giskard's world has applied `required_position` from the client's world sync stream (returning immediately if `None`). Fails fast with `RequiredWorldUpdateNotAppliedError` if a publisher divergence is detected, `ClientDisconnectedError` if the watchdog reports the client gone, or `RequiredWorldUpdateNotReceivedError` once `world_update_timeout` elapses.

**Contract (Docstring):** Wait until the world contains the change the goal was built on.

The change is the one the client published, so a client that left is never going
to deliver it and waiting out the timeout would only delay the answer.

**Parameters:**
- `required_position`: `StreamPosition | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world_updates.apply_all`, `self.world_updates.has_applied`, `self.world_updates.divergence_from`, `RequiredWorldUpdateNotAppliedError`, `self.client_watchdog.is_client_gone`, `ClientDisconnectedError`, `time.monotonic`, `RequiredWorldUpdateNotReceivedError`, `self.idle_pacer.sleep`
- Raises: `ClientDisconnectedError` (If the client of the goal disconnects while its change is awaited.); `RequiredWorldUpdateNotAppliedError` (If an update of the client could not be applied to the world.); `RequiredWorldUpdateNotReceivedError` (If that change does not arrive within `world_update_timeout`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:252 (MotionServer.execute_goal)`

#### `MotionServer.compile_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L311-L332`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L311-L332) (22 LOC)

```python
def compile_goal(self, *, goal: MotionGoal) -> None
```

**Explanation:** Turn the goal message into a compiled motion statechart.

**Parameters:**
- `goal`: `MotionGoal`

**Returns:** `None`

**Implementation Details:**
- Key calls: `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `self.feedback_publisher.publish_structure`, `self.executor.compile`, `goal.parse_motion_statechart`, `tracker.create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:255 (MotionServer.execute_goal)`

#### `MotionServer.write_trajectory_plot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L334-L353`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L334-L353) (20 LOC)

```python
def write_trajectory_plot(self) -> None
```

**Explanation:** Plot the trajectory the goal recorded into `plot_directory`.

A plot that fails is only reported as a warning, because it is debug output and
does not change what the motion did.

**Returns:** `None`

**Implementation Details:**
- Key calls: `plotter.plot_trajectory`, `background_node.get_node().get_logger().warning`, `background_node.get_node().get_logger`, `background_node.get_node`, `self.plot_directory.goal_plot_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:369 (MotionServer.finish_goal)`

#### `MotionServer.finish_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L355-L375`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L355-L375) (21 LOC)

```python
def finish_goal(self, *, error: Exception | None, debug_output: DebugOutput) -> None
```

**Explanation:** Stop the robot, write the trajectory plot the goal asked for, whatever its
outcome, clean up the motion statechart and answer the client.

The client is answered even if cleaning up fails, so that a failure here cannot
make it wait forever.

**Parameters:**
- `error`: `Exception | None`
- `debug_output`: `DebugOutput`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.client_watchdog.stop_watching`, `self.control_loop.stop`, `self.write_trajectory_plot`, `self.executor.statechart.cleanup_nodes`, `self.feedback_publisher.publish`, `self.create_result`, `self.action_server.send_result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:265 (MotionServer.execute_goal)`

#### `MotionServer.create_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L377-L403`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L377-L403) (27 LOC)

```python
def create_result(self, *, error: Exception | None) -> JsonAction.Result
```

**Explanation:** Maps `error` to the action server outcome (`ExecutionCanceledException` -> canceled, `None` -> succeeded, any other exception -> aborted), collects final statechart node states via `create_states()`, embeds `serialize_error(error=error)` under `"error"` when present, and returns the serialized `JsonAction.Result`.

**Contract (Docstring):** Mark the goal as canceled, aborted or succeeded and describe its final state.

A failed goal also reports the error itself, because the ROS action status alone
cannot tell a client whether sending the goal again would help. The error is
serialized so that the client can rebuild and raise the very same exception, see
`serialize_error`.

**Parameters:**
- `error`: `Exception | None`

**Returns:** `JsonAction.Result`

**Implementation Details:**
- Key calls: `json.dumps`, `JsonAction.Result`, `self.serialize_error`, `self.create_states`, `self.action_server.set_canceled`, `background_node.get_node().get_logger().warning`, `background_node.get_node().get_logger`, `background_node.get_node`, `self.action_server.set_succeeded`, `background_node.get_node().get_logger().info` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:374 (MotionServer.finish_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:897 (TestGoalResult.test_the_fields_of_a_failure_survive_the_round_trip)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:915 (TestGoalResult.test_a_failure_that_cannot_be_serialized_is_reported_by_its_message)`

#### `MotionServer.serialize_error`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L405-L425`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L405-L425) (21 LOC)

```python
def serialize_error(self, *, error: Exception) -> dict[str, Any]
```

**Explanation:** Serialize the error a goal failed with, so that the client can rebuild it.

An error that cannot be serialized, for instance because it holds expressions of
the motion statechart, is reported as `UnserializableGoalError` carrying
its message, so that the client is answered either way.

**Parameters:**
- `error`: `Exception`

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Key calls: `to_json`, `background_node.get_node().get_logger().error`, `background_node.get_node().get_logger`, `background_node.get_node`, `type`, `UnserializableGoalError`, `get_full_class_name`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:400 (MotionServer.create_result)`

#### `MotionServer.create_states`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/motion_server.py:L427-L435`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/motion_server.py#L427-L435) (9 LOC)

```python
def create_states(self) -> dict[str, Any]
```

**Explanation:** Collect the final life cycle and observation state of the motion statechart.

A goal whose statechart could not be compiled has no states to report.

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Key calls: `self.feedback_publisher.create_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:398 (MotionServer.create_result)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:436 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:805 (_run_reporting_the_waiting_nodes)`
