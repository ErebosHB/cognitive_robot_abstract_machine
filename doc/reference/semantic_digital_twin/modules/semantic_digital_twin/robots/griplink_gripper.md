[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.griplink_gripper`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py) (352 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GriplinkGripper`, `GriplinkPresetConfiguration`, and `GriplinkFlexConfiguration` for Griplink-controlled parallel grippers, handling 0.1 mm / 0.1 N hardware rounding, open/close joint-state interpolation for flex motions, and ROS action-topic resolution.

> **Module docstring:** Grippers driven through a Griplink controller, with the commands, grip presets and
configurations it accepts.

## Contents

- **Classes:** [`GriplinkCommand`](#class-griplinkcommand) (0 methods), [`GriplinkEndpoint`](#class-griplinkendpoint) (0 methods), [`GriplinkGripPreset`](#class-griplinkgrippreset) (0 methods), [`GriplinkGripperConfiguration`](#class-griplinkgripperconfiguration) (0 methods), [`GriplinkPresetConfiguration`](#class-griplinkpresetconfiguration) (1 methods), [`GriplinkFlexConfiguration`](#class-griplinkflexconfiguration) (5 methods), [`GriplinkGripper`](#class-griplinkgripper) (4 methods)

## Classes

### Class `GriplinkCommand`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L33-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L33-L57) | **Bases:** `StrEnum` | **Class references:** 21 prod, 2 test

The commands a griplink action server executes, each named as its ROS action in
`griplink_interfaces.action`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkEndpoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L61-L74`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L61-L74) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 15 prod, 0 test

A griplink action server endpoint a single gripper is reached on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_topic` | `str` | *(required)* | ROS action topic the griplink server for one gripper listens on. |
| `command` | `GriplinkCommand` | *(required)* | The command this endpoint's server executes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkGripPreset`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L80-L92`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L80-L92) | **Bases:** `Enum` | **Class references:** 4 prod, 3 test

Grip preset selectable on a WEISS WPG gripper controller.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkGripperConfiguration`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L99-L103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L99-L103) | **Bases:** `GripperConfiguration`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 0 test

A configuration for a griplink gripper, carrying the hardware parameters the
griplink action server executes the motion with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GriplinkPresetConfiguration`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L107-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L107-L136) | **Bases:** `GriplinkGripperConfiguration` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 6 test

A griplink gripper motion driven by a stored grip preset, used for `Grip`/
`Release` actions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grip_preset` | `GriplinkGripPreset` | `GriplinkGripPreset.PRESET_0` | Stored grip preset selected on the controller, used by `Grip`/`Release`. |

#### `GriplinkPresetConfiguration.from_state_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L119-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L119-L136) (18 LOC)

```python
@classmethod
def from_state_type(cls, end_effector: EndEffector, state_type: GripperState, grip_preset: GriplinkGripPreset=GriplinkGripPreset.PRESET_0) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `end_effector`: `EndEffector` — The griplink gripper to build the configuration for.
- `state_type`: `GripperState` — The state type the configuration is labelled with.
- `grip_preset`: `GriplinkGripPreset` = `GriplinkGripPreset.PRESET_0` — Stored grip preset selected on the controller.

**Returns:** `Self` — The configuration for the given state type, commanding the joint state the robot description declares for it.

**Implementation Details:**
- Key calls: `cls`, `end_effector.get_joint_state_by_type`
- Raises: `NoJointStateWithType` (If the end effector declares no such state.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.datastructures.robots.gripper_configuration.GripperConfiguration.from_state_type`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:329 (GriplinkGripper.default_configuration)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:150 (test_a_preset_configuration_is_reached_through_the_endpoint_of_its_state)`

### Class `GriplinkFlexConfiguration`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L140-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L140-L285) | **Bases:** `GriplinkGripperConfiguration` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 15 test

A griplink gripper motion driven by a commanded opening width, used for
`Flexgrip`/`Flexrelease` actions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grip_position` | `float \| None` | `None` | Opening width of the gripper in metres [-0.005..0.12], used by `Flexgrip`/ `Flexrelease`.  `None` commands the declared open or close state, depending on the state type. |
| `grip_force` | `float \| None` | `None` | Force the gripper applies to the object in newtons [30..300], used by `Flexgrip` only (ignored for `Flexrelease`, which has no force goal).  `None` defers to the default the griplink action server picks (90). |
| `grip_velocity` | `float \| None` | `None` | Motion velocity of the gripper in metres per second [0.005..0.35], used by `Flexgrip`/`Flexrelease`.  `None` defers to the per-motion default the griplink action server picks (0.15 for `Flexgrip`, 0.25 for `Flexrelease`). |
| `grip_acceleration` | `float \| None` | `None` | Motion acceleration of the gripper in metres per second squared [0.1..4], used by `Flexgrip`/`Flexrelease`.  `None` defers to the per-motion default the griplink action server picks (0.6 for `Flexgrip`, 2 for `Flexrelease`). |

