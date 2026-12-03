[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.minimal_robot`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py) (73 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Provides `MinimalRobot`, a lightweight `AbstractRobot` implementation that enables hardware interfaces on all active connections and omits custom joint states, used as a minimal robot wrapper for generic or test kinematic trees.

## Contents

- **Classes:** [`MinimalRobot`](#class-minimalrobot) (7 methods)

## Classes

### Class `MinimalRobot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L17-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L17-L73) | **Bases:** `AbstractRobot` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 50 test

Creates the bare minimum semantic annotation.

Used when you only care that there is a robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bodies_of_branch` | `list[KinematicStructureEntity]` | `field(default_factory=list)` |  |

#### `MinimalRobot.get_ros_file_path`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L27-L28`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L27-L28) (2 LOC)

```python
@classmethod
def get_ros_file_path(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`):** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `''`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.get_ros_file_path`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`

#### `MinimalRobot._get_root_body_name`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L31-L33`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L31-L33) (3 LOC)

```python
@classmethod
def _get_root_body_name(cls) -> str
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`):** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — Returns `''`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._get_root_body_name`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:734 (test_a_robot_is_spawned_from_the_description_it_reads_itself)`

#### `MinimalRobot.from_branch_in_world`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L36-L56`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L36-L56) (21 LOC)

```python
@classmethod
def from_branch_in_world(cls, branch_root: KinematicStructureEntity) -> Self
```

**Explanation:** Creates a robot from a branch in a world.

This is useful when you have multiple of the same robots in the same world,
which would normally cause naming conflicts.

**Parameters:**
- `branch_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `self`.

**Implementation Details:**
- Mutates state: `self.bodies_of_branch`
- Key calls: `world.modify_world`, `cls`, `world.get_kinematic_structure_entities_of_branch`, `self.setup_robot_part_semantic_annotations`, `world.add_semantic_annotation_recursively`, `self._setup_hardware_interfaces`, `self._setup_joint_states`, `self._setup_velocity_limits`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot.from_branch_in_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot.from_branch_in_world`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:434 (test_a_robots_own_parts_are_not_furniture)`, `test/semantic_digital_twin_test/test_specifications.py:910 (RobotBelowTheRootOfItsDescription.from_world)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2684 (test_robot_velocity_limit_setup_does_not_touch_environment_joints)`

#### `MinimalRobot._setup_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L58-L59`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L58-L59) (2 LOC)

```python
def _setup_collision_rules(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`):** Sets up collision rules for the robot.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_collision_rules`

#### `MinimalRobot._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L61-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L61-L63) (3 LOC)

```python
def _setup_velocity_limits(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`):** Sets up velocity limits for 1-DOF connections in the robot.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_of_1dof_connections`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobot._setup_velocity_limits`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:55 (MinimalRobot.from_branch_in_world)`

#### `MinimalRobot._setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L65-L70`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L65-L70) (6 LOC)

```python
def _setup_hardware_interfaces(self)
```

**Explanation:** Iterates over all `self.connections` and marks `connection.active_dofs` as having a hardware interface in `self._world` for every `ActiveConnection`.

**Implementation Details:**
- Key calls: `isinstance`, `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:53 (MinimalRobot.from_branch_in_world)`

#### `MinimalRobot._setup_joint_states`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:L72-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py#L72-L73) (2 LOC)

```python
def _setup_joint_states(self)
```

**Explanation:** No-op override that registers no predefined joint states for `MinimalRobot`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:54 (MinimalRobot.from_branch_in_world)`
