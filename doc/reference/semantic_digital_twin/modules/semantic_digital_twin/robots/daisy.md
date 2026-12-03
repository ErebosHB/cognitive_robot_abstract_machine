[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.daisy`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py) (512 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 12 classes, 0 top-level functions, 38 total functions/methods (38 active, 0 test-only, 0 unreferenced)

## Overview

Defines the dual-arm `DAiSy` robot model, its semantic parts, joint enumerations, Griplink gripper configurations, controllers, and SRDF-backed self/external collision avoidance rules.

> **Module docstring:** The DAiSy dual-arm robot: its semantic parts, joint names, controllers and griplink
grippers.

## Contents

- **Classes:** [`DAiSyController`](#class-daisycontroller) (0 methods), [`DAiSyJoint`](#class-daisyjoint) (0 methods), [`DAiSyLeftGripperLeftFinger`](#class-daisyleftgripperleftfinger) (3 methods), [`DAiSyLeftGripperRightFinger`](#class-daisyleftgripperrightfinger) (3 methods), [`DAiSyRightGripperLeftFinger`](#class-daisyrightgripperleftfinger) (3 methods), [`DAiSyRightGripperRightFinger`](#class-daisyrightgripperrightfinger) (3 methods), [`DAiSyLeftGripper`](#class-daisyleftgripper) (6 methods), [`DAiSyRightGripper`](#class-daisyrightgripper) (6 methods), [`DAiSyLeftArm`](#class-daisyleftarm) (3 methods), [`DAiSyRightArm`](#class-daisyrightarm) (3 methods), [`DAiSyCamera`](#class-daisycamera) (3 methods), [`DAiSy`](#class-daisy) (5 methods)

## Classes

### Class `DAiSyController`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L58-L71`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L58-L71) | **Bases:** `StrEnum` | **Class references:** 3 prod, 3 test

The ros2_control controllers of the DAiSy, as its controller manager names them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DAiSyJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L74-L98`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L74-L98) | **Bases:** `JointName` | **Class references:** 2 prod, 29 test

Names of the DAiSy's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed
by them stays a plain mapping of names to positions.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DAiSyLeftGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L102-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L102-L120) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `DAiSyLeftGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L103-L104`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L103-L104) (2 LOC)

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

#### `DAiSyLeftGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L106-L107`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L106-L107) (2 LOC)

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

#### `DAiSyLeftGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L110-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L110-L120) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_gripper_left_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_gripper_left_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyLeftGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L124-L142`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L124-L142) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `DAiSyLeftGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L125-L126`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L125-L126) (2 LOC)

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

#### `DAiSyLeftGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L128-L129`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L128-L129) (2 LOC)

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

#### `DAiSyLeftGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L132-L142`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L132-L142) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_gripper_right_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_gripper_righ`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyRightGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L146-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L146-L164) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `DAiSyRightGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L147-L148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L147-L148) (2 LOC)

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

#### `DAiSyRightGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L150-L151`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L150-L151) (2 LOC)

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

#### `DAiSyRightGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L154-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L154-L164) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_gripper_left_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_gripper_lef`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyRightGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L168-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L168-L186) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `DAiSyRightGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L169-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L169-L170) (2 LOC)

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

#### `DAiSyRightGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L172-L173`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L172-L173) (2 LOC)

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

#### `DAiSyRightGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L176-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L176-L186) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_gripper_right_finger_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_gripper_ri`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyLeftGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L190-L261`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L190-L261) | **Bases:** `GriplinkGripper`, `HasTwoFingers[DAiSyLeftGripperLeftFinger, DAiSyLeftGripperRightFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 13 test

#### `DAiSyLeftGripper.griplink_endpoints`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L195-L214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L195-L214) (20 LOC)

```python
@classproperty
def griplink_endpoints(cls) -> Mapping[GripperState, GriplinkEndpoint]
```

**Explanation:** Griplink action server endpoints of the left gripper, by the state each
commands.

**Returns:** `Mapping[GripperState, GriplinkEndpoint]` — Returns `{GripperState.OPEN: GriplinkEndpoint(action_topic='/left_gripper/release', command=GriplinkCommand.RELEASE), GripperState.CLOSE: GriplinkEndpoint(action_topic='/left_gripper/grip',`.

**Implementation Details:**
- Key calls: `GriplinkEndpoint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.griplink_gripper.GriplinkGripper.griplink_endpoints) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.griplink_gripper.GriplinkGripper.griplink_endpoints`

#### `DAiSyLeftGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L216-L217`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L216-L217) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `DAiSyLeftGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L219-L240`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L219-L240) (22 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** The gripper stands open with its fingers at the start of their travel and closed
where the facing surfaces of their tips meet, 28 mm along it; further travel
carries the fingers past each other.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `DAiSyLeftGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L243-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L243-L244) (2 LOC)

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

#### `DAiSyLeftGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L247-L248`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L247-L248) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.X(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.X(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `DAiSyLeftGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L251-L261`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L251-L261) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_gripper_base_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_gripper_tool_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyRightGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L265-L337`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L265-L337) | **Bases:** `GriplinkGripper`, `HasTwoFingers[DAiSyRightGripperLeftFinger, DAiSyRightGripperRightFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 9 test

#### `DAiSyRightGripper.griplink_endpoints`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L270-L289`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L270-L289) (20 LOC)

```python
@classproperty
def griplink_endpoints(cls) -> Mapping[GripperState, GriplinkEndpoint]
```

**Explanation:** Griplink action server endpoints of the right gripper, by the state each
commands.

