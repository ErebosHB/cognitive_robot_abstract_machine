[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.robotiq_grippers`

- **Source:** [`coraplex/src/coraplex/robotiq_grippers.py`](../../../../../coraplex/src/coraplex/robotiq_grippers.py) (44 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `DriveRobotiqGrippersThroughTheirActionServers`, a `ConfigurationTransformation[OperatesGripper]` included by default in `RealRobotPlanExecutor.plan_adaptations`. When a robot has an end effector implementing `HasParallelGripperCommandServer` (such as Tracy or Tiago Robotiq grippers), it reconfigures `gripper_goal_type` to GiskardPy's `RobotiqGripperActionServerTask`.

> **Module docstring:** Driving grippers with a parallel gripper command server, such as the Robotiq grippers of
the real Tracy and Tiago, through that server.

> **Note:** Importing this module needs `control_msgs`.

## Contents

- **Classes:** [`DriveRobotiqGrippersThroughTheirActionServers`](#class-driverobotiqgrippersthroughtheiractionservers) (2 methods)

## Classes

### Class `DriveRobotiqGrippersThroughTheirActionServers`

**Source:** [`coraplex/src/coraplex/robotiq_grippers.py:L25-L44`](../../../../../coraplex/src/coraplex/robotiq_grippers.py#L25-L44) | **Bases:** `ConfigurationTransformation[OperatesGripper]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Brings the grippers of a robot that have a `control_msgs/ParallelGripperCommand`
server into their configurations through that server, instead of with goals for
their finger joints.

Grippers whose servers take other action messages, such as the griplink grippers of
DAiSy, are left as they are.

#### `DriveRobotiqGrippersThroughTheirActionServers.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robotiq_grippers.py:L37-L41`](../../../../../coraplex/src/coraplex/robotiq_grippers.py#L37-L41) (5 LOC)

```python
def is_applicable(self, *, plan_node: OperatesGripper) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `OperatesGripper` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `DriveRobotiqGrippersThroughTheirActionServers.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robotiq_grippers.py:L43-L44`](../../../../../coraplex/src/coraplex/robotiq_grippers.py#L43-L44) (2 LOC)

```python
def apply(self, *, plan_node: OperatesGripper) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `OperatesGripper` — The node this transformation is applied to

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`
