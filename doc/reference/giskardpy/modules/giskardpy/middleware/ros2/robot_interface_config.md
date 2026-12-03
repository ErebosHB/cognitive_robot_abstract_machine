[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.robot_interface_config`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py) (386 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 21 total functions/methods (20 active, 1 test-only, 0 unreferenced)

## Overview

Defines the `RobotInterfaceConfig` strategy hierarchy (`StandAloneRobotInterfaceConfig` with `NoPacing` for kinematic simulation vs. abstract `ClosedLoopRobotInterfaceConfig` with `RealTimePacer` for real or physically simulated robots). `ClosedLoopRobotInterfaceConfig` supplies `sync_*` methods (joint states, odometry, TF 6-DoF frames, semantic robot parts), `add_*` velocity publisher builders, and automatic `ros2_control` discovery via `discover_interfaces_from_controller_manager`.

## Contents

- **Classes:** [`RobotInterfaceConfig`](#class-robotinterfaceconfig) (8 methods), [`StandAloneRobotInterfaceConfig`](#class-standalonerobotinterfaceconfig) (2 methods), [`ClosedLoopRobotInterfaceConfig`](#class-closedlooprobotinterfaceconfig) (11 methods)

## Classes

### Class `RobotInterfaceConfig`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L52-L104`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L52-L104) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Describes how Giskard reads the state of a robot and how it commands it.

The kind of interface decides whether the motion is simulated or executed on the
robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `giskard` | `Giskard` | `field(init=False, repr=False, compare=False)` | The Giskard instance this interface belongs to, set by `attach`.  > **Note:** Kept out of `__repr__` and `__eq__` because Giskard refers back to this     interface. |

#### `RobotInterfaceConfig.attach`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L68-L72`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L68-L72) (5 LOC)

```python
def attach(self, *, giskard: Giskard) -> None
```

**Explanation:** Bind this interface to the Giskard instance it configures.

**Parameters:**
- `giskard`: `Giskard`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.giskard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:229 (Giskard.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:73 (test_attaching_lets_the_interface_reach_the_server_config)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:543 (test_closed_loop_does_not_rewrite_a_joint_state_it_already_wrote)`

#### `RobotInterfaceConfig.create_pacer`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L75-L78`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L75-L78) (4 LOC)

```python
@abstractmethod
def create_pacer(self) -> Pacer
```

**Explanation:** Build the pacer of the control loop.

**Returns:** `Pacer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `experiments.control_loop_experiments.scenarios.RealTimeStandAloneRobotInterfaceConfig.create_pacer`, `giskardpy.middleware.ros2.robot_interface_config.StandAloneRobotInterfaceConfig.create_pacer`, `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.create_pacer`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:217 (Giskard.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:88 (test_a_closed_loop_interface_runs_in_real_time)`

#### `RobotInterfaceConfig.connect`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L81-L84`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L81-L84) (4 LOC)

```python
@abstractmethod
def connect(self) -> None
```

**Explanation:** Decide which joints Giskard controls and how it reaches them.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 14, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.robot_interface_config.StandAloneRobotInterfaceConfig.connect`, `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.connect`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:230 (Giskard.setup)`

#### `RobotInterfaceConfig.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L87-L88`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L87-L88) (2 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** Property returning `self.giskard.executor.context.world`, providing robot interface setup hooks direct access to the robot's `World`.

**Returns:** `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (19 sites) (cross-pkg: 0, intra-pkg: 19, dynamic: 13, tests: 8)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:154 (ClosedLoopRobotInterfaceConfig.connect)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:153 (ClosedLoopRobotInterfaceConfig.connect)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:152 (ClosedLoopRobotInterfaceConfig.connect)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:183 (ClosedLoopRobotInterfaceConfig.sync_odometry_topic)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:200 (ClosedLoopRobotInterfaceConfig.sync_6dof_joint_with_tf_frame)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:237 (ClosedLoopRobotInterfaceConfig.sync_joint_state_topic)` (+13 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:125 (test_standalone_controls_the_joints_tracy_declares)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:135 (test_standalone_controls_the_joints_daisy_declares)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:145 (test_standalone_controls_the_joints_the_pr2_declares)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:155 (test_standalone_controls_the_joints_the_hsr_declares)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:165 (test_standalone_controls_the_joints_stretch_declares)` (+3 more)

#### `RobotInterfaceConfig.robot`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L91-L92`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L91-L92) (2 LOC)

```python
@property
def robot(self) -> AbstractRobot
```

**Explanation:** Property returning `self.giskard.robot`, the primary `AbstractRobot` semantic annotation configured by this interface.

