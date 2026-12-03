[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.tiago`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py) (1236 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 34 classes, 0 top-level functions, 100 total functions/methods (100 active, 0 test-only, 0 unreferenced)

## Overview

Defines the PAL Robotics `Tiago` dual-arm mobile robot (both ROS/URDF and MuJoCo variants), including `ServoedByItsMujocoModel` actuator gains extracted from `tiago_dual_position.xml` and `TiagoMujocoCamera` optical-frame attachment.

> **Module docstring:** The TIAGo robot: its joints, grippers and other robot parts.

## Contents

- **Classes:** [`TiagoOdomTopic`](#class-tiagoodomtopic) (0 methods), [`TiagoParallelGripperCommandTopic`](#class-tiagoparallelgrippercommandtopic) (0 methods), [`TiagoJoint`](#class-tiagojoint) (0 methods), [`TiagoLeftThumb`](#class-tiagoleftthumb) (3 methods), [`TiagoLeftIndexFinger`](#class-tiagoleftindexfinger) (3 methods), [`TiagoRightThumb`](#class-tiagorightthumb) (3 methods), [`TiagoRightIndexFinger`](#class-tiagorightindexfinger) (3 methods), [`TiagoGripper`](#class-tiagogripper) (6 methods), [`TiagoLeftGripper`](#class-tiagoleftgripper) (3 methods), [`TiagoRightGripper`](#class-tiagorightgripper) (3 methods), [`TiagoLeftArm`](#class-tiagoleftarm) (3 methods), [`TiagoRightArm`](#class-tiagorightarm) (3 methods), [`TiagoCamera`](#class-tiagocamera) (3 methods), [`TiagoNeck`](#class-tiagoneck) (3 methods), [`TiagoTorso`](#class-tiagotorso) (3 methods), [`TiagoBaseLidar`](#class-tiagobaselidar) (1 methods), [`TiagoMobileBase`](#class-tiagomobilebase) (5 methods), [`Tiago`](#class-tiago) (4 methods), [`TiagoMujocoFingerJoint`](#class-tiagomujocofingerjoint) (0 methods), [`TiagoMujocoBody`](#class-tiagomujocobody) (0 methods), [`ServoedByItsMujocoModel`](#class-servoedbyitsmujocomodel) (3 methods), [`TiagoMujocoLeftThumb`](#class-tiagomujocoleftthumb) (3 methods), [`TiagoMujocoLeftIndexFinger`](#class-tiagomujocoleftindexfinger) (3 methods), [`TiagoMujocoRightThumb`](#class-tiagomujocorightthumb) (3 methods), [`TiagoMujocoRightIndexFinger`](#class-tiagomujocorightindexfinger) (3 methods), [`TiagoMujocoLeftGripper`](#class-tiagomujocoleftgripper) (5 methods), [`TiagoMujocoRightGripper`](#class-tiagomujocorightgripper) (5 methods), [`TiagoMujocoLeftArm`](#class-tiagomujocoleftarm) (3 methods), [`TiagoMujocoRightArm`](#class-tiagomujocorightarm) (3 methods), [`TiagoMujocoCamera`](#class-tiagomujococamera) (3 methods), [`TiagoMujocoNeck`](#class-tiagomujoconeck) (3 methods), [`TiagoMujocoTorso`](#class-tiagomujocotorso) (3 methods), [`TiagoMujocoMobileBase`](#class-tiagomujocomobilebase) (6 methods), [`TiagoMujoco`](#class-tiagomujoco) (5 methods)

## Classes

### Class `TiagoOdomTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L76-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L76-L84) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Names of the topics the Tiago publishes odometry, where it does not
follow conventional names.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TiagoParallelGripperCommandTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L89-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L89-L96) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The names the drivers of the Tiago's grippers serve their parallel gripper command
actions under, one driver per gripper.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TiagoJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L99-L130`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L99-L130) | **Bases:** `JointName` | **Class references:** 50 prod, 4 test

Names of the Tiago's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed by
them stays a plain mapping of names to positions.

> **Note:** Connections that no controller commands, such as the base wheels and the
    gripper's coupled knuckle and inner finger joints, are left out.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TiagoLeftThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L134-L152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L134-L152) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoLeftThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L135-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L135-L136) (2 LOC)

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

#### `TiagoLeftThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L138-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L138-L139) (2 LOC)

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

