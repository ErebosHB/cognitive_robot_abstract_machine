[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.plans.plan_transformation`

- **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py) (358 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 7 classes, 0 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Provides the generic `PlanTransformation[MatchedType]` framework for declarative AST-style rewriting of plan statecharts before compilation and during runtime recovery. It defines `ConfigurationTransformation` (applied right before a node expands via `PlanRewriting.configure`), `InsertionTransformation` with `SequentialInsertion` and `ParallelInsertion` (wrapping anchor steps in `Sequence`/`Parallel` as needed), the `PlanRewriting` `ContextExtension` that tracks already-offered nodes and recursively rewrites newly inserted subtrees, and `RecoveryByInsertion` for runtime failure recovery via `LimitedRecovery`.

> **Module docstring:** Plan transformations, which configure a node before it expands, insert nodes next to it
or recover from its failure, and the context extension rewriting a plan with them.

## Contents

- **Classes:** [`PlanTransformation`](#class-plantransformation) (4 methods), [`ConfigurationTransformation`](#class-configurationtransformation) (0 methods), [`InsertionTransformation`](#class-insertiontransformation) (4 methods), [`SequentialInsertion`](#class-sequentialinsertion) (2 methods), [`ParallelInsertion`](#class-parallelinsertion) (1 methods), [`PlanRewriting`](#class-planrewriting) (7 methods), [`RecoveryByInsertion`](#class-recoverybyinsertion) (1 methods)

## Classes

### Class `PlanTransformation`

**Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L31-L78`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L31-L78) | **Bases:** `Generic[MatchedType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 23 prod, 11 test

Rewrites the part of a plan around a node, before the statechart running the plan is
compiled.

The bound type says which nodes it rewrites: the nodes of that type. Every node of
a plan is offered to a transformation once, after it has been expanded, see
`PlanRewriting`.

#### `PlanTransformation.matched_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L42-L46`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L42-L46) (5 LOC)

```python
@property
def matched_type(self) -> type[MatchedType]
```

**Explanation:** Read-only property returning `type(self).get_type_of_generic_parameter(parameter=MatchedType)`.

**Returns:** `type[MatchedType]` — The type this selects its nodes by.

**Implementation Details:**
- Key calls: `type(self).get_type_of_generic_parameter`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:56 (PlanTransformation.matches_node)`, `coraplex/src/coraplex/plans/plan_transformation.py:54 (PlanTransformation.matches_node)`, `coraplex/src/coraplex/plans/plan_transformation.py:58 (PlanTransformation.matches_node)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:382 (test_a_transformation_that_binds_no_type_cannot_say_what_it_matches)`, `test/coraplex_test/test_plan/test_plan_transformations.py:513 (test_a_transformation_bound_to_an_action_type_selects_the_actions_of_it)`, `test/coraplex_test/test_plan/test_plan_transformations.py:529 (test_a_transformation_bound_to_the_base_type_selects_every_action)`

#### `PlanTransformation.matches_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L48-L58`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L48-L58) (11 LOC)

```python
def matches_node(self, *, plan_node: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `StatechartNode` — The node that was just expanded

**Returns:** `bool` — Whether the given node is one this rewrites.

**Implementation Details:**
- Key calls: `isinstance`, `issubclass`, `CannotMatchOnType`, `type`
- Raises: `CannotMatchOnType` (If the bound type is not a statechart node type)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 5)
- Overridden by: `coraplex.robot_plans.plan_transformations.OpenDrawerBeforeMoveAndPickUp.matches_node`
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:349 (RecoveryByInsertion.recover)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:299 (OpenDrawerBeforeMoveAndPickUp.matches_node)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:391 (test_a_transformation_bound_to_an_unmatchable_type_is_rejected)`, `test/coraplex_test/test_plan/test_plan_transformations.py:514 (test_a_transformation_bound_to_an_action_type_selects_the_actions_of_it)`, `test/coraplex_test/test_plan/test_plan_transformations.py:515 (test_a_transformation_bound_to_an_action_type_selects_the_actions_of_it)`, `test/coraplex_test/test_plan/test_plan_transformations.py:530 (test_a_transformation_bound_to_the_base_type_selects_every_action)`, `test/coraplex_test/test_plan/test_plan_transformations.py:531 (test_a_transformation_bound_to_the_base_type_selects_every_action)`