**Returns:** `AbstractRobot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:216 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:217 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:218 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:234 (ClosedLoopRobotInterfaceConfig.sync_joint_state_topic)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:240 (ClosedLoopRobotInterfaceConfig.sync_joint_state_topic)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:23 (HSRVelocityInterface.setup)` (+3 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:339 (test_a_chain_read_from_the_robot_is_applied_by_the_motion_server)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:376 (test_the_base_pose_is_read_by_both_loops_from_one_source)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:399 (BaseReadingInterface.setup)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:418 (test_syncing_one_part_applies_that_part)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:432 (test_syncing_one_part_leaves_the_other_parts_reading_the_world)`

#### `RobotInterfaceConfig.server_config`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L95-L96`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L95-L96) (2 LOC)

```python
@property
def server_config(self) -> GiskardServerConfig
```

**Explanation:** Property returning `self.giskard.server_config` for subclasses inspecting server lifecycle settings.

**Returns:** `GiskardServerConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:283 (Giskard.create_motion_server)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_launching.py:42 (test_a_standalone_giskard_simulates_the_robot_of_its_world)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:75 (test_attaching_lets_the_interface_reach_the_server_config)`

#### `RobotInterfaceConfig.motion_server`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L99-L100`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L99-L100) (2 LOC)

```python
@property
def motion_server(self) -> MotionServer
```

**Explanation:** Property returning `self.giskard.motion_server`, used by `ClosedLoopRobotInterfaceConfig` to register idle-loop sensor synchronizers.

**Returns:** `MotionServer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 9, tests: 86)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:188 (ClosedLoopRobotInterfaceConfig.sync_odometry_topic)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:202 (ClosedLoopRobotInterfaceConfig.sync_6dof_joint_with_tf_frame)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:217 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:226 (ClosedLoopRobotInterfaceConfig.sync_robot_part)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:235 (ClosedLoopRobotInterfaceConfig.sync_joint_state_topic)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:256 (test_a_child_the_client_chooses_runs_and_the_goal_succeeds)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:275 (test_the_feedback_names_the_nodes_waiting_for_a_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:291 (test_no_child_left_fails_the_node)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:320 (test_a_child_out_of_step_with_the_statechart_aborts_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:347 (test_a_choice_for_another_goal_is_not_taken)` (+81 more)

#### `RobotInterfaceConfig.control_loop`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L103-L104`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L103-L104) (2 LOC)

```python
@property
def control_loop(self) -> ControlLoop
```

**Explanation:** Property returning `self.giskard.motion_server.control_loop`, used by `ClosedLoopRobotInterfaceConfig` to register control-loop synchronizers and hardware command publishers.

**Returns:** `ControlLoop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 3, tests: 30)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:190 (ClosedLoopRobotInterfaceConfig.sync_odometry_topic)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:205 (ClosedLoopRobotInterfaceConfig.sync_6dof_joint_with_tf_frame)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:218 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:227 (ClosedLoopRobotInterfaceConfig.sync_robot_part)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:242 (ClosedLoopRobotInterfaceConfig.sync_joint_state_topic)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:285 (ClosedLoopRobotInterfaceConfig.add_drive_velocity_command_topic)` (+1 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:197 (_client_answering)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:205 (_cancel_after)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:349 (commanded_joint_names_by_topic)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:522 (test_a_diff_drive_controller_is_commanded_on_its_topic_in_its_message_type)`, `test/giskardpy_test/test_ros2_stuff/test_integration_universal_robot.py:165 (test_discovery_commands_the_joints_of_the_active_velocity_controller)` (+25 more)

### Class `StandAloneRobotInterfaceConfig`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L108-L123`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L108-L123) | **Bases:** `RobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 18 test

Simulates the motion in place, without talking to any hardware.

Giskard controls the joints the robot class declares and the base drive of the world
config.

#### `StandAloneRobotInterfaceConfig.create_pacer`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L116-L120`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L116-L120) (5 LOC)

```python
def create_pacer(self) -> Pacer
```

**Explanation:** A simulated motion runs as fast as the computer allows.

**Returns:** `Pacer` — Returns `NoPacing()`.

**Implementation Details:**
- Key calls: `NoPacing`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.create_pacer) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.create_pacer`
- Overridden by: `experiments.control_loop_experiments.scenarios.RealTimeStandAloneRobotInterfaceConfig.create_pacer`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:82 (test_a_standalone_interface_is_not_paced)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:88 (test_a_closed_loop_interface_runs_in_real_time)`

#### `StandAloneRobotInterfaceConfig.connect`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L122-L123`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L122-L123) (2 LOC)

