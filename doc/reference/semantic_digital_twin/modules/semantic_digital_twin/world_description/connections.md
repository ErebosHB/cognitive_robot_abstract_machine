[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.connections`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py) (1073 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 9 classes, 0 top-level functions, 49 total functions/methods (44 active, 3 test-only, 2 unreferenced)

## Overview

Implements concrete kinematic `Connection` subclasses linking parent and child entities: `FixedConnection`, `ActiveConnection1DOF` (`RevoluteConnection`, `PrismaticConnection`), free-floating `Connection6DoF`, and planar mobile base drives (`WheeledDrive`, `OmniDrive`, `DifferentialDrive`).

> **Module docstring:** The connections between kinematic structure entities: fixed ones, ones that move their
child along a screw axis, ones with six degrees of freedom, and wheeled drives.

## Contents

- **Classes:** [`HasUpdateState`](#class-hasupdatestate) (1 methods), [`FixedConnection`](#class-fixedconnection) (1 methods), [`ActiveConnection`](#class-activeconnection) (2 methods), [`ActiveConnection1DOF`](#class-activeconnection1dof) (10 methods), [`ScrewAxisConnection`](#class-screwaxisconnection) (16 methods), [`Connection6DoF`](#class-connection6dof) (5 methods), [`WheeledDrive`](#class-wheeleddrive) (2 methods), [`OmniDrive`](#class-omnidrive) (6 methods), [`DifferentialDrive`](#class-differentialdrive) (6 methods)

## Classes

### Class `HasUpdateState`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L49-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L49-L68) | **Bases:** `ABC` | **Class references:** 3 prod, 0 test

Mixin class for connections that need state updated which are not trivial
integrations.

Typically needed for connections that use active and passive degrees of freedom.
Look at OmniDrive for an example usage.

#### `HasUpdateState.update_state`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L59-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L59-L68) (10 LOC)

```python
@abstractmethod
def update_state(self, dt: float) -> None
```

**Explanation:** Allows the connection to update the state of its dofs.

An integration update for active dofs will have happened before this method is
called. Write directly into self._world.state, but don't touch dofs that don't
belong to this connection.

**Parameters:**
- `dt`: `float` — Time passed since last update.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.connections.OmniDrive.update_state`, `semantic_digital_twin.world_description.connections.DifferentialDrive.update_state`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2938 (World.apply_control_commands)`

### Class `FixedConnection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L72-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L72-L94) | **Bases:** `Connection` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

Has 0 degrees of freedom.

#### `FixedConnection.create_with_dofs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L78-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L78-L94) (17 LOC)

```python
@classmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None) -> Self
```

**Explanation:** Uniform factory for fixed connections matching the `create_with_dofs` interface of moving connections. Since a fixed joint has no degrees of freedom, `world` is ignored and it simply constructs the `FixedConnection` with the given parent, child, name and constant origin expressions; used by parsers and builders cross-package.

**Inherited Contract (`semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`):** Generates the degrees of freedom for this connection into the given world and
initializes the connection with them.

**Parameters:**
- `world`: `World` — Reference to the world where the dofs should be added.
- `parent`: `KinematicStructureEntity` — Parent of the connection.
- `child`: `KinematicStructureEntity` — Child of the connection.
- `name`: `PrefixedName | None` = `None` — Name of the connection. If `None`, a default is generated from parent and child.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the connection relative to its parent.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the child relative to the connection.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 4, tests: 28)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`
- Cross-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:151 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:140 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:129 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:367 (MontessoriScene._stand_the_board)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:331 (GraspClutter6DScene._add_world_frame)`
- Test references: `test/conftest.py:561 (world_with_urdf_factory)`, `test/experiments_test/test_free_space_volume_estimation.py:43 (_world_with_box_obstacle)`, `test/experiments_test/test_free_space_volume_estimation.py:84 (test_non_watertight_mesh_is_convex_decomposed_instead_of_using_its_bounding_box)`, `test/experiments_test/test_free_space_volume_estimation.py:118 (test_decomposition_yielding_no_pieces_falls_back_to_the_bounding_box)`, `test/giskardpy_test/test_motion_statechart/test_insert_cylinder.py:69 (test_insert_cylinder_with_tracy)` (+23 more)

### Class `ActiveConnection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L98-L121`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L98-L121) | **Bases:** `Connection`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 28 prod, 9 test

Has one or more degrees of freedom that can be actively controlled, e.g., robot
joints.

#### `ActiveConnection.has_hardware_interface`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L105-L117`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L105-L117) (13 LOC)

```python
@property
def has_hardware_interface(self) -> bool
```

**Explanation:** Whether this connection is linked to a controller and can therefore respond to
control commands.

E.g. the caster wheels of a PR2 are active, because they have a DOF, but they
are not directly controlled. Instead a the omni drive connection is directly
controlled and a low level controller translates these commands to commands for
the caster wheels.

A door hinge is also active but cannot be controlled.

**Returns:** `bool` — Returns `any((dof.has_hardware_interface for dof in self.active_dofs))`.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 20)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.has_hardware_interface`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:121 (ActiveConnection.is_controlled)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_stretch.py:119 (test_standalone_interface_controls_the_base_drive)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:104 (test_dof_hardware_interface_serialization)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:525 (TestCollisionRules.test_AllowCollisionForAdjacentPairs)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:205 (test_has_hardware_interface_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:210 (test_has_hardware_interface_round_trip)` (+15 more)

#### `ActiveConnection.is_controlled`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L120-L121`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L120-L121) (2 LOC)

```python
@property
def is_controlled(self)
```

**Explanation:** Returns whether the connection is actively controlled, defined as `has_hardware_interface`. Chain utilities like `is_controlled_connection_in_chain` and collision-avoidance reduction rely on this flag.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 6)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.is_controlled`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:405 (Giskard._controlled_joints_sanity_check)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:143 (CollisionGroupConsumer.update_collision_groups)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1425 (AbstractRobot.controlled_connections)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:952 (World.controlled_connections)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2361 (World.is_controlled_connection_in_chain)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2384 (World.compute_chain_reduced_to_controlled_connections)` (+2 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:102 (controlled_joint_names)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:179 (test_a_world_with_an_omni_drive_robot_controls_its_drive)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:188 (test_a_world_with_a_differential_drive_robot_controls_its_drive)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:262 (test_closed_loop_does_not_control_a_drive_nothing_commands)`, `test/giskardpy_test/test_ros2_stuff/test_stretch_configs.py:24 (test_stretch_declares_both_wheels_as_controlled)` (+1 more)

### Class `ActiveConnection1DOF`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L125-L226`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L125-L226) | **Bases:** `ActiveConnection`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 45 test

Superclass for active connections with 1 degree of freedom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `multiplier` | `float` | `1.0` | The position is multiplied by this value, e.g. for shared DoFs.  > **Warning:** Set it only before the connection is added to a world: a later     assignment is not recorded, published or rolled back. Replace the connection. |
| `offset` | `float` | `0.0` | The position is offset by this value, e.g. for shared DoFs.  > **Warning:** Set it only before the connection is added to a world: a later     assignment is not recorded, published or rolled back. Replace the connection. |
| `raw_dof` | `DegreeOfFreedom` | `field(kw_only=True)` | The degree of freedom whose raw, unscaled state this connection drives.  Use the `dof` property to obtain it with `multiplier` and `offset` applied. |
| `dynamics` | `JointDynamics` | `field(default_factory=JointDynamics)` | Dynamic properties of the joint. |

#### `ActiveConnection1DOF.dof`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L160-L182`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L160-L182) (23 LOC)

