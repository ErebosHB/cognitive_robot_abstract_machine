[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.robot_plans.plan_transformations`

- **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py) (591 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 12 classes, 0 top-level functions, 34 total functions/methods (34 active, 0 test-only, 0 unreferenced)

## Overview

Defines reusable domain- and execution-mode `PlanTransformation` rules applied to plan statecharts before compilation or during recovery. It provides perception insertion (`DetectBeforeGrasp`), drawer-prerequisite insertion (`DrawerOpening`, `OpenDrawerBeforePickUp`, `OpenDrawerBeforeMoveAndPickUp` including static inspection of ungrounded `StatementNode` EQL expressions), arm-parking rewrites (`ParkArmsAroundPickAndPlaceSteps`, `ParkArmsBeforeFirstAction`), contact-friendly width grasping (`CloseFingersToObjectWidth`), and configuration rewrites for odometry teleportation (`WriteTheOdometryInsteadOfDriving`, `WriteTheOdometryInsteadOfCommandingAPose`), RoboKudo perception (`DetectWithRoboKudo`), and physics-carried bodies (`LetContactCarryTheBodies`).

> **Module docstring:** The transformations that insert steps into a plan or change how its actions are carried
out, such as opening a drawer before picking up what it holds.

## Contents

- **Classes:** [`DetectBeforeGrasp`](#class-detectbeforegrasp) (6 methods), [`DrawerOpening`](#class-draweropening) (4 methods), [`OpenDrawerBeforePickUp`](#class-opendrawerbeforepickup) (2 methods), [`PickUpTarget`](#class-pickuptarget) (0 methods), [`OpenDrawerBeforeMoveAndPickUp`](#class-opendrawerbeforemoveandpickup) (5 methods), [`ParkArmsAroundPickAndPlaceSteps`](#class-parkarmsaroundpickandplacesteps) (2 methods), [`ParkArmsBeforeFirstAction`](#class-parkarmsbeforefirstaction) (5 methods), [`CloseFingersToObjectWidth`](#class-closefingerstoobjectwidth) (3 methods), [`WriteTheOdometryInsteadOfDriving`](#class-writetheodometryinsteadofdriving) (2 methods), [`WriteTheOdometryInsteadOfCommandingAPose`](#class-writetheodometryinsteadofcommandingapose) (1 methods), [`DetectWithRoboKudo`](#class-detectwithrobokudo) (2 methods), [`LetContactCarryTheBodies`](#class-letcontactcarrythebodies) (2 methods)

## Classes

### Class `DetectBeforeGrasp`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L85-L145`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L85-L145) | **Bases:** `SequentialInsertion[ReachAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 11 test

Looks at the object and detects it before a reach makes its final approach, so that
the approach acts on a freshly perceived pose instead of the one the world holds.

#### `DetectBeforeGrasp.position`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L92-L93`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L92-L93) (2 LOC)

```python
@property
def position(self) -> InsertionPosition
```

**Explanation:** Read-only property returning `InsertionPosition.BEFORE`.

**Returns:** `InsertionPosition` — Whether the inserted nodes run before or after the anchor node.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.SequentialInsertion.position) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `coraplex.plans.plan_transformation.SequentialInsertion.position`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:139 (test_preparing_a_plan_does_not_move_the_robot)`, `test/coraplex_test/test_plan/test_plan_execution.py:146 (test_preparing_a_plan_does_not_move_the_robot)`, `test/coraplex_test/test_plan/test_plan_transformations.py:835 (test_a_drawer_reports_how_far_it_stands_open)`, `test/coraplex_test/test_plan/test_plan_transformations.py:839 (test_a_drawer_reports_how_far_it_stands_open)`, `test/coraplex_test/test_plan/test_plan_transformations.py:859 (test_a_drawer_that_already_stands_open_needs_no_opening)` (+3 more)

#### `DetectBeforeGrasp.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L95-L96`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L95-L96) (2 LOC)

```python
def is_applicable(self, *, plan_node: ReachAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `ReachAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `DetectBeforeGrasp.final_approach`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L98-L115`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L98-L115) (18 LOC)

