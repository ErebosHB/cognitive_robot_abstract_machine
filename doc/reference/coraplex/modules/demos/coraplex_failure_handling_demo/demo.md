[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_failure_handling_demo.demo`

- **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py) (531 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 9 classes, 1 top-level functions, 23 total functions/methods (23 active, 0 test-only, 0 unreferenced)

## Overview

Self-contained PR2 demonstration (`FailureHandlingDemonstration`) exercising both runtime failure-recovery mechanisms in `coraplex`/`cramph`. It defines custom monitor and disturbance nodes (`JointReading`, `GraspCheck`, `Nudge`) plus plan transformations (`CheckGraspBeforeAttaching`, `NudgeWhileClosing`, `OpenGripperBeforeReading`) to demonstrate dynamic plan repair via `RecoveryByInsertion` when a gripper starts closed and retry-based recovery via `RetryFailedNode` when the milk carton is nudged away during closing.

> **Module docstring:** The PR2 picks up the milk and recovers from two failures on the way, one with each way of
handling a failure.

- Its gripper is closed when the plan needs it open. A plan transformation inserts the
  missing step into the running plan, and the step that failed runs again after it.
- The milk is nudged away while its gripper closes, so the gripper closes beside it and a
  check finds nothing between the fingers. The whole pick-up runs again, up to a limited
  number of attempts, and reaches for the milk where it now stands.

Runs in kinematic simulation against the apartment, so nothing on the network is needed.
Lower `FailureHandlingDemonstration.maximum_attempts` below
`FailureHandlingDemonstration.nudges` to see the plan give up.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`SceneFile`](#class-scenefile) (0 methods), [`ApartmentBody`](#class-apartmentbody) (0 methods), [`JointReading`](#class-jointreading) (1 methods), [`GraspCheck`](#class-graspcheck) (1 methods), [`Nudge`](#class-nudge) (2 methods), [`CheckGraspBeforeAttaching`](#class-checkgraspbeforeattaching) (4 methods), [`NudgeWhileClosing`](#class-nudgewhileclosing) (3 methods), [`OpenGripperBeforeReading`](#class-opengripperbeforereading) (4 methods), [`FailureHandlingDemonstration`](#class-failurehandlingdemonstration) (7 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L519-L527`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L519-L527) (9 LOC)

```python
def main() -> None
```

**Explanation:** Entry point for the failure-handling demo: creates and runs `FailureHandlingDemonstration(used_robot=PR2)`, calls `print_what_happened()` to display the mutated plan steps and node life-cycle histories, and prints the milk carton's final parent body name.

**Contract (Docstring):** Run the demonstration and print what happened.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `world.get_semantic_annotations_by_type`, `demonstration.print_what_happened`, `demonstration.run`, `FailureHandlingDemonstration`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:531 (<module>)`

## Classes

### Class `SceneFile`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L72-L85`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L72-L85) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The files the demonstration builds its scene from, as `package://` URIs.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ApartmentBody`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L88-L96`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L88-L96) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The apartment's own bodies the demonstration reads.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `JointReading`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L103-L128`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L103-L128) | **Bases:** `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 0 test

Reads the joints of the robot once it runs, and succeeds if they stand at
`joint_state` or fails otherwise.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_state` | `JointState` | *(required)* | The joint positions this node expects to read. |
| `tolerance` | `float` | `0.01` | How far a joint may stand from its expected position and still count as being there. |

#### `JointReading.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L119-L128`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L119-L128) (10 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `all`, `abs`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

### Class `GraspCheck`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L132-L151`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L132-L151) | **Bases:** `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 0 test

Checks once it runs whether `body` lies between the fingers of
`gripper`, and succeeds if it does or fails otherwise.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body that should be held. |
| `gripper` | `HasTwoFingers` | *(required)* | The gripper whose fingers should be around `body`. |

#### `GraspCheck.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L148-L151`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L148-L151) (4 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `bodies_in_gripper`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

### Class `Nudge`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L158-L211`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L158-L211) | **Bases:** `SucceedsOnObservingTrue`, `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 0 test

Slides `body` by `displacement` once it runs, as a push would, and
succeeds once the body stands there. Only its first `nudged_runs` runs move
the body; later ones succeed at once.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body that is pushed, which hangs off a connection with six degrees of freedom. |
| `displacement` | `Vector3` | *(required)* | How far and which way the body slides, in the frame of its parent. |
| `nudged_runs` | `int` | *(required)* | How many runs of this node move the body. |
| `duration_in_ticks` | `int` | `10` | Over how many ticks the body slides. |
| `_runs` | `int` | `field(default=0, init=False, repr=False)` | How often this node started. |
| `_ticks_slid` | `int` | `field(default=0, init=False, repr=False)` | How many ticks of the current run moved the body. |

#### `Nudge.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L195-L197`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L195-L197) (3 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._runs`, `self._ticks_slid`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `Nudge.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L199-L211`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L199-L211) (13 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Implementation Details:**
- Mutates state: `self._ticks_slid`
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`, `self.displacement.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

### Class `CheckGraspBeforeAttaching`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L218-L248`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L218-L248) | **Bases:** `SequentialInsertion[PickUpAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Checks that the object of a pick-up is between the fingers once its grasp closed.

A pick-up moves the object under the gripper only after its grasp, so a failed
check leaves the object where it stands and the pick-up can simply run again.

#### `CheckGraspBeforeAttaching.position`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L227-L228`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L227-L228) (2 LOC)

```python
@property
def position(self) -> InsertionPosition
```

**Explanation:** Read-only property returning `InsertionPosition.AFTER`.

**Returns:** `InsertionPosition` — Whether the inserted nodes run before or after the anchor node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.SequentialInsertion.position`
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_failure_handling_demo/demo.py:121 (JointReading.on_tick)`

#### `CheckGraspBeforeAttaching.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L230-L231`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L230-L231) (2 LOC)

```python
def is_applicable(self, *, plan_node: PickUpAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `PickUpAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `CheckGraspBeforeAttaching.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L233-L239`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L233-L239) (7 LOC)