#### `PlanTransformation.is_applicable`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L61-L70`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L61-L70) (10 LOC)

```python
@abstractmethod
def is_applicable(self, *, plan_node: MatchedType) -> bool
```

**Explanation:** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

**Parameters:**
- `plan_node`: `MatchedType` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `coraplex.demos.coraplex_failure_handling_demo.demo.CheckGraspBeforeAttaching.is_applicable`, `coraplex.demos.coraplex_failure_handling_demo.demo.NudgeWhileClosing.is_applicable`, `coraplex.demos.coraplex_failure_handling_demo.demo.OpenGripperBeforeReading.is_applicable`, `coraplex.garmi_franka_grippers.DriveGarmiGripperStatesWithTheirFrankaDriver.is_applicable`, `coraplex.garmi_franka_grippers.CloseGarmiFingersToWidthWithTheirFrankaDriver.is_applicable`, `coraplex.griplink_grippers.DriveGriplinkGrippersThroughTheirActionServers.is_applicable`, `coraplex.robot_plans.plan_transformations.DetectBeforeGrasp.is_applicable`, `coraplex.robot_plans.plan_transformations.OpenDrawerBeforePickUp.is_applicable` (+14 more)
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:351 (RecoveryByInsertion.recover)`

#### `PlanTransformation.apply`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L73-L78`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L73-L78) (6 LOC)

```python
@abstractmethod
def apply(self, *, plan_node: MatchedType) -> None
```

**Explanation:** Rewrites the plan around the given node.

**Parameters:**
- `plan_node`: `MatchedType` — The node this transformation is applied to

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `coraplex.garmi_franka_grippers.DriveGarmiGripperStatesWithTheirFrankaDriver.apply`, `coraplex.garmi_franka_grippers.CloseGarmiFingersToWidthWithTheirFrankaDriver.apply`, `coraplex.griplink_grippers.DriveGriplinkGrippersThroughTheirActionServers.apply`, `coraplex.plans.plan_transformation.InsertionTransformation.apply`, `coraplex.robot_plans.plan_transformations.ParkArmsAroundPickAndPlaceSteps.apply`, `coraplex.robot_plans.plan_transformations.CloseFingersToObjectWidth.apply`, `coraplex.robot_plans.plan_transformations.WriteTheOdometryInsteadOfDriving.apply`, `coraplex.robot_plans.plan_transformations.DetectWithRoboKudo.apply` (+5 more)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/plan_transformation.py:253 (PlanRewriting.configure)`, `coraplex/src/coraplex/plans/plan_transformation.py:317 (PlanRewriting._apply_to)`

### Class `ConfigurationTransformation`

**Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L85-L94`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L85-L94) | **Bases:** `PlanTransformation[MatchedType]`, `Generic[MatchedType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 0 test

Rewrites a plan by changing the settings of a node before it expands, so that what
it expands into already reflects them.

Offered every node right before it expands, see `PlanRewriting.configure`, and
never after.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InsertionTransformation`

**Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L101-L141`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L101-L141) | **Bases:** `PlanTransformation[MatchedType]`, `Generic[MatchedType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Rewrites a plan by inserting freshly built nodes next to an anchor node.

The nodes are built anew on every application, since a node belongs to the one
statechart it was inserted into.

#### `InsertionTransformation.anchor`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L112-L116`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L112-L116) (5 LOC)

```python
@abstractmethod
def anchor(self, *, plan_node: MatchedType) -> StatechartNode
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `plan_node`: `MatchedType` — The node this transformation is applied to

**Returns:** `StatechartNode` — The node the new nodes are inserted next to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_failure_handling_demo.demo.CheckGraspBeforeAttaching.anchor`, `coraplex.demos.coraplex_failure_handling_demo.demo.NudgeWhileClosing.anchor`, `coraplex.demos.coraplex_failure_handling_demo.demo.OpenGripperBeforeReading.anchor`, `coraplex.robot_plans.plan_transformations.DetectBeforeGrasp.anchor`, `coraplex.robot_plans.plan_transformations.DrawerOpening.anchor`, `coraplex.robot_plans.plan_transformations.ParkArmsBeforeFirstAction.anchor`, `coraplex.robot_plans.robot_specific_plan_transformations.KeepTheTorsoUprightWhileUsingATool.anchor`, `coraplex.robot_plans.robot_specific_plan_transformations.KeepStretchFromTurningWhileMovingItsTool.anchor`
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:126 (InsertionTransformation.apply)`

#### `InsertionTransformation.nodes_to_insert`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L119-L123`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L119-L123) (5 LOC)