```python
def final_approach(self, *, plan_node: ReachAction) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `ReachAction` — The reach

**Returns:** `StatechartNode` — The last step of a sequence below the reach moving the tool center point of its arm, which brings the gripper onto the object, whatever a transformation put after it or around the sequence.

**Implementation Details:**
- Key calls: `ReachHasNoFinalApproach`, `reversed`, `self._moves_the_tool_center_point`, `isinstance`
- Raises: `ReachHasNoFinalApproach` (If no step of the reach moves its tool center point, which it has none of before it is expanded.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:130 (DetectBeforeGrasp.anchor)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:711 (test_a_reach_not_yet_expanded_has_no_final_approach)`

#### `DetectBeforeGrasp._moves_the_tool_center_point`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L118-L127`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L118-L127) (10 LOC)

```python
@staticmethod
def _moves_the_tool_center_point(*, step: StatechartNode, arm: Arm) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `step`: `StatechartNode`
- `arm`: `Arm`

**Returns:** `bool` — Whether a Cartesian task in `step` moves the tool center point of `arm`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:113 (DetectBeforeGrasp.final_approach)`

#### `DetectBeforeGrasp.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L129-L130`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L129-L130) (2 LOC)

```python
def anchor(self, *, plan_node: ReachAction) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `ReachAction` — The node this transformation is applied to

**Returns:** `StatechartNode` — The node the new nodes are inserted next to.

**Implementation Details:**
- Key calls: `self.final_approach`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

#### `DetectBeforeGrasp.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L132-L145`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L132-L145) (14 LOC)

```python
def nodes_to_insert(self, *, plan_node: ReachAction) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `ReachAction` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `LookAtAction`, `DetectAction`, `type`, `plan_node.grasp_pose_sequence`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

### Class `DrawerOpening`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L152-L209`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L152-L209) | **Bases:** `SequentialInsertion[MatchedType]`, `Generic[MatchedType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The shared part of the rewrites that open the drawers an object lies in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_containment_ratio` | `float` | `0.9` | How much of the object has to lie within a drawer for it to count as being in it. |
| `minimum_opening_ratio` | `float` | `0.9` | How far along its travel a drawer has to stand pulled out to count as open already. |

#### `DrawerOpening.position`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L173-L174`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L173-L174) (2 LOC)

```python
@property
def position(self) -> InsertionPosition
```

**Explanation:** Read-only property returning `InsertionPosition.BEFORE`.

**Returns:** `InsertionPosition` — Whether the inserted nodes run before or after the anchor node.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.SequentialInsertion.position) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.SequentialInsertion.position`

#### `DrawerOpening._closed_drawers_containing`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L176-L191`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L176-L191) (16 LOC)

```python
def _closed_drawers_containing(self, *, annotation: HasRootBody, world: World) -> list[Drawer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `HasRootBody` — The object to locate
- `world`: `World` — The world the object and the drawers belong to

**Returns:** `list[Drawer]` — The drawers the object lies in that do not already stand open.

**Implementation Details:**
- Key calls: `world.get_semantic_annotations_by_type`, `InsideOf(body=object_body, other=drawer.root).compute_containment_ratio`, `InsideOf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:225 (OpenDrawerBeforePickUp.is_applicable)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:233 (OpenDrawerBeforePickUp.nodes_to_insert)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:304 (OpenDrawerBeforeMoveAndPickUp.is_applicable)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:314 (OpenDrawerBeforeMoveAndPickUp.nodes_to_insert)`

#### `DrawerOpening.opening_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L193-L206`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L193-L206) (14 LOC)

```python
def opening_nodes(self, *, drawer: Drawer, arm: Arm, context: StatechartContext) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `drawer`: `Drawer` — The drawer to open
- `arm`: `Arm` — The arm that opens it
- `context`: `StatechartContext` — The context of the statechart the opening is inserted in, holding the robot that opens the drawer

**Returns:** `list[StatechartNode]` — The opening, from a standing pose tried together with it.

**Implementation Details:**
- Key calls: `StatementNode`, `MoveAndOpenAction.from_handle_by_closest_grasps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:237 (OpenDrawerBeforePickUp.nodes_to_insert)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:318 (OpenDrawerBeforeMoveAndPickUp.nodes_to_insert)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:875 (test_opening_a_drawer_tries_its_standing_pose_with_the_opening)`, `test/coraplex_test/test_plan/test_plan_transformations.py:893 (test_opening_a_drawer_stands_where_it_is_opened_from)`, `test/coraplex_test/test_plan/test_plan_transformations.py:915 (test_opening_a_drawer_faces_the_handle_where_it_is_when_it_opens_it)`

