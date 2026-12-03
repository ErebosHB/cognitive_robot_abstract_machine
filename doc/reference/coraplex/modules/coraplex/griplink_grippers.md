[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.griplink_grippers`

- **Source:** [`coraplex/src/coraplex/griplink_grippers.py`](../../../../../coraplex/src/coraplex/griplink_grippers.py) (57 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides `DriveGriplinkGrippersThroughTheirActionServers` (a `ConfigurationTransformation[OperatesGripper]`) and `RealDAiSyPlanExecutor` for robots equipped with `GriplinkGripper` hardware such as the real DAiSy robot. Whenever any robot end effector is a `GriplinkGripper`, it reconfigures `OperatesGripper.gripper_goal_type` to GiskardPy's `GriplinkActionServerTask`.

> **Module docstring:** Driving griplink grippers, such as those of the real DAiSy, through their griplink
action servers.

> **Note:** Importing this module needs `griplink_interfaces`.

## Contents

- **Classes:** [`DriveGriplinkGrippersThroughTheirActionServers`](#class-drivegriplinkgrippersthroughtheiractionservers) (2 methods), [`RealDAiSyPlanExecutor`](#class-realdaisyplanexecutor) (1 methods)

## Classes

### Class `DriveGriplinkGrippersThroughTheirActionServers`

**Source:** [`coraplex/src/coraplex/griplink_grippers.py:L22-L38`](../../../../../coraplex/src/coraplex/griplink_grippers.py#L22-L38) | **Bases:** `ConfigurationTransformation[OperatesGripper]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Brings the griplink grippers of a robot into their configurations through the
griplink action servers driving the gripper hardware, instead of with goals for
their finger joints.

#### `DriveGriplinkGrippersThroughTheirActionServers.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/griplink_grippers.py:L31-L35`](../../../../../coraplex/src/coraplex/griplink_grippers.py#L31-L35) (5 LOC)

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

#### `DriveGriplinkGrippersThroughTheirActionServers.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/griplink_grippers.py:L37-L38`](../../../../../coraplex/src/coraplex/griplink_grippers.py#L37-L38) (2 LOC)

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

### Class `RealDAiSyPlanExecutor`

**Source:** [`coraplex/src/coraplex/griplink_grippers.py:L45-L57`](../../../../../coraplex/src/coraplex/griplink_grippers.py#L45-L57) | **Bases:** `RealRobotPlanExecutor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Runs plans on the real DAiSy, whose grippers move through their griplink action
servers: `plan_adaptations` is extended by
`DriveGriplinkGrippersThroughTheirActionServers`.

#### `RealDAiSyPlanExecutor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/griplink_grippers.py:L52-L57`](../../../../../coraplex/src/coraplex/griplink_grippers.py#L52-L57) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation (Inherited from `coraplex.plans.executors.PlanExecutor.__post_init__`):** Extends `cramph.executor.Executor.__post_init__` by giving the context
`child_chooser`, and by putting `adaptations` before the
transformations of the context's own
`coraplex.plans.plan_transformation.PlanRewriting`.

Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.plan_adaptations`
- Key calls: `super().__post_init__`, `super`, `DriveGriplinkGrippersThroughTheirActionServers`
- Raises: `DebuggingWithoutRosNode` (If `debug` is set without a `ros_node`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.PlanExecutor.__post_init__, cramph.executor.Executor.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.PlanExecutor.__post_init__`, `cramph.executor.Executor.__post_init__`
