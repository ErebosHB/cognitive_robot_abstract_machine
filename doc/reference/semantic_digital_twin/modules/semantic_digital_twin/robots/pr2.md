[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.pr2`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py) (819 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 18 classes, 0 top-level functions, 57 total functions/methods (57 active, 0 test-only, 0 unreferenced)

## Overview

Defines the Willow Garage `PR2` dual-arm mobile robot (`PR2`, `PR2Arm`, `PR2MobileBase`, `PR2Torso`, grippers, sensors), including per-joint servo drive gains, `odom_combined` odometry frame, and tiered SRDF/arm/base collision rules.

> **Module docstring:** The PR2 robot: its topics, joints, sensors, grippers and other robot parts.

## Contents

- **Classes:** [`PR2Topic`](#class-pr2topic) (0 methods), [`PR2Joint`](#class-pr2joint) (0 methods), [`PR2KinectV1`](#class-pr2kinectv1) (3 methods), [`PR2BaseLidar`](#class-pr2baselidar) (1 methods), [`PR2RightGripperLeftFinger`](#class-pr2rightgripperleftfinger) (3 methods), [`PR2RightGripperRightFinger`](#class-pr2rightgripperrightfinger) (3 methods), [`PR2LeftGripperLeftFinger`](#class-pr2leftgripperleftfinger) (3 methods), [`PR2LeftGripperRightFinger`](#class-pr2leftgripperrightfinger) (3 methods), [`PR2Gripper`](#class-pr2gripper) (1 methods), [`PR2RightGripper`](#class-pr2rightgripper) (5 methods), [`PR2LeftGripper`](#class-pr2leftgripper) (5 methods), [`PR2Neck`](#class-pr2neck) (4 methods), [`PR2Arm`](#class-pr2arm) (1 methods), [`PR2LeftArm`](#class-pr2leftarm) (3 methods), [`PR2RightArm`](#class-pr2rightarm) (3 methods), [`PR2Torso`](#class-pr2torso) (4 methods), [`PR2MobileBase`](#class-pr2mobilebase) (8 methods), [`PR2`](#class-pr2) (7 methods)

## Classes

### Class `PR2Topic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L79-L88`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L79-L88) | **Bases:** `StrEnum` | **Class references:** 1 prod, 4 test

Topics the PR2 publishes the state of its parts on, where it does not follow the
conventional name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PR2Joint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L91-L124`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L91-L124) | **Bases:** `JointName` | **Class references:** 50 prod, 50 test

Names of the PR2's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed by
them stays a plain mapping of names to positions.

> **Note:** Connections that no controller commands, such as the caster wheels and the
    grippers' screw, slider and finger tip joints, are left out.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PR2KinectV1`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L128-L161`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L128-L161) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 11 test

Kinect V1 camera attached to its RGB optical frame.

#### `PR2KinectV1.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L133-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L133-L134) (2 LOC)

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

#### `PR2KinectV1.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L136-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L136-L137) (2 LOC)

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

#### `PR2KinectV1.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L140-L161`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L140-L161) (22 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Attach the camera to the Kinect RGB optical frame below the robot root.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — Root of the robot branch containing the optical frame.

**Returns:** `Self` — Camera configured for the model's optical frame.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:177 (test_default_stretch_camera_uses_optical_positive_z)`, `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `PR2BaseLidar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L165-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L165-L186) | **Bases:** `Lidar` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 6 test

The Hokuyo scanner sweeping the floor in front of the PR2's base.

#### `PR2BaseLidar.with_source`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L171-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L171-L186) (16 LOC)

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

### Class `PR2RightGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L190-L208`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L190-L208) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 3 test

#### `PR2RightGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L191-L192`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L191-L192) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2RightGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L194-L195`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L194-L195) (2 LOC)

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

#### `PR2RightGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L198-L208`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L198-L208) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_l_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_l_finger_tip_l`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2RightGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L212-L230`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L212-L230) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 3 test