**Returns:** `Mapping[GripperState, GriplinkEndpoint]` — Returns `{GripperState.OPEN: GriplinkEndpoint(action_topic='/right_gripper/release', command=GriplinkCommand.RELEASE), GripperState.CLOSE: GriplinkEndpoint(action_topic='/right_gripper/grip`.

**Implementation Details:**
- Key calls: `GriplinkEndpoint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.griplink_gripper.GriplinkGripper.griplink_endpoints) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.griplink_gripper.GriplinkGripper.griplink_endpoints`

#### `DAiSyRightGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L291-L292`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L291-L292) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `DAiSyRightGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L294-L316`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L294-L316) (23 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** The gripper stands open with its fingers at the start of their travel and closed
where the facing surfaces of their tips meet, 28 mm along it; further travel
carries the fingers past each other.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `DAiSyRightGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L319-L320`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L319-L320) (2 LOC)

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

#### `DAiSyRightGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L323-L324`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L323-L324) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.X(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.X(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `DAiSyRightGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L327-L337`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L327-L337) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_gripper_base_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_gripper_too`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyLeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L341-L377`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L341-L377) | **Bases:** `Arm[DAiSyLeftGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `DAiSyLeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L342-L343`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L342-L343) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `DAiSyLeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L345-L364`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L345-L364) (20 LOC)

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

#### `DAiSyLeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L367-L377`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L367-L377) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'table_center'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_wrist_3_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyRightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L381-L417`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L381-L417) | **Bases:** `Arm[DAiSyRightGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `DAiSyRightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L382-L383`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L382-L383) (2 LOC)

```python
def setup_hardware_interfaces(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._setup_hardware_interfaces_for_active_connections`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `DAiSyRightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L385-L404`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L385-L404) (20 LOC)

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

#### `DAiSyRightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L407-L417`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L407-L417) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'table_center'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_wrist_3_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `DAiSyCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L421-L449`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L421-L449) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 4 test

DAiSy does not currently have a dedicated camera.

Setup a fake camera link in URDF to satisfy SemDT

#### `DAiSyCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L428-L429`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L428-L429) (2 LOC)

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

#### `DAiSyCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L431-L432`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L431-L432) (2 LOC)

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

#### `DAiSyCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L435-L449`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L435-L449) (15 LOC)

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

**Returns:** `Self` — Returns `cls(root=cls.create_optical_body(robot_root._world.get_body_in_branch_by_name(robot_root, 'camera_link'), HomogeneousTransformationMatrix()), camera_model=FieldOfViewCameraModel(an`.

**Implementation Details:**
- Key calls: `cls`, `cls.create_optical_body`, `robot_root._world.get_body_in_branch_by_name`, `HomogeneousTransformationMatrix`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`, `test/semantic_digital_twin_test/test_robots/test_optical_camera_roots.py:87 (test_approximate_camera_keeps_its_modeled_mount)`

### Class `DAiSy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L453-L512`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L453-L512) | **Bases:** `AbstractRobot`, `HasLeftRightArm[DAiSyLeftArm, DAiSyRightArm]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 50 test

Represents two UR5 Arms mounted on a table.

The arms are equipped with WEISS WPG 300-120 grippers

#### `DAiSy.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L461-L462`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L461-L462) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'package://iai_daisy_description/robots/daisy.urdf.xacro'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/conftest.py:646 (daisy_world)`, `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:138 (test_a_standalone_launcher_uses_the_description_its_robot_class_declares)`, `test/semantic_digital_twin_test/test_robots/test_robot_joint_names.py:58 (robot_world)`

#### `DAiSy._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L465-L466`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L465-L466) (2 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`):** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'table'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`

#### `DAiSy._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L468-L505`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L468-L505) (38 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation:** Loads `resources/collision_configs/daisy.srdf` as an ignore-collision rule on `world.collision_manager`, then registers default `AvoidExternalCollisions` (0.05 m buffer), `AvoidSelfCollisions` (0.03 m buffer), and four tighter `AvoidCollisionBetweenGroups` (0.015 m buffer) rules between forearm links and gripper wrist/side collision cylinders.

**Inherited Contract (`semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`):** Sets up collision rules for the robot.

**Implementation Details:**
- Key calls: `self._world.collision_manager.extend_default_rules`, `AvoidExternalCollisions`, `AvoidSelfCollisions`, `AvoidCollisionBetweenGroups`, `self._world.get_body_by_name`, `self._world.collision_manager.add_ignore_collision_rule`, `SelfCollisionMatrixRule.from_collision_srdf`, `os.path.join`, `Path`, `files`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `DAiSy._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L507-L508`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L507-L508) (2 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`):** Sets up velocity limits for 1-DOF connections in the robot.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_proportionally`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`

#### `DAiSy.all_end_effectors`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:L511-L512`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py#L511-L512) (2 LOC)

```python
@property
def all_end_effectors(self) -> list[EndEffector]
```

**Explanation:** Read-only property returning `[self.left_arm.end_effector, self.right_arm.end_effector]`.

**Returns:** `list[EndEffector]` — Every end effector of this robot, wherever it sits in the robot's parts.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.all_end_effectors) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.all_end_effectors`
- Test references: `test/semantic_digital_twin_test/test_gripper_configuration.py:25 (test_closed_configuration_carries_the_end_effectors_own_joint_state)`, `test/semantic_digital_twin_test/test_robots/test_daisy.py:29 (test_daisy_grippers_build_griplink_configurations)`, `test/semantic_digital_twin_test/test_robots/test_daisy.py:52 (test_daisy_grippers_serve_each_state_under_the_topic_of_its_griplink_endpoint)`, `test/semantic_digital_twin_test/test_robots/test_daisy.py:62 (test_daisy_grippers_serve_no_state_without_a_griplink_endpoint)`
