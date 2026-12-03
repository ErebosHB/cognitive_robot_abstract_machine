[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.garmi_franka_grippers`

- **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py) (181 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 5 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Provides hardware-specific `PlanTransformation` rules and `RealGarmiPlanExecutor` for driving the real GARMI robot's left and right Franka grippers through `franka_msgs` action servers (`GripperMoveTask`, `GripperGraspTask`) instead of Giskard finger-joint goals. `DriveGarmiGripperStatesWithTheirFrankaDriver` rewrites `MoveGripper` nodes (routing closing widths to `grasp` and opening widths to `move`), while `CloseGarmiFingersToWidthWithTheirFrankaDriver` replaces `MoveFingersToWidthAction` with force-controlled Franka grasping.

> **Module docstring:** Driving the grippers of the real GARMI through their Franka gripper driver.

> **Note:** Importing this module needs `franka_msgs`.

## Contents

- **Classes:** [`FrankaGripperActionName`](#class-frankagripperactionname) (0 methods), [`DriveGarmiGrippersWithTheirFrankaDriver`](#class-drivegarmigripperswiththeirfrankadriver) (2 methods), [`DriveGarmiGripperStatesWithTheirFrankaDriver`](#class-drivegarmigripperstateswiththeirfrankadriver) (2 methods), [`CloseGarmiFingersToWidthWithTheirFrankaDriver`](#class-closegarmifingerstowidthwiththeirfrankadriver) (2 methods), [`RealGarmiPlanExecutor`](#class-realgarmiplanexecutor) (1 methods)

## Classes

### Class `FrankaGripperActionName`

**Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L31-L37`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L31-L37) | **Bases:** `StrEnum` | **Class references:** 3 prod, 4 test

The names the Franka gripper driver serves its actions under, inside its namespace.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DriveGarmiGrippersWithTheirFrankaDriver`

**Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L41-L105`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L41-L105) | **Bases:** `PlanTransformation[MatchedType]`, `Generic[MatchedType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Moves the fingers of GARMI's real grippers through the actions of their Franka
gripper driver instead of with a Giskard goal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left_gripper_namespace` | `str` | `'/garmi/arms/left/franka_gripper'` | The ROS namespace the driver of the left gripper serves its actions in. |
| `right_gripper_namespace` | `str` | `'/garmi/arms/right/franka_gripper'` | The ROS namespace the driver of the right gripper serves its actions in. |
| `finger_speed` | `float` | `0.1` | The speed the fingers move at, in metres per second. |
| `grasp_force` | `float` | `0.0` | The force the fingers hold an object with, in newtons. |
| `grasp_width_tolerance` | `float` | `0.1` | How far the fingers may stop from closed for a grasp to succeed, in metres.  The driver aborts a grasp whose fingers stop beyond it. |

#### `DriveGarmiGrippersWithTheirFrankaDriver.action_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L76-L87`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L76-L87) (12 LOC)

```python
def action_name(self, *, gripper: GarmiLeftGripper | GarmiRightGripper, action: FrankaGripperActionName) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `gripper`: `GarmiLeftGripper | GarmiRightGripper`
- `action`: `FrankaGripperActionName`

**Returns:** `str` — The name the driver of `gripper` serves `action` under.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:97 (DriveGarmiGrippersWithTheirFrankaDriver.grasp)`, `coraplex/src/coraplex/garmi_franka_grippers.py:132 (DriveGarmiGripperStatesWithTheirFrankaDriver.apply)`
- Test references: `test/coraplex_test/test_plan/test_garmi_franka_grippers.py:91 (test_garmi_opens_its_gripper_through_the_franka_driver)`, `test/coraplex_test/test_plan/test_garmi_franka_grippers.py:140 (test_the_right_gripper_of_garmi_is_driven_in_its_own_namespace)`

#### `DriveGarmiGrippersWithTheirFrankaDriver.grasp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L89-L105`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L89-L105) (17 LOC)