#### `DrawerOpening.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L208-L209`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L208-L209) (2 LOC)

```python
def anchor(self, *, plan_node: StatechartNode) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `StatechartNode` — The node this transformation is applied to

**Returns:** `StatechartNode` — The node the new nodes are inserted next to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

### Class `OpenDrawerBeforePickUp`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L213-L259`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L213-L259) | **Bases:** `DrawerOpening[PickUpAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 8 test

Opens the drawers an object lies in before the robot picks it up, so that it reaches
into an open drawer instead of a closed one.

Nothing else positions the robot for a pick-up of its own, and opening a drawer
leaves the robot standing at its handle, so the rewrite ends by parking and driving
to a pose the object itself can be reached from.

#### `OpenDrawerBeforePickUp.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L223-L228`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L223-L228) (6 LOC)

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

**Implementation Details:**
- Key calls: `bool`, `self._closed_drawers_containing`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:821 (test_the_drawer_is_only_opened_for_an_object_that_lies_in_one)`, `test/coraplex_test/test_plan/test_plan_transformations.py:822 (test_the_drawer_is_only_opened_for_an_object_that_lies_in_one)`, `test/coraplex_test/test_plan/test_plan_transformations.py:856 (test_a_drawer_that_already_stands_open_needs_no_opening)`, `test/coraplex_test/test_plan/test_plan_transformations.py:862 (test_a_drawer_that_already_stands_open_needs_no_opening)`

#### `OpenDrawerBeforePickUp.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L230-L259`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L230-L259) (30 LOC)

```python
def nodes_to_insert(self, *, plan_node: PickUpAction) -> list[StatechartNode]
```

**Explanation:** Generates the prerequisite steps inserted before a `PickUpAction` whose target object lies inside one or more closed drawers. For each closed drawer containing `plan_node.grasp_candidate.graspable`, it emits a `StatementNode` wrapping `MoveAndOpenAction.from_handle_by_closest_grasps`, then appends a `ParkArmsAction` for all arms and a deferred `StatementNode` wrapping `a(NavigateAction)` over a `ReachabilityLocation` so the robot repositions to reach the object only after the drawer stands open.

**Parameters:**
- `plan_node`: `PickUpAction` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `nodes.extend`, `ParkArmsAction`, `StatementNode`, `a(NavigateAction)`, `a`, `variable`, `ReachabilityLocation`, `Pose`, `self._closed_drawers_containing`, `self.opening_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

### Class `PickUpTarget`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L263-L276`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L263-L276) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

The object a pick-up takes hold of, and the arm it takes hold with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graspable` | `IsGraspable` | *(required)* | The object that is picked up. |
| `arm` | `Arm` | *(required)* | The arm that picks it up. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OpenDrawerBeforeMoveAndPickUp`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L280-L382`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L280-L382) | **Bases:** `DrawerOpening[MoveAndPickUpAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 12 test

Opens the drawers an object lies in before the robot moves to it and picks it up.

The opening precedes the whole move-and-pick-up, whose own drive then positions the
robot at the object. When every candidate of a move-and-pick-up still to be grounded
picks up the same object with the same arm, the drawer is opened once in front of
it, so every candidate is grounded and tried with the drawer standing open.
Otherwise each candidate gets its own opening, inside the sequence it is tried in.

#### `OpenDrawerBeforeMoveAndPickUp.matches_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L291-L299`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L291-L299) (9 LOC)

```python
def matches_node(self, *, plan_node: StatechartNode) -> bool
```

**Explanation:** Extends `coraplex.plans.plan_transformation.PlanTransformation.matches_node`
to a statement that is still to be grounded into a
`MoveAndPickUpAction`.

**Parameters:**
- `plan_node`: `StatechartNode` — The node that was just expanded

**Returns:** `bool` — Whether the given node is one this rewrites.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().matches_node`, `super`, `isinstance`, `issubclass`
- Raises: `CannotMatchOnType` (If the bound type is not a statechart node type)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.matches_node`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/plan_transformation.py:250 (PlanRewriting.configure)`, `coraplex/src/coraplex/plans/plan_transformation.py:308 (PlanRewriting._apply_to)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:391 (test_a_transformation_bound_to_an_unmatchable_type_is_rejected)`, `test/coraplex_test/test_plan/test_plan_transformations.py:514 (test_a_transformation_bound_to_an_action_type_selects_the_actions_of_it)`, `test/coraplex_test/test_plan/test_plan_transformations.py:515 (test_a_transformation_bound_to_an_action_type_selects_the_actions_of_it)`, `test/coraplex_test/test_plan/test_plan_transformations.py:530 (test_a_transformation_bound_to_the_base_type_selects_every_action)`, `test/coraplex_test/test_plan/test_plan_transformations.py:531 (test_a_transformation_bound_to_the_base_type_selects_every_action)`

#### `OpenDrawerBeforeMoveAndPickUp.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L301-L307`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L301-L307) (7 LOC)

```python
def is_applicable(self, *, plan_node: MoveAndPickUpAction | StatementNode) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `MoveAndPickUpAction | StatementNode` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `bool`, `self._closed_drawers_containing`, `self._pick_up_target`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `OpenDrawerBeforeMoveAndPickUp.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L309-L329`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L309-L329) (21 LOC)