```python
@abstractmethod
def nodes_to_insert(self, *, plan_node: MatchedType) -> list[StatechartNode]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `plan_node`: `MatchedType` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_failure_handling_demo.demo.CheckGraspBeforeAttaching.nodes_to_insert`, `coraplex.demos.coraplex_failure_handling_demo.demo.NudgeWhileClosing.nodes_to_insert`, `coraplex.demos.coraplex_failure_handling_demo.demo.OpenGripperBeforeReading.nodes_to_insert`, `coraplex.robot_plans.plan_transformations.DetectBeforeGrasp.nodes_to_insert`, `coraplex.robot_plans.plan_transformations.OpenDrawerBeforePickUp.nodes_to_insert`, `coraplex.robot_plans.plan_transformations.OpenDrawerBeforeMoveAndPickUp.nodes_to_insert`, `coraplex.robot_plans.plan_transformations.ParkArmsBeforeFirstAction.nodes_to_insert`, `coraplex.robot_plans.robot_specific_plan_transformations.KeepTheTorsoUprightWhileUsingATool.nodes_to_insert` (+1 more)
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:127 (InsertionTransformation.apply)`

#### `InsertionTransformation.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L125-L128`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L125-L128) (4 LOC)

```python
def apply(self, *, plan_node: MatchedType) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `MatchedType` — The node this transformation is applied to

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.nodes_to_insert`, `self._insert`, `self.anchor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:354 (RecoveryByInsertion.recover)`

#### `InsertionTransformation._insert`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L131-L141`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L131-L141) (11 LOC)

```python
@abstractmethod
def _insert(self, *, anchor: StatechartNode, node: StatechartNode) -> StatechartNode
```

**Explanation:** Inserts a node next to the anchor node.

**Parameters:**
- `anchor`: `StatechartNode` — The node the given node is placed next to.
- `node`: `StatechartNode` — The node to insert.

**Returns:** `StatechartNode` — The node the next node is placed next to, which keeps the inserted nodes in their order.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.plan_transformation.SequentialInsertion._insert`, `coraplex.plans.plan_transformation.ParallelInsertion._insert`
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:128 (InsertionTransformation.apply)`

### Class `SequentialInsertion`

**Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L145-L173`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L145-L173) | **Bases:** `InsertionTransformation[MatchedType]`, `Generic[MatchedType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 18 test

Inserts nodes that run right before or right after the anchor node: as steps of the
sequence that runs the anchor, or, when no sequence runs it, of a new sequence that
takes the place of the step holding the anchor.

#### `SequentialInsertion.position`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L156-L159`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L156-L159) (4 LOC)

```python
@property
@abstractmethod
def position(self) -> InsertionPosition
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `InsertionPosition` — Whether the inserted nodes run before or after the anchor node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 23)
- Overridden by: `coraplex.demos.coraplex_failure_handling_demo.demo.CheckGraspBeforeAttaching.position`, `coraplex.demos.coraplex_failure_handling_demo.demo.OpenGripperBeforeReading.position`, `coraplex.robot_plans.plan_transformations.DetectBeforeGrasp.position`, `coraplex.robot_plans.plan_transformations.DrawerOpening.position`, `coraplex.robot_plans.plan_transformations.ParkArmsBeforeFirstAction.position`
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:167 (SequentialInsertion._insert)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:200 (test_park_arms_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:218 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:261 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:271 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:290 (test_grasping)` (+18 more)

#### `SequentialInsertion._insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L161-L173`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L161-L173) (13 LOC)

```python
def _insert(self, *, anchor: StatechartNode, node: StatechartNode) -> StatechartNode
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.InsertionTransformation._insert`):** Inserts a node next to the anchor node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `anchor`: `StatechartNode` — The node the given node is placed next to.
- `node`: `StatechartNode` — The node to insert.

