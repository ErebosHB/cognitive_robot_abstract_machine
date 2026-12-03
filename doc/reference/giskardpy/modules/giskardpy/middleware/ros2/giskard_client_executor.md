[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.giskard_client_executor`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py) (466 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 19 total functions/methods (17 active, 1 test-only, 1 unreferenced)

## Overview

Implements `GiskardClientExecutor` and `GiskardClientExecutorNode`, `cramph.executor.Executor` subclasses that remotely execute motion statecharts on a running Giskard ROS 2 server over `JsonAction`. Actively invoked cross-package by `coraplex` (`RealRobotPlanExecutor`) and `experiments` (`BenchmarkRobot`, `ScenarioRunner`), it synchronizes the shared world via `join_shared_world`/`ClientWorldUpdates`, optionally publishes client liveness heartbeats, streams statechart feedback and dynamic `ChildChoiceClient` responses, and re-raises deserialized server abort exceptions.

> **Module docstring:** Executors that run a statechart on a remote Giskard over ROS.

## Contents

- **Classes:** [`GiskardClientExecutor`](#class-giskardclientexecutor) (16 methods), [`GiskardClientExecutorNode`](#class-giskardclientexecutornode) (2 methods)

## Classes

### Class `GiskardClientExecutor`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L52-L364`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L52-L364) | **Bases:** `Executor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 13 test

Executes a statechart by sending it to Giskard over ROS and waiting until it ended
there.

The statechart is built in `context`, whose world is kept in step with the
world of Giskard. The nodes of the statechart that choose their child are answered
with the `cramph.composites.ChildChooserAccess` of `context`, if it
has one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `StatechartContext \| None` | `field(default=None, kw_only=True)` | The context the statecharts sent to Giskard are built in.  When not given, it is built over `world` with what `giskardpy.motion_control.MotionControl` adds to a context, which the motion nodes need to expand. |
| `node_handle` | `Node` | *(required)* |  |
| `giskard_node_name` | `str` | `'giskard'` |  |
| `_goal_handle` | `ClientGoalHandle \| None` | `None` |  |
| `_goal_result` | `JsonAction_Result \| None` | `None` |  |
| `_result_future` | `Future \| None` | `None` |  |
| `world` | `World` | `None` |  |
| `_client` | `GiskardActionClient` | `None` |  |
| `world_updates` | `ClientWorldUpdates` | `field(init=False, default=None)` | Keeps this world in step with the world Giskard controls around a goal. |
| `node_states_receiver` | `NodeStatesReceiver` | `field(default_factory=NodeStatesReceiver, init=False, repr=False)` | Takes over the node states Giskard reports in its feedback and its results. |
| `announces_presence` | `bool` | `field(default=False, kw_only=True)` | Whether this client announces itself to Giskard from the start, see `announce_presence`. |
| `heartbeat_publisher` | `ClientHeartbeatPublisher \| None` | `field(init=False, default=None)` | Announces to Giskard that this client is still waiting for its goal, or `None` while this client does not announce itself. |

#### `GiskardClientExecutor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L111-L139`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L111-L139) (29 LOC)

```python
def __post_init__(self)
```

**Explanation:** Resolves `self.world` from `self.context` or fetches it from Giskard via `join_shared_world(self.node_handle, timeout_seconds=300)` when omitted, builds a default `StatechartContext` extended by `MotionControl().extend_context(...)` if needed, attaches `ClientWorldUpdates`, optionally starts `announce_presence()`, creates the `GiskardActionClient` for `<giskard_node_name>/command`, and sleeps 0.3 seconds for discovery stabilization.

**Contract (Docstring):** Take the world of `context`, or else join the world Giskard serves, and
connect to the command action of Giskard.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._client`, `self.context`, `self.world`, `self.world_updates`
- Key calls: `sleep`, `GiskardActionClient`, `self.announce_presence`, `ClientWorldUpdates`, `WorldSynchronizer.of_world`, `StatechartContext`, `MotionControl().extend_context`, `MotionControl`, `self.node_handle.get_logger().info`, `self.node_handle.get_logger` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.__post_init__`
- Overridden by: `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutorNode.__post_init__`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:455 (GiskardClientExecutorNode.__post_init__)`

#### `GiskardClientExecutor.default_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L141-L142`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L141-L142) (2 LOC)