```python
def nodes_to_insert(self, *, plan_node: MoveAndPickUpAction | StatementNode) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `MoveAndPickUpAction | StatementNode` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `isinstance`, `plan_node.context.require_extension`, `nodes.append`, `ParkArmsAction`, `self._closed_drawers_containing`, `nodes.extend`, `self.opening_nodes`, `self._pick_up_target`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

#### `OpenDrawerBeforeMoveAndPickUp._pick_up_target`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L331-L346`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L331-L346) (16 LOC)

```python
def _pick_up_target(self, *, plan_node: MoveAndPickUpAction | StatementNode) -> PickUpTarget | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `MoveAndPickUpAction | StatementNode` — A node this matches.

**Returns:** `PickUpTarget | None` — What the move-and-pick-up picks up and with which arm, or `None` if it is still to be grounded and its candidates differ in either.

**Implementation Details:**
- Key calls: `PickUpTarget`, `isinstance`, `self._pick_up_target_shared_by_candidates_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:302 (OpenDrawerBeforeMoveAndPickUp.is_applicable)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:312 (OpenDrawerBeforeMoveAndPickUp.nodes_to_insert)`

#### `OpenDrawerBeforeMoveAndPickUp._pick_up_target_shared_by_candidates_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L349-L382`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L349-L382) (34 LOC)

```python
@staticmethod
def _pick_up_target_shared_by_candidates_of(*, move_and_pick_up: Match[MoveAndPickUpAction]) -> PickUpTarget | None
```

**Explanation:** Statically inspects an ungrounded `Match[MoveAndPickUpAction]` EQL expression to determine whether every candidate picks up the same `IsGraspable` object with the same `Arm`. It resolves the `pick_up.grasp_candidate` and `pick_up.arm` expressions via `apply_mapping_on_external_root`, extracts the shared `graspable` either directly from a `GraspsByCloseness` `ExpressionDomain` factory kwarg or by checking that all `GraspCandidate` elements in the variable domain refer to a single unique `graspable`, and returns a `PickUpTarget` or `None` if ambiguous.

**Parameters:**
- `move_and_pick_up`: `Match[MoveAndPickUpAction]` — A move-and-pick-up still to be grounded.

**Returns:** `PickUpTarget | None` — The object and arm every one of its candidates picks up with, or `None` if they are not the same for all of them, or not known before grounding.

**Implementation Details:**
- Key calls: `PickUpTarget`, `len`, `all`, `isinstance`, `move_and_pick_up.pick_up.arm.apply_mapping_on_external_root`, `move_and_pick_up.pick_up.grasp_candidate.apply_mapping_on_external_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:340 (OpenDrawerBeforeMoveAndPickUp._pick_up_target)`

### Class `ParkArmsAroundPickAndPlaceSteps`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L389-L407`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L389-L407) | **Bases:** `PlanTransformation[PickAndPlaceAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Parks the robot's arms before the pick-up of a pick-and-place, between it and the
place, and after the place, so that neither step starts with the arms wherever the
one before it left them.

#### `ParkArmsAroundPickAndPlaceSteps.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L396-L397`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L396-L397) (2 LOC)

```python
def is_applicable(self, *, plan_node: PickAndPlaceAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `PickAndPlaceAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `ParkArmsAroundPickAndPlaceSteps.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L399-L407`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L399-L407) (9 LOC)

```python
def apply(self, *, plan_node: PickAndPlaceAction) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `PickAndPlaceAction` — The node this transformation is applied to

**Returns:** `None`

**Implementation Details:**
- Key calls: `plan_node.insert_after`, `ParkArmsAction`, `list`, `plan_node.insert_before`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`

### Class `ParkArmsBeforeFirstAction`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L414-L464`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L414-L464) | **Bases:** `SequentialInsertion[Action]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 9 test

Parks the robot's arms in front of the first action of a plan.

An action that is grounded against the world, such as a drive to a pose the object
can be reached from, judges the robot in the configuration it is in. Arms left
wherever an earlier plan dropped them stand in collision at every candidate pose,
which rules out the whole location before it is ever checked for reachability.

#### `ParkArmsBeforeFirstAction.position`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L425-L426`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L425-L426) (2 LOC)

