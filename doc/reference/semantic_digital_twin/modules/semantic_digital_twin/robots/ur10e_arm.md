[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.ur10e_arm`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py) (86 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `UR10eArm` 6-DOF industrial manipulator arm part with MuJoCo Menagerie-calibrated per-joint `JointDrive` torque limits and passive damping.

> **Module docstring:** The Universal Robots UR10e arm.

## Contents

- **Classes:** [`UR10eArm`](#class-ur10earm) (3 methods)

## Classes

### Class `UR10eArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py:L23-L86`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py#L23-L86) | **Bases:** `Arm[TGenericEndEffector]`, `ServoedRobotPart`, `Generic[TGenericEndEffector]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

A Universal Robots UR10e arm.

The robot description the arm is parsed from is a URDF, which carries the joints but
nothing about what drives them, and there is no MuJoCo description of this arm in
this repository to read that from either. The arm therefore declares its own drives,
the way `semantic_digital_twin.robots.robotiq_85_gripper.Robotiq85Gripper`
declares the gripper's, as MuJoCo Menagerie tunes them in
`universal_robots_ur10e/ur10e.xml`.

#### `UR10eArm.holds_its_own_weight`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py:L38-L39`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py#L38-L39) (2 LOC)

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

#### `UR10eArm.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py:L42-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py#L42-L67) (26 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation:** Maps each active 1-DOF UR10e arm connection (after stripping `left_`/`right_` prefixes from its raw DOF name) to MuJoCo Menagerie `JointDrive` parameters: 330 Nm / 10 damping for shoulders, 150 Nm / 5 damping for the elbow, and 56 Nm / 2 damping for the three wrist joints.

**Contract (Docstring):** The two shoulder joints carry the whole rest of the arm and need the most torque
and passive damping to settle without ringing, the elbow less, and the three
wrist joints, which carry only the gripper, the least.

**Returns:** `dict[str, JointDrive]`

**Implementation Details:**
- Key calls: `connection.raw_dof.name.name.removeprefix('left_').removeprefix`, `connection.raw_dof.name.name.removeprefix`, `isinstance`, `self._menagerie_drive`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`

#### `UR10eArm._menagerie_drive`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py:L70-L86`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py#L70-L86) (17 LOC)

```python
@staticmethod
def _menagerie_drive(torque_limit: float, joint_damping: float) -> JointDrive
```

**Explanation:** Stiffness, servo damping and armature are the same for every joint of the arm in
MuJoCo Menagerie; only the torque limit and the joint's own passive damping
differ between the shoulder, elbow and wrist joints.

**Parameters:**
- `torque_limit`: `float` — The largest torque the servo may exert.
- `joint_damping`: `float` — The joint's own passive damping, on top of the servo's.

**Returns:** `JointDrive` — The drive of one joint of the arm.

**Implementation Details:**
- Key calls: `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py:48 (UR10eArm.drive_of_each_joint)`, `semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py:49 (UR10eArm.drive_of_each_joint)`, `semantic_digital_twin/src/semantic_digital_twin/robots/ur10e_arm.py:50 (UR10eArm.drive_of_each_joint)`