```python
def default_context_extensions(self) -> list[ContextExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ContextExtension]` — The context extensions `context` holds unless one of the same type was supplied.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.default_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.default_context_extensions`

#### `GiskardClientExecutor.default_executor_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L144-L145`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L144-L145) (2 LOC)

```python
def default_executor_extensions(self) -> list[ExecutorExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ExecutorExtension]` — The executor extensions appended to `extensions` unless one of the same type was supplied.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.Executor.default_executor_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.Executor.default_executor_extensions`

#### `GiskardClientExecutor.client`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L148-L152`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L148-L152) (5 LOC)

```python
@property
def client(self) -> Sender
```

**Explanation:** Who this client is, as it names itself in its goals and its heartbeats.

**Returns:** `Sender` — Returns `self.world_updates.world_synchronizer.origin.sender`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:169 (GiskardClientExecutor.announce_presence)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:319 (GiskardClientExecutor._create_goal_message)`

#### `GiskardClientExecutor.announce_presence`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L154-L171`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L154-L171) (18 LOC)

```python
def announce_presence(self) -> None
```

**Explanation:** Start announcing to Giskard that this client is still there.

Giskard only watches clients that announce themselves. It stops the goal of one
whose announcements stop arriving, so that a robot does not finish a motion
nobody is waiting for any more. This is off unless asked for, because a client
on a machine too busy to announce itself in time looks just like one that died.

Does nothing if this client already announces itself.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.heartbeat_publisher`
- Key calls: `ClientHeartbeatPublisher`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:132 (GiskardClientExecutor.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:238 (TestAnnouncingPresence.test_a_client_can_start_announcing_itself_later)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:253 (TestAnnouncingPresence.test_announcing_twice_keeps_the_first_heartbeat)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:483 (TestActionServerEvents.test_a_goal_whose_client_stops_announcing_itself_is_aborted)`

#### `GiskardClientExecutor.robot_name`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L174-L175`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L174-L175) (2 LOC)

```python
@property
def robot_name(self) -> PrefixedName
```

**Explanation:** Property returning `self.robot.name`, the `PrefixedName` of the first `AbstractRobot` semantic annotation in the client's synchronized world.

**Returns:** `PrefixedName`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GiskardClientExecutor.robot`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L178-L179`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L178-L179) (2 LOC)

```python
@property
def robot(self) -> AbstractRobot
```

**Explanation:** Property returning the primary `AbstractRobot` semantic annotation from `self.world`. Actively accessed across packages by `experiments` scenarios (`CollisionAvoidanceScenario`, `LongSequenceScenario`) when building robot-specific motion statecharts.

**Returns:** `AbstractRobot`

**Implementation Details:**
- Key calls: `self.world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 2, tests: 0)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:428 (CollisionAvoidanceScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:434 (CollisionAvoidanceScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:607 (LongSequenceScenario.build_motion_statechart)`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:175 (GiskardClientExecutor.robot_name)`

#### `GiskardClientExecutor.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L181-L187`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L181-L187) (7 LOC)

```python
def compile(self, *, statechart: Statechart) -> None
```

**Explanation:** Delegates to `Executor.compile(statechart=statechart)` to build and validate the statechart in `self.context`, then invokes `self._notify_compiled()` so attached executor extensions observe compilation. Called cross-package by `coraplex` (`RealRobotPlanExecutor._run`) and `experiments` (`BenchmarkRobot`, `ScenarioRunner`) immediately prior to `execute()`.

**Contract (Docstring):** Does what `Executor.compile` does, then tells every extension that the
statechart is compiled.

**Parameters:**
- `statechart`: `Statechart` — The statechart to execute.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._notify_compiled`, `super().compile`, `super`
- Raises: `StatechartOfDifferentContextError` (If `statechart` was not built in `context`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 2, dynamic: 0, tests: 2)
- Overrides: `cramph.executor.Executor.compile`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:671 (RealRobotPlanExecutor._run)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:269 (BenchmarkRobot.teleport_to_configuration)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:792 (ScenarioRunner._execute)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:797 (ScenarioRunner._execute)`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:287 (InteractiveMarkerNode.process_feedback)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:46 (main)`
- Test references: `test/giskardpy_test/conftest.py:240 (giskard_factory._create_giskard)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:81 (executor_with_a_statechart)`

#### `GiskardClientExecutor.execute_async`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L189-L200`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L189-L200) (12 LOC)

```python
def execute_async(self, *, debug_output: DebugOutput=DebugOutput()) -> Future
```

**Explanation:** Sends the compiled statechart to Giskard without waiting for it to end, see
`get_result`.

