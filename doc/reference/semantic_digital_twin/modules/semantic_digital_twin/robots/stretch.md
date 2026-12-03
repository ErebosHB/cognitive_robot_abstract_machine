[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.stretch`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py) (548 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 15 classes, 0 top-level functions, 43 total functions/methods (43 active, 0 test-only, 0 unreferenced)

## Overview

Defines the Hello Robot `Stretch` mobile manipulator model (`Stretch`, `StretchGripper`, arm, lift, head, mobile base) including `fingers_are_modelled_like_the_real_ones = False` for its compliant gripper.

> **Module docstring:** The Hello Robot Stretch: its topics, joints, gripper, arm, cameras and other robot
parts.

## Contents

- **Classes:** [`StretchTopic`](#class-stretchtopic) (0 methods), [`StretchJoint`](#class-stretchjoint) (0 methods), [`StretchLeftFinger`](#class-stretchleftfinger) (3 methods), [`StretchRightFinger`](#class-stretchrightfinger) (3 methods), [`StretchGripper`](#class-stretchgripper) (6 methods), [`StretchArm`](#class-stretcharm) (3 methods), [`StretchCameraColor`](#class-stretchcameracolor) (3 methods), [`StretchCameraDepth`](#class-stretchcameradepth) (3 methods), [`StretchCameraInfra1`](#class-stretchcamerainfra1) (3 methods), [`StretchCameraInfra2`](#class-stretchcamerainfra2) (3 methods), [`StretchNeck`](#class-stretchneck) (3 methods), [`StretchTorso`](#class-stretchtorso) (3 methods), [`StretchBaseLidar`](#class-stretchbaselidar) (1 methods), [`StretchMobileBase`](#class-stretchmobilebase) (5 methods), [`Stretch`](#class-stretch) (4 methods)

## Classes

### Class `StretchTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L66-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L66-L75) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Topics the Stretch publishes the state of its parts on, where it does not follow the
conventional name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StretchJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L78-L105`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L78-L105) | **Bases:** `JointName` | **Class references:** 26 prod, 4 test

Names of the Stretch's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed by
them stays a plain mapping of names to positions.

> **Note:** The two drive wheels are members because the standalone interface registers
    them alongside the arm and head joints.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StretchLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L109-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L109-L127) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `StretchLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L110-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L110-L111) (2 LOC)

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

#### `StretchLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L113-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L113-L114) (2 LOC)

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

#### `StretchLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L117-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L117-L127) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_gripper_finger_left'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_gripper_fingertip_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `StretchRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L131-L149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L131-L149) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `StretchRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L132-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L132-L133) (2 LOC)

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

#### `StretchRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L135-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L135-L136) (2 LOC)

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

#### `StretchRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L139-L149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L139-L149) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_gripper_finger_right'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_gripper_fingertip`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `StretchGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L153-L197`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L153-L197) | **Bases:** `EndEffector`, `HasTwoFingers[StretchLeftFinger, StretchRightFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `StretchGripper.fingers_are_modelled_like_the_real_ones`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L155-L156`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L155-L156) (2 LOC)

```python
@classproperty
def fingers_are_modelled_like_the_real_ones(cls) -> bool
```

**Explanation:** Classproperty returning `False` to signal that the Stretch compliant gripper's URDF finger geometry does not match the physical hardware width 1:1.

**Inherited Contract (`semantic_digital_twin.robots.robot_part_mixins.HasTwoFingers.fingers_are_modelled_like_the_real_ones`):** Whether the description's fingers match the real gripper's closely enough that a
width measured or reached on the model holds on the real gripper.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasTwoFingers.fingers_are_modelled_like_the_real_ones`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/plan_transformations.py:494 (CloseFingersToObjectWidth.is_applicable)`

#### `StretchGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L158-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L158-L159) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `StretchGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L161-L176`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L161-L176) (16 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `StretchGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L179-L180`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L179-L180) (2 LOC)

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

#### `StretchGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L183-L184`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L183-L184) (2 LOC)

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

#### `StretchGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L187-L197`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L187-L197) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_straight_gripper'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_grasp_center')`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `StretchArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L201-L229`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L201-L229) | **Bases:** `Arm[StretchGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `StretchArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L202-L203`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L202-L203) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `StretchArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L205-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L205-L218) (14 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `StretchArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L221-L229`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L221-L229) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_lift'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_wrist_roll'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `StretchCameraColor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L233-L266`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L233-L266) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 5 test

Camera attached to its robot model's optical frame.

#### `StretchCameraColor.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L238-L239`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L238-L239) (2 LOC)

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

#### `StretchCameraColor.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L241-L242`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L241-L242) (2 LOC)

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

#### `StretchCameraColor.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L245-L266`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L245-L266) (22 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Attach the camera to the optical frame below the supplied robot root.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — Root of the robot branch containing the optical frame.

**Returns:** `Self` — Camera configured for the model's optical frame.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:177 (test_default_stretch_camera_uses_optical_positive_z)`, `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `StretchCameraDepth`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L270-L302`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L270-L302) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

Camera attached to its robot model's optical frame.

#### `StretchCameraDepth.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L275-L276`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L275-L276) (2 LOC)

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

