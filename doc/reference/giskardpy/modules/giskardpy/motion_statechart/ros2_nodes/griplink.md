[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.ros2_nodes.griplink`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py) (495 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 9 classes, 0 top-level functions, 16 total functions/methods (15 active, 0 test-only, 1 unreferenced)

## Overview

Implements Griplink gripper ROS 2 action integration (`GriplinkStatus`, message dataclasses, `GriplinkActionServerTask`, `GriplinkPresetActionServerTask`, `GriplinkFlexActionServerTask`) implementing `MovesGripperToConfiguration` to dispatch `Grip`/`Release`/`Flexgrip`/`Flexrelease` actions with unit conversions (µm, mN) and parameter range validation.

> **Module docstring:** Motion statechart tasks that drive a Griplink gripper through its ROS 2 action server,
with the action's goal, feedback and result messages.

## Contents

- **Classes:** [`GriplinkStatus`](#class-griplinkstatus) (0 methods), [`GriplinkGoal`](#class-griplinkgoal) (0 methods), [`GriplinkResult`](#class-griplinkresult) (0 methods), [`GriplinkFeedback`](#class-griplinkfeedback) (0 methods), [`GriplinkResultResponse`](#class-griplinkresultresponse) (0 methods), [`GriplinkAction`](#class-griplinkaction) (0 methods), [`GriplinkActionServerTask`](#class-griplinkactionservertask) (6 methods), [`GriplinkPresetActionServerTask`](#class-griplinkpresetactionservertask) (3 methods), [`GriplinkFlexActionServerTask`](#class-griplinkflexactionservertask) (7 methods)

## Classes

### Class `GriplinkStatus`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L45-L77`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L45-L77) | **Bases:** `IntEnum` | **Class references:** 2 prod, 7 test

The status values a griplink action server reports in its result.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L84-L92`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L84-L92) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A griplink action goal; every griplink action addresses one port of the controller.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `port` | `int` | *(required)* | The port of the controller the goal addresses. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkResult`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L96-L115`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L96-L115) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The result every griplink action reports: a status code, a human-readable message
and the controller's device state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `status` | `int` | *(required)* | The status code the action ended with, a `GriplinkStatus` value. |
| `message` | `str` | *(required)* | Human-readable description of the status. |
| `device_state` | `int` | *(required)* | The state of the controller's device. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkFeedback`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L119-L127`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L119-L127) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The feedback every griplink action streams: the controller's device state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `device_state` | `int` | *(required)* | The state of the controller's device. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkResultResponse`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L131-L145`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L131-L145) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The response the action client resolves a result future with, wrapping the
`GriplinkResult` the server reported and the goal state it reached.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `status` | `int` | *(required)* | The goal state the action reached. |
| `result` | `GriplinkResult` | *(required)* | The result the server reported. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkAction`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L149-L168`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L149-L168) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A griplink action, carrying the goal, result and feedback message classes the action
client sends and receives.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `Goal` | `type[GriplinkGoal]` | *(required)* | The goal message class of the action. |
| `Result` | `type[GriplinkResult]` | *(required)* | The result message class of the action. |
| `Feedback` | `type[GriplinkFeedback]` | *(required)* | The feedback message class of the action. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkActionServerTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L175-L288`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L175-L288) | **Bases:** `ActionServerTask[GriplinkAction, GriplinkGoal, GriplinkResultResponse, GriplinkFeedback]`, `MovesGripperToConfiguration`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 11 test

Base class for tasks calling a griplink action server.

Observes the gripper status the server reports in its result; subclasses build the
goal for their griplink actions.

#### `GriplinkActionServerTask.action_types`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L193-L202`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L193-L202) (10 LOC)

```python
@classproperty
def action_types(cls) -> Mapping[GriplinkCommand, type]
```

**Explanation:** The ROS action each griplink command is executed as.