**Parameters:**
- `debug_output`: `DebugOutput` = `DebugOutput()` — what Giskard produces to debug this goal

**Returns:** `Future` — future that completes once Giskard accepted or rejected the goal

**Implementation Details:**
- Key calls: `self._client.send_goal_async`, `self._create_goal_message`, `self.statechart.sanity_check`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:288 (InteractiveMarkerNode.process_feedback)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:405 (TestActionServerEvents.test_cancel_with_new_goal)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:426 (TestActionServerEvents.test_cancel_with_new_goal)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:449 (TestActionServerEvents.test_interrupt)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:484 (TestActionServerEvents.test_a_goal_whose_client_stops_announcing_itself_is_aborted)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:524 (TestActionServerEvents.test_world_model_modification_terminates_the_motion)`

#### `GiskardClientExecutor.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L202-L237`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L202-L237) (36 LOC)

```python
def execute(self, *, debug_output: DebugOutput=DebugOutput()) -> None
```

**Explanation:** Validates the compiled statechart via `sanity_check()`, packages it into a `JsonAction.Goal` with `required_position` and `debug_output`, and dispatches it via `_client.send_goal` (or `_send_action_goal_choosing_children` when `ChildChooserAccess` is present in `self.context`), mirroring feedback node states into `self.statechart`. Always calls `_take_over_result` to synchronize final states or re-raise server exceptions, and invokes `self.finish_run()` in `finally`; primary cross-package execution entry point for `coraplex` and `experiments`.

**Contract (Docstring):** Sends the compiled statechart to Giskard, keeps its states in step with the ones
Giskard reports while it runs, waits until it ended there, takes over its final
states and tells every extension that the run stopped.

A goal that fails raises the exception that made Giskard abort it, for example
`WorldModelModifiedDuringMotionError` when another process modified the
world model while the motion was running.

**Parameters:**
- `debug_output`: `DebugOutput` = `DebugOutput()` — what Giskard produces to debug this goal

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._client.send_goal`, `self.node_states_receiver.take_over_node_states`, `json.loads`, `self._send_action_goal_choosing_children`, `self._take_over_result`, `self.finish_run`, `self._create_goal_message`, `self.context.get_extension`, `self.statechart.sanity_check`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 0, tests: 4)
- Overrides: `cramph.executor.Executor.execute`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:672 (RealRobotPlanExecutor._run)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:270 (BenchmarkRobot.teleport_to_configuration)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:793 (ScenarioRunner._execute)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:798 (ScenarioRunner._execute)`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:47 (main)`
- Test references: `test/giskardpy_test/conftest.py:241 (giskard_factory._create_giskard)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:107 (test_an_extension_is_told_that_an_aborted_goal_stopped)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:137 (test_executing_sends_what_giskard_produces_to_debug_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:156 (test_executing_asks_for_no_debug_output_unless_told_to)`

#### `GiskardClientExecutor._send_action_goal_choosing_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L239-L277`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L239-L277) (39 LOC)

```python
def _send_action_goal_choosing_children(self, *, child_chooser_access: ChildChooserAccess, goal_message: JsonAction.Goal) -> JsonAction_Result
```

**Explanation:** Sets up a `ChildChoiceClient` and a transient ROS 2 publisher on `<giskard_node_name>/child_choices`, then sends `goal_message` with a feedback callback that updates local node states via `node_states_receiver` and publishes every `ChildChoiceMessage` generated by `client.answer(feedback=feedback)`. Destroys the temporary publisher in a `finally` block once the action terminates.

**Contract (Docstring):** Send the goal, take over the node states Giskard reports, and answer every node
Giskard reports as waiting for a child.

> **Note:** The states are followed and the children are chosen in the thread that
    receives the feedback.

**Parameters:**
- `child_chooser_access`: `ChildChooserAccess` — holds the chooser of the children
- `goal_message`: `JsonAction.Goal` — the goal to send

**Returns:** `JsonAction_Result` — result of the finished goal

**Implementation Details:**
- Key calls: `self._client.send_goal`, `self.node_handle.destroy_publisher`, `self.node_handle.create_publisher`, `child_choices_topic`, `ChildChoiceClient`, `self.world_updates.required_position`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:231 (GiskardClientExecutor.execute)`

##### `GiskardClientExecutor._send_action_goal_choosing_children.<locals>.answer`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L263-L272`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L263-L272) (10 LOC)

