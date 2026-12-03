[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.tracy`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py) (570 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 16 classes, 0 top-level functions, 47 total functions/methods (47 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Tracy` dual-arm manipulation table setup (`Tracy`, `TracyLeftGripper`, `TracyRightGripper`, `TracyTable`), including open/close knuckle joint states, tabletop height computation (`top_z`), ROS xacro path, and arm-only velocity-limit scaling.

> **Module docstring:** The Tracy robot: its topics, controllers, joints, grippers and other robot parts.

## Contents

- **Classes:** [`TracyTopic`](#class-tracytopic) (0 methods), [`TracyControllerManager`](#class-tracycontrollermanager) (0 methods), [`TracyController`](#class-tracycontroller) (0 methods), [`TracyParallelGripperCommandTopic`](#class-tracyparallelgrippercommandtopic) (0 methods), [`TracyJoint`](#class-tracyjoint) (0 methods), [`TracyLeftGripperLeftFinger`](#class-tracyleftgripperleftfinger) (4 methods), [`TracyLeftGripperRightFinger`](#class-tracyleftgripperrightfinger) (4 methods), [`TracyRightGripperLeftFinger`](#class-tracyrightgripperleftfinger) (4 methods), [`TracyRightGripperRightFinger`](#class-tracyrightgripperrightfinger) (4 methods), [`TracyLeftGripper`](#class-tracyleftgripper) (7 methods), [`TracyRightGripper`](#class-tracyrightgripper) (7 methods), [`TracyLeftArm`](#class-tracyleftarm) (4 methods), [`TracyRightArm`](#class-tracyrightarm) (4 methods), [`TracyCamera`](#class-tracycamera) (3 methods), [`TracyTable`](#class-tracytable) (1 methods), [`Tracy`](#class-tracy) (5 methods)

## Classes

### Class `TracyTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L60-L71`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L60-L71) | **Bases:** `StrEnum` | **Class references:** 6 prod, 5 test

Topics the Tracy publishes the state of its parts on.

Each arm and each gripper runs its own controller, so each publishes its joints
separately instead of the one topic most robots use.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TracyControllerManager`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L74-L80`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L74-L80) | **Bases:** `StrEnum` | **Class references:** 2 prod, 4 test

The ros2_control controller managers of the Tracy, one per arm.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TracyController`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L83-L91`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L83-L91) | **Bases:** `StrEnum` | **Class references:** 2 prod, 3 test

The ros2_control controllers of the Tracy, as its controller managers name them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TracyParallelGripperCommandTopic`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L94-L101`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L94-L101) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The names the drivers of the Tracy's grippers serve their parallel gripper command
actions under, one driver per gripper.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TracyJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L104-L131`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L104-L131) | **Bases:** `JointName` | **Class references:** 4 prod, 50 test

Names of the Tracy's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed by
them stays a plain mapping of names to positions.

> **Note:** Connections that no controller commands, such as the grippers' inner knuckle
    and finger tip joints, are left out.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TracyLeftGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L135-L160`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L135-L160) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `TracyLeftGripperLeftFinger.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L137-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L137-L141) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the gripper this finger belongs to publishes its joints on.

**Returns:** `str` — Returns `TracyTopic.LEFT_GRIPPER_JOINT_STATES`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name, semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name`, `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:122 (PartReadFromADeclaredTopic.real_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:209 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:236 (test_a_base_lidar_whose_scanner_topic_is_unknown_declares_none)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:245 (test_a_finger_reads_the_topic_of_the_gripper_it_belongs_to)`

#### `TracyLeftGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L143-L144`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L143-L144) (2 LOC)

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

#### `TracyLeftGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L146-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L146-L147) (2 LOC)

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

#### `TracyLeftGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L150-L160`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L150-L160) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_robotiq_85_left_knuckle_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_robotiq_8`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyLeftGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L164-L189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L164-L189) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TracyLeftGripperRightFinger.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L166-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L166-L170) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the gripper this finger belongs to publishes its joints on.

**Returns:** `str` — Returns `TracyTopic.LEFT_GRIPPER_JOINT_STATES`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name, semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name`, `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`

#### `TracyLeftGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L172-L173`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L172-L173) (2 LOC)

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

#### `TracyLeftGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L175-L176`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L175-L176) (2 LOC)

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

#### `TracyLeftGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L179-L189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L179-L189) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_robotiq_85_right_knuckle_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_robotiq_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyRightGripperLeftFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L193-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L193-L218) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TracyRightGripperLeftFinger.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L195-L199`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L195-L199) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the gripper this finger belongs to publishes its joints on.

**Returns:** `str` — Returns `TracyTopic.RIGHT_GRIPPER_JOINT_STATES`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name, semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name`, `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`

#### `TracyRightGripperLeftFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L201-L202`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L201-L202) (2 LOC)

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

#### `TracyRightGripperLeftFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L204-L205`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L204-L205) (2 LOC)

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