```python
def grasp(self, *, gripper: GarmiLeftGripper | GarmiRightGripper) -> GripperGraspTask
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `gripper`: `GarmiLeftGripper | GarmiRightGripper`

**Returns:** `GripperGraspTask` — A new task shutting `gripper` on whatever lies between its fingers, which succeeds where the fingers stop within `grasp_width_tolerance`.

**Implementation Details:**
- Key calls: `GripperGraspTask`, `self.action_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:129 (DriveGarmiGripperStatesWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/garmi_franka_grippers.py:159 (CloseGarmiFingersToWidthWithTheirFrankaDriver.apply)`
- Test references: `test/coraplex_test/test_plan/test_garmi_franka_grippers.py:109 (test_garmi_shuts_its_gripper_with_a_grasp_of_the_franka_driver_while_doing_more)`, `test/coraplex_test/test_plan/test_garmi_franka_grippers.py:154 (test_garmi_closes_its_fingers_to_a_width_with_a_grasp_of_the_franka_driver)`

### Class `DriveGarmiGripperStatesWithTheirFrankaDriver`

**Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L109-L140`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L109-L140) | **Bases:** `DriveGarmiGrippersWithTheirFrankaDriver[MoveGripper]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 5 test

Moves the fingers of a gripper of GARMI to a width, or shuts them on whatever lies
between them where they are sent to stand closed, through its Franka gripper driver.

#### `DriveGarmiGripperStatesWithTheirFrankaDriver.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L117-L120`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L117-L120) (4 LOC)

```python
def is_applicable(self, *, plan_node: MoveGripper) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `MoveGripper` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `DriveGarmiGripperStatesWithTheirFrankaDriver.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L122-L140`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L122-L140) (19 LOC)

```python
def apply(self, *, plan_node: MoveGripper) -> None
```

**Explanation:** Puts the task in place of the step that drives the fingers: `plan_node`, or the
action whose goal it is.

**Parameters:**
- `plan_node`: `MoveGripper` — The node this transformation is applied to

**Returns:** `None`

**Implementation Details:**
- Key calls: `plan_node.statechart.replace`, `ControlStructureNode.step_holding`, `gripper.separation_in`, `self.grasp`, `GripperMoveTask`, `self.action_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`

### Class `CloseGarmiFingersToWidthWithTheirFrankaDriver`

**Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L144-L160`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L144-L160) | **Bases:** `DriveGarmiGrippersWithTheirFrankaDriver[MoveFingersToWidthAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

Shuts a gripper of GARMI on the object it is to meet at its width through its Franka
gripper driver, whose grasp stops the fingers where the object pushes back.

#### `CloseGarmiFingersToWidthWithTheirFrankaDriver.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L152-L155`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L152-L155) (4 LOC)

```python
def is_applicable(self, *, plan_node: MoveFingersToWidthAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `MoveFingersToWidthAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `CloseGarmiFingersToWidthWithTheirFrankaDriver.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L157-L160`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L157-L160) (4 LOC)

```python
def apply(self, *, plan_node: MoveFingersToWidthAction) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `MoveFingersToWidthAction` — The node this transformation is applied to

**Returns:** `None`

**Implementation Details:**
- Key calls: `plan_node.statechart.replace`, `self.grasp`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`

### Class `RealGarmiPlanExecutor`

**Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L167-L181`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L167-L181) | **Bases:** `RealRobotPlanExecutor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

Runs plans on the real GARMI, whose grippers move through their Franka gripper
driver: `plan_adaptations` is extended by
`DriveGarmiGripperStatesWithTheirFrankaDriver` and
`CloseGarmiFingersToWidthWithTheirFrankaDriver`.

#### `RealGarmiPlanExecutor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/garmi_franka_grippers.py:L175-L181`](../../../../../coraplex/src/coraplex/garmi_franka_grippers.py#L175-L181) (7 LOC)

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
- Key calls: `super().__post_init__`, `super`, `DriveGarmiGripperStatesWithTheirFrankaDriver`, `CloseGarmiFingersToWidthWithTheirFrankaDriver`
- Raises: `DebuggingWithoutRosNode` (If `debug` is set without a `ros_node`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.executors.PlanExecutor.__post_init__, cramph.executor.Executor.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.executors.PlanExecutor.__post_init__`, `cramph.executor.Executor.__post_init__`