```python
def connect(self) -> None
```

**Explanation:** No-op implementation of `RobotInterfaceConfig.connect` for kinematic standalone simulation: leaves all robot-declared joints controlled in software without subscribing to hardware topics or creating command publishers.

**Inherited Contract (`giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.connect`):** Decide which joints Giskard controls and how it reaches them.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 14, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.connect`
- Polymorphic/dynamic production references: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:549 (setup)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:252 (ReasonCheckBox.connect_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:307 (CollisionMatrixTable.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:544 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:545 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:609 (DisableBodyItem.__post_init__)` (+8 more)

### Class `ClosedLoopRobotInterfaceConfig`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L127-L386`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L127-L386) | **Bases:** `RobotInterfaceConfig`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 7 test

Reads the state of a real robot and sends it the commands of the controller.

Giskard controls exactly the joints that `setup` adds a command publisher for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tf_frame_synchronizer` | `TfFrameSynchronizer \| None` | `field(init=False, default=None, repr=False, compare=False)` | Created on demand, tracks all 6 degree of freedom connections that follow tf. |

#### `ClosedLoopRobotInterfaceConfig.create_pacer`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L141-L145`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L141-L145) (5 LOC)

```python
def create_pacer(self) -> Pacer
```

**Explanation:** A real robot has to be commanded in real time.

**Returns:** `Pacer` — Returns `RealTimePacer()`.

**Implementation Details:**
- Key calls: `RealTimePacer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.create_pacer) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.create_pacer`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:88 (test_a_closed_loop_interface_runs_in_real_time)`

#### `ClosedLoopRobotInterfaceConfig.connect`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L147-L156`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L147-L156) (10 LOC)

```python
def connect(self) -> None
```

**Explanation:** Clears `has_hardware_interface` across all `world.degrees_of_freedom` inside `world.modify_world()` and then invokes the subclass's `setup()` method, ensuring Giskard controls only the exact joints for which `setup()` registers a command publisher.

**Contract (Docstring):** Release every joint the robot class declared as controlled, then let
`setup` declare the ones that are commanded.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.setup`, `self.world.modify_world`, `self.world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 14, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.RobotInterfaceConfig.connect`
- Polymorphic/dynamic production references: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:549 (setup)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:252 (ReasonCheckBox.connect_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:307 (CollisionMatrixTable.__post_init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:544 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:545 (ComputeSelfCollisionMatrixParameterDialog.__init__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:609 (DisableBodyItem.__post_init__)` (+8 more)

#### `ClosedLoopRobotInterfaceConfig.setup`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L159-L163`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L159-L163) (5 LOC)

```python
@abstractmethod
def setup(self) -> None
```

