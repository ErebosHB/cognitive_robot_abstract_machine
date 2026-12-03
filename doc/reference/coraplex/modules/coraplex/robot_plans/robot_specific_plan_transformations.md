[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.robot_plans.robot_specific_plan_transformations`

- **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py) (264 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 5 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements embodiment-specific `PlanTransformation` rules installed by default in `PlanExecutor.robot_adaptations` and `KinematicallySimulatedPlanExecutor.plan_adaptations` to tailor generic plans to particular robots. It includes `KeepTheTorsoUprightWhileUsingATool` (aligning Justin's torso upright during `ToolMotionAction`), `DriveWithTheDifferentialDrive` (switching `DrivesBase.base_goal_type` to `DifferentialDriveBaseGoal` for differential-drive robots), and three Stretch adaptations: `KeepStretchFromTurningWhileMovingItsTool`, `MoveStretchToolCenterPointInAStraightLine` (replacing `CartesianPose` tasks with `CartesianPoseStraight` tasks), and `KeepStretchInFrontOfTheContainerItCloses`.

> **Module docstring:** Plan transformations that let particular robots carry out an action with a motion of
their own.

## Contents

- **Classes:** [`KeepTheTorsoUprightWhileUsingATool`](#class-keepthetorsouprightwhileusingatool) (3 methods), [`DriveWithTheDifferentialDrive`](#class-drivewiththedifferentialdrive) (2 methods), [`KeepStretchFromTurningWhileMovingItsTool`](#class-keepstretchfromturningwhilemovingitstool) (4 methods), [`MoveStretchToolCenterPointInAStraightLine`](#class-movestretchtoolcenterpointinastraightline) (2 methods), [`KeepStretchInFrontOfTheContainerItCloses`](#class-keepstretchinfrontofthecontaineritcloses) (3 methods)

## Classes

### Class `KeepTheTorsoUprightWhileUsingATool`

**Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L48-L79`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L48-L79) | **Bases:** `ParallelInsertion[ToolMotionAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Keeps Justin's torso upright while it moves a tool, which no other robot needs: its
torso would otherwise lean into the motion.

#### `KeepTheTorsoUprightWhileUsingATool.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L54-L55`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L54-L55) (2 LOC)

```python
def is_applicable(self, *, plan_node: ToolMotionAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `ToolMotionAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`
- Test references: `test/coraplex_test/test_tool_based_actions.py:590 (test_a_robot_other_than_justin_keeps_its_torso_as_it_is)`

#### `KeepTheTorsoUprightWhileUsingATool.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L57-L67`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L57-L67) (11 LOC)

```python
def anchor(self, *, plan_node: ToolMotionAction) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `ToolMotionAction` — The node this transformation is applied to

**Returns:** `StatechartNode` — The goal moving the tool along its path, alongside which the torso is held.

**Implementation Details:**
- Key calls: `ToolPathNotFound`, `isinstance`
- Raises: `ToolPathNotFound` (If the action holds no goal moving the tool along a path.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

#### `KeepTheTorsoUprightWhileUsingATool.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L69-L79`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L69-L79) (11 LOC)

```python
def nodes_to_insert(self, *, plan_node: ToolMotionAction) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `ToolMotionAction` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `AlignPlanes`, `KinematicChain`, `Vector3.X`, `Vector3.Z`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

### Class `DriveWithTheDifferentialDrive`

**Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L86-L99`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L86-L99) | **Bases:** `ConfigurationTransformation[DrivesBase]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Moves the base of a robot driven by a differential drive with a goal for that drive,
which turns towards a pose, drives there and turns again, instead of a goal that
asks the base to move sideways.

Applies simulated or not.

#### `DriveWithTheDifferentialDrive.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L95-L96`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L95-L96) (2 LOC)

```python
def is_applicable(self, *, plan_node: DrivesBase) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `DrivesBase` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `DriveWithTheDifferentialDrive.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L98-L99`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L98-L99) (2 LOC)

```python
def apply(self, *, plan_node: DrivesBase) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `DrivesBase` — The node this transformation is applied to

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`

### Class `KeepStretchFromTurningWhileMovingItsTool`

**Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L106-L157`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L106-L157) | **Bases:** `ParallelInsertion[MovesToolCenterPoint]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Holds the orientation of a Stretch's base while its tool moves, so that the base
only drives along its heading, as the tool's sixth degree of freedom.

The base does not turn to bring a target into reach, which would sweep it through
wide arcs: a target out of reach fails, and where the robot stands is up to the
plan. Left as they are: actions driving the base, actions moving a container by its
handle, and actions below one that holds the base already.

#### `KeepStretchFromTurningWhileMovingItsTool.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L117-L131`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L117-L131) (15 LOC)

```python
def is_applicable(self, *, plan_node: MovesToolCenterPoint) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `MovesToolCenterPoint` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `isinstance`, `any`, `self._holds_the_base`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `KeepStretchFromTurningWhileMovingItsTool.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L133-L134`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L133-L134) (2 LOC)