**Returns:** `StatechartNode` — The node the next node is placed next to, which keeps the inserted nodes in their order.

**Implementation Details:**
- Key calls: `step.parent_node.insert_before`, `step.parent_node.insert_after`, `isinstance`, `step.statechart.replace`, `Sequence`, `ControlStructureNode.step_holding`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation._insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation._insert`

### Class `ParallelInsertion`

**Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L177-L193`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L177-L193) | **Bases:** `InsertionTransformation[MatchedType]`, `Generic[MatchedType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Inserts nodes that run alongside the anchor node: in the parallel that runs the
anchor, or, when no parallel runs it, in a new parallel that takes the place of the
step holding the anchor.

#### `ParallelInsertion._insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L186-L193`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L186-L193) (8 LOC)

```python
def _insert(self, *, anchor: StatechartNode, node: StatechartNode) -> StatechartNode
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.InsertionTransformation._insert`):** Inserts a node next to the anchor node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `anchor`: `StatechartNode` — The node the given node is placed next to.
- `node`: `StatechartNode` — The node to insert.

**Returns:** `StatechartNode` — The node the next node is placed next to, which keeps the inserted nodes in their order.

**Implementation Details:**
- Key calls: `step.parent_node.add_node`, `isinstance`, `step.statechart.replace`, `Parallel`, `ControlStructureNode.step_holding`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation._insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation._insert`

### Class `PlanRewriting`

**Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L200-L317`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L200-L317) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 23 test

Offers the nodes of a plan to the transformations that may rewrite it.

A node is offered to the `ConfigurationTransformation` instances right before
it expands, see `configure`, and to the other transformations once it and
everything below it has been expanded, in the order the plan runs its nodes; the
nodes a transformation inserts are offered in turn. Carried in the context of the
statechart running the plan, so that a part of the plan that joins it later can be
rewritten too.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transformations` | `list[PlanTransformation]` | `field(default_factory=list)` | The transformations the nodes are offered to. |
| `_offered` | `set[StatechartNode]` | `field(default_factory=set, init=False, repr=False)` | The nodes offered already, so that rewriting a part of the plan again offers only what is new. |

#### `PlanRewriting.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L223-L228`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L223-L228) (6 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any]) -> PlanRewriting
```

**Explanation:** Creates a deep copy of this object.

**Parameters:**
- `memo`: `dict[int, Any]`

**Returns:** `PlanRewriting` — A rewriting by the same transformations that has offered nothing yet, since the nodes offered so far belong to the statechart this one rewrites.

**Implementation Details:**
- Key calls: `PlanRewriting`, `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/coraplex_test/test_dataclasses/test_context_extensions.py:77 (test_the_robot_of_a_copied_world_is_its_own_copy)`

#### `PlanRewriting.copy_with_preceding_transformations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L230-L238`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L230-L238) (9 LOC)

```python
def copy_with_preceding_transformations(self, *, transformations: list[PlanTransformation]) -> PlanRewriting
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `transformations`: `list[PlanTransformation]` — The transformations to offer every node to first.

**Returns:** `PlanRewriting` — A new rewriting by `transformations` and then this one's, which has offered nothing yet.

**Implementation Details:**
- Key calls: `PlanRewriting`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/executors.py:221 (PlanExecutor.__post_init__)`

#### `PlanRewriting.configure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L240-L253`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L240-L253) (14 LOC)

```python
def configure(self, *, node: StatechartNode) -> None
```

**Explanation:** Applies every `ConfigurationTransformation` that matches and applies to
`node`, which has not expanded yet.

**Parameters:**
- `node`: `StatechartNode` — The node about to expand.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `transformation.matches_node`, `transformation.is_applicable`, `transformation.apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/base.py:175 (Action.expand)`

#### `PlanRewriting.rewrite`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L255-L273`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L255-L273) (19 LOC)

```python
def rewrite(self, *, root: StatechartNode) -> StatechartNode
```

**Explanation:** Applies every transformation to every node below and including `root` that it
matches and applies to, and to every node a transformation puts around `root`.

**Parameters:**
- `root`: `StatechartNode` — The part of the plan to rewrite.