```python
@property
def position(self) -> InsertionPosition
```

**Explanation:** Read-only property returning `InsertionPosition.BEFORE`.

**Returns:** `InsertionPosition` — Whether the inserted nodes run before or after the anchor node.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.SequentialInsertion.position) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 34)
- Overrides: `coraplex.plans.plan_transformation.SequentialInsertion.position`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:365 (test_move_torso_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:383 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:415 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:435 (test_park_arms_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:459 (test_reach_action_multi)` (+29 more)

#### `ParkArmsBeforeFirstAction.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L428-L431`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L428-L431) (4 LOC)

```python
def is_applicable(self, *, plan_node: Action) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `Action` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `self._first_action_of_the_plan_of`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `ParkArmsBeforeFirstAction.anchor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L433-L445`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L433-L445) (13 LOC)

```python
def anchor(self, *, plan_node: Action) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `Action` — The node this transformation is applied to

**Returns:** `StatechartNode` — The node that holds `plan_node` as a step of the nearest `cramph.composites.Sequence` above it, or the plan itself when no sequence runs `plan_node`, so the parking ends before anything running alongside `plan_node` starts.

**Implementation Details:**
- Key calls: `plan_node.find_upwards`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.anchor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.anchor`

#### `ParkArmsBeforeFirstAction.nodes_to_insert`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L447-L448`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L447-L448) (2 LOC)

```python
def nodes_to_insert(self, *, plan_node: Action) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `Action` — The node this transformation is applied to

**Returns:** `list[StatechartNode]` — The nodes to insert, in the order they take.

**Implementation Details:**
- Key calls: `ParkArmsAction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.InsertionTransformation.nodes_to_insert`

#### `ParkArmsBeforeFirstAction._first_action_of_the_plan_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L451-L464`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L451-L464) (14 LOC)

```python
@staticmethod
def _first_action_of_the_plan_of(*, node: StatechartNode) -> Action | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of a plan.

**Returns:** `Action | None` — The action of that plan that runs first.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:429 (ParkArmsBeforeFirstAction.is_applicable)`

### Class `CloseFingersToObjectWidth`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L471-L523`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L471-L523) | **Bases:** `PlanTransformation[GraspingAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 3 test

Closes a grasp onto the width of the object it takes hold of, instead of shutting
the gripper onto it, where the object pushes back.

Shutting the gripper all the way onto an object that is not centred between the
fingers wedges it sideways instead of holding it, so a robot whose grasp holds by
contact alone meets the object at its own width, measured on the object. A gripper
whose fingers are not modelled like the real ones keeps shutting, since a width
reached on its model need not hold on the real gripper, and so does a gripper the
grasp does not move by goals for its fingers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `squeeze` | `float` | `0.0` | How far past the object's width each finger is sent, in metres, so the fingers press into it rather than merely touching it. |

#### `CloseFingersToObjectWidth.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L490-L497`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L490-L497) (8 LOC)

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

**Implementation Details:**
- Key calls: `isinstance`, `issubclass`, `plan_node.grasp_candidate.graspable.root.has_collision`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `CloseFingersToObjectWidth.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L499-L510`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L499-L510) (12 LOC)

```python
def apply(self, *, plan_node: GraspingAction) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `GraspingAction` — The node this transformation is applied to

**Returns:** `None`