#### `TiagoLeftThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L142-L152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L142-L152) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_left_base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_left_left_inner_f`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoLeftIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L156-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L156-L174) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoLeftIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L157-L158`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L157-L158) (2 LOC)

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

#### `TiagoLeftIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L160-L161`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L160-L161) (2 LOC)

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

#### `TiagoLeftIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L164-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L164-L174) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_left_base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_left_right_inner_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoRightThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L178-L196`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L178-L196) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoRightThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L179-L180`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L179-L180) (2 LOC)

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

#### `TiagoRightThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L182-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L182-L183) (2 LOC)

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

#### `TiagoRightThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L186-L196`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L186-L196) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_right_base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_right_left_inner`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoRightIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L200-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L200-L218) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoRightIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L201-L202`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L201-L202) (2 LOC)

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

#### `TiagoRightIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L204-L205`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L204-L205) (2 LOC)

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

#### `TiagoRightIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L208-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L208-L218) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_right_base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_right_right_inne`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L222-L276`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L222-L276) | **Bases:** `EndEffector`, `HasParallelGripperCommandServer`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A Robotiq gripper of a Tiago, whose joints all follow the one joint its controller
commands.

#### `TiagoGripper.finger_joint`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L230-L234`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L230-L234) (5 LOC)

```python
@classproperty
@abstractmethod
def finger_joint(cls) -> TiagoJoint
```

**Explanation:** The joint the controller commands, which every other joint of the gripper
mimics.

**Returns:** `TiagoJoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.tiago.TiagoLeftGripper.finger_joint`, `semantic_digital_twin.robots.tiago.TiagoRightGripper.finger_joint`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:238 (TiagoGripper.commanded_connection)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:242 (TiagoGripper.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:252 (TiagoGripper.setup_joint_states)`

#### `TiagoGripper.commanded_connection`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L237-L238`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L237-L238) (2 LOC)

```python
@property
def commanded_connection(self) -> ActiveConnection1DOF
```

**Explanation (Inherited from `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection`):** The connection the driver's controller commands, whose position, in its own
units, a goal of the parallel gripper command action gives.

Read-only property returning `self._world.get_connection_by_name(self.finger_joint)`.

**Returns:** `ActiveConnection1DOF` — Returns `self._world.get_connection_by_name(self.finger_joint)`.

**Implementation Details:**
- Key calls: `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection`

#### `TiagoGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L240-L244`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L240-L244) (5 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._world.set_dofs_has_hardware_interface`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `TiagoGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L246-L268`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L246-L268) (23 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** The gripper stands open with `finger_joint` at its lower limit and closed
with it at its upper limit.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `TiagoGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L271-L272`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L271-L272) (2 LOC)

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

#### `TiagoGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L275-L276`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L275-L276) (2 LOC)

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

### Class `TiagoLeftGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L280-L302`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L280-L302) | **Bases:** `TiagoGripper`, `HasTwoFingers[TiagoLeftThumb, TiagoLeftIndexFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoLeftGripper.finger_joint`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L284-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L284-L285) (2 LOC)

```python
@classproperty
def finger_joint(cls) -> TiagoJoint
```

**Explanation (Inherited from `semantic_digital_twin.robots.tiago.TiagoGripper.finger_joint`):** The joint the controller commands, which every other joint of the gripper
mimics.

Class-level property returning `TiagoJoint.LEFT_GRIPPER_FINGER`.

**Returns:** `TiagoJoint` — Returns `TiagoJoint.LEFT_GRIPPER_FINGER`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.tiago.TiagoGripper.finger_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.tiago.TiagoGripper.finger_joint`
- Test references: `test/semantic_digital_twin_test/test_robots/test_parallel_gripper_command_servers.py:32 (test_the_servers_of_tiagos_grippers_command_the_finger_joint_of_each_gripper)`

#### `TiagoLeftGripper.parallel_gripper_command_topic`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L288-L289`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L288-L289) (2 LOC)

```python
@classproperty
def parallel_gripper_command_topic(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`):** The name the driver serves the parallel gripper command action under.

Class-level property returning `TiagoParallelGripperCommandTopic.LEFT_GRIPPER`.

**Returns:** `str` — Returns `TiagoParallelGripperCommandTopic.LEFT_GRIPPER`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`

#### `TiagoLeftGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L292-L302`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L292-L302) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_left_base_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_left_grasp`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoRightGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L306-L328`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L306-L328) | **Bases:** `TiagoGripper`, `HasTwoFingers[TiagoRightThumb, TiagoRightIndexFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoRightGripper.finger_joint`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L310-L311`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L310-L311) (2 LOC)

