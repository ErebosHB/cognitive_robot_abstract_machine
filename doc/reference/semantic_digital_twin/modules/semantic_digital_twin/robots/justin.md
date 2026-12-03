[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.justin`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py) (532 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 18 classes, 0 top-level functions, 56 total functions/methods (56 active, 0 test-only, 0 unreferenced)

## Overview

Defines the DLR Rollin' `Justin` dual-arm mobile robot (`JustinJoint`, four-finger left/right hands, arms, torso, head, and mobile base) and its semantic parts.

> **Module docstring:** The Rollin' Justin robot: its joints and robot parts.

## Contents

- **Classes:** [`JustinJoint`](#class-justinjoint) (0 methods), [`JustinLeftThumb`](#class-justinleftthumb) (3 methods), [`JustinLeftIndexFinger`](#class-justinleftindexfinger) (3 methods), [`JustinLeftMiddleFinger`](#class-justinleftmiddlefinger) (3 methods), [`JustinLeftRingFinger`](#class-justinleftringfinger) (3 methods), [`JustinRightThumb`](#class-justinrightthumb) (3 methods), [`JustinRightIndexFinger`](#class-justinrightindexfinger) (3 methods), [`JustinRightMiddleFinger`](#class-justinrightmiddlefinger) (3 methods), [`JustinRightRingFinger`](#class-justinrightringfinger) (3 methods), [`JustinLeftHand`](#class-justinlefthand) (5 methods), [`JustinRightHand`](#class-justinrighthand) (5 methods), [`JustinLeftArm`](#class-justinleftarm) (3 methods), [`JustinRightArm`](#class-justinrightarm) (3 methods), [`JustinCamera`](#class-justincamera) (3 methods), [`JustinNeck`](#class-justinneck) (3 methods), [`JustinTorso`](#class-justintorso) (3 methods), [`JustinMobileBase`](#class-justinmobilebase) (4 methods), [`Justin`](#class-justin) (3 methods)

## Classes

### Class `JustinJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L50-L105`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L50-L105) | **Bases:** `JointName` | **Class references:** 0 prod, 2 test

Names of the Justin's commandable connections, as spelled in its URDF.

Members are usable wherever a connection name is expected, so a configuration keyed by
them stays a plain mapping of names to positions.

> **Note:** Each finger's distal joint follows its middle joint and is left out.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JustinLeftThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L109-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L109-L127) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinLeftThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L110-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L110-L111) (2 LOC)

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

#### `JustinLeftThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L113-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L113-L114) (2 LOC)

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

#### `JustinLeftThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L117-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L117-L127) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_1thumb_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_1thumb4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinLeftIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L131-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L131-L147) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinLeftIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L132-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L132-L133) (2 LOC)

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

#### `JustinLeftIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L135-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L135-L136) (2 LOC)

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

#### `JustinLeftIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L139-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L139-L147) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_2tip_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_2tip4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinLeftMiddleFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L151-L169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L151-L169) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinLeftMiddleFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L152-L153`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L152-L153) (2 LOC)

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

#### `JustinLeftMiddleFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L155-L156`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L155-L156) (2 LOC)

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

#### `JustinLeftMiddleFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L159-L169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L159-L169) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_3middle_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_3middle4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinLeftRingFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L173-L189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L173-L189) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinLeftRingFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L174-L175`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L174-L175) (2 LOC)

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

#### `JustinLeftRingFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L177-L178`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L177-L178) (2 LOC)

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

#### `JustinLeftRingFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L181-L189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L181-L189) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_4ring_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_4ring4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinRightThumb`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L193-L211`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L193-L211) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinRightThumb.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L194-L195`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L194-L195) (2 LOC)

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

#### `JustinRightThumb.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L197-L198`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L197-L198) (2 LOC)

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

#### `JustinRightThumb.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L201-L211`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L201-L211) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_1thumb_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_1thumb4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinRightIndexFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L215-L231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L215-L231) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinRightIndexFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L216-L217`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L216-L217) (2 LOC)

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

#### `JustinRightIndexFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L219-L220`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L219-L220) (2 LOC)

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

#### `JustinRightIndexFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L223-L231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L223-L231) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_2tip_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_2tip4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinRightMiddleFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L235-L253`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L235-L253) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinRightMiddleFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L236-L237`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L236-L237) (2 LOC)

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

#### `JustinRightMiddleFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L239-L240`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L239-L240) (2 LOC)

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

#### `JustinRightMiddleFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L243-L253`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L243-L253) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_3middle_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_3middle4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinRightRingFinger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L257-L275`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L257-L275) | **Bases:** `Finger` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinRightRingFinger.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L258-L259`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L258-L259) (2 LOC)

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

#### `JustinRightRingFinger.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L261-L262`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L261-L262) (2 LOC)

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

#### `JustinRightRingFinger.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L265-L275`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L265-L275) (11 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_4ring_base'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_4ring4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinLeftHand`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L279-L325`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L279-L325) | **Bases:** `EndEffector`, `HasFingers[JustinLeftThumb, JustinLeftIndexFinger, JustinLeftMiddleFinger, JustinLeftRingFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinLeftHand.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L288-L289`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L288-L289) (2 LOC)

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

#### `JustinLeftHand.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L291-L306`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L291-L306) (16 LOC)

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