#### `GriplinkFlexConfiguration.maximum_opening_width`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L147-L152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L147-L152) (6 LOC)

```python
@classproperty
def maximum_opening_width(cls) -> float
```

**Explanation:** Maximum opening width of the gripper, in metres; the
scale the flex configuration interpolates `grip_position` on.

**Returns:** `float` — Returns `0.12`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:270 (GriplinkFlexConfiguration._build_joint_state)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:275 (GriplinkFlexConfiguration._build_joint_state)`
- Test references: `test/semantic_digital_twin_test/test_gripper_configuration.py:85 (test_flex_configuration_interpolates_between_the_declared_states)`, `test/semantic_digital_twin_test/test_gripper_configuration.py:84 (test_flex_configuration_interpolates_between_the_declared_states)`

#### `GriplinkFlexConfiguration.fully_closed_opening_width`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L155-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L155-L159) (5 LOC)

```python
@classproperty
def fully_closed_opening_width(cls) -> float
```

**Explanation:** Opening width of the gripper in metres that commands the fully closed state.

**Returns:** `float` — Returns `0.0`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:268 (GriplinkFlexConfiguration._build_joint_state)`

#### `GriplinkFlexConfiguration.from_state_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L196-L233`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L196-L233) (38 LOC)

```python
@classmethod
def from_state_type(cls, end_effector: EndEffector, state_type: GripperState, grip_position: float | None=None, grip_force: float | None=None, grip_velocity: float | None=None, grip_acceleration: float | None=None) -> Self
```

**Explanation:** Builds a `GriplinkFlexConfiguration` for `end_effector` and `state_type`, rounding `grip_position`, `grip_velocity`, and `grip_acceleration` to 4 decimal places (0.1 mm) and `grip_force` to 1 decimal place (0.1 N) to match Griplink controller resolution, and computing the corresponding `joint_state` via `_build_joint_state`.

**Contract (Docstring):** The opening width, velocity and acceleration are rounded to 0.1 millimetres and the
force to 0.1 newtons, the precision the griplink controller works with.

**Parameters:**
- `end_effector`: `EndEffector` — The griplink gripper to build the configuration for.
- `state_type`: `GripperState` — The state type the configuration is labelled with.
- `grip_position`: `float | None` = `None` — Opening width in metres; `None` commands the declared open or close state.
- `grip_force`: `float | None` = `None` — Force in newtons; `None` defers to the action server default.
- `grip_velocity`: `float | None` = `None` — Velocity in metres per second; `None` defers to the action server default.
- `grip_acceleration`: `float | None` = `None` — Acceleration in metres per second squared; `None` defers to the action server default.

**Returns:** `Self` — The configuration for the given state type, commanding the joint state the parameters describe.