```python
def anchor(self, *, plan_node: MovesToolCenterPoint) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `MovesToolCenterPoint` — The node this transformation is applied to

**Returns:** `StatechartNode` — The node the new nodes are inserted next to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

#### `KeepStretchFromTurningWhileMovingItsTool.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L136-L145`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L136-L145) (10 LOC)

```python
def nodes_to_insert(self, *, plan_node: MovesToolCenterPoint) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `MovesToolCenterPoint` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `HoldOrientation`, `KinematicChain`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

#### `KeepStretchFromTurningWhileMovingItsTool._holds_the_base`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L148-L157`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L148-L157) (10 LOC)

```python
@staticmethod
def _holds_the_base(*, node: StatechartNode, robot: Stretch) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode`
- `robot`: `Stretch`

**Returns:** `bool` — Whether `node` holds the orientation of the base of `robot` beside its other children, as this transformation makes an action do. A hold further down, such as that of an earlier action, does not cover the others.

**Implementation Details:**
- Key calls: `isinstance`, `any`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:128 (KeepStretchFromTurningWhileMovingItsTool.is_applicable)`

### Class `MoveStretchToolCenterPointInAStraightLine`

**Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L164-L206`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L164-L206) | **Bases:** `PlanTransformation[CartesianPose]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Moves the tool center point of a Stretch to each of its targets along a straight
line, by giving every pose goal that an action moving it sets relative to its
controlled root the tasks of a
`giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPoseStraight`
reaching the same pose. Pose goals inside another goal are left as they are.

#### `MoveStretchToolCenterPointInAStraightLine.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L173-L191`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L173-L191) (19 LOC)

```python
def is_applicable(self, *, plan_node: CartesianPose) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `CartesianPose` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `isinstance`, `parent.find_upwards`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `MoveStretchToolCenterPointInAStraightLine.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L193-L206`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L193-L206) (14 LOC)

```python
def apply(self, *, plan_node: CartesianPose) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `CartesianPose` — The node this transformation is applied to

**Returns:** `None`

**Implementation Details:**
- Key calls: `zip`, `list`, `straight.create_tasks`, `plan_node.statechart.replace`, `CartesianPoseStraight`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`

### Class `KeepStretchInFrontOfTheContainerItCloses`

**Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L213-L264`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L213-L264) | **Bases:** `PlanTransformation[CloseAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Keeps a kinematically simulated Stretch standing in front of the container it closes
and holding on to the handle, so that it closes the container by pushing its arm
forward.

#### `KeepStretchInFrontOfTheContainerItCloses.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L220-L221`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L220-L221) (2 LOC)

```python
def is_applicable(self, *, plan_node: CloseAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `CloseAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `KeepStretchInFrontOfTheContainerItCloses.closing_goal`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L224-L234`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L224-L234) (11 LOC)

```python
@staticmethod
def closing_goal(*, plan_node: CloseAction) -> ArticulateGraspedMechanism
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `CloseAction` — The close action.

**Returns:** `ArticulateGraspedMechanism` — The goal closing the container.

**Implementation Details:**
- Key calls: `ClosingGoalNotFound`, `isinstance`
- Raises: `ClosingGoalNotFound` (If the action holds no goal closing a container, which it has none of before it is expanded.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:237 (KeepStretchInFrontOfTheContainerItCloses.apply)`

#### `KeepStretchInFrontOfTheContainerItCloses.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:L236-L264`](../../../../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py#L236-L264) (29 LOC)

```python
def apply(self, *, plan_node: CloseAction) -> None
```

**Explanation:** Rewrites a `CloseAction` on a `Stretch` robot by locating its descendant `ArticulateGraspedMechanism` goal via `self.closing_goal` and replacing it in the statechart with a `Parallel` composite of three concurrent tasks: a `CartesianPose` locking `tool_frame` to `handle`, an `AlignPlanes` task aligning the Stretch base's `-y` normal with the handle's `+x` normal so the robot stays squared in front of the container, and a fresh `ArticulateGraspedMechanism` driving the joint to `closing_goal.goal_position`.

**Inherited Contract (`coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

**Parameters:**
- `plan_node`: `CloseAction` — The node this transformation is applied to

**Returns:** `None`

**Implementation Details:**
- Key calls: `plan_node.statechart.replace`, `Parallel`, `CartesianPose`, `KinematicChain`, `Pose`, `AlignPlanes`, `Vector3.X`, `Vector3.NEGATIVE_Y`, `ArticulateGraspedMechanism`, `self.closing_goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`