```python
@classproperty
def finger_joint(cls) -> TiagoJoint
```

**Explanation (Inherited from `semantic_digital_twin.robots.tiago.TiagoGripper.finger_joint`):** The joint the controller commands, which every other joint of the gripper
mimics.

Class-level property returning `TiagoJoint.RIGHT_GRIPPER_FINGER`.

**Returns:** `TiagoJoint` — Returns `TiagoJoint.RIGHT_GRIPPER_FINGER`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.tiago.TiagoGripper.finger_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.tiago.TiagoGripper.finger_joint`
- Test references: `test/semantic_digital_twin_test/test_robots/test_parallel_gripper_command_servers.py:32 (test_the_servers_of_tiagos_grippers_command_the_finger_joint_of_each_gripper)`

#### `TiagoRightGripper.parallel_gripper_command_topic`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L314-L315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L314-L315) (2 LOC)

```python
@classproperty
def parallel_gripper_command_topic(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`):** The name the driver serves the parallel gripper command action under.

Class-level property returning `TiagoParallelGripperCommandTopic.RIGHT_GRIPPER`.

**Returns:** `str` — Returns `TiagoParallelGripperCommandTopic.RIGHT_GRIPPER`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`

#### `TiagoRightGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L318-L328`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L318-L328) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_right_base_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'gripper_right_gra`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoLeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L332-L373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L332-L373) | **Bases:** `Arm[TiagoLeftGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoLeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L333-L347`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L333-L347) (15 LOC)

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

#### `TiagoLeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L349-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L349-L360) (12 LOC)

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

#### `TiagoLeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L363-L373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L363-L373) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'arm_left_tool_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoRightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L377-L418`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L377-L418) | **Bases:** `Arm[TiagoRightGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoRightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L378-L392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L378-L392) (15 LOC)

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

#### `TiagoRightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L394-L405`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L394-L405) (12 LOC)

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

#### `TiagoRightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L408-L418`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L408-L418) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'arm_right_tool_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L422-L455`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L422-L455) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

Camera attached to its robot model's optical frame.

#### `TiagoCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L428-L449`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L428-L449) (22 LOC)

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
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

#### `TiagoCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L451-L452`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L451-L452) (2 LOC)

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

#### `TiagoCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L454-L455`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L454-L455) (2 LOC)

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

### Class `TiagoNeck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L459-L483`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L459-L483) | **Bases:** `Neck[TiagoCamera]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoNeck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L460-L469`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L460-L469) (10 LOC)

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

#### `TiagoNeck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L471-L472`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L471-L472) (2 LOC)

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

#### `TiagoNeck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L475-L483`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L475-L483) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'head_2_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoTorso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L487-L533`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L487-L533) | **Bases:** `Torso`, `HasLeftRightArm[TiagoLeftArm, TiagoRightArm]`, `HasNeck[TiagoNeck]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoTorso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L490-L498`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L490-L498) (9 LOC)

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

#### `TiagoTorso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L500-L520`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L500-L520) (21 LOC)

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

#### `TiagoTorso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L523-L533`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L523-L533) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_fixed_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso_lift_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoBaseLidar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L537-L561`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L537-L561) | **Bases:** `Lidar` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

The SICK TIM551 scanner sweeping the floor in front of the Tiago's base.

> **Note:** The description's own beam count is not a whole number, so the scanner's
    angular resolution of a third of a degree gives the angle between two beams.

#### `TiagoBaseLidar.with_source`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L546-L561`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L546-L561) (16 LOC)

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

### Class `TiagoMobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L565-L597`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L565-L597) | **Bases:** `MobileBase[DifferentialDrive]`, `HasTorso[TiagoTorso]`, `HasLidar[TiagoBaseLidar]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Differential-drive mobile base of the Tiago robot carrying its torso

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `full_body_controlled` | `bool` | `field(default=True, kw_only=True)` |  |

#### `TiagoMobileBase.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L573-L577`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L573-L577) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the Tiago publishes its odometry on.

**Returns:** `str` — Returns `TiagoOdomTopic.ODOMETRY`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`

#### `TiagoMobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L580-L581`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L580-L581) (2 LOC)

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

#### `TiagoMobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L585-L586`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L585-L586) (2 LOC)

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

#### `TiagoMobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L588-L589`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L588-L589) (2 LOC)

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

#### `TiagoMobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L592-L597`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L592-L597) (6 LOC)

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

### Class `Tiago`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L601-L641`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L601-L641) | **Bases:** `AbstractRobot`, `HasMobileBase[TiagoMobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 27 test

The Tiago++ robot by PAL Robotics with updated Robotiq grippers.

https://pal-robotics.com/blog/tiago-bi-manual-robot-research/

#### `Tiago.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L609-L610`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L609-L610) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'package://iai_tiago_description/urdf/tiago_from_our_robot.urdf'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/semantic_digital_twin_test/test_adapters/test_urdf.py:228 (tiago_parser)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:45 (LidarCase.annotate_own_world)`, `test/semantic_digital_twin_test/test_robots/test_robot_joint_names.py:58 (robot_world)`