**Implementation Details:**
- Key calls: `plan_node.statechart.replace`, `plan_node.closing_step`, `MoveFingersToWidthAction`, `self.closing_step`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`

#### `CloseFingersToObjectWidth.closing_step`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L513-L523`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L513-L523) (11 LOC)

```python
@staticmethod
def closing_step(*, plan_node: GraspingAction) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan_node`: `GraspingAction` — The grasp.

**Returns:** `StatechartNode` — The last step of the grasp that moves its fingers, which shuts them.

**Implementation Details:**
- Key calls: `GraspHasNoClosingGoal`, `reversed`, `any`, `isinstance`
- Raises: `GraspHasNoClosingGoal` (If no goal moving the fingers lies below the grasp, which it has none of before it is expanded.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:500 (CloseFingersToObjectWidth.apply)`

### Class `WriteTheOdometryInsteadOfDriving`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L530-L540`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L530-L540) | **Bases:** `ConfigurationTransformation[DrivesBase]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Puts the base at the poses it drives to by writing the odometry, however it would be
driven there.

#### `WriteTheOdometryInsteadOfDriving.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L536-L537`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L536-L537) (2 LOC)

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

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`
- Overridden by: `coraplex.robot_plans.plan_transformations.WriteTheOdometryInsteadOfCommandingAPose.is_applicable`

#### `WriteTheOdometryInsteadOfDriving.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L539-L540`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L539-L540) (2 LOC)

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

### Class `WriteTheOdometryInsteadOfCommandingAPose`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L544-L556`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L544-L556) | **Bases:** `WriteTheOdometryInsteadOfDriving` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Puts the base at the poses it drives to by writing the odometry where the controller
would drive it there in any direction, which a world moved kinematically has no
drive to follow.

#### `WriteTheOdometryInsteadOfCommandingAPose.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L551-L556`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L551-L556) (6 LOC)

```python
def is_applicable(self, *, plan_node: DrivesBase) -> bool
```

**Explanation:** Unlike `WriteTheOdometryInsteadOfDriving.is_applicable`, applies only
where the base would be sent to its pose by a `HolonomicBaseGoal`.

**Parameters:**
- `plan_node`: `DrivesBase` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.plan_transformations.WriteTheOdometryInsteadOfDriving.is_applicable`, `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

### Class `DetectWithRoboKudo`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L563-L573`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L563-L573) | **Bases:** `ConfigurationTransformation[DetectAction]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Answers a detection with RoboKudo instead of the world model, where the world model
does not know what is in front of the robot.

#### `DetectWithRoboKudo.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L569-L570`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L569-L570) (2 LOC)

```python
def is_applicable(self, *, plan_node: DetectAction) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `DetectAction` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `DetectWithRoboKudo.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L572-L573`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L572-L573) (2 LOC)

```python
def apply(self, *, plan_node: DetectAction) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `DetectAction` — The node this transformation is applied to

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`

### Class `LetContactCarryTheBodies`

**Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L580-L591`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L580-L591) | **Bases:** `ConfigurationTransformation[ReattachesBranches]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Leaves the world model alone where an action would move a body under a new parent,
where a running physics moves the world: contact carries the body there, and putting
a picked object under the gripper would hold it whether or not the grasp did.

#### `LetContactCarryTheBodies.is_applicable`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L587-L588`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L587-L588) (2 LOC)

```python
def is_applicable(self, *, plan_node: ReattachesBranches) -> bool
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`):** Reports whether the case the node describes needs this transformation.

It is asked only about nodes `matches_node` selected, so the node can be
read as the type this is bound to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `ReattachesBranches` — A node this matches

**Returns:** `bool` — Whether the transformation is needed here.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.is_applicable) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.is_applicable`

#### `LetContactCarryTheBodies.apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/plan_transformations.py:L590-L591`](../../../../../../coraplex/src/coraplex/robot_plans/plan_transformations.py#L590-L591) (2 LOC)

```python
def apply(self, *, plan_node: ReattachesBranches) -> None
```

**Explanation (Inherited from `coraplex.plans.plan_transformation.PlanTransformation.apply`):** Rewrites the plan around the given node.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `plan_node`: `ReattachesBranches` — The node this transformation is applied to

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.plan_transformation.PlanTransformation.apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.plan_transformation.PlanTransformation.apply`
