[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.garmi`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py) (813 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 14 classes, 0 top-level functions, 54 total functions/methods (54 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Garmi` dual-arm mobile service robot (7-DOF FR3 arms, cameras, grippers, torso, and mobile base), its `GarmiJoint` enum, and its SRDF and base-cover collision avoidance rules.

> **Module docstring:** The GARMI robot: its joints, cameras, grippers and other robot parts.

## Contents

- **Classes:** [`GarmiJoint`](#class-garmijoint) (7 methods), [`GarmiCamera`](#class-garmicamera) (3 methods), [`GarmiNeck`](#class-garmineck) (3 methods), [`GarmiLeftGripperLeftFinger`](#class-garmileftgripperleftfinger) (3 methods), [`GarmiLeftGripperRightFinger`](#class-garmileftgripperrightfinger) (3 methods), [`GarmiRightGripperLeftFinger`](#class-garmirightgripperleftfinger) (3 methods), [`GarmiRightGripperRightFinger`](#class-garmirightgripperrightfinger) (3 methods), [`GarmiLeftGripper`](#class-garmileftgripper) (5 methods), [`GarmiRightGripper`](#class-garmirightgripper) (5 methods), [`GarmiLeftArm`](#class-garmileftarm) (3 methods), [`GarmiRightArm`](#class-garmirightarm) (3 methods), [`GarmiTorso`](#class-garmitorso) (3 methods), [`GarmiMobileBase`](#class-garmimobilebase) (5 methods), [`Garmi`](#class-garmi) (5 methods)

## Classes

### Class `GarmiJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L67-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L67-L174) | **Bases:** `JointName` | **Class references:** 27 prod, 2 test

Names of GARMI's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected.

#### `GarmiJoint.left_arm`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L107-L119`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L107-L119) (13 LOC)

```python
@classmethod
def left_arm(cls) -> list[GarmiJoint]
```

**Explanation:** Classmethod returning the ordered list of the seven left FR3 arm `GarmiJoint` enum members (`LEFT_ARM_1` through `LEFT_ARM_7`) from base to tip. Used cross-package for arm trajectory and joint-state setup.

**Returns:** `list[GarmiJoint]` — The seven left FR3 arm joints, ordered from base to tip.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:65 (GarmiVelocityInterface.setup)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:520 (GarmiLeftArm.setup_hardware_interfaces)`

#### `GarmiJoint.right_arm`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L122-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L122-L134) (13 LOC)

```python
@classmethod
def right_arm(cls) -> list[GarmiJoint]
```

**Explanation:** Classmethod returning the ordered list of the seven right FR3 arm `GarmiJoint` enum members (`RIGHT_ARM_1` through `RIGHT_ARM_7`) from base to tip.

**Returns:** `list[GarmiJoint]` — The seven right FR3 arm joints, ordered from base to tip.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:70 (GarmiVelocityInterface.setup)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:576 (GarmiRightArm.setup_hardware_interfaces)`

#### `GarmiJoint.left_fingers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L137-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L137-L141) (5 LOC)

```python
@classmethod
def left_fingers(cls) -> list[GarmiJoint]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GarmiJoint]` — The two finger joints of the left FR3 gripper.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:403 (GarmiLeftGripper.setup_hardware_interfaces)`

#### `GarmiJoint.right_fingers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L144-L148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L144-L148) (5 LOC)

```python
@classmethod
def right_fingers(cls) -> list[GarmiJoint]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GarmiJoint]` — The two finger joints of the right FR3 gripper.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:463 (GarmiRightGripper.setup_hardware_interfaces)`

#### `GarmiJoint.wheels`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L151-L160`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L151-L160) (10 LOC)

```python
@classmethod
def wheels(cls) -> list[GarmiJoint]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GarmiJoint]` — The four mecanum wheel joints of the base.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:700 (GarmiMobileBase.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:761 (Garmi._setup_velocity_limits)`

#### `GarmiJoint.head`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L163-L167`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L163-L167) (5 LOC)