```python
def answer(feedback_message: JsonAction_FeedbackMessage) -> None
```

**Explanation:** Processes the node states feedback from the action server and applies it to the statechart

**Parameters:**
- `feedback_message`: `JsonAction_FeedbackMessage`

**Returns:** `None`

**Implementation Details:**
- Key calls: `client.answer`, `publisher.publish`, `String`, `json.dumps`, `choice.to_json`, `self.node_states_receiver.take_over_node_states`, `json.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_send_action_goal_choosing_children` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GiskardClientExecutor._take_over_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L279-L306`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L279-L306) (28 LOC)

```python
def _take_over_result(self, *, result: JsonAction_Result) -> None
```

**Explanation:** Parses the JSON payload from `result.result.result`. On `GoalStatus.STATUS_ABORTED`, applies any reported final node states and raises the reconstructed exception from `_client.create_abort_exception` (passing `WorldEntityWithIDKwargsTracker` kwargs so world references deserialize cleanly); on success, blocks in `world_updates.wait_for_the_changes_of_a_goal`, applies final node states, and verifies `self.statechart.is_ended()` (raising `StatechartNotEndedByResultError` otherwise).

**Contract (Docstring):** Copy the final states of a finished goal into the compiled statechart.

An aborted goal whose statechart never compiled reports no states.

**Parameters:**
- `result`: `JsonAction_Result` — result of a goal that succeeded or was aborted

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.statechart.is_ended`, `StatechartNotEndedByResultError`, `self.node_states_receiver.take_over_node_states`, `self.world_updates.wait_for_the_changes_of_a_goal`, `self._client.create_abort_exception`, `WorldEntityWithIDKwargsTracker.from_world(self.world).create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`, `json.loads`
- Raises: `Exception` (The exception that made Giskard abort the goal, see `GiskardActionClient.create_abort_exception`.); `StatechartNotEndedByResultError` (If a goal that succeeded leaves the statechart not ended.); `self._client.create_abort_exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:235 (GiskardClientExecutor.execute)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:349 (GiskardClientExecutor.get_result)`

#### `GiskardClientExecutor._create_goal_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L308-L324`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L308-L324) (17 LOC)

```python
def _create_goal_message(self, *, debug_output: DebugOutput) -> JsonAction.Goal
```

**Explanation:** Wrap the compiled statechart into a goal that names the change of this world it
was built on.

**Parameters:**
- `debug_output`: `DebugOutput` — what Giskard produces to debug the goal

**Returns:** `JsonAction.Goal` — action goal message holding the serialized motion goal

**Implementation Details:**
- Key calls: `json.dumps`, `goal.to_json`, `MotionGoal.from_motion_statechart`, `self.world_updates.required_position`, `JsonAction.Goal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:199 (GiskardClientExecutor.execute_async)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:218 (GiskardClientExecutor.execute)`

#### `GiskardClientExecutor.cancel_goal_async`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L326-L336`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L326-L336) (11 LOC)

```python
def cancel_goal_async(self) -> Future
```

**Explanation:** Stops the goal that was last sent to Giskard.

**Returns:** `Future` — future that completes once the cancel request was answered

**Implementation Details:**
- Key calls: `self._client._goal_handle.cancel_goal_async`, `NoActiveGoalToCancelError`
- Raises: `NoActiveGoalToCancelError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:189 (GiskardActionClient._receive_feedback)`, `giskardpy/src/giskardpy/middleware/ros2/action_client.py:306 (GiskardActionClient._receive_goal_response)`, `giskardpy/src/giskardpy/middleware/ros2/action_client.py:313 (GiskardActionClient._receive_goal_response)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:96 (SentGoal.cancel)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:113 (SentGoal.receive_goal_response)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:453 (TestActionServerEvents.test_interrupt)`

#### `GiskardClientExecutor.get_result`

- **Kind:** `async_method` | **Usage:** 🟡 Test-Only | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L338-L351`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L338-L351) (14 LOC)

```python
async def get_result(self)
```

**Explanation:** Wait for the goal sent with `execute_async`, sync its final states and
tell every extension that the run stopped.

A goal that fails raises the exception that made Giskard abort it, for example
`WorldModelModifiedDuringMotionError` when another process modified the
world model while the motion was running.

**Implementation Details:**
- Key calls: `self._client.get_result`, `self._take_over_result`, `self.finish_run`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:429 (TestActionServerEvents.test_cancel_with_new_goal)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:456 (TestActionServerEvents.test_interrupt)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:495 (TestActionServerEvents.test_a_goal_whose_client_stops_announcing_itself_is_aborted)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:539 (TestActionServerEvents.test_world_model_modification_terminates_the_motion)`