#### `PR2RightGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L213-L214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L213-L214) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2RightGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L216-L217`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L216-L217) (2 LOC)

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

#### `PR2RightGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L220-L230`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L220-L230) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_r_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_r_finger_tip_l`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2LeftGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L234-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L234-L252) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 3 test

#### `PR2LeftGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L235-L236`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L235-L236) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2LeftGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L238-L239`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L238-L239) (2 LOC)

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

#### `PR2LeftGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L242-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L242-L252) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_l_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_l_finger_tip_l`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2LeftGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L256-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L256-L274) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 3 test

#### `PR2LeftGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L257-L258`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L257-L258) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2LeftGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L260-L261`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L260-L261) (2 LOC)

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

#### `PR2LeftGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L264-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L264-L274) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_r_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_r_finger_tip_l`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2Gripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L278-L304`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L278-L304) | **Bases:** `EndEffector`, `HasTwoFingers[TGenericLeftFinger, TGenericRightFinger]`, `ServoedRobotPart`, `Generic[TGenericLeftFinger, TGenericRightFinger]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A gripper of the PR2: two fingers coupled by a mimic linkage, driven through the
joint of the thumb.

#### `PR2Gripper.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L291-L304`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L291-L304) (14 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation:** The joint of the thumb, and with it every finger joint that follows it.

**Returns:** `dict[str, JointDrive]` — Returns `{connection.name.name: thumb_drive for connection in self.active_connections if connection.raw_dof is thumb_degree_of_freedom}`.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

### Class `PR2RightGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L308-L350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L308-L350) | **Bases:** `PR2Gripper[PR2RightGripperLeftFinger, PR2RightGripperRightFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `PR2RightGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L311-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L311-L326) (16 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[right_gripper_open, right_gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `PR2RightGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L328-L329`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L328-L329) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2RightGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L332-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L332-L333) (2 LOC)

```python
@property
def approach_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`):** The direction the gripper travels toward an object, expressed in
`tool_frame`.

It is the x-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes.

Read-only property returning `Vector3.X(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.X(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`

#### `PR2RightGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L336-L337`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L336-L337) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.Y(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.Y(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.Y`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `PR2RightGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L340-L350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L340-L350) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_palm_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_tool_frame'`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2LeftGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L354-L393`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L354-L393) | **Bases:** `PR2Gripper[PR2LeftGripperLeftFinger, PR2LeftGripperRightFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `PR2LeftGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L355-L369`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L355-L369) (15 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[left_gripper_open, left_gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `PR2LeftGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L372-L373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L372-L373) (2 LOC)

```python
@property
def approach_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`):** The direction the gripper travels toward an object, expressed in
`tool_frame`.

It is the x-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes.

Read-only property returning `Vector3.X(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.X(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`

#### `PR2LeftGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L376-L377`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L376-L377) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.Y(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.Y(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.Y`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `PR2LeftGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L380-L390`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L380-L390) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_palm_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_tool_frame'`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

#### `PR2LeftGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L392-L393`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L392-L393) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

### Class `PR2Neck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L397-L437`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L397-L437) | **Bases:** `Neck[PR2KinectV1]`, `ServoedRobotPart` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `PR2Neck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L398-L408`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L398-L408) (11 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._world.get_connection_by_name`, `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2Neck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L410-L411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L410-L411) (2 LOC)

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

#### `PR2Neck.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L414-L424`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L414-L424) (11 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`):** What drives each joint of this part, by the joint's name.

Read-only property returning `{PR2Joint.HEAD_PAN: JointDrive(gains=ServoGains(stiffness=200.0, damping=60.0, torque_limit=20.0), armature=0.5), PR2Joint.HEAD_TILT: JointDrive(gains=ServoGains(stiffness=400.0, d`.

