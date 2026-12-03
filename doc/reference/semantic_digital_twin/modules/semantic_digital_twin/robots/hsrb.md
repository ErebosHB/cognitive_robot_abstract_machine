[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.hsrb`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py) (690 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 16 classes, 0 top-level functions, 53 total functions/methods (53 active, 0 test-only, 0 unreferenced)

## Overview

Defines the Toyota `HSRB` mobile manipulator (`HSRB`, `HSRBGripper`, `HSRBJoint`, cameras, torso, arm, and mobile base), including spring-finger open/close joint states, ROS xacro path, and SRDF plus base/wrist collision rules.

> **Module docstring:** The Toyota HSR B robot: its topics, joints, gripper, cameras and other robot parts.

## Contents

- **Classes:** [`HSRBTopic`](#class-hsrbtopic) (0 methods), [`HSRBJoint`](#class-hsrbjoint) (0 methods), [`HSRBLeftFinger`](#class-hsrbleftfinger) (3 methods), [`HSRBRightFinger`](#class-hsrbrightfinger) (3 methods), [`HSRBGripper`](#class-hsrbgripper) (7 methods), [`HSRBHandCamera`](#class-hsrbhandcamera) (3 methods), [`HSRBArm`](#class-hsrbarm) (4 methods), [`HSRBHeadCenterCamera`](#class-hsrbheadcentercamera) (3 methods), [`HSRBHeadLeftCamera`](#class-hsrbheadleftcamera) (3 methods), [`HSRBHeadRightCamera`](#class-hsrbheadrightcamera) (3 methods), [`HSRBHeadRGBDCamera`](#class-hsrbheadrgbdcamera) (3 methods), [`HSRBNeck`](#class-hsrbneck) (4 methods), [`HSRBTorso`](#class-hsrbtorso) (4 methods), [`HSRBBaseLidar`](#class-hsrbbaselidar) (1 methods), [`HSRBMobileBase`](#class-hsrbmobilebase) (7 methods), [`HSRB`](#class-hsrb) (5 methods)

## Classes

### Class `HSRBTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L75-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L75-L84) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Topics the HSRB publishes the state of its parts on, where it does not follow the
conventional name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HSRBJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L87-L113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L87-L113) | **Bases:** `JointName` | **Class references:** 26 prod, 50 test

Names of the HSRB's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed by
them stays a plain mapping of names to positions.

> **Note:** Connections that no controller commands, such as the drive and passive base
    wheels and the hand's distal joints, are left out. The hand's spring joints are
    commanded only in simulation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HSRBLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L117-L135`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L117-L135) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `HSRBLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L118-L119`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L118-L119) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L121-L122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L121-L122) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L125-L135`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L125-L135) (11 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_l_proximal_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_l_distal_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `HSRBRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L139-L157`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L139-L157) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `HSRBRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L140-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L140-L141) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L143-L144`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L143-L144) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L147-L157`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L147-L157) (11 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_r_proximal_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_r_distal_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `HSRBGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L161-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L161-L249) | **Bases:** `EndEffector`, `HasTwoFingers[HSRBLeftFinger, HSRBRightFinger]`, `ServoedRobotPart` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 2 test

The HSR B's two-fingered hand.

#### `HSRBGripper.squeeze`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L169-L175`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L169-L175) (7 LOC)

```python
@classproperty
def squeeze(cls) -> float
```

**Explanation:** Classproperty returning `0.07` m (half of the HSRB hand's 13.7 cm maximum opening) used as the commanded squeeze offset so the motor and finger springs apply grasping force past the object surface.

**Contract (Docstring):** Half the hand's widest opening of 13.7 cm, so the fingers are sent shut: the
hand grips with as much force as its motor builds up from how far it is sent
past what it holds, and its finger springs give way on top of that.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 5)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasTwoFingers.squeeze`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/executors.py:619 (PhysicallySimulatedPlanExecutor._squeeze_of_the_grippers)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:123 (MoveFingersToWidthAction.create_goal)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:121 (MoveFingersToWidthAction.create_goal)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:507 (CloseFingersToObjectWidth.apply)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:1723 (test_the_squeeze_is_handed_on_to_the_fingers)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1740 (test_the_hsr_hand_is_sent_shut_in_a_physical_simulation)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1739 (test_the_hsr_hand_is_sent_shut_in_a_physical_simulation)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1768 (test_the_real_hsr_hand_is_squeezed_as_its_executor_says)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1767 (test_the_real_hsr_hand_is_squeezed_as_its_executor_says)`