#### `TracyRightGripperLeftFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L208-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L208-L218) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_robotiq_85_left_knuckle_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_robotiq`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyRightGripperRightFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L222-L247`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L222-L247) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `TracyRightGripperRightFinger.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L224-L228`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L224-L228) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic the gripper this finger belongs to publishes its joints on.

**Returns:** `str` — Returns `TracyTopic.RIGHT_GRIPPER_JOINT_STATES`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name, semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name`, `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:122 (PartReadFromADeclaredTopic.real_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:209 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:236 (test_a_base_lidar_whose_scanner_topic_is_unknown_declares_none)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:247 (test_a_finger_reads_the_topic_of_the_gripper_it_belongs_to)`

#### `TracyRightGripperRightFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L230-L231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L230-L231) (2 LOC)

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

#### `TracyRightGripperRightFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L233-L234`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L233-L234) (2 LOC)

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

#### `TracyRightGripperRightFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L237-L247`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L237-L247) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_robotiq_85_right_knuckle_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_roboti`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyLeftGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L251-L312`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L251-L312) | **Bases:** `Robotiq85Gripper[TracyLeftGripperLeftFinger, TracyLeftGripperRightFinger]`, `HasParallelGripperCommandServer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TracyLeftGripper.parallel_gripper_command_topic`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L256-L257`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L256-L257) (2 LOC)

```python
@classproperty
def parallel_gripper_command_topic(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`):** The name the driver serves the parallel gripper command action under.

Class-level property returning `TracyParallelGripperCommandTopic.LEFT_GRIPPER`.

**Returns:** `str` — Returns `TracyParallelGripperCommandTopic.LEFT_GRIPPER`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`

#### `TracyLeftGripper.commanded_connection`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L260-L261`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L260-L261) (2 LOC)

```python
@property
def commanded_connection(self) -> ActiveConnection1DOF
```

**Explanation (Inherited from `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection`):** The connection the driver's controller commands, whose position, in its own
units, a goal of the parallel gripper command action gives.

Read-only property returning `self.knuckle_joint`.

**Returns:** `ActiveConnection1DOF` — Returns `self.knuckle_joint`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection`

#### `TracyLeftGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L263-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L263-L264) (2 LOC)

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

#### `TracyLeftGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L266-L291`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L266-L291) (26 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Constructs and returns `OPEN` (`[0.0, 0.0]`) and `CLOSE` (`[0.8, -0.8]`) `JointState` presets on Tracy's left gripper left/right knuckle connections.

**Inherited Contract (`semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

**Returns:** `list[JointState]`

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `TracyLeftGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L294-L295`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L294-L295) (2 LOC)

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

#### `TracyLeftGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L298-L299`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L298-L299) (2 LOC)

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

#### `TracyLeftGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L302-L312`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L302-L312) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_robotiq_85_base_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_tool_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyRightGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L316-L370`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L316-L370) | **Bases:** `Robotiq85Gripper[TracyRightGripperLeftFinger, TracyRightGripperRightFinger]`, `HasParallelGripperCommandServer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `TracyRightGripper.parallel_gripper_command_topic`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L321-L322`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L321-L322) (2 LOC)

```python
@classproperty
def parallel_gripper_command_topic(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`):** The name the driver serves the parallel gripper command action under.

Class-level property returning `TracyParallelGripperCommandTopic.RIGHT_GRIPPER`.

**Returns:** `str` — Returns `TracyParallelGripperCommandTopic.RIGHT_GRIPPER`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.parallel_gripper_command_topic`

#### `TracyRightGripper.commanded_connection`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L325-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L325-L326) (2 LOC)

```python
@property
def commanded_connection(self) -> ActiveConnection1DOF
```

**Explanation (Inherited from `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection`):** The connection the driver's controller commands, whose position, in its own
units, a goal of the parallel gripper command action gives.

Read-only property returning `self.knuckle_joint`.

**Returns:** `ActiveConnection1DOF` — Returns `self.knuckle_joint`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.commanded_connection`

#### `TracyRightGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L328-L329`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L328-L329) (2 LOC)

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

#### `TracyRightGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L331-L349`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L331-L349) (19 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `self._world.get_connection_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `TracyRightGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L352-L353`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L352-L353) (2 LOC)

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

#### `TracyRightGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L356-L357`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L356-L357) (2 LOC)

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

#### `TracyRightGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L360-L370`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L360-L370) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_robotiq_85_base_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_tool`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyLeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L374-L403`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L374-L403) | **Bases:** `UR10eArm[TracyLeftGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `TracyLeftArm.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L376-L380`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L376-L380) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic this arm's controller publishes its joints on.

**Returns:** `str` — Returns `TracyTopic.LEFT_ARM_JOINT_STATES`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name, semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name`, `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:122 (PartReadFromADeclaredTopic.real_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:209 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:236 (test_a_base_lidar_whose_scanner_topic_is_unknown_declares_none)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:240 (test_an_arm_of_a_robot_publishing_per_controller_reads_its_own_topic)`

#### `TracyLeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L382-L383`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L382-L383) (2 LOC)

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

#### `TracyLeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L385-L392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L385-L392) (8 LOC)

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