#### `Tiago._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L613-L614`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L613-L614) (2 LOC)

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

#### `Tiago._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L616-L637`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L616-L637) (22 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`):** Sets up collision rules for the robot.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self._world.collision_manager.extend_default_rules`, `AvoidExternalCollisions`, `AvoidSelfCollisions`, `self._world.collision_manager.add_ignore_collision_rule`, `SelfCollisionMatrixRule.from_collision_srdf`, `os.path.join`, `Path`, `files`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `Tiago._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L639-L641`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L639-L641) (3 LOC)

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

### Class `TiagoMujocoFingerJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L647-L657`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L647-L657) | **Bases:** `JointName` | **Class references:** 4 prod, 2 test

Names of the sliding finger joints of MuJoCo's own model of the Tiago, which has
them in place of the URDF's linkage; its other joints are named as in
`TiagoJoint`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TiagoMujocoBody`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L660-L678`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L660-L678) | **Bases:** `StrEnum` | **Class references:** 23 prod, 2 test

Names of the bodies of MuJoCo's own model of the Tiago that its parts are rooted in
or end at.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ServoedByItsMujocoModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L685-L775`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L685-L775) | **Bases:** `ServoedRobotPart`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 0 test

A part of the MuJoCo Tiago whose joints are driven in a physical simulation by the
drives of `drive_of_each_model_joint`.

#### `ServoedByItsMujocoModel.drive_of_each_model_joint`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L692-L763`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L692-L763) (72 LOC)

```python
@classproperty
def drive_of_each_model_joint(cls) -> dict[str, JointDrive]
```

**Explanation:** Classproperty returning the dictionary of `JointDrive` (`ServoGains` stiffness, damping, and torque limit) for all 21 servoed torso, head, dual-arm, and finger joints of `tiago_dual_position.xml`.

**Contract (Docstring):** What drives every servoed joint of the MuJoCo description, by the name that
description gives it: the stiffness and force limit of the position actuators
of `tiago_dual_position.xml`, and the damping MuJoCo works out for the damping
ratio of 1 they state.

**Returns:** `dict[str, JointDrive]`

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:772 (ServoedByItsMujocoModel.drive_of_each_joint)`

#### `ServoedByItsMujocoModel.holds_its_own_weight`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L766-L767`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L766-L767) (2 LOC)

```python
@classproperty
def holds_its_own_weight(cls) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.holds_its_own_weight`):** Whether a physical simulation carries the weight of this part's bodies, see
`_compensate_gravity`.

Class-level property returning `True`.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.holds_its_own_weight) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.holds_its_own_weight`

#### `ServoedByItsMujocoModel.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L770-L775`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L770-L775) (6 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`):** What drives each joint of this part, by the joint's name.

Read-only property returning `{connection.name.name: self.drive_of_each_model_joint[connection.name.name] for connection in self.active_connections if isinstance(connection, ActiveConnection1DOF)}`.

**Returns:** `dict[str, JointDrive]` — Returns `{connection.name.name: self.drive_of_each_model_joint[connection.name.name] for connection in self.active_connections if isinstance(connection, ActiveConnection1DOF)}`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

### Class `TiagoMujocoLeftThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L779-L797`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L779-L797) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoLeftThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L780-L781`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L780-L781) (2 LOC)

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

#### `TiagoMujocoLeftThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L783-L784`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L783-L784) (2 LOC)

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

#### `TiagoMujocoLeftThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L787-L797`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L787-L797) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.LEFT_WRIST), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.LEFT_GRI`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoLeftIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L801-L819`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L801-L819) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoLeftIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L802-L803`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L802-L803) (2 LOC)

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