#### `GiskardClientExecutor.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L353-L364`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L353-L364) (12 LOC)

```python
def close(self) -> None
```

**Explanation:** Closes the underlying `GiskardActionClient` and stops `self.heartbeat_publisher` if active, without touching the caller-owned `node_handle`. Called cross-package by `coraplex` (`RealRobotPlanExecutor.close`) during executor teardown.

**Contract (Docstring):** Withdraw the action client from the ROS graph and stop announcing this client's
heartbeat to Giskard, if it announces one.

Does not touch `node_handle`: it was given to this executor by its caller,
who owns its lifecycle.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.heartbeat_publisher.stop`, `self._client.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 6)
- Overridden by: `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutorNode.close`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:679 (RealRobotPlanExecutor.close)`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:464 (GiskardClientExecutorNode.close)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:83 (executor_with_a_statechart)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:179 (TestGiskardClientExecutorClose.test_close_stops_the_heartbeat)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:212 (TestAnnouncingPresence.test_a_client_that_never_announced_itself_can_be_closed)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:227 (TestAnnouncingPresence.test_a_client_asked_to_on_construction_announces_itself)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:241 (TestAnnouncingPresence.test_a_client_can_start_announcing_itself_later)` (+1 more)

### Class `GiskardClientExecutorNode`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L368-L466`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L368-L466) | **Bases:** `GiskardClientExecutor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

A `GiskardClientExecutor` that creates and owns its own ros node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_name` | `str` | `'giskard_client'` | The name of the ros node this executor creates. |
| `giskard_node_name` | `str` | `'giskard'` | The name of the ros node of the Giskard this executor talks to. |
| `ros_context` | `Context \| None` | `field(kw_only=True, default=None)` | The ros context the node is created in, or None for the default context. |
| `cli_args` | `list[str] \| None` | `field(kw_only=True, default=None)` | Command line arguments of the node. |
| `namespace` | `str \| None` | `field(kw_only=True, default=None)` | The namespace of the node. |
| `use_global_arguments` | `bool` | `field(kw_only=True, default=True)` | Whether the node uses the global command line arguments. |
| `enable_rosout` | `bool` | `field(kw_only=True, default=True)` | Whether the node logs to rosout. |
| `start_parameter_services` | `bool` | `field(kw_only=True, default=True)` | Whether the node offers its parameter services. |
| `parameter_overrides` | `list[Parameter] \| None` | `field(kw_only=True, default=None)` | Parameters that override the declared defaults of the node. |
| `allow_undeclared_parameters` | `bool` | `field(kw_only=True, default=False)` | Whether the node accepts parameters it did not declare. |
| `automatically_declare_parameters_from_overrides` | `bool` | `field(kw_only=True, default=False)` | Whether the node declares every parameter of `parameter_overrides`. |
| `enable_logger_service` | `bool` | `field(kw_only=True, default=False)` | Whether the node offers the services to get and set its logger levels. |
| `node_handle` | `Node` | `field(init=False)` | The ros node this executor created. |

#### `GiskardClientExecutorNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L440-L455`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L440-L455) (16 LOC)

```python
def __post_init__(self)
```

**Explanation (Inherited from `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.__post_init__`):** Take the world of `context`, or else join the world Giskard serves, and
connect to the command action of Giskard.

Runs post-initialization validation and derived-state setup after dataclass construction.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.node_handle`
- Key calls: `super().__post_init__`, `super`, `background_node.executor.add_node`, `Node`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.__post_init__, cramph.executor.Executor.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.__post_init__`, `cramph.executor.Executor.__post_init__`

#### `GiskardClientExecutorNode.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:L457-L466`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py#L457-L466) (10 LOC)

```python
def close(self) -> None
```

**Explanation:** Stop the heartbeat and destroy the node this executor created for itself.

Removes the node from Giskard's shared executor before destroying it, since a
destroyed node left registered there would break the next spin.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.node_handle.destroy_node`, `background_node.executor.remove_node`, `super().close`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `giskardpy.middleware.ros2.giskard_client_executor.GiskardClientExecutor.close`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:105 (GiskardTester.close)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_client_executor.py:275 (TestGiskardClientExecutorNodeClose.test_close_removes_the_node_from_the_shared_executor)`