**Returns:** `dict[str, JointDrive]` — Returns `{PR2Joint.HEAD_PAN: JointDrive(gains=ServoGains(stiffness=200.0, damping=60.0, torque_limit=20.0), armature=0.5), PR2Joint.HEAD_TILT: JointDrive(gains=ServoGains(stiffness=400.0, d`.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

#### `PR2Neck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L427-L437`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L427-L437) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_tilt_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2Arm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L441-L476`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L441-L476) | **Bases:** `Arm[TGenericEndEffector]`, `ServoedRobotPart`, `Generic[TGenericEndEffector]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

An arm of the PR2.

#### `PR2Arm.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L449-L476`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L449-L476) (28 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation:** Returns a mapping from each active arm joint name to its `JointDrive` parameters, assigning stiffer high-torque drives (stiffness 2000, damping 200, torque 100, armature 0.5) to shoulder/elbow/forearm joints and lighter drives (stiffness 500, damping 30, torque 30, armature 0.1) to `wrist_flex_joint` and `wrist_roll_joint` after stripping `l_`/`r_` prefixes.

**Contract (Docstring):** The shoulder, upper arm, elbow and forearm joints may exert more torque than the
two wrist joints, which carry only the gripper.

**Returns:** `dict[str, JointDrive]`

**Implementation Details:**
- Key calls: `connection.name.name.removeprefix('l_').removeprefix`, `connection.name.name.removeprefix`, `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

### Class `PR2LeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L480-L530`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L480-L530) | **Bases:** `PR2Arm[PR2LeftGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 4 test

#### `PR2LeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L481-L495`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L481-L495) (15 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._world.get_connection_by_name`, `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2LeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L497-L517`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L497-L517) (21 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[left_arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `PR2LeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L520-L530`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L520-L530) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_force_torque_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2RightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L534-L576`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L534-L576) | **Bases:** `PR2Arm[PR2RightGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 3 test

#### `PR2RightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L535-L549`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L535-L549) (15 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._world.get_connection_by_name`, `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2RightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L551-L563`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L551-L563) (13 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[right_arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `PR2RightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L566-L576`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L566-L576) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_wrist_roll_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `PR2Torso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L580-L641`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L580-L641) | **Bases:** `Torso`, `HasLeftRightArm[PR2LeftArm, PR2RightArm]`, `HasNeck[PR2Neck]`, `ServoedRobotPart` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 2 test

#### `PR2Torso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L587-L595`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L587-L595) (9 LOC)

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

#### `PR2Torso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L597-L605`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L597-L605) (9 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._world.get_connection_by_name`, `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2Torso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L607-L627`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L607-L627) (21 LOC)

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

#### `PR2Torso.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L630-L641`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L630-L641) (12 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation:** The torso lift joint, which carries the whole upper body.

**Returns:** `dict[str, JointDrive]` — Returns `{PR2Joint.TORSO_LIFT: JointDrive(gains=ServoGains(stiffness=100000.0, damping=8000.0, torque_limit=10000.0), armature=1.0)}`.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

### Class `PR2MobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L645-L696`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L645-L696) | **Bases:** `MobileBase[OmniDrive]`, `HasTorso[PR2Torso]`, `HasLidar[PR2BaseLidar]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 14 test

#### `PR2MobileBase.odometry_body_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L647-L652`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L647-L652) (6 LOC)

```python
@classproperty
def odometry_body_name(cls) -> str
```

**Explanation:** Classproperty overriding `MobileBase.odometry_body_name` to return `"odom_combined"`, matching the PR2's ROS odometry frame.

**Contract (Docstring):** The PR2 reports its odometry relative to `odom_combined` instead of the
`odom` of `MobileBase.odometry_body_name`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 5)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase.odometry_body_name`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:23 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:44 (StretchVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:87 (TiagoVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:46 (GarmiVelocityInterface.setup)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:233 (RobotSpecification._odometry_body_name)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:657 (_odometry_bodies)`, `test/semantic_digital_twin_test/test_specifications.py:680 (test_world_specification_with_robot)`, `test/semantic_digital_twin_test/test_specifications.py:751 (test_world_specification_from_urdf_with_robot)`, `test/semantic_digital_twin_test/test_specifications.py:1076 (test_an_odometry_body_is_named_as_its_mobile_base_declares_in_the_namespace_of_the_robot)`, `test/semantic_digital_twin_test/test_specifications.py:1091 (test_a_pr2_reports_its_odometry_relative_to_the_body_its_mobile_base_declares)`