```python
@property
def dof(self) -> DegreeOfFreedom
```

**Explanation:** Returns a deep copy of `raw_dof` with multiplier and offset applied: its symbolic variables are scaled by `multiplier`, the limits are scaled (and lower/upper swapped if the multiplier is negative), and `offset` is added to the position variable and position limits. This 'effective' DOF is what kinematics expressions and controllers see (e.g. mimic joints).

**Contract (Docstring):** A reference to the Degree of Freedom associated with this connection.

> **Warning:** WITH multiplier and offset applied.

**Returns:** `DegreeOfFreedom`

**Implementation Details:**
- Key calls: `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 3, dynamic: 18, tests: 139)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/container.py:171 (OpenAction._create_mechanism_goal)`, `giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py:44 (JointPositionReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py:48 (JointPositionReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:84 (JointPositionList.apply_limits_to_target)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:85 (JointPositionList.apply_limits_to_target)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:749 (Connection1DOFConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:648 (HasMovableJoint.opening_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:353 (ScrewAxisConnection.add_to_world)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1539 (test_opening_drives_the_mechanism_to_its_upper_limit)`, `test/coraplex_test/test_plan/test_plan_transformations.py:835 (test_a_drawer_reports_how_far_it_stands_open)`, `test/coraplex_test/test_plan/test_plan_transformations.py:839 (test_a_drawer_reports_how_far_it_stands_open)`, `test/coraplex_test/test_plan/test_plan_transformations.py:859 (test_a_drawer_that_already_stands_open_needs_no_opening)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:411 (test_joint_velocity_limit_measures_its_violation_in_the_velocity_limit_of_the_joint)` (+134 more)

#### `ActiveConnection1DOF.active_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L185-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L185-L186) (2 LOC)