**Explanation:** Implement this method to configure how Giskard reads the state of the robot and
how it sends commands, using the `sync_*` and `add_*` methods.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 22)
- Overridden by: `giskardpy.middleware.ros2.scripts.iai_robots.daisy.configs.DAiSyVelocityInterface.setup`, `giskardpy.middleware.ros2.scripts.iai_robots.hsr.configs.HSRVelocityInterface.setup`, `giskardpy.middleware.ros2.scripts.iai_robots.stretch.configs.StretchVelocityInterface.setup`, `giskardpy.middleware.ros2.scripts.iai_robots.tiago.configs.TiagoVelocityInterface.setup`, `giskardpy.middleware.ros2.scripts.iai_robots.tracy.configs.TracyVelocityInterface.setup`, `giskardpy.middleware.ros2.scripts.other_robots.garmi.configs.GarmiVelocityInterface.setup`, `giskardpy.middleware.ros2.scripts.tutorial.universal_robot_velocity.ControllerManagerInterface.setup`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:156 (ClosedLoopRobotInterfaceConfig.connect)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:391 (test_a_controller_manager_in_a_namespace_yields_its_velocity_controller)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:419 (test_an_inactive_velocity_controller_is_not_commanded)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:448 (test_a_whitelist_limits_the_commanded_controllers)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:476 (test_a_whitelisted_controller_that_is_not_loaded_raises)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:498 (test_a_whitelisted_controller_that_is_not_active_raises)` (+17 more)

#### `ClosedLoopRobotInterfaceConfig.sync_odometry_topic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L167-L190`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L167-L190) (24 LOC)

```python
def sync_odometry_topic(self, *, odometry_topic: str | None=None, joint: OmniDrive | DifferentialDrive=None, sync_in_control_loop: bool=True)
```

**Explanation:** Tell Giskard to sync an odometry joint added during by the world config.

**Parameters:**
- `odometry_topic`: `str | None` = `None`
- `joint`: `OmniDrive | DifferentialDrive` = `None`
- `sync_in_control_loop`: `bool` = `True`

**Implementation Details:**
- Key calls: `self.control_loop.inputs.synchronizers.append`, `self.motion_server.inputs.synchronizers.append`, `OdometrySynchronizer`, `background_node.get_node`, `isinstance`, `RosGraph(background_node.get_node()).unique_publisher_of_type`, `RosGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:49 (GarmiVelocityInterface.setup)`

#### `ClosedLoopRobotInterfaceConfig.sync_6dof_joint_with_tf_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L192-L206`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L192-L206) (15 LOC)

```python
def sync_6dof_joint_with_tf_frame(self, *, joint: Connection6DoF, tf_parent_frame: str, tf_child_frame: str)
```

**Explanation:** Tell Giskard to sync a 6dof joint with a tf frame.

**Parameters:**
- `joint`: `Connection6DoF`
- `tf_parent_frame`: `str`
- `tf_child_frame`: `str`

**Implementation Details:**
- Mutates state: `self.tf_frame_synchronizer`
- Key calls: `self.tf_frame_synchronizer.track`, `TfFrameSynchronizer`, `background_node.get_node`, `self.motion_server.inputs.synchronizers.insert`, `self.control_loop.inputs.synchronizers.insert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:20 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:41 (StretchVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:84 (TiagoVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:43 (GarmiVelocityInterface.setup)`

#### `ClosedLoopRobotInterfaceConfig.sync_robot_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L208-L218`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L208-L218) (11 LOC)

```python
def sync_robot_parts(self)
```

**Explanation:** Tell Giskard to read every part of the robot that declares a topic from the
robot itself, instead of from the world it stands in.

The topics come from the parts, so a part mounted on a different robot is read
wherever that robot publishes it.

**Implementation Details:**
- Key calls: `self.control_loop.inputs.add_robot_inputs`, `self.motion_server.inputs.add_robot_inputs`, `self.robot.use_real_sources`, `background_node.get_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py:29 (DAiSyVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:26 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:47 (StretchVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:90 (TiagoVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py:19 (TracyVelocityInterface.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:318 (PartReadingInterface.setup)`

#### `ClosedLoopRobotInterfaceConfig.sync_robot_part`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L220-L227`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L220-L227) (8 LOC)

```python
def sync_robot_part(self, *, robot_part: HasInputSource)
```

**Explanation:** Tell Giskard to read one part of the robot from the robot itself, on the topic
that part declares.

**Parameters:**
- `robot_part`: `HasInputSource`

**Implementation Details:**
- Key calls: `self.control_loop.inputs.add_robot_part_input`, `self.motion_server.inputs.add_robot_part_input`, `robot_part.use_real_source`, `background_node.get_node`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:399 (BaseReadingInterface.setup)`

#### `ClosedLoopRobotInterfaceConfig.sync_joint_state_topic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L229-L246`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L229-L246) (18 LOC)

```python
def sync_joint_state_topic(self, *, topic_name: str, group_name: str | None=None)
```

**Explanation:** Tell Giskard to sync the world state with a joint state topic.

**Parameters:**
- `topic_name`: `str`
- `group_name`: `str | None` = `None`

**Implementation Details:**
- Key calls: `self.control_loop.inputs.synchronizers.append`, `PendingJointStateSynchronizer`, `background_node.get_node`, `self.motion_server.inputs.synchronizers.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:361 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:61 (GarmiVelocityInterface.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:534 (JointStateTopicInterface.setup)`

#### `ClosedLoopRobotInterfaceConfig.add_drive_velocity_command_topic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L250-L298`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L250-L298) (49 LOC)

```python
def add_drive_velocity_command_topic(self, *, command_topic: str | None=None, drive: WheeledDrive | None=None, minimum_linear_velocity: float=0.0, minimum_angular_velocity: float=0.0, command_format: DriveCommandFormat | None=None) -> None
```

**Explanation:** Resolves `drive` (raising `NoUniqueDriveError` if `None` and the world does not have exactly one `WheeledDrive`), defaults `command_format` to `TwistFormat()`, auto-discovers `command_topic` via `RosGraph.unique_subscriber_of_type` if omitted, and appends a configured `DriveVelocityCommandPublisher` to `self.control_loop.command_publishers`.

**Contract (Docstring):** Tell Giskard to send the velocity of a drive to a topic.

**Parameters:**
- `command_topic`: `str | None` = `None` — The topic the velocity is sent to, the only topic of the message type of `command_format` if `None`.
- `drive`: `WheeledDrive | None` = `None` — The drive to command, the only drive of the world if `None`.
- `minimum_linear_velocity`: `float` = `0.0` — magnitude that smaller linear velocities are raised to so the hardware moves, without changing the driving direction. `0.0` disables raising.
- `minimum_angular_velocity`: `float` = `0.0` — magnitude that smaller rotational velocities are raised to. `0.0` disables raising.
- `command_format`: `DriveCommandFormat | None` = `None` — message format the drive controller consumes; defaults to `giskardpy.middleware.ros2.command_publishing.TwistFormat`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.control_loop.command_publishers.append`, `DriveVelocityCommandPublisher`, `MinimumVelocity`, `RosGraph(background_node.get_node()).unique_subscriber_of_type`, `RosGraph`, `background_node.get_node`, `command_format.message_type`, `TwistFormat`, `self.world.get_connections_by_type`, `len` (+1 more)
- Raises: `NoUniqueDriveError` (If `drive` is `None` and the world does not hold exactly one drive.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:380 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:29 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:50 (StretchVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:93 (TiagoVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:52 (GarmiVelocityInterface.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:275 (DriveCommandingInterface.setup)`

#### `ClosedLoopRobotInterfaceConfig.add_joint_group_velocity_command_topic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L300-L337`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L300-L337) (38 LOC)

```python
def add_joint_group_velocity_command_topic(self, *, command_topic: str, connections: list[str], minimum_valid_velocity: float=0.0, minimum_velocity_overrides: dict[str, float] | None=None, command_format: GroupCommandFormat | None=None) -> None
```

**Explanation:** Resolves each joint name in `connections` to its `ActiveConnection1DOF` in `self.world`, builds `JointMinimumVelocities.from_magnitudes` from `minimum_valid_velocity` and `minimum_velocity_overrides`, and appends a `JointGroupVelocityCommandPublisher` (defaulting to `Float64MultiArrayFormat`) to `self.control_loop.command_publishers`.

**Contract (Docstring):** Tell Giskard to send the velocities of a group of joints, all in one message, to
a topic.

**Parameters:**
- `command_topic`: `str` — The topic the velocities are sent to.
- `connections`: `list[str]` — The names of the joints, in the order the message lists their velocities.
- `minimum_valid_velocity`: `float` = `0.0` — magnitude that smaller joint velocities are raised to so the hardware moves. `0.0` disables raising.
- `minimum_velocity_overrides`: `dict[str, float] | None` = `None` — minimum magnitude per joint name, overriding `minimum_valid_velocity`; `0.0` exempts a joint.
- `command_format`: `GroupCommandFormat | None` = `None` — message format the controller consumes; defaults to `giskardpy.middleware.ros2.command_publishing.Float64MultiArrayFormat`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.control_loop.command_publishers.append`, `JointGroupVelocityCommandPublisher`, `JointMinimumVelocities.from_magnitudes`, `Float64MultiArrayFormat`, `self.world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:368 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:42 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:54 (StretchVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:98 (TiagoVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:104 (TiagoVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:110 (TiagoVelocityInterface.setup)` (+3 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:206 (GroupCommandingInterface.setup)`

#### `ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:L341-L386`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py#L341-L386) (46 LOC)

```python
def discover_interfaces_from_controller_manager(self, *, controller_manager_name: str='controller_manager', whitelist: list[str] | None=None) -> None
```

**Explanation:** Queries `ControllerManager(name=controller_manager_name).active_controllers(whitelist=whitelist)` and automatically registers matching interfaces for every active controller: `JOINT_STATE_BROADCASTER` via `sync_joint_state_topic`, `JOINT_GROUP_VELOCITY` via `add_joint_group_velocity_command_topic` (`Float64MultiArrayFormat`), and `DIFF_DRIVE` via `add_drive_velocity_command_topic` (`TwistStampedFormat`).

**Contract (Docstring):** Tell Giskard to read and command the robot through the active controllers of a
controller manager.

**Parameters:**
- `controller_manager_name`: `str` = `'controller_manager'` — The controller manager node, including the namespace it runs in.
- `whitelist`: `list[str] | None` = `None` — The names of the controllers to consider, all if `None`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `controller_manager.active_controllers`, `self.sync_joint_state_topic`, `controller_manager.joint_state_topic_of`, `Float64MultiArrayFormat`, `self.add_joint_group_velocity_command_topic`, `controller_manager.command_topic_of`, `command_format.message_type`, `controller_manager.joints_of`, `TwistStampedFormat`, `self.add_drive_velocity_command_topic` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py:30 (DAiSyVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py:21 (TracyVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:25 (ControllerManagerInterface.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:324 (DiscoveringInterface.setup)`