**Returns:** `StatechartNode` — The node that runs in the place of `root` once rewritten: `root` itself, or the node a transformation put in its place around it.

**Implementation Details:**
- Key calls: `self._next_node_to_offer`, `self._offered.add`, `self._apply_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/executors.py:260 (PlanExecutor.prepare)`, `coraplex/src/coraplex/plans/plan_transformation.py:357 (RecoveryByInsertion.recover)`, `coraplex/src/coraplex/plans/underspecified.py:75 (PlanChildChooser.prepare_chosen_child)`
- Test references: `test/coraplex_test/test_dataclasses/test_context_extensions.py:114 (test_a_copied_plan_rewriting_offers_the_nodes_offered_already_again)`, `test/coraplex_test/test_dataclasses/test_context_extensions.py:116 (test_a_copied_plan_rewriting_offers_the_nodes_offered_already_again)`

#### `PlanRewriting.treat_as_offered`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L275-L282`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L275-L282) (8 LOC)

```python
def treat_as_offered(self, *, node: StatechartNode) -> None
```

**Explanation:** Keep the transformations from rewriting `node`, although the nodes below it are
still offered to them.

**Parameters:**
- `node`: `StatechartNode` — A node of the plan.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._offered.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/underspecified.py:127 (CandidateHandOver.prepare_chosen_child)`

#### `PlanRewriting._next_node_to_offer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L284-L293`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L284-L293) (10 LOC)

```python
def _next_node_to_offer(self, *, root: StatechartNode) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root`: `StatechartNode` — The part of the plan being rewritten.

**Returns:** `StatechartNode | None` — The first node of `root` in the order the plan runs its nodes that has not been offered yet, or None if there is none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:268 (PlanRewriting.rewrite)`

#### `PlanRewriting._apply_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L295-L317`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L295-L317) (23 LOC)

```python
def _apply_to(self, *, node: StatechartNode) -> None
```

**Explanation:** Rewrites the plan with every transformation that applies to `node`.

Each of them rewrites what the ones before it left, so more than one of them on
the same node is reported.

**Parameters:**
- `node`: `StatechartNode` — The node offered to the transformations.

**Returns:** `None`

**Implementation Details:**
- Key calls: `transformation.apply`, `len`, `logger.warning`, `isinstance`, `transformation.matches_node`, `transformation.is_applicable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/plan_transformation.py:270 (PlanRewriting.rewrite)`

### Class `RecoveryByInsertion`

**Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L324-L358`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L324-L358) | **Bases:** `LimitedRecovery` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 9 test

Recovers by rewriting the plan with `transformation`, and then running the
step holding the failed node again, which waits for inserted nodes that run before
it.

It gives up on a node `transformation` does not match or apply to. The inserted
nodes are offered to the `PlanRewriting` of the context of the failed node, if
any, like every other part of the plan.

> **Warning:** The step has to be held by a control structure node of the kind
    `transformation` inserts into, since a compiled node cannot be put below a
    new one: `InsertionTransformation.apply` raises
    `cramph.exceptions.StatechartAlreadyCompiledError` otherwise.

> **Warning:** It only works in a locally ticked statechart, since a remote executor
    does not send the nodes it inserts back.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transformation` | `InsertionTransformation` | *(required)* | The transformation inserting the nodes that recover the plan. |

#### `RecoveryByInsertion.recover`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/plan_transformation.py:L348-L358`](../../../../../../coraplex/src/coraplex/plans/plan_transformation.py#L348-L358) (11 LOC)

```python
def recover(self, *, failed_node: StatechartNode) -> None
```

**Explanation (Inherited from `cramph.failure_handling.LimitedRecovery.recover`):** Changes the plan so that it recovers from the failure of `failed_node`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `failed_node`: `StatechartNode` — The node that failed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `failed_node.statechart.request_reset`, `rewriting.rewrite`, `failed_node.context.get_extension`, `self.transformation.apply`, `ControlStructureNode.step_holding`, `self.transformation.matches_node`, `self.transformation.is_applicable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.failure_handling.LimitedRecovery.recover) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.failure_handling.LimitedRecovery.recover`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:179 (RecoveryByRootCause.recover)`