**Implementation Details:**
- Key calls: `cls`, `cls._build_joint_state`, `cls._rounded`
- Raises: `NoJointStateWithType` (If the end effector declares no such state.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Overrides: `semantic_digital_twin.datastructures.robots.gripper_configuration.GripperConfiguration.from_state_type`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:333 (GriplinkGripper.default_configuration)`
- Test references: `test/coraplex_test/test_plan/test_griplink_grippers.py:100 (test_the_real_daisy_moves_its_gripper_to_a_width_through_the_griplink_server)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:169 (test_a_flex_configuration_is_reached_with_its_hardware_parameters)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:217 (test_a_state_served_by_an_action_of_the_other_kind_has_no_endpoint)`, `test/semantic_digital_twin_test/test_gripper_configuration.py:79 (test_flex_configuration_interpolates_between_the_declared_states)`, `test/semantic_digital_twin_test/test_gripper_configuration.py:103 (test_flex_configuration_without_grip_position_commands_the_open_state)` (+3 more)

#### `GriplinkFlexConfiguration._rounded`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L236-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L236-L244) (9 LOC)

```python
@staticmethod
def _rounded(value: float | None, decimals: int) -> float | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `float | None` — A gripper hardware parameter in its own unit.
- `decimals`: `int` — The number of decimals to keep.

**Returns:** `float | None` — The value rounded to `decimals`, or `None` if it was `None`.

**Implementation Details:**
- Key calls: `round`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:222 (GriplinkFlexConfiguration.from_state_type)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:223 (GriplinkFlexConfiguration.from_state_type)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:224 (GriplinkFlexConfiguration.from_state_type)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:225 (GriplinkFlexConfiguration.from_state_type)`

#### `GriplinkFlexConfiguration._build_joint_state`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L247-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L247-L285) (39 LOC)

```python
@classmethod
def _build_joint_state(cls, end_effector: EndEffector, state_type: GripperState, grip_position: float | None) -> JointState
```

**Explanation:** Computes the `JointState` for a Griplink flex command by linearly interpolating every connection between `end_effector`'s declared `OPEN` and `CLOSE` states according to `fraction = 1 - grip_position / maximum_opening_width` (defaulting `grip_position` to fully closed for `FLEXCLOSE` or maximum opening otherwise).

**Contract (Docstring):** Build the joint state a griplink flex motion commands, interpolating between the
declared open and close states by the configured opening width.

Without a configured opening width, a `FLEXCLOSE` motion commands the declared
close state and a `FLEXOPEN` motion the declared open state.

**Parameters:**
- `end_effector`: `EndEffector` — The griplink gripper whose connections are commanded.
- `state_type`: `GripperState` — The flex state type the joint state is labelled with.
- `grip_position`: `float | None` — The opening width in metres driving the joint state.

**Returns:** `JointState` — The joint state driving the gripper's connections to the interpolated position.

**Implementation Details:**
- Key calls: `JointState`, `PrefixedName`, `open_state.items`, `dict`, `close_state.items`, `end_effector.get_joint_state_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:228 (GriplinkFlexConfiguration.from_state_type)`

### Class `GriplinkGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L292-L352`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L292-L352) | **Bases:** `EndEffector`, `HasGripperActionServers`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 0 test

An `WEISS WPG gripper <https://weiss-robotics.com/servo-electric/wpg-series/>`_ driven by the Griplink interface.

Builds griplink-specific configurations so generic actions and demos produce robot-
appropriate configurations without naming the robot.

#### `GriplinkGripper.griplink_endpoints`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L301-L306`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L301-L306) (6 LOC)

```python
@classproperty
def griplink_endpoints(cls) -> Mapping[GripperState, GriplinkEndpoint]
```

**Explanation:** Griplink action server endpoints of this gripper, by the state each endpoint's
action commands; a gripper overrides this for the states it serves.

**Returns:** `Mapping[GripperState, GriplinkEndpoint]` — Returns `{}`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.daisy.DAiSyLeftGripper.griplink_endpoints`, `semantic_digital_twin.robots.daisy.DAiSyRightGripper.griplink_endpoints`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:346 (GriplinkGripper.griplink_endpoint)`

#### `GriplinkGripper.default_configuration`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L308-L338`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L308-L338) (31 LOC)

```python
def default_configuration(self, state_type: GripperState, finger_velocity: float | None=None) -> GripperConfiguration
```

**Explanation:** Dispatches `OPEN`/`CLOSE` states to `GriplinkPresetConfiguration.from_state_type`, `FLEXOPEN`/`FLEXCLOSE` states to `GriplinkFlexConfiguration.from_state_type`, and all other states to `super().default_configuration`, optionally overriding `configuration.finger_velocity` when provided.

**Contract (Docstring):** Build the griplink configuration for a state this gripper declares.

Preset states (`OPEN`/`CLOSE`) build a
`semantic_digital_twin.robots.griplink_gripper.GriplinkPresetConfiguration`,
flex states (`FLEXOPEN`/`FLEXCLOSE`) a
`semantic_digital_twin.robots.griplink_gripper.GriplinkFlexConfiguration`.

**Parameters:**
- `state_type`: `GripperState` — The state type to build the configuration for.
- `finger_velocity`: `float | None` = `None` — Optional maximum finger joint velocity (in m/s) to enforce during the motion.

**Returns:** `GripperConfiguration` — The griplink configuration for that state type, or the configuration the base implementation builds for state types a griplink controller does not command.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `GriplinkPresetConfiguration.from_state_type`, `GriplinkFlexConfiguration.from_state_type`, `super().default_configuration`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (15 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 15, tests: 24)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.default_configuration`
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_failure_handling_demo/demo.py:469 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:461 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:410 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/src/coraplex/robot_plans/actions/core/container.py:146 (MovesContainerByItsHandle.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:104 (ReachAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:256 (GraspingAction.create_steps)` (+9 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:404 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1473 (test_set_gripper_drives_the_gripper_it_names)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:250 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:264 (test_move_gripper_multi)`, `test/coraplex_test/test_plan/test_failure_recovery.py:128 (GripperIsOpen.on_tick)` (+19 more)

#### `GriplinkGripper.griplink_endpoint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L340-L346`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L340-L346) (7 LOC)

```python
def griplink_endpoint(self, state_type: GripperState) -> GriplinkEndpoint | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `state_type`: `GripperState` — The gripper state to command.

**Returns:** `GriplinkEndpoint | None` — The endpoint the griplink server of this gripper listens on for the given state, or `None` if this gripper serves no endpoint for it.

**Implementation Details:**
- Key calls: `self.griplink_endpoints.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:349 (GriplinkGripper.action_topic_serving)`
- Test references: `test/coraplex_test/test_plan/test_griplink_grippers.py:88 (test_the_real_daisy_moves_its_gripper_to_a_preset_state_through_the_griplink_server)`, `test/coraplex_test/test_plan/test_griplink_grippers.py:161 (test_the_real_daisy_opens_and_shuts_its_gripper_on_a_grasp_through_the_griplink_server)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:153 (test_a_preset_configuration_is_reached_through_the_endpoint_of_its_state)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:177 (test_a_flex_configuration_is_reached_with_its_hardware_parameters)`, `test/semantic_digital_twin_test/test_robots/test_daisy.py:55 (test_daisy_grippers_serve_each_state_under_the_topic_of_its_griplink_endpoint)`

#### `GriplinkGripper.action_topic_serving`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:L348-L352`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py#L348-L352) (5 LOC)

```python
def action_topic_serving(self, state_type: JointStateType | None) -> str | None
```

**Explanation:** Resolves the Griplink endpoint serving `state_type` via `self.griplink_endpoint(state_type)` and returns its ROS `action_topic` string, or `None` if no endpoint handles that state type.

**Parameters:**
- `state_type`: `JointStateType | None` — The state to bring the gripper into.

**Returns:** `str | None` — The name the driver serves the action bringing the gripper into `state_type` under, None if it serves none for that state.

**Implementation Details:**
- Key calls: `self.griplink_endpoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.HasGripperActionServers.action_topic_serving`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:113 (RobotiqGripperActionServerTask.create_gripper_goal)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_daisy.py:54 (test_daisy_grippers_serve_each_state_under_the_topic_of_its_griplink_endpoint)`, `test/semantic_digital_twin_test/test_robots/test_daisy.py:63 (test_daisy_grippers_serve_no_state_without_a_griplink_endpoint)`
