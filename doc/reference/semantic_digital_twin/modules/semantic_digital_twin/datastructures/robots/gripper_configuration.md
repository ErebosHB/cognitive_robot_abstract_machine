[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.datastructures.robots.gripper_configuration`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py) (100 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GripperConfiguration` and `GripperStateConfiguration`, pairing an `EndEffector` with a target `JointState` and optional finger velocity limits.

## Contents

- **Classes:** [`GripperConfiguration`](#class-gripperconfiguration) (2 methods), [`GripperStateConfiguration`](#class-gripperstateconfiguration) (0 methods)

## Classes

### Class `GripperConfiguration`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py:L26-L89`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py#L26-L89) | **Bases:** `SubClassSafeGeneric`, `ABC`, `Generic[TGripperConfiguration]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 15 prod, 0 test

A configuration a gripper can be commanded into.

Carries the end effector the configuration configures and the joint positions to
reach, so both the action and the motion that consume it share one object instead of
resolving the end effector and looking up the joint state independently.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector this configuration configures. |
| `joint_state` | `JointState` | *(required)* | The positions the end effector's connections are commanded to. |
| `finger_velocity` | `float \| None` | `None` | Maximum finger joint velocity (in m/s) enforced during the motion.  `None` leaves the speed unconstrained. |

#### `GripperConfiguration.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py:L52-L74`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py#L52-L74) (23 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates that the joint state only commands connections inside the end
effector.

**Returns:** None

**Implementation Details:**
- Key calls: `ConnectionsOutsideEndEffector`, `str`, `set`
- Raises: `ConnectionsOutsideEndEffector` (If the joint state commands a connection outside the end effector.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GripperConfiguration.from_state_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py:L77-L89`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py#L77-L89) (13 LOC)

```python
@classmethod
def from_state_type(cls, end_effector: EndEffector, state_type: GripperState) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `end_effector`: `EndEffector` — The end effector whose declared state is used.
- `state_type`: `GripperState` — The state type to build the configuration for.

**Returns:** `Self` — The configuration for the declared state of the given type.

**Implementation Details:**
- Key calls: `cls`, `end_effector.get_joint_state_by_type`
- Raises: `NoJointStateWithType` (If the end effector declares no such state.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `semantic_digital_twin.robots.griplink_gripper.GriplinkPresetConfiguration.from_state_type`, `semantic_digital_twin.robots.griplink_gripper.GriplinkFlexConfiguration.from_state_type`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:831 (EndEffector.default_configuration)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:202 (test_a_configuration_of_no_griplink_kind_is_reached_with_a_finger_goal)`, `test/semantic_digital_twin_test/test_gripper_configuration.py:27 (test_closed_configuration_carries_the_end_effectors_own_joint_state)`, `test/semantic_digital_twin_test/test_gripper_configuration.py:58 (test_configuration_end_effector_and_joint_state_are_carried)`

### Class `GripperStateConfiguration`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py:L96-L100`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py#L96-L100) | **Bases:** `GripperConfiguration` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 6 test

The configuration a robot description already declares for a gripper, selected by
its `semantic_digital_twin.datastructures.definitions.GripperState`.

*No methods defined directly on this class (pure data/enum/marker class).*