#### `TracyLeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L395-L403`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L395-L403) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'table'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_wrist_3_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyRightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L407-L436`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L407-L436) | **Bases:** `UR10eArm[TracyRightGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

#### `TracyRightArm.topic_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L409-L413`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L409-L413) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic this arm's controller publishes its joints on.

**Returns:** `str` — Returns `TracyTopic.RIGHT_ARM_JOINT_STATES`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name, semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name`, `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:122 (PartReadFromADeclaredTopic.real_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:209 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:236 (test_a_base_lidar_whose_scanner_topic_is_unknown_declares_none)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:241 (test_an_arm_of_a_robot_publishing_per_controller_reads_its_own_topic)`

#### `TracyRightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L415-L416`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L415-L416) (2 LOC)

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

#### `TracyRightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L418-L425`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L418-L425) (8 LOC)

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

#### `TracyRightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L428-L436`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L428-L436) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'table'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_wrist_3_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `TracyCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L440-L465`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L440-L465) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

Tracy's fixed camera rooted at its calibrated camera link.

#### `TracyCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L445-L446`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L445-L446) (2 LOC)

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

#### `TracyCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L448-L449`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L448-L449) (2 LOC)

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

#### `TracyCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L452-L465`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L452-L465) (14 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'camera_link'), camera_model=FieldOfViewCameraModel(angular_extent=FieldOfView(horizontal_angle=1.047, vertical_an`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`

### Class `TracyTable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L469-L489`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L469-L489) | **Bases:** `MountingTable` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

The table Tracy's arms are bolted onto.

#### `TracyTable.top_z`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L475-L489`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L475-L489) (15 LOC)

```python
@property
def top_z(self) -> float
```

**Explanation:** Computes the world-frame Z height of Tracy's tabletop surface by finding the collision shape with the largest horizontal footprint (`scale.x * scale.y`) and summing the table root's Z translation, the tabletop shape's local Z origin, and half its Z thickness.

**Contract (Docstring):** Height of the table top above the world root, in metres.

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `tabletop.origin.to_np`, `self._world.compute_forward_kinematics_np`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_real_tracy/demo.py:91 (<module>)`, `experiments/src/experiments/robocasa_kitchen_demo.py:340 (_spawn_robot_and_prepare_pick_up)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:438 (physically_simulated_block_context)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:86 (test_the_mounting_table_is_a_table_at_the_robots_root)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:279 (ArmSwungIntoAWall.next_to)`

### Class `Tracy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L493-L570`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L493-L570) | **Bases:** `AbstractRobot`, `HasLeftRightArm[TracyLeftArm, TracyRightArm]`, `HasSensors[TracyCamera]`, `HasMountingTable[TracyTable]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 19 prod, 50 test

The dual UR10 arm setup used in the TraceBot project.

https://vib.ai.uni-bremen.de/page/comingsoon/the-tracebot-laboratory/

#### `Tracy.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L506-L507`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L506-L507) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation:** Classmethod returning the ROS package URI `"package://iai_tracy_description/urdf/tracy.urdf.xacro"` used to load Tracy's URDF.

**Inherited Contract (`semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Cross-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:82 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:318 (MontessoriScene.build_world)`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/conftest.py:612 (tracy_world)`, `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:138 (test_a_standalone_launcher_uses_the_description_its_robot_class_declares)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:103 (<module>)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:59 (_worlds_of_supported_robots_setup)` (+5 more)

#### `Tracy._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L510-L511`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L510-L511) (2 LOC)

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

#### `Tracy._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L513-L535`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L513-L535) (23 LOC)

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

#### `Tracy._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L537-L566`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L537-L566) (30 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation:** Collects all non-end-effector 1-DOF arm connections, computes `arm_scale = min(1.0, 0.2 / fastest_arm_velocity)` so the fastest arm joint is capped at `0.2 rad/s` proportionally, and applies the scaled limits via `tighten_dof_velocity_limits_of_1dof_connections` while leaving gripper finger velocity limits untouched.

**Contract (Docstring):** Slow the arms down to 0.2 rad/s at their fastest joint, keeping the joints'
proportions.

The grippers keep the description's own limits: a finger is no danger at that
speed, and scaling it down with the arms would leave it too slow to close within
a motion.

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_of_1dof_connections`, `min`, `max`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`

#### `Tracy.all_end_effectors`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:L569-L570`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py#L569-L570) (2 LOC)

```python
@property
def all_end_effectors(self) -> list[EndEffector]
```

**Explanation:** Read-only property returning `[self.left_arm.end_effector, self.right_arm.end_effector]`.

**Returns:** `list[EndEffector]` — Every end effector of this robot, wherever it sits in the robot's parts.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.all_end_effectors) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.all_end_effectors`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:409 (test_pr2_semantic_annotation)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:480 (test_tracy_semantic_annotation)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:488 (test_hsrb_semantic_annotation)`