**Returns:** `Mapping[GriplinkCommand, type]` — Returns `{GriplinkCommand.GRIP: Grip, GriplinkCommand.RELEASE: Release, GriplinkCommand.FLEXGRIP: Flexgrip, GriplinkCommand.FLEXRELEASE: Flexrelease}`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:312 (GriplinkPresetActionServerTask.from_configuration)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:380 (GriplinkFlexActionServerTask.from_configuration)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:139 (test_every_griplink_command_is_executed_as_the_ros_action_of_its_name)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:160 (test_a_preset_configuration_is_reached_through_the_endpoint_of_its_state)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:191 (test_a_flex_configuration_is_reached_with_its_hardware_parameters)`

#### `GriplinkActionServerTask.commanded_actions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L206-L209`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L206-L209) (4 LOC)

```python
@classproperty
@abstractmethod
def commanded_actions(cls) -> frozenset[GriplinkCommand]
```

**Explanation:** The griplink commands this task builds goals for.

**Returns:** `frozenset[GriplinkCommand]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkPresetActionServerTask.commanded_actions`, `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkFlexActionServerTask.commanded_actions`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:267 (GriplinkActionServerTask.endpoint_serving)`

#### `GriplinkActionServerTask.create_gripper_goal`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L212-L242`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L212-L242) (31 LOC)

```python
@classmethod
def create_gripper_goal(cls, *, configuration: GripperConfiguration, finger_stall_minimum_time: float | None=None, tolerate_finger_stall: bool=False) -> StatechartNode
```

**Explanation:** Dispatches a `GripperConfiguration` to the matching Griplink action node: `GriplinkPresetConfiguration` constructs a `GriplinkPresetActionServerTask`, `GriplinkFlexConfiguration` constructs a `GriplinkFlexActionServerTask`, and any non-Griplink configuration falls back to `MoveFingers.create_gripper_goal`.

**Contract (Docstring):** Differs from `MovesGripperToConfiguration.create_gripper_goal` in driving a
griplink gripper through the griplink action server serving the state of
`configuration`; any other configuration is reached as
`MoveFingers.create_gripper_goal` reaches it, which alone reads
`finger_stall_minimum_time` and `tolerate_finger_stall`.

**Parameters:**
- `configuration`: `GripperConfiguration` — The configuration to bring the gripper of its end effector into.
- `finger_stall_minimum_time`: `float | None` = `None` — See `giskardpy.motion_statechart.mixins.HasFingerStallMinimumTimeParameter.finger_stall_minimum_time`.
- `tolerate_finger_stall`: `bool` = `False` — See `giskardpy.motion_statechart.mixins.HasTolerateFingerStallParameter.tolerate_finger_stall`.

**Returns:** `StatechartNode` — A new node bringing the gripper into `configuration`.