#### `JustinLeftHand.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L309-L310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L309-L310) (2 LOC)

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

#### `JustinLeftHand.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L313-L314`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L313-L314) (2 LOC)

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

#### `JustinLeftHand.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L317-L325`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L317-L325) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_arm7'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'l_gripper_tool_frame'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinRightHand`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L329-L375`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L329-L375) | **Bases:** `EndEffector`, `HasFingers[JustinRightThumb, JustinRightRingFinger, JustinRightIndexFinger, JustinRightMiddleFinger]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinRightHand.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L338-L339`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L338-L339) (2 LOC)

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

#### `JustinRightHand.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L341-L356`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L341-L356) (16 LOC)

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

#### `JustinRightHand.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L359-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L359-L360) (2 LOC)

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

#### `JustinRightHand.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L363-L364`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L363-L364) (2 LOC)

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

#### `JustinRightHand.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L367-L375`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L367-L375) (9 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_arm7'), tool_frame=robot_root._world.get_body_in_branch_by_name(robot_root, 'r_gripper_tool_frame'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinLeftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L379-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L379-L400) | **Bases:** `Arm[JustinLeftHand]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinLeftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L380-L381`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L380-L381) (2 LOC)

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

#### `JustinLeftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L383-L391`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L383-L391) (9 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `JustinLeftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L394-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L394-L400) (7 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'left_arm7'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinRightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L404-L425`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L404-L425) | **Bases:** `Arm[JustinRightHand]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinRightArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L405-L406`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L405-L406) (2 LOC)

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

#### `JustinRightArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L408-L416`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L408-L416) (9 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[arm_park]`.

**Implementation Details:**
- Key calls: `JointState.from_mapping`, `PrefixedName`, `dict`, `zip`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

#### `JustinRightArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L419-L425`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L419-L425) (7 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'right_arm7'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L429-L453`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L429-L453) | **Bases:** `RobotCamera[FieldOfViewCameraModel]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 4 test

#### `JustinCamera.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L431-L447`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L431-L447) (17 LOC)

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

**Returns:** `Self` — Returns `cls(root=cls.create_optical_body(robot_root._world.get_body_in_branch_by_name(robot_root, 'head2'), HomogeneousTransformationMatrix()), camera_model=FieldOfViewCameraModel(angular_`.

**Implementation Details:**
- Key calls: `cls`, `cls.create_optical_body`, `robot_root._world.get_body_in_branch_by_name`, `HomogeneousTransformationMatrix`, `FieldOfViewCameraModel`, `FieldOfView`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_model_types.py:142 (test_robot_projection_field_matches_default_model)`, `test/semantic_digital_twin_test/test_robots/test_optical_camera_roots.py:87 (test_approximate_camera_keeps_its_modeled_mount)`

#### `JustinCamera.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L449-L450`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L449-L450) (2 LOC)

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

#### `JustinCamera.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L452-L453`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L452-L453) (2 LOC)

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

### Class `JustinNeck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L457-L471`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L457-L471) | **Bases:** `Neck[JustinCamera]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinNeck.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L458-L459`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L458-L459) (2 LOC)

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

#### `JustinNeck.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L461-L462`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L461-L462) (2 LOC)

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

#### `JustinNeck.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L465-L471`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L465-L471) (7 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso4'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'head2'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinTorso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L475-L491`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L475-L491) | **Bases:** `Torso`, `HasLeftRightArm[JustinLeftArm, JustinRightArm]`, `HasNeck[JustinNeck]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinTorso.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L478-L479`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L478-L479) (2 LOC)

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

#### `JustinTorso.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L481-L482`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L481-L482) (2 LOC)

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

#### `JustinTorso.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L485-L491`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L485-L491) (7 LOC)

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

**Returns:** `Self` — Returns `cls(root=robot_root._world.get_body_in_branch_by_name(robot_root, 'base_link'), tip=robot_root._world.get_body_in_branch_by_name(robot_root, 'torso4'))`.

**Implementation Details:**
- Key calls: `cls`, `robot_root._world.get_body_in_branch_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

### Class `JustinMobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L495-L512`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L495-L512) | **Bases:** `MobileBase[OmniDrive]`, `HasTorso[JustinTorso]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

#### `JustinMobileBase.forward_axis`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L497-L498`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L497-L498) (2 LOC)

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

#### `JustinMobileBase.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L501-L506`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L501-L506) (6 LOC)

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

#### `JustinMobileBase.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L508-L509`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L508-L509) (2 LOC)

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

#### `JustinMobileBase.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L511-L512`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L511-L512) (2 LOC)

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

### Class `Justin`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L516-L532`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L516-L532) | **Bases:** `AbstractRobot`, `HasMobileBase[JustinMobileBase]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 8 test

The Justin robot built by the DLR.

https://www.dlr.de/en/rm/research/robotic-systems/humanoids/rollin-justin

#### `Justin._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L523-L524`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L523-L524) (2 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`):** Sets up collision rules for the robot.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `Justin.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L527-L528`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L527-L528) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `'package://iai_dlr_rollin_justin/urdf/rollin_justin.urdf'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/coraplex_test/test_tool_based_actions.py:546 (justin_world)`, `test/semantic_digital_twin_test/test_robots/test_robot_joint_names.py:58 (robot_world)`

#### `Justin._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:L531-L532`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/justin.py#L531-L532) (2 LOC)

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