#### `PR2MobileBase.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L655-L659`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L655-L659) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the PR2 publishes the pose of its base on.

**Returns:** `str` — Returns `PR2Topic.ODOMETRY`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:122 (PartReadFromADeclaredTopic.real_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:209 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:229 (test_the_pr2_base_reads_the_odometry_its_interface_names)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:236 (test_a_base_lidar_whose_scanner_topic_is_unknown_declares_none)`

#### `PR2MobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L662-L663`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L662-L663) (2 LOC)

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

#### `PR2MobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L665-L666`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L665-L666) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `PR2MobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L668-L669`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L668-L669) (2 LOC)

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

#### `PR2MobileBase.drive_servos`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L672-L680`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L672-L680) (9 LOC)

```python
@property
def drive_servos(self) -> DriveServos
```

**Explanation:** Servos tuned for the base, which carries the whole robot, to follow its
commanded velocity; they are not taken from the real robot.

**Returns:** `DriveServos` — Returns `DriveServos(translation_gains=VelocityServoGains(damping=20000.0, torque_limit=10000.0), rotation_gains=VelocityServoGains(damping=5000.0, torque_limit=5000.0))`.

**Implementation Details:**
- Key calls: `DriveServos`, `VelocityServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.MobileBase.drive_servos) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase.drive_servos`

#### `PR2MobileBase._setup_servos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L682-L688`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L682-L688) (7 LOC)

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

#### `PR2MobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L691-L696`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L691-L696) (6 LOC)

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

### Class `PR2`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L700-L819`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L700-L819) | **Bases:** `AbstractRobot`, `HasMobileBase[PR2MobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 24 prod, 50 test

The PR2 robot built by Willow Garage.

https://robotsguide.com/robots/pr2

> **Note:** Its joint drives are not taken from the real robot; they are tuned for the
    simulated joints to follow their commanded positions.

#### `PR2.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L711-L712`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L711-L712) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'package://iai_pr2_description/robots/pr2_with_ft2_cableguide.xacro'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:138 (test_a_standalone_launcher_uses_the_description_its_robot_class_declares)`, `test/semantic_digital_twin_test/test_adapters/test_urdf.py:187 (urdf_paths)`, `test/semantic_digital_twin_test/test_adapters/test_urdf.py:220 (pr2_parser)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:59 (_worlds_of_supported_robots_setup)` (+8 more)

#### `PR2._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L715-L716`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L715-L716) (2 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`):** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'base_footprint'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:734 (test_a_robot_is_spawned_from_the_description_it_reads_itself)`

#### `PR2._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L718-L729`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L718-L729) (12 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`):** Sets up velocity limits for 1-DOF connections in the robot.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_of_1dof_connections`, `defaultdict`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`

#### `PR2._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L731-L807`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L731-L807) (77 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation:** Loads `resources/collision_configs/pr2.srdf` as an ignore rule, registers tiered default `AvoidExternalCollisions` rules (0.1 m general, 0.05 m for left/right arm links excluding end effectors, and 0.15 m buffer / 0.05 m violated for `base_link`) plus `AvoidSelfCollisions` (0.05 m), and sets `MaxAvoidedCollisionsOverride` caps of `2` for `base_link` and `4` for direct collidable children of both wrist roll links.

**Contract (Docstring):** Loads the SRDF file for the PR2 robot, if it exists.