#### `HSRBGripper.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L178-L193`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L178-L193) (16 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[JointName, JointDrive]
```

**Explanation:** The hand's motor, which opens and closes both fingers, and the spring of each
finger, which holds its fingertip straight until what the hand grips presses it
back.

**Returns:** `dict[JointName, JointDrive]` — Returns `{HSRBJoint.HAND_MOTOR: JointDrive(gains=ServoGains(stiffness=50.0, damping=5.0, torque_limit=100.0)), HSRBJoint.HAND_LEFT_SPRING_PROXIMAL: spring, HSRBJoint.HAND_RIGHT_SPRING_PROXI`.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

#### `HSRBGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L195-L196`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L195-L196) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L198-L228`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L198-L228) (31 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Constructs and returns the `OPEN` and `CLOSE` `JointState` presets for `HSRBGripper`: `OPEN` sets `HAND_MOTOR` and both proximal finger springs to their upper DOF limits, while `CLOSE` sets `HAND_MOTOR` to `0.0` and both springs to their lower limits.

**Contract (Docstring):** The gripper stands open with its motor and both finger springs at their upper
limits, and closed with its motor at zero and the springs relaxed.

**Returns:** `list[JointState]`

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L231-L232`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L231-L232) (2 LOC)

```python
@property
def approach_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`):** The direction the gripper travels toward an object, expressed in
`tool_frame`.

It is the x-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes.

Read-only property returning `Vector3.Z(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.Z(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.Z`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`

#### `HSRBGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L235-L236`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L235-L236) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.NEGATIVE_Y(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_Y(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_Y`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `HSRBGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L239-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L239-L249) (11 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_palm_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_gripper_tool_frame'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `HSRBHandCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L253-L275`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L253-L275) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `HSRBHandCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L254-L255`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L254-L255) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBHandCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L257-L258`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L257-L258) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBHandCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L261-L275`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L261-L275) (15 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_camera_frame'), camera_model=FieldOfViewCameraModel(angular_extent=FieldOfView(horizontal_angle=0.99483, ver`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `HSRBArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L279-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L279-L333) | **Bases:** `Arm[HSRBGripper]`, `HasSensors[HSRBHandCamera]`, `ServoedRobotPart` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `HSRBArm.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L281-L294`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L281-L294) (14 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[JointName, JointDrive]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`):** What drives each joint of this part, by the joint's name.

Read-only property returning `{HSRBJoint.ARM_FLEX: JointDrive(gains=ServoGains(stiffness=2000.0, damping=200.0, torque_limit=100.0), armature=0.1), HSRBJoint.ARM_ROLL: wrist, HSRBJoint.WRIST_FLEX: wrist, HSRBJo`.

**Returns:** `dict[JointName, JointDrive]` — Returns `{HSRBJoint.ARM_FLEX: JointDrive(gains=ServoGains(stiffness=2000.0, damping=200.0, torque_limit=100.0), armature=0.1), HSRBJoint.ARM_ROLL: wrist, HSRBJoint.WRIST_FLEX: wrist, HSRBJo`.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

#### `HSRBArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L296-L306`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L296-L306) (11 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.get_connection_by_name`, `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L308-L320`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L308-L320) (13 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L323-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L323-L333) (11 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'arm_lift_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'hand_palm_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `HSRBHeadCenterCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L337-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L337-L360) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `HSRBHeadCenterCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L338-L339`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L338-L339) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBHeadCenterCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L341-L342`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L341-L342) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBHeadCenterCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L345-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L345-L360) (16 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_center_camera_frame'), camera_model=FieldOfViewCameraModel(angular_extent=FieldOfView(horizontal_angle=0.994`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `HSRBHeadLeftCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L364-L386`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L364-L386) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `HSRBHeadLeftCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L365-L366`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L365-L366) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBHeadLeftCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L368-L369`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L368-L369) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBHeadLeftCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L372-L386`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L372-L386) (15 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_l_stereo_camera_link'), camera_model=FieldOfViewCameraModel(angular_extent=FieldOfView(horizontal_angle=0.99`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `HSRBHeadRightCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L390-L412`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L390-L412) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `HSRBHeadRightCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L391-L392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L391-L392) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBHeadRightCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L394-L395`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L394-L395) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBHeadRightCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L398-L412`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L398-L412) (15 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_r_stereo_camera_link'), camera_model=FieldOfViewCameraModel(angular_extent=FieldOfView(horizontal_angle=0.99`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `HSRBHeadRGBDCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L416-L439`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L416-L439) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `HSRBHeadRGBDCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L417-L418`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L417-L418) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBHeadRGBDCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L420-L421`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L420-L421) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBHeadRGBDCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L424-L439`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L424-L439) (16 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_rgbd_sensor_link'), camera_model=FieldOfViewCameraModel(angular_extent=FieldOfView(horizontal_angle=0.99483,`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `HSRBNeck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L443-L480`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L443-L480) | **Bases:** `Neck[HSRBHeadCenterCamera, HSRBHeadLeftCamera, HSRBHeadRightCamera, HSRBHeadRGBDCamera]`, `ServoedRobotPart` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `HSRBNeck.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L453-L458`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L453-L458) (6 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[JointName, JointDrive]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`):** What drives each joint of this part, by the joint's name.

Read-only property returning `{HSRBJoint.HEAD_PAN: head, HSRBJoint.HEAD_TILT: head}`.

**Returns:** `dict[JointName, JointDrive]` — Returns `{HSRBJoint.HEAD_PAN: head, HSRBJoint.HEAD_TILT: head}`.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

#### `HSRBNeck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L460-L464`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L460-L464) (5 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.get_connection_by_name`, `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBNeck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L466-L467`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L466-L467) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBNeck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L470-L480`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L470-L480) (11 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_pan_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_tilt_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `HSRBTorso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L484-L531`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L484-L531) | **Bases:** `Torso`, `HasOneArm[HSRBArm]`, `HasNeck[HSRBNeck]`, `ServoedRobotPart` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `HSRBTorso.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L486-L495`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L486-L495) (10 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[JointName, JointDrive]
```

**Explanation:** The arm lift, which the torso lift follows at half its travel.

**Returns:** `dict[JointName, JointDrive]` — Returns `{HSRBJoint.ARM_LIFT: JointDrive(gains=ServoGains(stiffness=10000.0, damping=1000.0, torque_limit=300.0), armature=0.1)}`.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

#### `HSRBTorso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L497-L498`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L497-L498) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBTorso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L500-L520`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L500-L520) (21 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[torso_low, torso_mid, torso_high]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBTorso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L523-L531`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L523-L531) (9 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `HSRBBaseLidar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L535-L556`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L535-L556) | **Bases:** `Lidar` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

The Hokuyo scanner sweeping the floor around the HSRB's base.

#### `HSRBBaseLidar.with_source`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L541-L556`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L541-L556) (16 LOC)

```python
@classmethod
def with_source(cls, robot_root: KinematicStructureEntity, source: LidarSource) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — The root of the robot carrying this lidar.
- `source`: `LidarSource` — Where the readings come from, such as a real scanner on a topic.

**Returns:** `Self` — This lidar, mounted on the body and sweeping the pattern its robot description declares.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `ScanPattern`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.sensors.lidar.Lidar.with_source) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.adapters.sensors.lidar.Lidar.with_source`
- Test references: `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:161 (subscribed_lidar)`

### Class `HSRBMobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L560-L607`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L560-L607) | **Bases:** `MobileBase[OmniDrive]`, `HasTorso[HSRBTorso]`, `HasLidar[HSRBBaseLidar]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `full_body_controlled` | `bool` | `field(default=True, kw_only=True)` |  |

#### `HSRBMobileBase.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L564-L568`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L564-L568) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the HSRB publishes the pose of its base on.

**Returns:** `str` — Returns `HSRBTopic.ODOMETRY`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`

#### `HSRBMobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L571-L572`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L571-L572) (2 LOC)

```python
@classproperty
def forward_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis`):** The axis of this base that points where the robot faces.

Class-level property returning `Vector3.X()`.

**Returns:** `Vector3` — Returns `Vector3.X()`.

**Implementation Details:**
- Key calls: `Vector3.X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis`

#### `HSRBMobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L576-L577`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L576-L577) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `HSRBMobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L579-L580`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L579-L580) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `HSRBMobileBase.drive_servos`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L583-L591`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L583-L591) (9 LOC)

```python
@property
def drive_servos(self) -> DriveServos
```

**Explanation:** Servos tuned for the base, which carries the whole robot, to follow its
commanded velocity; they are not taken from the real robot.

**Returns:** `DriveServos` — Returns `DriveServos(translation_gains=VelocityServoGains(damping=4000.0, torque_limit=2000.0), rotation_gains=VelocityServoGains(damping=1000.0, torque_limit=1000.0))`.

**Implementation Details:**
- Key calls: `DriveServos`, `VelocityServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.MobileBase.drive_servos) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase.drive_servos`

#### `HSRBMobileBase._setup_servos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L593-L599`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L593-L599) (7 LOC)

```python
def _setup_servos(self) -> None
```

**Explanation:** Declare the drive's servos, see `MobileBase._setup_servos`, and let a
physical simulation carry the weight of every body standing on the base.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._compensate_gravity`, `super()._setup_servos`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase._setup_servos`, `semantic_digital_twin.robots.robot_parts.AbstractRobotPart._setup_servos`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1412 (AbstractRobot.from_branch_in_world)`

#### `HSRBMobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L602-L607`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L602-L607) (6 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'base_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `HSRB`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L611-L690`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L611-L690) | **Bases:** `AbstractRobot`, `HasMobileBase[HSRBMobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 15 prod, 50 test

The HSRB Robot built by Toyota.

https://robotsguide.com/robots/hsr

> **Note:** The torque limits of its joint drives are the effort limits of its
    description; their stiffness, damping and armature are not taken from the real
    robot, they are tuned for the simulated joints to follow their commanded
    positions.

#### `HSRB.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L624-L625`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L624-L625) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation:** Classmethod returning the ROS package URI `"package://hsr_description/robots/hsrb4s.urdf.xacro"` used cross-package when loading the HSRB robot description.

**Inherited Contract (`semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Cross-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:51 (_build_hsrb_world)`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:138 (test_a_standalone_launcher_uses_the_description_its_robot_class_declares)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:102 (<module>)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:59 (_worlds_of_supported_robots_setup)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:45 (LidarCase.annotate_own_world)` (+4 more)