```python
@classmethod
def head(cls) -> list[GarmiJoint]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GarmiJoint]` — The head's pan and tilt joints.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:231 (GarmiNeck.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:763 (Garmi._setup_velocity_limits)`

#### `GarmiJoint.lift`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L170-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L170-L174) (5 LOC)

```python
@classmethod
def lift(cls) -> list[GarmiJoint]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GarmiJoint]` — The two prismatic torso lift joints.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:634 (GarmiTorso.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:645 (GarmiTorso.setup_joint_states)`

### Class `GarmiCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L178-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L178-L218) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 7 test

The head camera of the GARMI robot.

#### `GarmiCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L183-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L183-L186) (4 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** No hardware interface for the camera itself.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L188-L192`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L188-L192) (5 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** No joint states for the camera.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L195-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L195-L218) (24 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the camera.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=cls.create_optical_body(robot_root._world.get_body_in_branch_by_name(robot_root, 'head'), HomogeneousTransformationMatrix(data=RotationMatrix.from_vectors(x=-Vector3.Y(), `.

**Implementation Details:**
- Key calls: `cls`, `cls.create_optical_body`, `robot_root._world.get_body_in_branch_by_name`, `HomogeneousTransformationMatrix`, `RotationMatrix.from_vectors`, `Vector3.Y`, `Vector3.Z`, `Vector3.X`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:177 (test_default_stretch_camera_uses_optical_positive_z)`, `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`, `test/semantic_digital_twin_test/test_robots/test_optical_camera_roots.py:87 (test_approximate_camera_keeps_its_modeled_mount)`

### Class `GarmiNeck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L222-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L222-L252) | **Bases:** `Neck[GarmiCamera]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The pan/tilt neck of the GARMI robot.

#### `GarmiNeck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L227-L234`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L227-L234) (8 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** Sets up hardware interfaces for the neck's pan and tilt joints.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiJoint.head`, `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiNeck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L236-L240`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L236-L240) (5 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** No default joint states for the neck.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiNeck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L243-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L243-L252) (10 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the neck.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'neck_1'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'head'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiLeftGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L256-L286`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L256-L286) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The left finger of the left gripper.

#### `GarmiLeftGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L261-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L261-L264) (4 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** No separate hardware interface for the finger.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiLeftGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L266-L270`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L266-L270) (5 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** No separate joint states for the finger.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiLeftGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L273-L286`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L273-L286) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the finger.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_fr3_hand'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_fr3_leftfinger_tip'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiLeftGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L290-L320`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L290-L320) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The right finger of the left gripper.

#### `GarmiLeftGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L295-L298`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L295-L298) (4 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** No separate hardware interface for the finger.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiLeftGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L300-L304`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L300-L304) (5 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** No separate joint states for the finger.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiLeftGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L307-L320`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L307-L320) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the finger.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_fr3_hand'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_fr3_rightfinger_tip'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiRightGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L324-L354`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L324-L354) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The left finger of the right gripper.

#### `GarmiRightGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L329-L332`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L329-L332) (4 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** No separate hardware interface for the finger.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiRightGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L334-L338`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L334-L338) (5 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** No separate joint states for the finger.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiRightGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L341-L354`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L341-L354) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the finger.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_fr3_hand'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_fr3_leftfinger_tip'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiRightGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L358-L388`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L358-L388) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The right finger of the right gripper.

#### `GarmiRightGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L363-L366`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L363-L366) (4 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** No separate hardware interface for the finger.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiRightGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L368-L372`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L368-L372) (5 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** No separate joint states for the finger.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiRightGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L375-L388`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L375-L388) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the finger.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_fr3_hand'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_fr3_rightfinger_tip'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiLeftGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L392-L447`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L392-L447) | **Bases:** `EndEffector`, `HasTwoFingers[GarmiLeftGripperLeftFinger, GarmiLeftGripperRightFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 6 test