```python
def anchor(self, *, plan_node: PickUpAction) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `PickUpAction` — The node this transformation is applied to

**Returns:** `StatechartNode` — The grasp of the pick-up.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

#### `CheckGraspBeforeAttaching.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L241-L248`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L241-L248) (8 LOC)

```python
def nodes_to_insert(self, *, plan_node: PickUpAction) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `PickUpAction` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `GraspCheck`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

### Class `NudgeWhileClosing`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L252-L292`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L252-L292) | **Bases:** `ParallelInsertion[GraspingAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Pushes the grasped object away along the direction the gripper approached it from,
while the gripper closes, so that it closes beside the object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nudges` | `int` | *(required)* | How many closings of the gripper the object is pushed away during. |
| `distance` | `float` | *(required)* | How far the object is pushed, in meters. |

#### `NudgeWhileClosing.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L268-L269`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L268-L269) (2 LOC)

```python
def is_applicable(self, *, plan_node: GraspingAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `GraspingAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `NudgeWhileClosing.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L271-L277`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L271-L277) (7 LOC)

```python
def anchor(self, *, plan_node: GraspingAction) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `GraspingAction` — The node this transformation is applied to

**Returns:** `StatechartNode` — The goal closing the gripper, the last finger goal of the grasp.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

#### `NudgeWhileClosing.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L279-L292`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L279-L292) (14 LOC)

```python
def nodes_to_insert(self, *, plan_node: GraspingAction) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `GraspingAction` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `Nudge`, `Vector3.from_iterable`, `plan_node.grasp_candidate.world_T_grasp.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

### Class `OpenGripperBeforeReading`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L296-L324`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L296-L324) | **Bases:** `SequentialInsertion[JointReading]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Opens a gripper before the reading that expects it to be open.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector whose gripper is opened. |

#### `OpenGripperBeforeReading.position`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L307-L308`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L307-L308) (2 LOC)

```python
@property
def position(self) -> InsertionPosition
```

**Explanation:** Read-only property returning `InsertionPosition.BEFORE`.

**Returns:** `InsertionPosition` — Whether the inserted nodes run before or after the anchor node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.SequentialInsertion.position`
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_failure_handling_demo/demo.py:121 (JointReading.on_tick)`

#### `OpenGripperBeforeReading.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L310-L311`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L310-L311) (2 LOC)

```python
def is_applicable(self, *, plan_node: JointReading) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `JointReading` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `OpenGripperBeforeReading.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L313-L314`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L313-L314) (2 LOC)

```python
def anchor(self, *, plan_node: JointReading) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `JointReading` — The node this transformation is applied to

**Returns:** `StatechartNode` — The node the new nodes are inserted next to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

#### `OpenGripperBeforeReading.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L316-L324`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L316-L324) (9 LOC)

```python
def nodes_to_insert(self, *, plan_node: JointReading) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `JointReading` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `SetGripperAction`, `self.end_effector.default_configuration`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

### Class `FailureHandlingDemonstration`

**Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L331-L516`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L331-L516) | **Bases:** `RobotDemonstration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The PR2 walks up to the counter and picks up the milk, recovering from the failures it
meets on the way.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node_name` | `str` | `'failure_handling_demo_node'` |  |
| `event_segmentation` | `bool` | `False` |  |
| `nudges` | `int` | `1` | How many closings of the gripper the milk is nudged away during, each of which fails the pick-up. |
| `nudge_distance` | `float` | `0.08` | How far the milk is nudged away from the closing gripper, in meters. |
| `maximum_attempts` | `int` | `2` | How often the pick-up is run again after it failed. |
| `robot_start` | `HomogeneousTransformationMatrix` | `field(default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(1.1, 2.5, 0))` | Where the PR2 stands before the plan begins. |
| `milk_start` | `HomogeneousTransformationMatrix` | `field(default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(2.37, 2, 1.0345))` | Where the milk stands on the counter. |
| `counter_stand` | `Pose2D` | `field(default_factory=lambda: Pose2D.from_xy_yaw(x=1.65, y=2.4))` | Where the PR2 stands to pick up the milk, on the floor of the world. |
| `plan` | `Sequence \| None` | `field(default=None, init=False)` | The plan performed, None until it was built. |
| `statechart` | `Statechart \| None` | `field(default=None, init=False)` | The statechart performing `plan`, None until it was built. |