#### `StretchCameraDepth.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L278-L279`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L278-L279) (2 LOC)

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

#### `StretchCameraDepth.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L282-L302`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L282-L302) (21 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Attach the camera to the optical frame below the supplied robot root.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — Root of the robot branch containing the optical frame.

**Returns:** `Self` — Camera configured for the model's optical frame.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:177 (test_default_stretch_camera_uses_optical_positive_z)`, `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `StretchCameraInfra1`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L306-L338`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L306-L338) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

Camera attached to its robot model's optical frame.

#### `StretchCameraInfra1.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L311-L312`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L311-L312) (2 LOC)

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

#### `StretchCameraInfra1.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L314-L315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L314-L315) (2 LOC)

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

#### `StretchCameraInfra1.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L318-L338`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L318-L338) (21 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Attach the camera to the optical frame below the supplied robot root.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — Root of the robot branch containing the optical frame.

**Returns:** `Self` — Camera configured for the model's optical frame.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:177 (test_default_stretch_camera_uses_optical_positive_z)`, `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `StretchCameraInfra2`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L342-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L342-L374) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

Camera attached to its robot model's optical frame.

#### `StretchCameraInfra2.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L347-L348`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L347-L348) (2 LOC)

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

#### `StretchCameraInfra2.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L350-L351`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L350-L351) (2 LOC)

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

#### `StretchCameraInfra2.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L354-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L354-L374) (21 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Attach the camera to the optical frame below the supplied robot root.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — Root of the robot branch containing the optical frame.

**Returns:** `Self` — Camera configured for the model's optical frame.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:177 (test_default_stretch_camera_uses_optical_positive_z)`, `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `StretchNeck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L378-L401`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L378-L401) | **Bases:** `Neck[StretchCameraColor, StretchCameraDepth, StretchCameraInfra1, StretchCameraInfra2]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `StretchNeck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L386-L387`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L386-L387) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `StretchNeck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L389-L390`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L389-L390) (2 LOC)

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

#### `StretchNeck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L393-L401`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L393-L401) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_head'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_head_tilt'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `StretchTorso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L405-L438`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L405-L438) | **Bases:** `Torso`, `HasNeck[StretchNeck]`, `HasOneArm[StretchArm]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `StretchTorso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L406-L407`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L406-L407) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `StretchTorso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L409-L429`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L409-L429) (21 LOC)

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

#### `StretchTorso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L432-L438`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L432-L438) (7 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_mast'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'link_lift'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `StretchBaseLidar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L442-L464`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L442-L464) | **Bases:** `Lidar` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

The RPLIDAR scanner sweeping the whole floor around the Stretch's base.

> **Note:** The sweep closes a full circle, so its last beam stops one increment short
    of its first rather than repeating it.

#### `StretchBaseLidar.with_source`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L451-L464`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L451-L464) (14 LOC)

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

### Class `StretchMobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L468-L502`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L468-L502) | **Bases:** `MobileBase[DifferentialDrive]`, `HasTorso[StretchTorso]`, `HasLidar[StretchBaseLidar]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 5 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `full_body_controlled` | `bool` | `field(default=True, kw_only=True)` |  |

#### `StretchMobileBase.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L474-L478`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L474-L478) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the Stretch publishes the pose of its base on.

**Returns:** `str` — Returns `StretchTopic.ODOMETRY`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`

#### `StretchMobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L483-L484`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L483-L484) (2 LOC)

```python
@classproperty
def forward_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis`):** The axis of this base that points where the robot faces.

Class-level property returning `Vector3.NEGATIVE_Y()`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_Y()`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_Y`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis`

#### `StretchMobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L486-L491`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L486-L491) (6 LOC)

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

#### `StretchMobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L493-L494`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L493-L494) (2 LOC)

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

#### `StretchMobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L497-L502`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L497-L502) (6 LOC)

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

### Class `Stretch`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L506-L548`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L506-L548) | **Bases:** `AbstractRobot`, `HasMobileBase[StretchMobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 41 test

The Stretch 2 robot by Hello Robot.

https://teal-blue-zpt3.squarespace.com/stretch-2

#### `Stretch.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L514-L515`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L514-L515) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'package://stretch_description/urdf/stretch_from_our_robot.urdf'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:138 (test_a_standalone_launcher_uses_the_description_its_robot_class_declares)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:45 (LidarCase.annotate_own_world)`, `test/semantic_digital_twin_test/test_robots/test_robot_joint_names.py:58 (robot_world)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:659 (test_robots_and_validate)`

#### `Stretch._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L518-L519`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L518-L519) (2 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`):** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'base_link'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`

#### `Stretch._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L521-L535`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L521-L535) (15 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`):** Sets up collision rules for the robot.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._world.collision_manager.add_default_rule`, `AvoidExternalCollisions`, `self._world.collision_manager.add_ignore_collision_rule`, `SelfCollisionMatrixRule.from_collision_srdf`, `os.path.join`, `Path`, `files`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `Stretch._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:L537-L548`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py#L537-L548) (12 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`):** Sets up velocity limits for 1-DOF connections in the robot.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_of_1dof_connections`, `self._world.get_connection_by_name`, `defaultdict`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`