#### `TiagoMujocoLeftIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L805-L806`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L805-L806) (2 LOC)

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

#### `TiagoMujocoLeftIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L809-L819`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L809-L819) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.LEFT_WRIST), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.LEFT_GRI`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoRightThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L823-L841`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L823-L841) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoRightThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L824-L825`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L824-L825) (2 LOC)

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

#### `TiagoMujocoRightThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L827-L828`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L827-L828) (2 LOC)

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

#### `TiagoMujocoRightThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L831-L841`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L831-L841) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.RIGHT_WRIST), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.RIGHT_G`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoRightIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L845-L863`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L845-L863) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoRightIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L846-L847`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L846-L847) (2 LOC)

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

#### `TiagoMujocoRightIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L849-L850`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L849-L850) (2 LOC)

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

#### `TiagoMujocoRightIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L853-L863`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L853-L863) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.RIGHT_WRIST), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.RIGHT_G`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoLeftGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L867-L917`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L867-L917) | **Bases:** `EndEffector`, `HasTwoFingers[TiagoMujocoLeftThumb, TiagoMujocoLeftIndexFinger]`, `ServoedByItsMujocoModel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoLeftGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L872-L873`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L872-L873) (2 LOC)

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

#### `TiagoMujocoLeftGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L875-L896`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L875-L896) (22 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** The hand opens and closes to the ends of its fingers' travel.

**Returns:** `list[JointState]` — Returns `[gripper_close, gripper_open]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `TiagoMujocoLeftGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L899-L900`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L899-L900) (2 LOC)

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

#### `TiagoMujocoLeftGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L903-L904`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L903-L904) (2 LOC)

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

#### `TiagoMujocoLeftGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L907-L917`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L907-L917) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.LEFT_WRIST), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.L`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoRightGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L921-L971`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L921-L971) | **Bases:** `EndEffector`, `HasTwoFingers[TiagoMujocoRightThumb, TiagoMujocoRightIndexFinger]`, `ServoedByItsMujocoModel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoRightGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L926-L927`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L926-L927) (2 LOC)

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

#### `TiagoMujocoRightGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L929-L950`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L929-L950) (22 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** The hand opens and closes to the ends of its fingers' travel.

**Returns:** `list[JointState]` — Returns `[gripper_close, gripper_open]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `TiagoMujocoRightGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L953-L954`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L953-L954) (2 LOC)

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

#### `TiagoMujocoRightGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L957-L958`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L957-L958) (2 LOC)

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

#### `TiagoMujocoRightGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L961-L971`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L961-L971) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.RIGHT_WRIST), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoLeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L975-L1003`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L975-L1003) | **Bases:** `Arm[TiagoMujocoLeftGripper]`, `ServoedByItsMujocoModel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoLeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L976-L977`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L976-L977) (2 LOC)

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

#### `TiagoMujocoLeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L979-L990`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L979-L990) (12 LOC)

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

#### `TiagoMujocoLeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L993-L1003`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L993-L1003) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.TORSO_LIFT), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.LEFT_WRI`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoRightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1007-L1035`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1007-L1035) | **Bases:** `Arm[TiagoMujocoRightGripper]`, `ServoedByItsMujocoModel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoRightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1008-L1009`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1008-L1009) (2 LOC)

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

#### `TiagoMujocoRightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1011-L1022`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1011-L1022) (12 LOC)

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

#### `TiagoMujocoRightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1025-L1035`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1025-L1035) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.TORSO_LIFT), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.RIGHT_WR`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1042-L1080`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1042-L1080) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

Head-mounted camera with optical forward aligned to the head's positive X axis.

#### `TiagoMujocoCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1048-L1074`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1048-L1074) (27 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Locates `TiagoMujocoBody.HEAD` below `robot_root`, attaches a synthetic optical body via `create_optical_body` with the ROS optical-axis rotation matrix, and returns a default `TiagoMujocoCamera` configured with its `FieldOfViewCameraModel` and height bounds.

**Contract (Docstring):** Attach an optical frame to the head below the supplied robot root.

**Parameters:**
- `robot_root`: `KinematicStructureEntity` — Root of the robot branch containing the head.

**Returns:** `Self` — Camera configured for the head's mounting frame.