**Implementation Details:**
- Key calls: `MoveFingers.create_gripper_goal`, `GriplinkPresetActionServerTask.from_configuration`, `GriplinkFlexActionServerTask.from_configuration`
- Raises: `NoGriplinkEndpoint` (If the gripper declares no endpoint for the state of a griplink configuration that executes it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 4)
- Overrides: `giskardpy.motion_statechart.tasks.gripper.MovesGripperToConfiguration.create_gripper_goal`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/container.py:145 (MovesContainerByItsHandle.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:103 (ReachAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:255 (GraspingAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:113 (PlaceAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:73 (SetGripperAction.create_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:155 (test_a_preset_configuration_is_reached_through_the_endpoint_of_its_state)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:179 (test_a_flex_configuration_is_reached_with_its_hardware_parameters)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:206 (test_a_configuration_of_no_griplink_kind_is_reached_with_a_finger_goal)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:222 (test_a_state_served_by_an_action_of_the_other_kind_has_no_endpoint)`

#### `GriplinkActionServerTask.from_configuration`

- **Kind:** `abstract_classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L246-L253`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L246-L253) (8 LOC)

```python
@classmethod
@abstractmethod
def from_configuration(cls, *, configuration: GriplinkGripperConfiguration) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `configuration`: `GriplinkGripperConfiguration` — The configuration to bring the gripper into.

**Returns:** `Self` — A new task bringing the gripper into `configuration` through the endpoint serving its state.

**Implementation Details:**
- Raises: `NoGriplinkEndpoint` (If the gripper declares no endpoint for that state that executes one of `commanded_actions`.)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkPresetActionServerTask.from_configuration`, `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkFlexActionServerTask.from_configuration`

#### `GriplinkActionServerTask.endpoint_serving`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L256-L271`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L256-L271) (16 LOC)

```python
@classmethod
def endpoint_serving(cls, *, configuration: GriplinkGripperConfiguration) -> GriplinkEndpoint
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `configuration`: `GriplinkGripperConfiguration` — The configuration to bring the gripper into.

**Returns:** `GriplinkEndpoint` — The endpoint the gripper of `configuration` declares for its state.

**Implementation Details:**
- Key calls: `NoGriplinkEndpoint`, `configuration.end_effector.griplink_endpoint`
- Raises: `NoGriplinkEndpoint` (If the gripper declares none, or one executing an action other than `commanded_actions`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:309 (GriplinkPresetActionServerTask.from_configuration)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:377 (GriplinkFlexActionServerTask.from_configuration)`

#### `GriplinkActionServerTask.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L273-L288`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L273-L288) (16 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation:** Observes the gripper status the server reports once its result arrived.

**Returns:** `ObservationStateValue` — `TRUE` when the server reported success, `FALSE` otherwise, and `UNKNOWN` while no result has arrived yet.

**Implementation Details:**
- Key calls: `logger.info`, `GriplinkStatus`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.on_tick`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:253 (test_task_observes_whether_the_server_reports_success)`

### Class `GriplinkPresetActionServerTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L292-L332`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L292-L332) | **Bases:** `GriplinkActionServerTask` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 10 test

Node for calling the griplink action server of a griplink gripper to execute a
stored grip preset (`Grip`) or open the gripper (`Release`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grip_preset` | `GriplinkGripPreset` | `GriplinkGripPreset.PRESET_0` | Grip preset the server executes. |

#### `GriplinkPresetActionServerTask.commanded_actions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L304-L305`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L304-L305) (2 LOC)

```python
@classproperty
def commanded_actions(cls) -> frozenset[GriplinkCommand]
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.commanded_actions`):** The griplink commands this task builds goals for.

Class-level property returning `frozenset((GriplinkCommand.GRIP, GriplinkCommand.RELEASE))`.

**Returns:** `frozenset[GriplinkCommand]` — Returns `frozenset((GriplinkCommand.GRIP, GriplinkCommand.RELEASE))`.

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.commanded_actions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.commanded_actions`

#### `GriplinkPresetActionServerTask.from_configuration`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L308-L314`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L308-L314) (7 LOC)

```python
@classmethod
def from_configuration(cls, *, configuration: GriplinkPresetConfiguration) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `configuration`: `GriplinkPresetConfiguration` — The configuration to bring the gripper into.

**Returns:** `Self` — A new task bringing the gripper into `configuration` through the endpoint serving its state.

**Implementation Details:**
- Key calls: `cls`, `cls.endpoint_serving`
- Raises: `NoGriplinkEndpoint` (If the gripper declares no endpoint for that state that executes one of `commanded_actions`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.from_configuration`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:231 (GriplinkActionServerTask.create_gripper_goal)`

#### `GriplinkPresetActionServerTask.build_action_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L316-L332`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L316-L332) (17 LOC)

```python
def build_action_goal(self) -> None
```

**Explanation:** Builds the `Grip` or `Release` goal selecting the configured preset.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_goal`
- Key calls: `goal_type`, `UnknownGriplinkActionError`
- Raises: `UnknownGriplinkActionError` (If the task was built for neither `Grip` nor `Release`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`

### Class `GriplinkFlexActionServerTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L336-L495`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L336-L495) | **Bases:** `GriplinkActionServerTask` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 8 test

Node for calling the griplink action server of a griplink gripper to flex grip to a
commanded opening width (`Flexgrip`) or flex release from it (`Flexrelease`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grip_position` | `float \| None` | `None` | Opening width of the gripper in m [-0.005..0.12].  Converted to µm when building the goal message. |
| `grip_force` | `float \| None` | `None` | Force the gripper applies to the object in N [30..300], rounded to one decimal.  Converted to mN when building the Flexgrip goal message; `Flexrelease` has no force goal. |
| `grip_velocity` | `float \| None` | `None` | Motion velocity of the gripper in m/s [0.005..0.35].  Converted to µm/s when building the goal message. |
| `grip_acceleration` | `float \| None` | `None` | Motion acceleration of the gripper in m/s² [0.1..4].  Converted to µm/s² when building the goal message. |

#### `GriplinkFlexActionServerTask.commanded_actions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L372-L373`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L372-L373) (2 LOC)

```python
@classproperty
def commanded_actions(cls) -> frozenset[GriplinkCommand]
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.commanded_actions`):** The griplink commands this task builds goals for.

Class-level property returning `frozenset((GriplinkCommand.FLEXGRIP, GriplinkCommand.FLEXRELEASE))`.

**Returns:** `frozenset[GriplinkCommand]` — Returns `frozenset((GriplinkCommand.FLEXGRIP, GriplinkCommand.FLEXRELEASE))`.

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.commanded_actions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.commanded_actions`

#### `GriplinkFlexActionServerTask.from_configuration`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L376-L385`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L376-L385) (10 LOC)

```python
@classmethod
def from_configuration(cls, *, configuration: GriplinkFlexConfiguration) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `configuration`: `GriplinkFlexConfiguration` — The configuration to bring the gripper into.

**Returns:** `Self` — A new task bringing the gripper into `configuration` through the endpoint serving its state.

**Implementation Details:**
- Key calls: `cls`, `cls.endpoint_serving`
- Raises: `NoGriplinkEndpoint` (If the gripper declares no endpoint for that state that executes one of `commanded_actions`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.from_configuration`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:235 (GriplinkActionServerTask.create_gripper_goal)`

#### `GriplinkFlexActionServerTask.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L387-L434`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L387-L434) (48 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validates `message_type` is `Flexgrip` or `Flexrelease` (raising `UnknownGriplinkActionError` otherwise), fills any `None` fields (`grip_position`, `grip_force`, `grip_velocity`, `grip_acceleration`) with action-specific defaults, and checks all four parameters against their hardware bounds (raising `GriplinkParameterOutOfRangeError` if out of range).

**Contract (Docstring):** Fills the parameters left unset with the defaults of the commanded action.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.grip_acceleration`, `self.grip_force`, `self.grip_position`, `self.grip_velocity`
- Key calls: `self._check_within`, `UnknownGriplinkActionError`, `super().__post_init__`, `super`
- Raises: `GriplinkParameterOutOfRangeError` (If a parameter lies outside its documented interval.); `UnknownGriplinkActionError` (If the task was built for neither `Flexgrip` nor `Flexrelease`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__post_init__`

#### `GriplinkFlexActionServerTask._check_within`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L437-L453`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L437-L453) (17 LOC)

```python
@staticmethod
def _check_within(*, value: float, parameter_name: str, lower_bound: float, upper_bound: float) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `float` — The parameter value to check.
- `parameter_name`: `str` — The name of the parameter, for the error.
- `lower_bound`: `float` — The smallest accepted value.
- `upper_bound`: `float` — The largest accepted value.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GriplinkParameterOutOfRangeError`
- Raises: `GriplinkParameterOutOfRangeError` (If the value is outside the interval.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:411 (GriplinkFlexActionServerTask.__post_init__)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:417 (GriplinkFlexActionServerTask.__post_init__)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:423 (GriplinkFlexActionServerTask.__post_init__)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:429 (GriplinkFlexActionServerTask.__post_init__)`

#### `GriplinkFlexActionServerTask.build_action_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L455-L478`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L455-L478) (24 LOC)

```python
def build_action_goal(self) -> None
```

**Explanation:** Builds the `Flexgrip` or `Flexrelease` goal from the task's parameters.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_goal`
- Key calls: `Flexgrip.Goal`, `self._to_micrometres`, `self._to_millinewtons`, `Flexrelease.Goal`, `UnknownGriplinkActionError`
- Raises: `UnknownGriplinkActionError` (If the task was built for neither `Flexgrip` nor `Flexrelease`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`

#### `GriplinkFlexActionServerTask._to_micrometres`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L481-L487`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L481-L487) (7 LOC)

```python
@staticmethod
def _to_micrometres(*, value: float) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `float` — A length in metres or its per-second derivations.

**Returns:** `int` — The value the griplink controller expects, in the matching µm-scaled integer unit.

**Implementation Details:**
- Key calls: `round`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:475 (GriplinkFlexActionServerTask.build_action_goal)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:474 (GriplinkFlexActionServerTask.build_action_goal)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:473 (GriplinkFlexActionServerTask.build_action_goal)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:468 (GriplinkFlexActionServerTask.build_action_goal)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:467 (GriplinkFlexActionServerTask.build_action_goal)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:465 (GriplinkFlexActionServerTask.build_action_goal)`

#### `GriplinkFlexActionServerTask._to_millinewtons`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:L490-L495`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py#L490-L495) (6 LOC)

```python
@staticmethod
def _to_millinewtons(*, value: float) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `float` — A force in newtons.

**Returns:** `int` — The force the griplink controller expects, in integer millinewtons.

**Implementation Details:**
- Key calls: `round`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:466 (GriplinkFlexActionServerTask.build_action_goal)`
