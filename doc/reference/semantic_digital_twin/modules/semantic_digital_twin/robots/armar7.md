[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.armar7`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py) (609 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 20 classes, 0 top-level functions, 63 total functions/methods (63 active, 0 test-only, 0 unreferenced)

## Overview

Defines the humanoid `Armar7` robot model (`Armar7Joint`, five-finger left/right hands, arms, head, torso, and mobile base) and its semantic robot parts.

> **Module docstring:** The ARMAR-7 robot: its joints and robot parts.

## Contents

- **Classes:** [`Armar7Joint`](#class-armar7joint) (0 methods), [`Armar7LeftThumb`](#class-armar7leftthumb) (3 methods), [`Armar7LeftRingFinger`](#class-armar7leftringfinger) (3 methods), [`Armar7LeftPinkyFinger`](#class-armar7leftpinkyfinger) (3 methods), [`Armar7LeftMiddleFinger`](#class-armar7leftmiddlefinger) (3 methods), [`Armar7LeftIndexFinger`](#class-armar7leftindexfinger) (3 methods), [`Armar7RightThumb`](#class-armar7rightthumb) (3 methods), [`Armar7RightRingFinger`](#class-armar7rightringfinger) (3 methods), [`Armar7RightPinkyFinger`](#class-armar7rightpinkyfinger) (3 methods), [`Armar7RightMiddleFinger`](#class-armar7rightmiddlefinger) (3 methods), [`Armar7RightIndexFinger`](#class-armar7rightindexfinger) (3 methods), [`Armar7LeftGripper`](#class-armar7leftgripper) (5 methods), [`Armar7RightGripper`](#class-armar7rightgripper) (5 methods), [`Armar7LeftArm`](#class-armar7leftarm) (3 methods), [`Armar7RightArm`](#class-armar7rightarm) (3 methods), [`AzureKinectRGB`](#class-azurekinectrgb) (3 methods), [`Armar7Neck`](#class-armar7neck) (3 methods), [`Armar7Torso`](#class-armar7torso) (3 methods), [`Armar7MobileBase`](#class-armar7mobilebase) (4 methods), [`Armar7`](#class-armar7) (4 methods)

## Classes

### Class `Armar7Joint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L48-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L48-L89) | **Bases:** `JointName` | **Class references:** 0 prod, 2 test

Names of the Armar7's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed by
them stays a plain mapping of names to positions.

> **Note:** Each hand exposes its four actuators; the phalanx joints they drive and the
    virtual gaze connections are left out.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Armar7LeftThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L93-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L93-L111) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7LeftThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L94-L95`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L94-L95) (2 LOC)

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

#### `Armar7LeftThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L97-L98`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L97-L98) (2 LOC)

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

#### `Armar7LeftThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L101-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L101-L111) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand L Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Thumb L Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7LeftRingFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L115-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L115-L133) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7LeftRingFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L116-L117`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L116-L117) (2 LOC)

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

#### `Armar7LeftRingFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L119-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L119-L120) (2 LOC)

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

#### `Armar7LeftRingFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L123-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L123-L133) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand L Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Ring L Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7LeftPinkyFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L137-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L137-L155) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7LeftPinkyFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L138-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L138-L139) (2 LOC)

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

#### `Armar7LeftPinkyFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L141-L142`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L141-L142) (2 LOC)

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

#### `Armar7LeftPinkyFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L145-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L145-L155) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand L Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Pinky L Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7LeftMiddleFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L159-L177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L159-L177) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7LeftMiddleFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L160-L161`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L160-L161) (2 LOC)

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

#### `Armar7LeftMiddleFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L163-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L163-L164) (2 LOC)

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

#### `Armar7LeftMiddleFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L167-L177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L167-L177) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand L Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Middle L Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7LeftIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L181-L199`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L181-L199) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7LeftIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L182-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L182-L183) (2 LOC)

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

#### `Armar7LeftIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L185-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L185-L186) (2 LOC)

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

#### `Armar7LeftIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L189-L199`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L189-L199) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand L Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Index L Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7RightThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L203-L221`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L203-L221) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7RightThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L204-L205`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L204-L205) (2 LOC)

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

#### `Armar7RightThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L207-L208`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L207-L208) (2 LOC)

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

#### `Armar7RightThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L211-L221`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L211-L221) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand R Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Thumb R Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7RightRingFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L225-L243`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L225-L243) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7RightRingFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L226-L227`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L226-L227) (2 LOC)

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

#### `Armar7RightRingFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L229-L230`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L229-L230) (2 LOC)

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

#### `Armar7RightRingFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L233-L243`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L233-L243) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand R Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Ring R Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7RightPinkyFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L247-L265`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L247-L265) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7RightPinkyFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L248-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L248-L249) (2 LOC)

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

#### `Armar7RightPinkyFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L251-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L251-L252) (2 LOC)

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

#### `Armar7RightPinkyFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L255-L265`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L255-L265) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand R Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Pinky R Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7RightMiddleFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L269-L287`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L269-L287) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7RightMiddleFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L270-L271`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L270-L271) (2 LOC)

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

#### `Armar7RightMiddleFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L273-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L273-L274) (2 LOC)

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

#### `Armar7RightMiddleFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L277-L287`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L277-L287) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand R Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Middle R Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7RightIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L291-L309`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L291-L309) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7RightIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L292-L293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L292-L293) (2 LOC)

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

#### `Armar7RightIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L295-L296`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L295-L296) (2 LOC)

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