**Implementation Details:**
- Key calls: `cls`, `cls.create_optical_body`, `robot_root._world.get_body_in_branch_by_name`, `HomogeneousTransformationMatrix`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`, `test/semantic_digital_twin_test/test_robots/test_tiago_camera.py:39 (test_camera_optical_forward_follows_head_forward)`

#### `TiagoMujocoCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1076-L1077`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1076-L1077) (2 LOC)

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

#### `TiagoMujocoCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1079-L1080`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1079-L1080) (2 LOC)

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

### Class `TiagoMujocoNeck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1084-L1102`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1084-L1102) | **Bases:** `Neck[TiagoMujocoCamera]`, `ServoedByItsMujocoModel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoNeck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1085-L1086`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1085-L1086) (2 LOC)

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

#### `TiagoMujocoNeck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1088-L1089`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1088-L1089) (2 LOC)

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

#### `TiagoMujocoNeck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1092-L1102`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1092-L1102) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.TORSO_LIFT), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.HEAD))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoTorso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1106-L1145`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1106-L1145) | **Bases:** `Torso`, `HasLeftRightArm[TiagoMujocoLeftArm, TiagoMujocoRightArm]`, `HasNeck[TiagoMujocoNeck]`, `ServoedByItsMujocoModel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoTorso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1112-L1113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1112-L1113) (2 LOC)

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

#### `TiagoMujocoTorso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1115-L1132`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1115-L1132) (18 LOC)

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

#### `TiagoMujocoTorso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1135-L1145`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1135-L1145) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.BASE), tip=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.TORSO_LIFT))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujocoMobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1149-L1188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1149-L1188) | **Bases:** `MobileBase[DifferentialDrive]`, `HasTorso[TiagoMujocoTorso]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TiagoMujocoMobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1151-L1152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1151-L1152) (2 LOC)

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

#### `TiagoMujocoMobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1154-L1155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1154-L1155) (2 LOC)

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

#### `TiagoMujocoMobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1157-L1158`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1157-L1158) (2 LOC)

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

#### `TiagoMujocoMobileBase.drive_servos`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1161-L1169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1161-L1169) (9 LOC)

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

#### `TiagoMujocoMobileBase._setup_servos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1171-L1177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1171-L1177) (7 LOC)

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

#### `TiagoMujocoMobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1180-L1188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1180-L1188) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, TiagoMujocoBody.BASE), full_body_controlled=False)`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TiagoMujoco`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1192-L1236`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1192-L1236) | **Bases:** `AbstractRobot`, `HasMobileBase[TiagoMujocoMobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 11 test

Class that describes the Take It And Go Robot (TIAGo).

Described by MuJoCo's own model of the robot, whose gripper is two sliding fingers,
rather than by the URDF, whose gripper is a linkage. The model carries fewer bodies
than the URDF, the camera's optical frame among those it leaves out.

#### `TiagoMujoco.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1202-L1203`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1202-L1203) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'package://iai_tiago_description/mjcf/tiago_dual.xml'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1211 (TiagoMujoco.from_description)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_servoed_robot_parts.py:85 (_parse_urdf)`, `test/semantic_digital_twin_test/test_robots/test_servoed_robot_parts.py:92 (_parse_mjcf)`, `test/semantic_digital_twin_test/test_robots/test_tiago_mujoco.py:110 (test_a_servo_keeps_the_joint_dynamics_its_description_states)`

#### `TiagoMujoco.from_description`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1206-L1214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1206-L1214) (9 LOC)

```python
@classmethod
def from_description(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — This robot, read from its MJCF without the world body MJCF puts above every robot's root.

**Implementation Details:**
- Key calls: `cls.from_world`, `world.modify_world`, `world.remove_kinematic_structure_entity`, `MJCFParser(cls.get_ros_file_path()).create_world`, `MJCFParser`, `cls.get_ros_file_path`
- Raises: `RobotDescriptionMissingError` (If this robot declares no description file.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.from_description`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:172 (RobotSpecification._create_described_robot)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_tiago_mujoco.py:61 (test_the_robot_hangs_straight_off_the_drive_that_moves_it)`

#### `TiagoMujoco._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1217-L1218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1217-L1218) (2 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`):** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `TiagoMujocoBody.BASE`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`

#### `TiagoMujoco._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1220-L1231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1220-L1231) (12 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation:** Avoid collisions with everything but the robot itself, whose description states
which of its own bodies may touch.

**Implementation Details:**
- Key calls: `self._world.collision_manager.extend_default_rules`, `AvoidExternalCollisions`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `TiagoMujoco._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:L1233-L1236`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py#L1233-L1236) (4 LOC)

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