**Implementation Details:**
- Key calls: `self._world.collision_manager.extend_max_avoided_bodies_rules`, `MaxAvoidedCollisionsOverride`, `self._world.get_body_in_branch_by_name`, `set`, `self._world.get_direct_child_bodies_with_collision`, `self._world.collision_manager.extend_default_rules`, `AvoidExternalCollisions`, `AvoidSelfCollisions`, `self._world.collision_manager.add_ignore_collision_rule`, `SelfCollisionMatrixRule.from_collision_srdf` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `PR2.left_arm`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L810-L811`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L810-L811) (2 LOC)

```python
@property
def left_arm(self) -> PR2LeftArm
```

**Explanation:** Convenience property returning `self.torso.left_arm` (`PR2LeftArm`).

**Returns:** `PR2LeftArm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 13, tests: 138)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_bullet_world_demo/demo.py:350 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_real_tracy/demo.py:195 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:192 (<module>)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:188 (build_statechart)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:175 (build_statechart)`, `experiments/src/experiments/daisy_gripper_demo/demo.py:150 (DAiSyGripperDemonstration.build_statechart)` (+7 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:575 (test_an_action_keeps_its_collision_allowances_in_force_while_it_runs)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:596 (test_an_action_takes_its_collision_allowances_out_once_it_ended)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:613 (test_a_reset_action_takes_its_collision_allowances_out)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:638 (test_an_aborted_run_takes_the_collision_allowances_of_a_running_action_out)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:660 (test_an_action_is_sent_with_its_collision_allowances)` (+133 more)

#### `PR2.right_arm`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L814-L815`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L814-L815) (2 LOC)

```python
@property
def right_arm(self) -> PR2RightArm
```

**Explanation:** Convenience property returning `self.torso.right_arm` (`PR2RightArm`).

**Returns:** `PR2RightArm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (18 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 22, tests: 140)
- Polymorphic/dynamic production references: `.claude/skills/cram-live-session/templates/robocasa_session.py:37 (<module>)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:445 (FailureHandlingDemonstration.build_statechart)`, `coraplex/demos/coraplex_real_tracy/demo.py:213 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:210 (<module>)`, `experiments/src/experiments/daisy_gripper_demo/demo.py:151 (DAiSyGripperDemonstration.build_statechart)`, `experiments/src/experiments/robocasa_kitchen_demo.py:377 (_spawn_robot_and_prepare_pick_up)` (+16 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:736 (test_opening_lets_the_gripper_on_the_handle_touch)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:742 (test_opening_lets_the_gripper_on_the_handle_touch)`, `test/coraplex_test/test_bowl_and_cup.py:208 (pick_ups_from_above)`, `test/coraplex_test/test_bowl_and_cup.py:266 (transport_plan)`, `test/coraplex_test/test_locations.py:178 (test_a_ring_from_the_arm_reach_distance_stands_off_by_the_reach_fraction)` (+135 more)

#### `PR2.torso`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:L818-L819`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py#L818-L819) (2 LOC)

```python
@property
def torso(self) -> PR2Torso
```

**Explanation:** Convenience property returning `self.mobile_base.torso` (`PR2Torso`).

**Returns:** `PR2Torso`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 10, tests: 20)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:811 (PR2.left_arm)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:815 (PR2.right_arm)`
- Test references: `test/coraplex_test/test_designator/test_physically_simulated_mobile_robot.py:36 (test_the_hsrb_raises_its_torso_and_drives_to_where_it_is_sent)`, `test/coraplex_test/test_tool_based_actions.py:574 (test_justin_keeps_its_torso_upright_while_it_uses_a_tool)`, `test/semantic_digital_twin_test/test_orm/test_orm.py:309 (test_hsrb_world)`, `test/semantic_digital_twin_test/test_orm/test_orm.py:310 (test_hsrb_world)`, `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:203 (test_the_servos_hold_the_parked_arm_and_the_raised_torso_up)` (+15 more)