The left Franka parallel gripper.

#### `GarmiLeftGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L399-L406`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L399-L406) (8 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** Sets up hardware interfaces for the gripper's finger joints.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiJoint.left_fingers`, `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiLeftGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L408-L423`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L408-L423) (16 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Sets up open and close states for the gripper.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiLeftGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L426-L427`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L426-L427) (2 LOC)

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

#### `GarmiLeftGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L430-L431`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L430-L431) (2 LOC)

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

#### `GarmiLeftGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L434-L447`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L434-L447) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the gripper.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_fr3_link8'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_fr3_hand_tcp'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiRightGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L451-L507`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L451-L507) | **Bases:** `EndEffector`, `HasTwoFingers[GarmiRightGripperLeftFinger, GarmiRightGripperRightFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 2 test

The right Franka parallel gripper.

#### `GarmiRightGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L459-L466`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L459-L466) (8 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** Sets up hardware interfaces for the gripper's finger joints.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiJoint.right_fingers`, `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiRightGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L468-L483`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L468-L483) (16 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Sets up open and close states for the gripper.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiRightGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L486-L487`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L486-L487) (2 LOC)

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

#### `GarmiRightGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L490-L491`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L490-L491) (2 LOC)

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

#### `GarmiRightGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L494-L507`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L494-L507) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the gripper.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_fr3_link8'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_fr3_hand_tcp'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiLeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L511-L563`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L511-L563) | **Bases:** `Arm[GarmiLeftGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The left Franka FR3 arm.

#### `GarmiLeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L516-L523`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L516-L523) (8 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** Sets up hardware interfaces for the arm joints.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiJoint.left_arm`, `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiLeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L525-L547`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L525-L547) (23 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Sets up the park configuration for the arm.

**Returns:** `list[JointState]` — Returns `[arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `self._world.get_connection_by_name`, `park_configuration.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiLeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L550-L563`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L550-L563) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the arm.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'arm_mount_left_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_fr3_link8'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiRightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L567-L619`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L567-L619) | **Bases:** `Arm[GarmiRightGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The right Franka FR3 arm.

#### `GarmiRightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L572-L579`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L572-L579) (8 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** Sets up hardware interfaces for the arm joints.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiJoint.right_arm`, `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiRightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L581-L603`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L581-L603) (23 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Sets up the park configuration for the arm.

**Returns:** `list[JointState]` — Returns `[arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `self._world.get_connection_by_name`, `park_configuration.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiRightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L606-L619`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L606-L619) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the arm.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'arm_mount_right_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_fr3_link8'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiTorso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L623-L675`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L623-L675) | **Bases:** `Torso`, `HasLeftRightArm[GarmiLeftArm, GarmiRightArm]`, `HasNeck[GarmiNeck]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The lift torso of the GARMI robot.

#### `GarmiTorso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L630-L637`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L630-L637) (8 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** Sets up hardware interfaces for the lift joints.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiJoint.lift`, `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiTorso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L639-L659`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L639-L659) (21 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Sets up torso states (low, mid, high).

**Returns:** `list[JointState]` — Returns `[JointState.from_mapping(name=PrefixedName(name, prefix=self.name.name), mapping=dict(zip(lift_joints, positions)), state_type=state_type) for name, positions, state_type in torso_`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `self._world.get_connection_by_name`, `GarmiJoint.lift`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiTorso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L662-L675`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L662-L675) (14 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the torso.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'lift_0_base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'lift_0_mount_rotated_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `GarmiMobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L679-L723`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L679-L723) | **Bases:** `MobileBase[OmniDrive]`, `HasTorso[GarmiTorso]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The mecanum mobile base of the GARMI robot.

#### `GarmiMobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L685-L686`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L685-L686) (2 LOC)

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

#### `GarmiMobileBase.drive_velocity_limits`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L689-L694`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L689-L694) (6 LOC)

```python
@classproperty
def drive_velocity_limits(cls) -> DriveVelocityLimits
```

**Explanation:** GARMI's drive is limited to 0.1 m/s and 0.1 rad/s instead of the limits of
`MobileBase.drive_velocity_limits`.

**Returns:** `DriveVelocityLimits` — Returns `DriveVelocityLimits(translation=0.1, rotation=0.1)`.

**Implementation Details:**
- Key calls: `DriveVelocityLimits`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.MobileBase.drive_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase.drive_velocity_limits`

#### `GarmiMobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L696-L703`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L696-L703) (8 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation:** Sets up hardware interfaces for the wheel joints.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiJoint.wheels`, `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `GarmiMobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L705-L709`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L705-L709) (5 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** No default joint states for the mobile base.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `GarmiMobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L712-L723`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L712-L723) (12 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up the default configuration for the mobile base.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'chassis_link'), full_body_controlled=True)`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Garmi`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L727-L813`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L727-L813) | **Bases:** `AbstractRobot`, `HasMobileBase[GarmiMobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 15 test

Semantic annotation for GARMI, a mobile service robot with a mecanum base, lift, two
Franka FR3 arms, parallel grippers, and a pan/tilt head.

#### `Garmi.uses_visual_as_collision_backup`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L734-L740`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L734-L740) (7 LOC)