#### `Armar7RightIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L299-L309`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L299-L309) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand R Palm_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Index R Tip_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7LeftGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L313-L362`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L313-L362) | **Bases:** `EndEffector`, `HasFingers[Armar7LeftThumb, Armar7LeftRingFinger, Armar7LeftPinkyFinger, Armar7LeftMiddleFinger, Armar7LeftIndexFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7LeftGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L323-L324`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L323-L324) (2 LOC)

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

#### `Armar7LeftGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L326-L341`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L326-L341) (16 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `Armar7LeftGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L344-L345`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L344-L345) (2 LOC)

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

#### `Armar7LeftGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L348-L349`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L348-L349) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.NEGATIVE_X(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_X(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `Armar7LeftGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L352-L362`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L352-L362) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'ArmL8_Wrist_Hemisphere_B_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand L TCP_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7RightGripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L366-L415`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L366-L415) | **Bases:** `EndEffector`, `HasFingers[Armar7RightThumb, Armar7RightRingFinger, Armar7RightPinkyFinger, Armar7RightMiddleFinger, Armar7RightIndexFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7RightGripper.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L376-L377`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L376-L377) (2 LOC)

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

#### `Armar7RightGripper.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L379-L394`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L379-L394) (16 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[gripper_open, gripper_close]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `Armar7RightGripper.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L397-L398`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L397-L398) (2 LOC)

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

#### `Armar7RightGripper.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L401-L402`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L401-L402) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.NEGATIVE_X(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.NEGATIVE_X(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.NEGATIVE_X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `Armar7RightGripper.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L405-L415`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L405-L415) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'ArmR8_Wrist_Hemisphere_B_link'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'Hand R TCP_`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7LeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L419-L443`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L419-L443) | **Bases:** `Arm[Armar7LeftGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7LeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L420-L421`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L420-L421) (2 LOC)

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

#### `Armar7LeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L423-L430`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L423-L430) (8 LOC)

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

#### `Armar7LeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L433-L443`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L433-L443) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'CenterArms_fixed_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'ArmL8_Wrist_Hemisphere_B_l`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7RightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L447-L471`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L447-L471) | **Bases:** `Arm[Armar7RightGripper]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7RightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L448-L449`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L448-L449) (2 LOC)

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

#### `Armar7RightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L451-L458`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L451-L458) (8 LOC)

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

#### `Armar7RightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L461-L471`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L461-L471) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'CenterArms_fixed_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'ArmR8_Wrist_Hemisphere_B_l`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `AzureKinectRGB`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L475-L501`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L475-L501) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

#### `AzureKinectRGB.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L477-L495`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L477-L495) (19 LOC)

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

**Returns:** `Self` — Returns `cls(root=cls.create_optical_body(robot_root._world.get_body_in_branch_by_name(robot_root, 'AzureKinect_RGB_link'), HomogeneousTransformationMatrix()), camera_model=FieldOfViewCamer`.

**Implementation Details:**
- Key calls: `cls`, `cls.create_optical_body`, `robot_root._world.get_body_in_branch_by_name`, `HomogeneousTransformationMatrix`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`, `test/semantic_digital_twin_test/test_robots/test_optical_camera_roots.py:87 (test_approximate_camera_keeps_its_modeled_mount)`

#### `AzureKinectRGB.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L497-L498`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L497-L498) (2 LOC)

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

#### `AzureKinectRGB.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L500-L501`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L500-L501) (2 LOC)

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

### Class `Armar7Neck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L505-L523`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L505-L523) | **Bases:** `Neck[AzureKinectRGB]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7Neck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L506-L507`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L506-L507) (2 LOC)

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

#### `Armar7Neck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L509-L510`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L509-L510) (2 LOC)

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

#### `Armar7Neck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L513-L523`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L513-L523) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Neck_Root_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'Head_Root_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7Torso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L527-L563`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L527-L563) | **Bases:** `Torso`, `HasLeftRightArm[Armar7LeftArm, Armar7RightArm]`, `HasNeck[Armar7Neck]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7Torso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L530-L531`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L530-L531) (2 LOC)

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

#### `Armar7Torso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L533-L550`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L533-L550) (18 LOC)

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

#### `Armar7Torso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L553-L563`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L553-L563) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Platform_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'CenterArms_fixed_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7MobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L567-L586`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L567-L586) | **Bases:** `MobileBase[OmniDrive]`, `HasTorso[Armar7Torso]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `Armar7MobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L569-L570`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L569-L570) (2 LOC)

```python
@classproperty
def forward_axis(cls) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis`):** The axis of this base that points where the robot faces.

Class-level property returning `Vector3.Y()`.

**Returns:** `Vector3` — Returns `Vector3.Y()`.

**Implementation Details:**
- Key calls: `Vector3.Y`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis`

#### `Armar7MobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L572-L573`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L572-L573) (2 LOC)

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

#### `Armar7MobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L575-L576`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L575-L576) (2 LOC)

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

#### `Armar7MobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L579-L586`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L579-L586) (8 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'Dummy_Platform_link'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `Armar7`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L590-L609`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L590-L609) | **Bases:** `AbstractRobot`, `HasMobileBase[Armar7MobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 4 test

The Armar7 robot built by the KIT.

https://h2t.iar.kit.edu/397.php

#### `Armar7.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L598-L599`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L598-L599) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'package://iai_kit_armar7/urdf/Armar7.urdf'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/semantic_digital_twin_test/test_robots/test_robot_joint_names.py:58 (robot_world)`

#### `Armar7._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L602-L603`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L602-L603) (2 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`):** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'root'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`

#### `Armar7._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L605-L606`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L605-L606) (2 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`):** Sets up collision rules for the robot.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `Armar7._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:L608-L609`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py#L608-L609) (2 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`):** Sets up velocity limits for 1-DOF connections in the robot.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`