#### `HSRB._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L628-L629`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L628-L629) (2 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`):** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'base_footprint'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`

#### `HSRB._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L631-L682`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L631-L682) (52 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation:** Loads `resources/collision_configs/hsrb.srdf` as an ignore rule, adds default external (0.05 m), `base_link`-specific external (0.1 m buffer, 0.03 m violated), and self-collision (0.03 m) rules, and overrides `max_avoided_bodies_rules` to `2` for `base_link` and `4` for direct collidable children of `wrist_roll_link`.

**Inherited Contract (`semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`):** Sets up collision rules for the robot.

**Implementation Details:**
- Key calls: `self._world.collision_manager.max_avoided_bodies_rules.append`, `MaxAvoidedCollisionsOverride`, `set`, `self._world.get_direct_child_bodies_with_collision`, `self._world.get_body_in_branch_by_name`, `self._world.collision_manager.add_default_rule`, `AvoidSelfCollisions`, `AvoidExternalCollisions`, `self._world.collision_manager.add_ignore_collision_rule`, `SelfCollisionMatrixRule.from_collision_srdf` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `HSRB._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L684-L686`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L684-L686) (3 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`):** Sets up velocity limits for 1-DOF connections in the robot.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_of_1dof_connections`, `defaultdict`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`

#### `HSRB.end_effector`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:L689-L690`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py#L689-L690) (2 LOC)

```python
@property
def end_effector(self) -> HSRBGripper
```

**Explanation:** Convenience property returning `self.mobile_base.torso.arm.end_effector` (`HSRBGripper`) directly from the top-level `HSRB` robot instance.

**Returns:** `HSRBGripper`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (63 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 79, tests: 191)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_failure_handling_demo/demo.py:246 (CheckGraspBeforeAttaching.nodes_to_insert)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:320 (OpenGripperBeforeReading.nodes_to_insert)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:446 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:348 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:501 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:607 (GarmiCleanUpDemonstration._lay_the_milk_into_the_drawer)` (+73 more)
- Test references: `test/coraplex_test/conftest.py:98 (grasp_point_of)`, `test/coraplex_test/conftest.py:254 (tool_center_point_goal)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:548 (ActionLettingAGripperTouch.create_temporary_collision_rules)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:575 (test_an_action_keeps_its_collision_allowances_in_force_while_it_runs)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:596 (test_an_action_takes_its_collision_allowances_out_once_it_ended)` (+186 more)