```python
@classproperty
def uses_visual_as_collision_backup(cls) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.uses_visual_as_collision_backup`):** Override where the description leaves cosmetic parts, such as covers, drawn but
not described for contact, which otherwise leaves them invisible to collision
checking even though they bound the robot's real shape.

Class-level property returning `True`.

**Returns:** `bool` — True, since GARMI's shell -- the side, front and rear covers -- is drawn but never described for contact, so without this the parts that bound its real width do not collide.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.uses_visual_as_collision_backup`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:99 (RobotSpecification.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:123 (RobotSpecification.specify_real_robot)`
- Test references: `test/conftest.py:544 (world_with_urdf_factory)`, `test/semantic_digital_twin_test/test_robots/test_visual_as_collision_backup.py:14 (test_a_robot_that_needs_it_gets_its_visual_geometry_as_collision)`

#### `Garmi.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L743-L747`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L743-L747) (5 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation:** Returns the ROS file path for the GARMI robot description.

**Returns:** `str` — Returns `'package://garmi_description/urdf/garmi.urdf'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`

#### `Garmi._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L750-L754`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L750-L754) (5 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation:** Returns the name of the root body for the GARMI robot.

**Returns:** `str` — Returns `'base_link'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`

#### `Garmi._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L756-L765`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L756-L765) (10 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation:** Sets up velocity limits for the robot's joints.

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_of_1dof_connections`, `GarmiJoint.head`, `self._world.get_connection_by_name`, `GarmiJoint.wheels`, `defaultdict`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`

#### `Garmi._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:L767-L813`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py#L767-L813) (47 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation:** Loads `resources/collision_configs/garmi.srdf` into `world.collision_manager` as an ignore rule, adds default `AvoidExternalCollisions` (0.05 m buffer) and `AvoidSelfCollisions` (0.03 m buffer), and adds a wider `AvoidExternalCollisions` rule (0.2 m buffer, 0.05 m violated distance) specifically for the five base shell cover links.

**Contract (Docstring):** Sets up collision avoidance rules for the robot, including SRDF-based self-
collision ignore rules.

**Implementation Details:**
- Key calls: `self._world.collision_manager.add_default_rule`, `AvoidExternalCollisions`, `self._world.get_body_in_branch_by_name`, `AvoidSelfCollisions`, `self._world.collision_manager.add_ignore_collision_rule`, `SelfCollisionMatrixRule.from_collision_srdf`, `os.path.join`, `Path`, `files`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`