```python
@property
def active_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Returns the single underlying `raw_dof` (without multiplier/offset) as a one-element list, so the world and controllers know which state entries this connection drives.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 11, tests: 1)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.active_dofs`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:459 (JointGroupVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:551 (DriveVelocityCommandPublisher.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2077 (MujocoSingleJoint.home_joint_positions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2213 (MujocoWheeledDriveJoints.servoed)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:306 (HSRBArm.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:464 (HSRBNeck.setup_hardware_interfaces)` (+5 more)
- Test references: `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:245 (test_a_drive_without_servos_keeps_the_base_where_it_is_built)`

#### `ActiveConnection1DOF.position`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L189-L192`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L189-L192) (4 LOC)

```python
@property
def position(self) -> float
```

**Explanation:** Reads the connection's effective position from `WorldState` as `state[raw_dof.id].position * multiplier + offset`.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 109, tests: 103)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:649 (HasMovableJoint.opening_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:690 (Elevator.drive_to_floor)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:365 (test_move_torso_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:383 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:415 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:435 (test_park_arms_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:459 (test_reach_action_multi)` (+98 more)

#### `ActiveConnection1DOF.position[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L195-L199`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L195-L199) (5 LOC)

```python
@position.setter
def position(self, value: float) -> None
```

**Explanation:** Writes an effective position by inverting the mimic mapping, `(value - offset) / multiplier`, into `state[raw_dof.id].position`, then calls `world.notify_state_change()` so FK and callbacks update.

**Parameters:**
- `value`: `float`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.notify_state_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 109, tests: 103)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:649 (HasMovableJoint.opening_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:690 (Elevator.drive_to_floor)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:365 (test_move_torso_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:383 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:415 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:435 (test_park_arms_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:459 (test_reach_action_multi)` (+98 more)

#### `ActiveConnection1DOF.velocity`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L202-L203`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L202-L203) (2 LOC)

```python
@property
def velocity(self) -> float
```

**Explanation:** Reads the effective velocity as the raw DOF velocity scaled by `multiplier` (offset does not affect derivatives).

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 15, tests: 59)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:71 (JointPositionList.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:135 (JointVelocityLimit.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:132 (JointVelocityLimit.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2385 (MujocoOmniDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2384 (MujocoOmniDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2443 (MujocoDifferentialDriveJoints._forward_velocity_in_odom)` (+9 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:318 (test_joint_velocity_limit_caps_a_fast_goal)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:411 (test_joint_velocity_limit_measures_its_violation_in_the_velocity_limit_of_the_joint)`, `test/giskardpy_test/test_qp/test_mimic_joints.py:115 (test_mimic_joint_velocity_limits_are_scaled_by_its_multiplier)`, `test/giskardpy_test/test_qp/test_mimic_joints.py:114 (test_mimic_joint_velocity_limits_are_scaled_by_its_multiplier)`, `test/giskardpy_test/test_qp/test_mimic_joints.py:119 (test_mimic_joint_velocity_limits_are_scaled_by_its_multiplier)` (+54 more)

#### `ActiveConnection1DOF.velocity[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L206-L208`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L206-L208) (3 LOC)

```python
@velocity.setter
def velocity(self, value: float) -> None
```

**Explanation:** Sets the raw DOF velocity to `value / multiplier` in the world state and triggers `notify_state_change()`.

**Parameters:**
- `value`: `float`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.notify_state_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 15, tests: 59)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:71 (JointPositionList.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:135 (JointVelocityLimit.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:132 (JointVelocityLimit.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2385 (MujocoOmniDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2384 (MujocoOmniDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2443 (MujocoDifferentialDriveJoints._forward_velocity_in_odom)` (+9 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:318 (test_joint_velocity_limit_caps_a_fast_goal)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:411 (test_joint_velocity_limit_measures_its_violation_in_the_velocity_limit_of_the_joint)`, `test/giskardpy_test/test_qp/test_mimic_joints.py:115 (test_mimic_joint_velocity_limits_are_scaled_by_its_multiplier)`, `test/giskardpy_test/test_qp/test_mimic_joints.py:114 (test_mimic_joint_velocity_limits_are_scaled_by_its_multiplier)`, `test/giskardpy_test/test_qp/test_mimic_joints.py:119 (test_mimic_joint_velocity_limits_are_scaled_by_its_multiplier)` (+54 more)

#### `ActiveConnection1DOF.acceleration`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L211-L212`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L211-L212) (2 LOC)

```python
@property
def acceleration(self) -> float
```

**Explanation:** Reads the effective acceleration as the raw DOF acceleration multiplied by `multiplier`.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:216 (ActiveConnection1DOF.acceleration)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:248 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:256 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:266 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:275 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:280 (test_apply_control_commands_omni_drive_pr2)` (+4 more)

#### `ActiveConnection1DOF.acceleration[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L215-L217`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L215-L217) (3 LOC)

```python
@acceleration.setter
def acceleration(self, value: float) -> None
```

**Explanation:** Sets the raw DOF acceleration to `value / multiplier` and notifies the world of the state change.

**Parameters:**
- `value`: `float`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.notify_state_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:212 (ActiveConnection1DOF.acceleration)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:248 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:256 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:266 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:275 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:280 (test_apply_control_commands_omni_drive_pr2)` (+4 more)

#### `ActiveConnection1DOF.jerk`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L220-L221`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L220-L221) (2 LOC)

```python
@property
def jerk(self) -> float
```

**Explanation:** Reads the effective jerk as the raw DOF jerk multiplied by `multiplier`.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 11)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:225 (ActiveConnection1DOF.jerk)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:246 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:247 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:254 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:264 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:274 (test_apply_control_commands_omni_drive_pr2)` (+6 more)

#### `ActiveConnection1DOF.jerk[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L224-L226`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L224-L226) (3 LOC)

```python
@jerk.setter
def jerk(self, value: float) -> None
```

**Explanation:** Sets the raw DOF jerk to `value / multiplier` and calls `notify_state_change()`.

**Parameters:**
- `value`: `float`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.notify_state_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 11)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:221 (ActiveConnection1DOF.jerk)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:246 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:247 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:254 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:264 (test_apply_control_commands_omni_drive_pr2)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:274 (test_apply_control_commands_omni_drive_pr2)` (+6 more)

### Class `ScrewAxisConnection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L230-L516`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L230-L516) | **Bases:** `ActiveConnection1DOF` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 50 prod, 50 test

Moves the child along a screw axis, in proportion to the position, so revolute,
prismatic and helical connections differ only in their `screw_axis`, which may
lie anywhere in the connection frame, as `Screw axis connections
<https://cram2.github.io/cognitive_robot_abstract_machine/semantic_digital_twin/examples/screw_axis_connections.html>`__ explains.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `screw_axis` | `ScrewAxis` | *(required)* | How the child's pose changes per unit of position, in the connection frame, `normalized <https://cram2.github.io/cognitive_robot_abstract_machine/semantic_digital_twin/examples/screw_axis_connections.html#why-the-screw-axis-is-normalized>`__ as in :cite:t:`lynch2017modern` (definition 3.24).  > **Warning:** Set it only before the connection is added to a world: a later     assignment is not recorded, published or rolled back. Replace the connection. |

#### `ScrewAxisConnection.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L248-L255`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L248-L255) (8 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `UnnormalizedScrewAxisError`, `super().__post_init__`, `super`
- Raises: `UnnormalizedScrewAxisError` (if `screw_axis` is not normalized, see `krrood_spatial_math.spatial_types.ScrewAxis.is_normalized`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:83 (PR2Tester.__post_init__)`

#### `ScrewAxisConnection.create_revolute_screw_axis`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L258-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L258-L263) (6 LOC)

```python
@classmethod
def create_revolute_screw_axis(cls, *, axis: Vector3) -> ScrewAxis
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `axis`: `Vector3` — The unit vector the child rotates about, in the connection frame.

**Returns:** `ScrewAxis` — The screw axis of a revolute connection, such as a door's hinge.

**Implementation Details:**
- Key calls: `ScrewAxis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 93)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:103 (SdfJointType.create_screw_axis)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:677 (MJCFParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:260 (ProcthorDoor._add_single_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:109 (door_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:735 (Sage10kDoor._create_hinge_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:340 (URDFParser.parse_joint)` (+5 more)
- Test references: `test/conftest.py:280 (mini_world)`, `test/conftest.py:447 (self_collision_bot_world)`, `test/conftest.py:433 (self_collision_bot_world)`, `test/conftest.py:410 (self_collision_bot_world)`, `test/conftest.py:397 (self_collision_bot_world)` (+88 more)

#### `ScrewAxisConnection.create_prismatic_screw_axis`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L266-L272`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L266-L272) (7 LOC)

```python
@classmethod
def create_prismatic_screw_axis(cls, *, axis: Vector3) -> ScrewAxis
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `axis`: `Vector3` — The unit vector the child translates along, in the connection frame.

**Returns:** `ScrewAxis` — The screw axis of a prismatic connection, such as a drawer's.

**Implementation Details:**
- Key calls: `ScrewAxis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 52)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:102 (SdfJointType.create_screw_axis)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:681 (MJCFParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:336 (URDFParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:246 (USDPhysicsJointType.create_screw_axis)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:817 (KitchenEnvironment._drawer_slide_specification)`, `semantic_digital_twin/src/semantic_digital_twin/testing.py:101 (world_setup)`
- Test references: `test/conftest.py:791 (_elevator_world_setup)`, `test/conftest.py:771 (_elevator_world_setup)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1242 (test_elevator_navigation_needs_a_cabin_that_can_move)`, `test/coraplex_test/test_plan/test_node_json_round_trips.py:266 (_elevator_navigation)`, `test/coraplex_test/test_plan/test_node_json_round_trips.py:253 (_elevator_navigation)` (+47 more)

#### `ScrewAxisConnection.create_helical_screw_axis`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L275-L289`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L275-L289) (15 LOC)

```python
@classmethod
def create_helical_screw_axis(cls, *, axis: Vector3, pitch: float) -> ScrewAxis
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `axis`: `Vector3` — The unit vector the child rotates about and translates along, in the connection frame.
- `pitch`: `float` — How far the child advances along `axis` per revolution, in meters, as the pitch of a single-start thread :cite:p:`wikipedia_screw_thread` (section "Lead, pitch, and starts"); negative for a left-handed thread. The pitch of :cite:t:`lynch2017modern` is per radian: `pitch / (2 * pi)`.

**Returns:** `ScrewAxis` — The screw axis of a helical connection, such as a bottle cap's.

**Implementation Details:**
- Key calls: `ScrewAxis`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (15 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 15)
- Test references: `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1333 (TestArticulateGraspedMechanism.test_unscrew_and_tighten_bottle_cap)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:379 (test_screw_connection_json_serialization_with_world)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:246 (_add_screw_connection)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:416 (test_copy_with_new_parent_keeps_name)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:684 (test_a_connection_survives_a_json_round_trip)` (+10 more)

#### `ScrewAxisConnection.create_with_dofs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L292-L342`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L292-L342) (51 LOC)

```python
@classmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None, multiplier: float=1.0, offset: float=0.0, dof_limits: DegreeOfFreedomLimits | None=None, dynamics: JointDynamics | None=None, screw_axis: ScrewAxis) -> Self
```

**Explanation:** Factory that creates a fresh `DegreeOfFreedom` named `dof/<connection name>` (with optional limits), registers it via `world.add_degree_of_freedom`, and returns a `ScrewAxisConnection` bound to it with the given screw axis, multiplier, offset and `JointDynamics` (frictionless default). The name defaults to `_generate_default_name(parent, child)`. Used by parsers and tests to build revolute/prismatic/helical joints.

**Contract (Docstring):** Creates and returns a screw axis connection with its single degree of freedom
added to `world`.

**Parameters:**
- `world`: `World` — The world in which to add the degree of freedom.
- `parent`: `KinematicStructureEntity` — The parent kinematic structure entity.
- `child`: `KinematicStructureEntity` — The child kinematic structure entity.
- `name`: `PrefixedName | None` = `None` — Optional specific name for the connection. If not provided, a default name is generated based on the parent and child.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the connection relative to its parent.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the child relative to the connection.
- `multiplier`: `float` = `1.0` — A scaling factor applied to the degree of freedom's motion.
- `offset`: `float` = `0.0` — A constant offset applied to the degree of freedom's motion.
- `dof_limits`: `DegreeOfFreedomLimits | None` = `None` — Optional limits for the generated degree of freedom.
- `dynamics`: `JointDynamics | None` = `None` — The dynamic properties of the joint. Frictionless and undamped if None.
- `screw_axis`: `ScrewAxis` — How the child's pose changes per unit of position, see `screw_axis`.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `JointDynamics`, `world.add_degree_of_freedom`, `DegreeOfFreedom`, `PrefixedName`, `str`, `cls._generate_default_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 75)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:466 (Sage10kObject.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1130 (MobileBase.create_drive)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:216 (ConnectionSpecification.connect)`
- Test references: `test/conftest.py:279 (mini_world)`, `test/conftest.py:446 (self_collision_bot_world)`, `test/conftest.py:432 (self_collision_bot_world)`, `test/conftest.py:409 (self_collision_bot_world)`, `test/conftest.py:396 (self_collision_bot_world)` (+70 more)

#### `ScrewAxisConnection.add_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L344-L376`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L344-L376) (33 LOC)

```python
def add_to_world(self, *, world: World) -> None
```

**Explanation:** Extends `WorldEntity.add_to_world` by building the symbolic joint transform from the screw axis: rotation uses Rodrigues' formula applied to each unit axis (`axis + ω×axis·sinθ + ω×(ω×axis)·(1−cosθ)`), and translation is `v·θ + (ω×v)(1−cosθ) + ω×(ω×v)(θ−sinθ)`, where θ is the effective DOF position. The result is stored in `self._kinematics` as a `HomogeneousTransformationMatrix` with the child as child frame.

**Contract (Docstring):** Extends `WorldEntity.add_to_world` by building the motion along
`screw_axis` from the position, as `The transformation matrix
<https://cram2.github.io/cognitive_robot_abstract_machine/semantic_digital_twin/examples/screw_axis_connections.html#the-transformation-matrix>`__
explains.

**Parameters:**
- `world`: `World` — The world this entity becomes part of.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._kinematics`
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `RotationMatrix`, `sm.hstack`, `Point3`, `rotation.cross`, `Vector3.X`, `Vector3.Y`, `Vector3.Z`, `sm.cos`, `sm.sin` (+2 more)
- Raises: `AlreadyBelongsToAWorldError` (If this entity belongs to another world, which has to release it first. Re-registering it would leave it in the previous world's lookup table under a world it no longer reports.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:435 (ProcthorWall.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:697 (ProcTHORParser.import_rooms)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:731 (ProcTHORParser.import_walls_and_doors)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1423 (test_adding_an_entity_that_belongs_to_another_world_raises)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1436 (test_adding_an_entity_to_the_world_it_belongs_to_re_registers_it)`

#### `ScrewAxisConnection.position_for_translation`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L378-L392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L378-L392) (15 LOC)

```python
def position_for_translation(self, *, distance: float) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `distance`: `float` — How far the child is to advance along the direction of the screw axis, in meters; negative to move it back.

**Returns:** `float` — The position at which the child has advanced `distance` from its pose at position zero, which is also the change of position that advances it by `distance`.

**Implementation Details:**
- Key calls: `float`, `self.screw_axis.translation_per_unit_position.dot`, `ScrewAxisWithoutTranslationError`
- Raises: `ScrewAxisWithoutTranslationError` (if the child does not advance.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1395 (TestArticulateGraspedMechanism.test_unscrew_and_tighten_bottle_cap)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:1140 (test_position_for_translation_advances_the_child_by_that_distance)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:1167 (test_position_for_translation_of_a_revolute_connection_raises)`

#### `ScrewAxisConnection.connection_T_frame_on_axis`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L395-L404`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L395-L404) (10 LOC)

```python
@property
def connection_T_frame_on_axis(self) -> HomogeneousTransformationMatrix
```

**Explanation:** The pose, relative to the connection frame, of the frame of the same orientation
whose origin is the point of the screw axis closest to the connection frame's
origin; the connection frame itself for an axis through that origin, or for a
child that does not rotate, whose axis has no line.

**Returns:** `HomogeneousTransformationMatrix` — Returns `HomogeneousTransformationMatrix.from_point_rotation_matrix(point=self.screw_axis.axis_point_closest_to_origin)`.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:793 (ConnectionScrewAxisConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:422 (ScrewAxisConnection.move_connection_frame_onto_axis)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:1047 (test_moving_the_connection_frame_onto_the_axis_keeps_the_motion)`

#### `ScrewAxisConnection.move_connection_frame_onto_axis`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L406-L444`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L406-L444) (39 LOC)

```python
def move_connection_frame_onto_axis(self) -> Self
```

**Explanation:** Normalizes the connection so its frame lies on the screw axis (as parsed URDF joints have it). If the axis already passes through the origin it returns `self`; otherwise it `replace`s the dataclass with `parent_T_connection` post-multiplied by `connection_T_frame_on_axis`, the child transform pre-multiplied by its inverse, and a recomputed screw axis (pure rotation × translation_per_radian), then swaps it into the world within `modify_world()`. Test-only today.

**Contract (Docstring):** Replaces this connection, in its world, by one whose connection frame lies on the
screw axis, as parsed joints have it, and which moves the child exactly as this
one does: `parent_T_connection_expression` moves by
`connection_T_frame_on_axis`, `connection_T_child_expression` by its
inverse, and the screw axis keeps its direction and its pitch through the moved
frame's origin. The replacement keeps the name and the degree of freedom. A
connection whose screw axis already passes through its frame's origin is left as
it is, without a model change.

**Returns:** `Self` — The replacement, or this connection if it is left as it is.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.remove_connection`, `world.add_connection`, `replace`, `PrefixedName`, `connection_T_frame_on_axis.inverse`, `ScrewAxis`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:870 (test_builder_puts_a_hinge_off_the_connection_origin_on_its_axis)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:1039 (test_moving_the_connection_frame_onto_the_axis_keeps_the_motion)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:1092 (test_moving_the_connection_frame_of_a_connection_already_on_its_axis_changes_nothing)`

#### `ScrewAxisConnection.smallest_rotation_per_unit_position`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L447-L455`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L447-L455) (9 LOC)

```python
@classproperty
def smallest_rotation_per_unit_position(cls) -> float
```

**Explanation:** Radians per unit of position up to which the child counts as not rotating.

A normalized screw axis rotates the child by one radian per unit of position or
not at all, so this only absorbs rounding errors, up to the same tolerance as
the normalization.

**Returns:** `float` — Returns `ScrewAxis.normalization_tolerance`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:498 (ScrewAxisConnection._rotates_child)`

#### `ScrewAxisConnection.smallest_advance_per_radian`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L458-L465`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L458-L465) (8 LOC)

```python
@classproperty
def smallest_advance_per_radian(cls) -> float
```

**Explanation:** Meters per radian below which a rotating child counts as not advancing along the
axis: a micrometer, about 6 micrometers per revolution, far below the pitch of any
thread and far above rounding errors, such as those of a screw axis estimated
from observed poses.

**Returns:** `float` — Returns `1e-06`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:515 (ScrewAxisConnection._advances_child)`

#### `ScrewAxisConnection.behaves_like_a_revolute_connection`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L468-L473`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L468-L473) (6 LOC)

```python
@property
def behaves_like_a_revolute_connection(self) -> bool
```

**Explanation:** True when the screw axis rotates the child but advances it along the axis by less than `smallest_advance_per_radian`, i.e. a pure revolute joint. Exporters and consumers use it to classify a generic screw joint as revolute.

**Contract (Docstring):** Whether the child only rotates about the axis, advancing along it by less than
`smallest_advance_per_radian`.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 26)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:168 (TaskWithJointsUnwound.unwindable)`, `giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py:47 (JointPositionReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:62 (JointPositionList.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:699 (doors_with_a_handle)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:736 (doors_without_a_handle)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr_defs.py:118 (conditions_317079062995625045064213599855869838805.world_holds_hinges)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:170 (TestJointGoals.test_joint_goal)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:247 (TestJointParsing.test_revolute_joint_becomes_revolute_connection)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:82 (test_parse_connects_a_revolute_joint)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:360 (test_component_parser_connects_a_link_inside_a_component_to_the_component)`, `test/semantic_digital_twin_test/test_artvip/test_loader.py:75 (test_door_cabinet_builds_a_tree_with_one_hinge)` (+21 more)

#### `ScrewAxisConnection.behaves_like_a_prismatic_connection`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L476-L481`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L476-L481) (6 LOC)

```python
@property
def behaves_like_a_prismatic_connection(self) -> bool
```

**Explanation:** Whether the child only translates along the axis, rotating by no more than
`smallest_rotation_per_unit_position`.

**Returns:** `bool` — Returns `not self._rotates_child`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 32)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1818 (MujocoScrewAxisJointConverter._post_convert)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:414 (ControlLoopFixture.moving_connection)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:550 (TestRealWorldUpdatesDuringAMotion.test_a_state_update_reaches_the_running_motion)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:307 (TestJointParsing.test_prismatic_joint_becomes_prismatic_connection)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:90 (test_parse_connects_a_prismatic_joint)`, `test/semantic_digital_twin_test/test_artvip/test_loader.py:94 (test_drawer_cabinet_builds_a_tree_with_two_slides)` (+27 more)

#### `ScrewAxisConnection.behaves_like_a_helical_connection`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L484-L489`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L484-L489) (6 LOC)

```python
@property
def behaves_like_a_helical_connection(self) -> bool
```

**Explanation:** Whether the child rotates about the axis and advances along it at once, by at
least `smallest_advance_per_radian`, as a thread does.

**Returns:** `bool` — Returns `self._rotates_child and self._advances_child`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1807 (MujocoScrewAxisJointConverter._post_convert)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:862 (test_screw_axis_connection_behaves_like_the_connection_its_screw_axis_describes)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:998 (test_a_hinge_off_the_connection_origin_behaves_like_a_revolute_connection)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:229 (TestFactories.test_bottle_cap_on_screw_factory)`

#### `ScrewAxisConnection._rotates_child`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L492-L499`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L492-L499) (8 LOC)

```python
@property
def _rotates_child(self) -> bool
```

**Explanation:** Whether the position rotates the child by more than
`smallest_rotation_per_unit_position`.

**Returns:** `bool` — Returns `self.screw_axis.turns_body(tolerance=self.smallest_rotation_per_unit_position)`.

**Implementation Details:**
- Key calls: `self.screw_axis.turns_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:473 (ScrewAxisConnection.behaves_like_a_revolute_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:481 (ScrewAxisConnection.behaves_like_a_prismatic_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:489 (ScrewAxisConnection.behaves_like_a_helical_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:511 (ScrewAxisConnection._advances_child)`

#### `ScrewAxisConnection._advances_child`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L502-L516`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L502-L516) (15 LOC)

```python
@property
def _advances_child(self) -> bool
```

**Explanation:** Whether the child advances along the axis: by at least
`smallest_advance_per_radian` per radian if it rotates, and always if it
does not, since its normalized screw axis then only translates it.

Unlike whether the point at the frame's origin moves, this holds wherever the
axis lies.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `bool`, `abs`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:387 (ScrewAxisConnection.position_for_translation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:473 (ScrewAxisConnection.behaves_like_a_revolute_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:489 (ScrewAxisConnection.behaves_like_a_helical_connection)`

### Class `Connection6DoF`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L520-L692`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L520-L692) | **Bases:** `Connection` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

Has full 6 degrees of freedom, that cannot be actively controlled.

Useful for synchronizing with transformations from external providers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `DegreeOfFreedom` | `field(kw_only=True)` | Displacement of child KinematicStructureEntity with respect to parent KinematicStructureEntity along the x-axis. |
| `y` | `DegreeOfFreedom` | `field(kw_only=True)` | Displacement of child KinematicStructureEntity with respect to parent KinematicStructureEntity along the y-axis. |
| `z` | `DegreeOfFreedom` | `field(kw_only=True)` | Displacement of child KinematicStructureEntity with respect to parent KinematicStructureEntity along the z-axis. |
| `qx` | `DegreeOfFreedom` | `field(kw_only=True)` |  |
| `qy` | `DegreeOfFreedom` | `field(kw_only=True)` |  |
| `qz` | `DegreeOfFreedom` | `field(kw_only=True)` |  |
| `qw` | `DegreeOfFreedom` | `field(kw_only=True)` | Rotation of child KinematicStructureEntity with respect to parent KinematicStructureEntity represented as a quaternion. |

#### `Connection6DoF.add_to_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L554-L575`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L554-L575) (22 LOC)

```python
def add_to_world(self, *, world: World)
```

**Explanation:** Extends `WorldEntity.add_to_world` by building the pose from the
translation and quaternion degrees of freedom.

**Parameters:**
- `world`: `World` — The world this entity becomes part of.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._kinematics`
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Quaternion`, `Point3`, `super().add_to_world`, `super`
- Raises: `AlreadyBelongsToAWorldError` (If this entity belongs to another world, which has to release it first. Re-registering it would leave it in the previous world's lookup table under a world it no longer reports.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1423 (test_adding_an_entity_that_belongs_to_another_world_raises)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1436 (test_adding_an_entity_to_the_world_it_belongs_to_re_registers_it)`

#### `Connection6DoF.create_with_dofs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L578-L643`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L578-L643) (66 LOC)

```python
@classmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None) -> Self
```

**Explanation:** Factory classmethod that instantiates a free-floating `Connection6DoF` between `parent` and `child` while creating and registering seven `DegreeOfFreedom` instances (`x`, `y`, `z`, `qx`, `qy`, `qz`, `qw`) in `world`. It generates a default connection name if `name` is omitted, prefixes each DOF with the stringified connection name, and initializes the `qw` state position to `1.0` so the starting orientation is a valid unit identity quaternion. Widely used across `coraplex`, `experiments`, and `robokudo` to spawn movable objects and robots in a world.

**Contract (Docstring):** Creates an instance of the class with automatically generated degrees of freedom
(DoFs) for the provided parent and child kinematic entities within the specified
world.

This method initializes and adds the required degrees of freedom to the world,
and sets their properties accordingly. It generates a name for the connection if
none is provided, and ensures valid initial state for relevant degrees of freedom.

**Parameters:**
- `world`: `World` — The World object where the degrees of freedom are added and modified.
- `parent`: `KinematicStructureEntity` — The KinematicStructureEntity serving as the parent.
- `child`: `KinematicStructureEntity` — The KinematicStructureEntity serving as the child.
- `name`: `PrefixedName | None` = `None` — An optional PrefixedName for the connection. If None, it will be auto-generated based on the parent and child names.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Optional transformation matrix specifying the connection relationship between parent and the connection.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Optional transformation matrix specifying the connection relationship between the connection and its child entities

**Returns:** `Self` — A new instance of the class representing the parent-child connection with automatically defined degrees of freedom.

**Implementation Details:**
- Key calls: `cls`, `world.add_degree_of_freedom`, `DegreeOfFreedom`, `PrefixedName`, `str`, `cls._generate_default_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (14 sites) (cross-pkg: 14, intra-pkg: 17, dynamic: 3, tests: 81)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:405 (MontessoriScene._stand_piece)`, `coraplex/src/coraplex/training_environments/training_environment.py:197 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:59 (_build_hsrb_world)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:191 (RelationalCircuitExperimentObject2D.spawn)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:144 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:123 (WorldDescriptor.__init__)` (+8 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:559 (GazeboParser.attach_unjointed_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:402 (GraspClutter6DScene._create_object_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:653 (MJCFParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:303 (URDFParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:718 (USDStageParser._add_free_body)`, `semantic_digital_twin/src/semantic_digital_twin/testing.py:122 (world_setup)` (+11 more)
- Test references: `test/conftest.py:561 (world_with_urdf_factory)`, `test/conftest.py:556 (world_with_urdf_factory)`, `test/coraplex_test/test_approach_sequence.py:63 (boxed_pr2_world)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:121 (robot_setup)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:113 (robot_setup)` (+76 more)

#### `Connection6DoF.passive_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L646-L647`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L646-L647) (2 LOC)

```python
@property
def passive_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Returns all seven degrees of freedom (`x`, `y`, `z`, `qx`, `qy`, `qz`, `qw`) as passive DOFs. Because a 6-DoF free joint is unactuated in the kinematic tree (typically updated by simulation or perception rather than joint controllers), none of its DOFs are reported as active.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 8)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.passive_dofs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2078 (MujocoSingleJoint.home_joint_positions)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:864 (World.passive_degrees_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2149 (World.move_branch)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:609 (test_create_with_dofs_registers_the_six_dof_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:610 (test_create_with_dofs_registers_the_six_dof_state)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2341 (test_move_branch_preserves_free_connection_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2349 (test_move_branch_preserves_free_connection_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2377 (test_move_branch_resets_free_connection_derivatives)` (+3 more)

#### `Connection6DoF.origin`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L650-L651`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L650-L651) (2 LOC)

```python
@property
def origin(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Returns the current parent-to-child `HomogeneousTransformationMatrix` of this 6-DoF connection by delegating to `Connection.origin`. The returned transform evaluates `parent_T_connection_expression @ _kinematics @ connection_T_child_expression` using the current world state.

**Returns:** `HomogeneousTransformationMatrix` — The relative transform between the parent and child frame.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 21, tests: 68)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.origin`, `semantic_digital_twin.world_description.world_entity.Connection.origin[setter]`
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:204 (CameraInterface.bind_world_T_camera)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:563 (GazeboParser.attach_unjointed_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:723 (USDStageParser._add_free_body)`
- Test references: `test/conftest.py:569 (world_with_urdf_factory)`, `test/conftest.py:572 (world_with_urdf_factory)`, `test/conftest.py:1027 (pr2_apartment_world)`, `test/coraplex_test/test_approach_sequence.py:67 (boxed_pr2_world)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:760 (stretch_reaching_milk_from)` (+63 more)

#### `Connection6DoF.origin[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L654-L692`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L654-L692) (39 LOC)

```python
@origin.setter
def origin(self, transformation: HomogeneousTransformationMatrix) -> None
```

**Explanation:** Updates the 6-DoF connection's pose so that its resulting parent-to-child origin matches `transformation`. It transforms `transformation` into `self.parent` via `self._world.transform`, un-composes the fixed `parent_T_connection_expression` and `connection_T_child_expression` offsets via `_calculate_local_kinematics`, and extracts position and quaternion components. All seven DOF position writes (`x`, `y`, `z`, `qx`, `qy`, `qz`, `qw`) and `self._world.notify_state_change()` are executed atomically under `self._world._world_lock` so concurrent observers (such as physics simulators) never read a half-updated pose.

**Contract (Docstring):** Set this connection's parent-to-child origin.

The origin is ``parent_T_connection_expression @ _kinematics @
connection_T_child_expression`, of which only `_kinematics`` is DOF-backed;
the other two are fixed at connection creation. So `transformation` is first
converted into the parent frame and then un-composed with those constants, to
find the DOF state that makes the *resulting* origin equal `transformation`,
rather than writing `transformation` in as `_kinematics` directly.

The degree-of-freedom writes and the notification they trigger are held
together under `World._world_lock`. They form one logical pose
change, and an observer that reads or writes the state between them --
such as a running physics simulator syncing its own values back into
the world -- would otherwise see, and be able to overwrite, a pose that
is only half applied.

**Parameters:**
- `transformation`: `HomogeneousTransformationMatrix` — The desired parent-to-child origin. Must carry a reference frame (`World.transform` raises `krrood_spatial_math.exceptions.MissingReferenceFrameError` otherwise); does not need to already be expressed in the parent frame. Other spatial types (e.g. `Pose`) must be converted with their own `homogeneous_matrix` before being assigned here.

**Returns:** `None` — The relative transform between the parent and child frame.

**Implementation Details:**
- Key calls: `self._world.notify_state_change`, `self._calculate_local_kinematics`, `self._world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 21, tests: 68)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.origin`, `semantic_digital_twin.world_description.world_entity.Connection.origin[setter]`
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:204 (CameraInterface.bind_world_T_camera)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:563 (GazeboParser.attach_unjointed_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:723 (USDStageParser._add_free_body)`
- Test references: `test/conftest.py:569 (world_with_urdf_factory)`, `test/conftest.py:572 (world_with_urdf_factory)`, `test/conftest.py:1027 (pr2_apartment_world)`, `test/coraplex_test/test_approach_sequence.py:67 (boxed_pr2_world)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:760 (stretch_reaching_milk_from)` (+63 more)

### Class `WheeledDrive`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L696-L762`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L696-L762) | **Bases:** `ActiveConnection`, `HasUpdateState`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 15 prod, 2 test

Superclass for connections that describe a drive, e.g., an omnidirectional drive or
a differential drive.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `DegreeOfFreedom` | `field(kw_only=True)` | Passive DoFs describing the measured odometry in x with respect to parent frame. |
| `y` | `DegreeOfFreedom` | `field(kw_only=True)` | Passive DoFs describing the measured odometry in y with respect to parent frame. |
| `roll` | `DegreeOfFreedom` | `field(kw_only=True)` | Passive DoF describing the measured odometry in roll using the IMU sensor. |
| `pitch` | `DegreeOfFreedom` | `field(kw_only=True)` | Passive DoF describing the measured odometry in pitch using the IMU sensor. |
| `yaw` | `DegreeOfFreedom` | `field(kw_only=True)` | Active DoF describing rotation around the robot's z-axis. |

#### `WheeledDrive.origin`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L728-L729`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L728-L729) (2 LOC)

```python
@property
def origin(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Returns the current parent-to-child `HomogeneousTransformationMatrix` of this wheeled drive connection by delegating to `Connection.origin`. Used by motion controllers and scene setup code to read the base pose of mobile robots.

**Returns:** `HomogeneousTransformationMatrix` — The relative transform between the parent and child frame.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 2, tests: 9)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.origin`, `semantic_digital_twin.world_description.world_entity.Connection.origin[setter]`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:143 (SetOdometry.on_start)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:596 (test_compute_relative_pose_both)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:966 (test_copy_world)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1165 (test_copy_connections)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1171 (test_copy_connections)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1174 (test_copy_connections)` (+4 more)

#### `WheeledDrive.origin[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L732-L762`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L732-L762) (31 LOC)

```python
@origin.setter
def origin(self, transformation: NpMatrix4x4 | HomogeneousTransformationMatrix) -> None
```

**Explanation:** Sets the planar pose of a wheeled drive connection to match `transformation` by un-composing fixed connection offsets via `_calculate_local_kinematics` and extracting `position.x`, `position.y`, and `yaw` (ignoring `z`, `roll`, and `pitch` since a planar drive cannot reach them). Writes `x`, `y`, and `yaw` into `self._world.state` and calls `self._world.notify_state_change()` atomically under `self._world._world_lock`.

**Contract (Docstring):** Overwrites the origin of the connection.

The origin is ``parent_T_connection_expression @ _kinematics @
connection_T_child_expression`, of which only `_kinematics`` is degree of
freedom backed, so `transformation` is un-composed with the other two to find
the drive's state that produces it.

> **Warning:** Ignores z position, pitch, and roll values, because a drive cannot
    reach them.

The degree-of-freedom writes and the notification they trigger are held
together under `World._world_lock`. They form one logical pose
change, and an observer that reads or writes the state between them --
such as a running physics simulator syncing its own values back into
the world -- would otherwise see, and be able to overwrite, a pose that
is only half applied.

**Parameters:**
- `transformation`: `NpMatrix4x4 | HomogeneousTransformationMatrix` — The desired parent-to-child origin.

**Returns:** `None` — The relative transform between the parent and child frame.

**Implementation Details:**
- Key calls: `self._world.notify_state_change`, `self._calculate_local_kinematics`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 2, tests: 9)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.origin`, `semantic_digital_twin.world_description.world_entity.Connection.origin[setter]`
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:143 (SetOdometry.on_start)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:596 (test_compute_relative_pose_both)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:966 (test_copy_world)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1165 (test_copy_connections)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1171 (test_copy_connections)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1174 (test_copy_connections)` (+4 more)

### Class `OmniDrive`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L766-L933`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L766-L933) | **Bases:** `WheeledDrive` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A connection describing an omnidirectional drive.

It can rotate about its z-axis and drive on the x-y plane simultaneously.
- x/y: Passive dofs describing the measured odometry with respect to parent frame.
    We assume that the robot can't fly, and we can't measure its z-axis position, so z=0.
    The odometry sensors typically provide velocity measurements with respect to the child frame,
    therefore the velocity values of x/y must stay 0.
- x_vel/y_vel: The measured and commanded velocity is represented with respect to the child frame with these
    active dofs. It must be ensured that their position values stay 0.
- roll/pitch: Some robots, like the PR2, have sensors to measure pitch and roll using an IMU,
    we therefore have passive dofs for them.
- yaw: Since the robot can only rotate about its z-axis, we don't need different dofs for position and velocity of yaw.
    They are combined into one active dof.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x_velocity` | `DegreeOfFreedom` | `field(kw_only=True)` | Active DoF describing the measured and commanded velocity in x.  Represented with respect to the child frame. |
| `y_velocity` | `DegreeOfFreedom` | `field(kw_only=True)` | Active DoF describing the measured and commanded velocity in y.  Represented with respect to the child frame. |

#### `OmniDrive.add_to_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L797-L820`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L797-L820) (24 LOC)

```python
def add_to_world(self, *, world: World)
```

**Explanation:** Extends `WorldEntity.add_to_world` by building the planar pose and the
velocity frames from the degrees of freedom.

**Parameters:**
- `world`: `World` — The world this entity becomes part of.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._kinematics`
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`, `super().add_to_world`, `super`
- Raises: `AlreadyBelongsToAWorldError` (If this entity belongs to another world, which has to release it first. Re-registering it would leave it in the previous world's lookup table under a world it no longer reports.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1423 (test_adding_an_entity_that_belongs_to_another_world_raises)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1436 (test_adding_an_entity_to_the_world_it_belongs_to_re_registers_it)`

#### `OmniDrive.create_with_dofs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L823-L909`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L823-L909) (87 LOC)

```python
@classmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None, translation_velocity_limits: float=0.6, rotation_velocity_limits: float=0.5) -> Self
```

**Explanation:** Factory classmethod that constructs an omnidirectional mobile base `OmniDrive` between `parent` and `child` and registers seven DOFs in `world`: passive pose DOFs (`x`, `y`, `roll`, `pitch`) and velocity/yaw DOFs (`yaw`, `x_vel`, `y_vel`). It applies symmetric velocity bounds via `DegreeOfFreedomLimits.from_position_range_and_speed` using `translation_velocity_limits` (default `0.6`) and `rotation_velocity_limits` (default `0.5`). Used across `coraplex` and `semantic_digital_twin` robot builders for holonomic mobile bases.

**Contract (Docstring):** Creates an instance of the class with automatically generated degrees of freedom
(DOFs) for translation on the x and y axes, rotation along roll, pitch, and yaw
axes, and velocity limits for translation and rotation.

This method modifies the provided world to add all required degrees of freedom
and their limits, based on the provided settings. Names for the degrees of
freedom are auto-generated using the stringified version of the provided name or
its default setting.

**Parameters:**
- `world`: `World` — The world where the configuration is being applied, and degrees of freedom are added.
- `parent`: `KinematicStructureEntity` — The parent kinematic structure entity.
- `child`: `KinematicStructureEntity` — The child kinematic structure entity.
- `name`: `PrefixedName | None` = `None` — Name of the connection. If None, it will be auto-generated.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Transformation matrix representing the relative position/orientation of the child to the parent. Default is Identity.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Transformation matrix representing the relative position/orientation of the child to the connection. Default is Identity.
- `translation_velocity_limits`: `float` = `0.6` — The velocity limit applied to the translation degrees of freedom (default is 0.6).
- `rotation_velocity_limits`: `float` = `0.5` — The velocity limit applied to the rotation degrees of freedom (default is 0.5).

**Returns:** `Self` — An instance of the class with the auto-generated DOFs incorporated.

**Implementation Details:**
- Key calls: `cls`, `world.add_degree_of_freedom`, `DegreeOfFreedom`, `PrefixedName`, `DegreeOfFreedomLimits.from_position_range_and_speed`, `str`, `cls._generate_default_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 3, dynamic: 0, tests: 16)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`
- Cross-package callers: `coraplex/src/coraplex/testing.py:119 (setup_world)`, `coraplex/src/coraplex/training_environments/training_environment.py:202 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:63 (_build_hsrb_world)`, `experiments/src/experiments/robocasa_kitchen_demo.py:348 (_spawn_robot_and_prepare_pick_up)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:52 (create_hsrb_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/testing.py:306 (two_arm_robot_world)`, `semantic_digital_twin/src/semantic_digital_twin/testing.py:325 (pr2_world)`
- Test references: `test/conftest.py:342 (cylinder_bot_world)`, `test/conftest.py:561 (world_with_urdf_factory)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:287 (test_external_collision_avoidance_battle)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:277 (test_external_collision_avoidance_battle)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:238 (add_drive)` (+11 more)

#### `OmniDrive.active_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L912-L913`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L912-L913) (2 LOC)

```python
@property
def active_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Returns the three controllable degrees of freedom for an omnidirectional base: `[self.x_velocity, self.y_velocity, self.yaw]`. Motion planners and QP controllers query this property to determine which DOFs receive velocity/yaw commands.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 13, tests: 15)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.active_dofs`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/training_environments/training_environment.py:208 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:65 (_build_hsrb_world)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:459 (JointGroupVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:551 (DriveVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:44 (GarmiGiskard.setup)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2077 (MujocoSingleJoint.home_joint_positions)` (+7 more)
- Test references: `test/conftest.py:346 (cylinder_bot_world)`, `test/conftest.py:522 (cylinder_bot_diff_world)`, `test/conftest.py:567 (world_with_urdf_factory)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:297 (test_external_collision_avoidance_battle)`, `test/giskardpy_test/test_ros2_stuff/test_garmi_configs.py:31 (test_garmi_giskard_weights_the_velocity_of_its_base)` (+10 more)

#### `OmniDrive.passive_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L916-L917`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L916-L917) (2 LOC)

```python
@property
def passive_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Returns the four passive pose degrees of freedom `[self.x, self.y, self.roll, self.pitch]` of the omnidirectional base. These DOFs reflect integrated or sensed base pose rather than directly actuated command variables.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 8)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.passive_dofs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2078 (MujocoSingleJoint.home_joint_positions)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:609 (test_create_with_dofs_registers_the_six_dof_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:610 (test_create_with_dofs_registers_the_six_dof_state)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2341 (test_move_branch_preserves_free_connection_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2349 (test_move_branch_preserves_free_connection_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2377 (test_move_branch_resets_free_connection_derivatives)` (+3 more)

#### `OmniDrive.update_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L919-L930`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L919-L930) (12 LOC)

```python
def update_state(self, dt: float) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.connections.HasUpdateState.update_state`):** Allows the connection to update the state of its dofs.

An integration update for active dofs will have happened before this method is
called. Write directly into self._world.state, but don't touch dofs that don't
belong to this connection.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `dt`: `float` — Time passed since last update.

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.sin`, `np.cos`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.connections.HasUpdateState.update_state`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2938 (World.apply_control_commands)`

#### `OmniDrive.get_free_variable_names`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L932-L933`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L932-L933) (2 LOC)

```python
def get_free_variable_names(self) -> list[UUID]
```

**Explanation:** Returns the list of `UUID` identifiers `[self.x.id, self.y.id, self.yaw.id]` representing the planar free configuration variables of the omnidirectional drive. Currently unreferenced in production code.

**Returns:** `list[UUID]`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `DifferentialDrive`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L937-L1073`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L937-L1073) | **Bases:** `WheeledDrive` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 22 prod, 45 test

A connection describing a differential drive.

It can rotate around its z-axis and drive in x-direction. It allows movement in the
x-y plane.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x_velocity` | `DegreeOfFreedom` | `field(kw_only=True)` | Active DoF describing the measured and commanded velocity in x.  Represented with respect to the child frame. |

#### `DifferentialDrive.add_to_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L952-L975`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L952-L975) (24 LOC)

```python
def add_to_world(self, *, world: World)
```

**Explanation:** Extends `WorldEntity.add_to_world` by building the planar pose and the
velocity frames from the degrees of freedom.

**Parameters:**
- `world`: `World` — The world this entity becomes part of.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._kinematics`
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`, `super().add_to_world`, `super`
- Raises: `AlreadyBelongsToAWorldError` (If this entity belongs to another world, which has to release it first. Re-registering it would leave it in the previous world's lookup table under a world it no longer reports.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1423 (test_adding_an_entity_that_belongs_to_another_world_raises)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1436 (test_adding_an_entity_to_the_world_it_belongs_to_re_registers_it)`

#### `DifferentialDrive.create_with_dofs`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L978-L1051`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L978-L1051) (74 LOC)

```python
@classmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None, translation_velocity_limits: float=0.6, rotation_velocity_limits: float=0.5) -> Self
```

**Explanation:** Factory classmethod that constructs a non-holonomic `DifferentialDrive` connection between `parent` and `child` and registers six DOFs in `world`: passive pose DOFs (`x`, `y`, `roll`, `pitch`) and active command DOFs (`yaw`, `x_vel`). Unlike `OmniDrive`, it omits `y_vel` because a differential drive cannot translate laterally; velocity limits are attached to `x_vel` and `yaw` via `DegreeOfFreedomLimits.from_position_range_and_speed`.

**Contract (Docstring):** Creates an instance of the class with automatically generated DoFs for
translation on the x-axis, rotation along roll, pitch, and yaw axes, and
velocity limits for translation and rotation.

**Parameters:**
- `world`: `World` — The world where the configuration is being applied, and degrees of freedom are added.
- `parent`: `KinematicStructureEntity` — The parent kinematic structure entity.
- `child`: `KinematicStructureEntity` — The child kinematic structure entity.
- `name`: `PrefixedName | None` = `None` — Name of the connection. If None, it will be auto-generated.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Transformation matrix representing the relative position/orientation of the child to the parent. Default is Identity.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Transformation matrix representing the relative position/orientation of the child to the connection. Default is Identity.
- `translation_velocity_limits`: `float` = `0.6` — The velocity limit applied to the translation degrees of freedom (default is 0.6).
- `rotation_velocity_limits`: `float` = `0.5` — The velocity limit applied to the rotation degrees of freedom (default is 0.5).

**Returns:** `Self` — An instance of the class with the auto-generated DOFs incorporated.

**Implementation Details:**
- Key calls: `cls`, `world.add_degree_of_freedom`, `DegreeOfFreedom`, `PrefixedName`, `DegreeOfFreedomLimits.from_position_range_and_speed`, `str`, `cls._generate_default_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`
- Test references: `test/conftest.py:518 (cylinder_bot_diff_world)`, `test/conftest.py:561 (world_with_urdf_factory)`, `test/giskardpy_test/test_ros2_tools/test_command_publishing.py:238 (add_drive)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:54 (_servoed_rover)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:46 (_add_drive)` (+6 more)

#### `DifferentialDrive.active_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L1054-L1055`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L1054-L1055) (2 LOC)

```python
@property
def active_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Returns the two controllable degrees of freedom `[self.x_velocity, self.yaw]` for a differential-drive mobile base. Controllers use this list to build linear-forward and angular-yaw command interfaces.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 15)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.active_dofs`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:459 (JointGroupVelocityCommandPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:551 (DriveVelocityCommandPublisher.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2077 (MujocoSingleJoint.home_joint_positions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2213 (MujocoWheeledDriveJoints.servoed)`, `semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:491 (StretchMobileBase.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:347 (TiagoLeftArm.setup_hardware_interfaces)` (+3 more)
- Test references: `test/conftest.py:346 (cylinder_bot_world)`, `test/conftest.py:522 (cylinder_bot_diff_world)`, `test/conftest.py:567 (world_with_urdf_factory)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2480 (TestDiffDriveBaseGoal.test_a_base_moved_onto_a_lift_drives_relative_to_the_lift)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:58 (_servoed_rover)` (+10 more)

#### `DifferentialDrive.passive_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L1058-L1059`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L1058-L1059) (2 LOC)

```python
@property
def passive_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Returns the four passive pose degrees of freedom `[self.x, self.y, self.roll, self.pitch]` tracked by the differential drive. These represent the robot's planar position and surface tilt rather than directly commanded inputs.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 8)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.passive_dofs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2078 (MujocoSingleJoint.home_joint_positions)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:609 (test_create_with_dofs_registers_the_six_dof_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:610 (test_create_with_dofs_registers_the_six_dof_state)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2341 (test_move_branch_preserves_free_connection_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2349 (test_move_branch_preserves_free_connection_degrees_of_freedom)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2377 (test_move_branch_resets_free_connection_derivatives)` (+3 more)

#### `DifferentialDrive.update_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L1061-L1070`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L1061-L1070) (10 LOC)

```python
def update_state(self, dt: float) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.connections.HasUpdateState.update_state`):** Allows the connection to update the state of its dofs.

An integration update for active dofs will have happened before this method is
called. Write directly into self._world.state, but don't touch dofs that don't
belong to this connection.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `dt`: `float` — Time passed since last update.

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.sin`, `np.cos`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.connections.HasUpdateState.update_state`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2938 (World.apply_control_commands)`

#### `DifferentialDrive.get_free_variable_names`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:L1072-L1073`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py#L1072-L1073) (2 LOC)

```python
def get_free_variable_names(self) -> list[UUID]
```

**Explanation:** Returns the list of `UUID` identifiers `[self.x.id, self.y.id, self.yaw.id]` corresponding to the planar pose variables of the differential drive. Currently unreferenced in production code.

**Returns:** `list[UUID]`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