#### `FailureHandlingDemonstration.scene_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L392-L396`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L392-L396) (5 LOC)

```python
def scene_specification(self) -> WorldSpecification
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldSpecification` — The apartment.

**Implementation Details:**
- Key calls: `WorldSpecification.from_urdf`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.scene_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.scene_specification`

#### `FailureHandlingDemonstration.robot_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L398-L404`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L398-L404) (7 LOC)

```python
def robot_specification(self) -> RobotSpecification
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.robot_specification`):** How a simulated run puts `used_robot` into the scene. A real run takes the
robot from the controller instead.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `RobotSpecification` — The PR2, placed at `robot_start` through its odom.

**Implementation Details:**
- Key calls: `RobotSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.robot_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.robot_specification`

#### `FailureHandlingDemonstration.is_scene_populated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L406-L407`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L406-L407) (2 LOC)

```python
def is_scene_populated(self, *, world: World) -> bool
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.is_scene_populated`):** Whether `world` already holds the scene, for instance because the controller
serving it was given the scene by an earlier run, in which case a real run does
not merge it in a second time.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world the controller serves.

**Returns:** `bool` — Whether `world` holds the scene already.

**Implementation Details:**
- Key calls: `world.is_kinematic_structure_entity_in_world_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.is_scene_populated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.is_scene_populated`

#### `FailureHandlingDemonstration.populate_scene`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L409-L422`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L409-L422) (14 LOC)

```python
def populate_scene(self, *, world: World) -> None
```

**Explanation:** Put the milk on the counter, free to be pushed.

**Parameters:**
- `world`: `World` — The scene, which holds no robot yet.

**Returns:** `None`

**Implementation Details:**
- Key calls: `SemanticAnnotationWithRootSpecification(name=name, semantic_annotation_type=Milk, root_specification=BodySpecification.m`, `SemanticAnnotationWithRootSpecification`, `BodySpecification.mesh`, `Connection6DoFSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.populate_scene) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.populate_scene`

#### `FailureHandlingDemonstration.build_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L424-L436`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L424-L436) (13 LOC)

```python
def build_context_extensions(self, *, world: World) -> list[ContextExtension]
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.build_context_extensions`):** Build what the plan's nodes read from their context, at least the
`coraplex.plans.context_extensions.RobotAccess` of the robot resolved in
`world`, and the `coraplex.plans.plan_transformation.PlanRewriting`
if the plan is to be rewritten.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World`

**Returns:** `list[ContextExtension]` — Returns `[RobotAccess(robot=world.get_semantic_annotations_by_type(self.used_robot)[0]), StatementGrounding(), PlanRewriting(transformations=[CheckGraspBeforeAttaching(), NudgeWhileClosing(`.

**Implementation Details:**
- Key calls: `RobotAccess`, `world.get_semantic_annotations_by_type`, `StatementGrounding`, `PlanRewriting`, `CheckGraspBeforeAttaching`, `NudgeWhileClosing`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_context_extensions`

#### `FailureHandlingDemonstration.build_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L438-L495`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L438-L495) (58 LOC)

```python
def build_statechart(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Constructs and stores `self.plan` and `self.statechart` for the PR2 failure-recovery demo: parks arms, raises torso, drives to `self.counter_stand`, intentionally closes the right gripper, wraps a `JointReading` expecting `GripperState.OPEN` inside `HandledOnFailure` with `RecoveryByInsertion(transformation=OpenGripperBeforeReading(...))`, and wraps `PickUpAction` inside `HandledOnFailure` with `RetryFailedNode(maximum_attempts=self.maximum_attempts)` to recover from `NudgeWhileClosing`.

**Contract (Docstring):** Walk up to the counter with a closed gripper, make sure the gripper is open, and
pick up the milk.

**Parameters:**
- `context`: `StatechartContext`

**Returns:** `Statechart`

**Implementation Details:**
- Mutates state: `self.plan`, `self.statechart`
- Key calls: `self.statechart.add_node`, `Statechart`, `Sequence`, `ParkArmsAction`, `MoveTorsoAction`, `NavigateAction`, `Pose2D`, `SetGripperAction`, `end_effector.default_configuration`, `HandledOnFailure` (+8 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_statechart`

#### `FailureHandlingDemonstration.print_what_happened`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_failure_handling_demo/demo.py:L497-L516`](../../../../../../coraplex/demos/coraplex_failure_handling_demo/demo.py#L497-L516) (20 LOC)

```python
def print_what_happened(self) -> None
```

**Explanation:** Print the steps the plan ended up with, including the one that joined it while it
ran, and how each node that handled or caused a failure went through its life
cycle.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.statechart.get_nodes_by_type`, `self.statechart.state_history.get_life_cycle_history_of_node`, `groupby`, `print`, `' -> '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:525 (main)`
