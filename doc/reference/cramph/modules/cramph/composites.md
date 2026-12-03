[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.composites`

- **Source:** [`cramph/src/cramph/composites.py`](../../../../../cramph/src/cramph/composites.py) (1561 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 19 classes, 0 top-level functions, 91 total functions/methods (90 active, 1 test-only, 0 unreferenced)

## Overview

Implements the plan-language composite nodes and runtime child-selection primitives built atop `CompositeNode`. Provides sequence/parallel/retry/fallback combinators (`Sequence`, `Parallel`, `RepeatUntil`, `TryAll`, `TryInOrder`), monitor-guarded wrappers (`PausedWhileTrue`, `PausedUntilTrue`, `StartedWhenTrue`, `StoppedWhenTrue`, `CancelledWhenTrue`), and dynamic child selection (`ChildChooser`, `ChildChooserAccess`, `CompositeNodeChoosingItsChild`, `StatementNode`, and `StatementsGroundedTogether`) supporting lazy grounding of `krrood.entity_query_language` `Match` statements at execution time. Heavily used across `coraplex`, `giskardpy`, and demos to structure hierarchical robot plans and adaptive recovery.

> **Module docstring:** Composite statechart nodes that control how their children run: in sequence, in
parallel, repeated until a condition holds, or tried until one succeeds.

## Contents

- **Classes:** [`CompositeNodeEndingItsChildren`](#class-compositenodeendingitschildren) (3 methods), [`ControlStructureNode`](#class-controlstructurenode) (16 methods), [`ControlStructureNodeRunningItsChildrenInTurn`](#class-controlstructurenoderunningitschildreninturn) (3 methods), [`Sequence`](#class-sequence) (3 methods), [`Parallel`](#class-parallel) (5 methods), [`RepeatUntil`](#class-repeatuntil) (5 methods), [`TryAll`](#class-tryall) (3 methods), [`TryInOrder`](#class-tryinorder) (3 methods), [`MonitoredCompositeNode`](#class-monitoredcompositenode) (4 methods), [`PausedWhileTrue`](#class-pausedwhiletrue) (1 methods), [`PausedUntilTrue`](#class-pauseduntiltrue) (1 methods), [`StartedWhenTrue`](#class-startedwhentrue) (1 methods), [`StoppedWhenTrue`](#class-stoppedwhentrue) (3 methods), [`CancelledWhenTrue`](#class-cancelledwhentrue) (1 methods), [`ChildChooser`](#class-childchooser) (6 methods), [`ChildChooserAccess`](#class-childchooseraccess) (2 methods), [`CompositeNodeChoosingItsChild`](#class-compositenodechoosingitschild) (19 methods), [`StatementNode`](#class-statementnode) (9 methods), [`StatementsGroundedTogether`](#class-statementsgroundedtogether) (3 methods)

## Classes

### Class `CompositeNodeEndingItsChildren`

**Source:** [`cramph/src/cramph/composites.py:L63-L109`](../../../../../cramph/src/cramph/composites.py#L63-L109) | **Bases:** `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `CompositeNode`, `ABC` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 5 prod, 0 test

Base for the goals that order or choose between children, which only works if each
child reaches a terminal state.

Such a goal reads its children's outcomes and never their observations, and it owns
their life cycles: what starts and ends a child is this goal's to decide. A child
whose owner decides its success is ended by this goal once it observes True. What
comes out decides itself in turn, which is what lets one be a step of another.

#### `CompositeNodeEndingItsChildren._check_can_decide`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L76-L87`](../../../../../cramph/src/cramph/composites.py#L76-L87) (12 LOC)

```python
def _check_can_decide(self, *, node: StatechartNode) -> None
```

**Explanation:** Rejects a child whose life cycle is not this goal's to decide.

**Parameters:**
- `node`: `StatechartNode` — The child the caller passed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_caller_wired_no_transitions`, `self._check_node_doesnt_belong_to_different_parent`
- Raises: `ChildTransitionAlreadyWiredError` (If the caller already wired one of the transitions of `node`.); `NodeAlreadyBelongsToDifferentNodeError` (If `node` is a child of another node.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:334 (ControlStructureNodeRunningItsChildrenInTurn._check_can_be_a_child)`, `cramph/src/cramph/composites.py:579 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:652 (TryAll._check_can_be_a_child)`, `cramph/src/cramph/failure_handling.py:126 (HandledOnFailure.expand)`

#### `CompositeNodeEndingItsChildren._succeed_children_at_their_goals`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L89-L98`](../../../../../cramph/src/cramph/composites.py#L89-L98) (10 LOC)

```python
def _succeed_children_at_their_goals(self) -> None
```

**Explanation:** Ends every child whose owner decides its success once it observes True, see
`cramph.node.CompositeNode._succeed_at_its_goal`.

A node that ends the statechart decides nothing and is left alone.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `self._succeed_at_its_goal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:343 (ControlStructureNodeRunningItsChildrenInTurn._wire_children)`, `cramph/src/cramph/composites.py:659 (TryAll._wire_children)`

#### `CompositeNodeEndingItsChildren._check_child_can_fail`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L100-L109`](../../../../../cramph/src/cramph/composites.py#L100-L109) (10 LOC)

```python
def _check_child_can_fail(self, *, child: StatechartNode) -> None
```

**Explanation:** Rejects a child this goal only moves on from once it failed, if it has no way to
fail.

**Parameters:**
- `child`: `StatechartNode` — The child this goal waits on to fail.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ChildCannotFailError`
- Raises: `ChildCannotFailError` (If `child` cannot fail on its own.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:597 (RepeatUntil.check_children)`, `cramph/src/cramph/composites.py:720 (TryInOrder.check_children)`, `cramph/src/cramph/failure_handling.py:140 (HandledOnFailure.check_children)`

### Class `ControlStructureNode`

**Source:** [`cramph/src/cramph/composites.py:L116-L321`](../../../../../cramph/src/cramph/composites.py#L116-L321) | **Bases:** `CompositeNode`, `ABC` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 16 prod, 13 test

A control structure of the plan language, whose children are the list of nodes it is
handed.

Its children can be changed after it joined a statechart, up to the moment the
statechart is compiled: `insert_before`, `insert_after` and
`cramph.statechart.Statechart.replace` rewire the conditions of the current
children accordingly.

Wherever it is handed a node, it also takes an underspecified `a(...)` statement,
for which it takes a `StatementNode` as its child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes` | `list[StatechartNode]` | `field(default_factory=list, init=True)` | The children of this goal, in order. |

#### `ControlStructureNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L135-L137`](../../../../../cramph/src/cramph/composites.py#L135-L137) (3 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Calls `super().__post_init__()` and normalizes every entry in `self.nodes` through `_as_node()`, transparently wrapping any `krrood.entity_query_language` `Match` statement inside a `StatementNode` while leaving concrete `StatechartNode` instances unchanged. Enables callers to mix concrete nodes and underspecified `a(...)`/`an(...)` queries seamlessly in `Sequence`, `Parallel`, `TryAll`, and `TryInOrder`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.nodes`
- Key calls: `self._as_node`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__post_init__`
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.WipingAction.__post_init__`

#### `ControlStructureNode._as_node`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L140-L147`](../../../../../cramph/src/cramph/composites.py#L140-L147) (8 LOC)

```python
@staticmethod
def _as_node(*, node: StatechartNode | Match) -> StatechartNode
```

**Explanation:** Converts an argument accepted by a `ControlStructureNode` into a `StatechartNode`: if `node` is a `krrood.entity_query_language` `Match`, wraps it in `StatementNode(statement=node)`; otherwise returns `node` unchanged. Called during `__post_init__`, `add_node`, `_insert_at`, and cross-package plan-transformation utilities.

**Parameters:**
- `node`: `StatechartNode | Match` — A node this goal was handed, or a statement of one.

**Returns:** `StatechartNode` — `node` itself, or a `StatementNode` grounding the statement.

**Implementation Details:**
- Key calls: `isinstance`, `StatementNode`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:301 (ActionOfSteps._create_children)`
- Intra-package callers: `cramph/src/cramph/composites.py:137 (ControlStructureNode.__post_init__)`, `cramph/src/cramph/composites.py:157 (ControlStructureNode.add_node)`, `cramph/src/cramph/composites.py:310 (ControlStructureNode._insert_at)`, `cramph/src/cramph/statechart.py:696 (Statechart.replace)`

#### `ControlStructureNode.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L149-L161`](../../../../../cramph/src/cramph/composites.py#L149-L161) (13 LOC)

```python
def add_node(self, *, node: StatechartNode) -> None
```

**Explanation:** Normalizes `node` via `_as_node()`, ignores it idempotently if `_has_child(node=node)` is already `True`, runs `_add_node_sanity_check(node=node)`, and appends it at `len(self.nodes)` through `_insert_at`. Used across `coraplex`, demos, and plan builders to incrementally assemble control structures.

**Contract (Docstring):** Hands this goal one more child, after all the others.

A node that is its child already is not added again.

**Parameters:**
- `node`: `StatechartNode` — The node to add as a child of this goal.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._insert_at`, `len`, `self._add_node_sanity_check`, `self._has_child`, `self._as_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 3, tests: 10)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:245 (MoveManipulatorAction.create_goal)`, `coraplex/src/coraplex/robot_plans/mixins.py:608 (MovesToolCenterPoint.tool_center_point_goal)`, `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:136 (MoveFingers.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:138 (MoveFingers.expand)`
- Intra-package callers: `cramph/src/cramph/nodes_for_testing.py:184 (SequenceCreatingItsSteps.expand)`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:309 (test_a_requested_reset_waits_while_a_recompile_is_held_back)`, `test/cramph_test/test_statechart/test_failure_handling.py:608 (test_a_rewriting_modification_lets_a_compiled_sequence_take_a_step)`, `test/cramph_test/test_statechart/test_failure_handling.py:620 (test_a_compiled_sequence_rejects_steps_again_after_a_rewriting_modification)`, `test/cramph_test/test_statechart/test_failure_handling.py:623 (test_a_compiled_sequence_rejects_steps_again_after_a_rewriting_modification)`, `test/cramph_test/test_statechart/test_failure_handling.py:635 (test_a_modification_nested_in_a_rewriting_one_may_rewrite_too)` (+5 more)

#### `ControlStructureNode.insert_before`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L163-L173`](../../../../../cramph/src/cramph/composites.py#L163-L173) (11 LOC)

```python
def insert_before(self, *, reference: StatechartNode, node: StatechartNode) -> None
```

**Explanation:** Resolves the child index holding `reference` (either a direct child or a descendant of one) via `_position_of(reference=reference)` and delegates to `_insert_at` at that index to insert `node` immediately before it. Raises `NodeIsNotAChildError` if `reference` is not below this composite or `NodeAlreadyAChildError` if `node` is already a child; used by `coraplex` plan transformations.

**Contract (Docstring):** Hands this goal a child right before `reference`, or before the child holding
it.

**Parameters:**
- `reference`: `StatechartNode` — A child of this goal, or a node below one.
- `node`: `StatechartNode` — The node to insert.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._insert_at`, `self._position_of`
- Raises: `NodeAlreadyAChildError` (If `node` is a child of this goal already.); `NodeIsNotAChildError` (If `reference` is not below this goal.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 9)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:401 (ParkArmsAroundPickAndPlaceSteps.apply)`
- Test references: `test/cramph_test/test_statechart/test_control_structure_node.py:101 (test_a_step_inserted_before_another_runs_right_before_it)`, `test/cramph_test/test_statechart/test_control_structure_node.py:115 (test_a_step_inserted_before_the_first_one_runs_first)`, `test/cramph_test/test_statechart/test_control_structure_node.py:187 (test_a_sequence_that_did_not_join_yet_only_changes_its_list)`, `test/cramph_test/test_statechart/test_control_structure_node.py:439 (test_a_step_inserted_before_a_nested_node_runs_before_what_holds_it)`, `test/cramph_test/test_statechart/test_control_structure_node.py:597 (test_inserting_next_to_a_node_that_is_not_below_the_goal_is_rejected)` (+4 more)

#### `ControlStructureNode.insert_after`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L175-L184`](../../../../../cramph/src/cramph/composites.py#L175-L184) (10 LOC)

```python
def insert_after(self, *, reference: StatechartNode, node: StatechartNode) -> None
```

**Explanation:** Resolves the index of the child equal to or enclosing `reference` via `_position_of(reference=reference)` and delegates to `_insert_at` at `position + 1` to insert `node` immediately after it. Rewires sibling transition conditions automatically when already attached to a statechart and raises `NodeIsNotAChildError` or `NodeAlreadyAChildError` on invalid arguments.

**Contract (Docstring):** Hands this goal a child right after `reference`, or after the child holding it.

**Parameters:**
- `reference`: `StatechartNode` — A child of this goal, or a node below one.
- `node`: `StatechartNode` — The node to insert.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._insert_at`, `self._position_of`
- Raises: `NodeAlreadyAChildError` (If `node` is a child of this goal already.); `NodeIsNotAChildError` (If `reference` is not below this goal.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 9)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:404 (ParkArmsAroundPickAndPlaceSteps.apply)`
- Test references: `test/cramph_test/test_statechart/test_control_structure_node.py:128 (test_a_step_inserted_after_the_last_one_runs_last)`, `test/cramph_test/test_statechart/test_control_structure_node.py:141 (test_a_step_inserted_after_another_runs_right_after_it)`, `test/cramph_test/test_statechart/test_control_structure_node.py:203 (test_an_inserted_alternative_starts_once_the_one_before_it_failed)`, `test/cramph_test/test_statechart/test_control_structure_node.py:220 (test_an_alternative_inserted_into_try_all_can_decide_it)`, `test/cramph_test/test_statechart/test_control_structure_node.py:233 (test_a_node_inserted_into_a_parallel_counts_towards_its_observation)` (+4 more)

#### `ControlStructureNode.closest_above`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/composites.py:L187-L204`](../../../../../cramph/src/cramph/composites.py#L187-L204) (18 LOC)

```python
@staticmethod
def closest_above(*, node: StatechartNode) -> ControlStructureNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of a statechart.

**Returns:** `ControlStructureNode` — The closest control structure node on the path from `node` up to the root, which can hold a neighbour of whatever holds `node` below it.

**Implementation Details:**
- Key calls: `NoControlStructureNodeAboveError`, `parent.find_upwards`, `isinstance`
- Raises: `NoControlStructureNodeAboveError` (If no control structure node is above `node`.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/cramph_test/test_statechart/test_control_structure_node.py:426 (test_the_closest_language_node_above_a_nested_node_is_the_first_one_on_its_path)`, `test/cramph_test/test_statechart/test_control_structure_node.py:439 (test_a_step_inserted_before_a_nested_node_runs_before_what_holds_it)`, `test/cramph_test/test_statechart/test_control_structure_node.py:454 (test_a_node_without_a_language_node_above_it_has_none_closest_above_it)`, `test/cramph_test/test_statechart/test_node_navigation.py:421 (CompositeNodeNavigatingWhileItExpands.expand)`

#### `ControlStructureNode.step_holding`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L207-L221`](../../../../../cramph/src/cramph/composites.py#L207-L221) (15 LOC)

```python
@staticmethod
def step_holding(*, node: StatechartNode) -> StatechartNode
```

**Explanation:** Walks upward from `node` via `find_upwards` to locate the ancestor whose `parent_node` is a `ControlStructureNode`, returning that direct step node. If no `ControlStructureNode` encloses `node`, falls back to the top-level ancestor `node.path[-1]` (or `node` itself when rootless). Used across `coraplex` plan transformations to find the step-level unit around a deeper target node.

**Parameters:**
- `node`: `StatechartNode` — A node of a statechart.

**Returns:** `StatechartNode` — `node`, or the node above it, that the closest control structure node above `node` holds as a step, or the top-level node above `node` when no control structure node is above it.

**Implementation Details:**
- Key calls: `node.find_upwards`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:139 (DriveGarmiGripperStatesWithTheirFrankaDriver.apply)`, `coraplex/src/coraplex/plans/plan_transformation.py:164 (SequentialInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:189 (ParallelInsertion._insert)`, `coraplex/src/coraplex/plans/plan_transformation.py:353 (RecoveryByInsertion.recover)`
- Test references: `test/cramph_test/test_statechart/test_control_structure_node.py:470 (test_the_step_holding_a_nested_node_is_the_child_of_the_closest_language_node)`, `test/cramph_test/test_statechart/test_control_structure_node.py:478 (test_a_step_holds_itself)`, `test/cramph_test/test_statechart/test_control_structure_node.py:491 (test_without_a_language_node_above_the_top_level_node_holds_a_node)`, `test/cramph_test/test_statechart/test_failure_handling.py:124 (StrategyInsertingBeforeTheFailedStep.handle_failure)`

#### `ControlStructureNode.adopt_handed_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L223-L232`](../../../../../cramph/src/cramph/composites.py#L223-L232) (10 LOC)

```python
def adopt_handed_children(self) -> None
```

**Explanation:** Puts every node in `nodes` below this goal in its statechart and wires
them.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._wire_children`, `list`, `self._add_listed_child_to_statechart`, `self.check_handed_children`, `self._check_accepts_children`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.adopt_handed_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.adopt_handed_children`

#### `ControlStructureNode.check_handed_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L234-L246`](../../../../../cramph/src/cramph/composites.py#L234-L246) (13 LOC)

```python
def check_handed_children(self, *, taken_over: StatechartNode | None=None) -> None
```

**Explanation:** Rejects every handed child `_check_can_be_a_child` or
`cramph.node.CompositeNode._add_node_sanity_check` rejects, see
`cramph.node.CompositeNode.check_handed_children`.

**Parameters:**
- `taken_over`: `StatechartNode | None` = `None` — A handed child this node takes over before it adopts its children, see `take_over`, which it can adopt then.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_can_be_a_child`, `self._add_node_sanity_check`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `cramph.node.CompositeNode.check_handed_children`
- Intra-package callers: `cramph/src/cramph/composites.py:229 (ControlStructureNode.adopt_handed_children)`

#### `ControlStructureNode.check_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L248-L252`](../../../../../cramph/src/cramph/composites.py#L248-L252) (5 LOC)

```python
def check_children(self) -> None
```

**Explanation:** Rejects this goal if it was never handed a child.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_has_children`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `cramph.node.CompositeNode.check_children`
- Overridden by: `cramph.composites.TryInOrder.check_children`
- Intra-package callers: `cramph/src/cramph/composites.py:718 (TryInOrder.check_children)`

#### `ControlStructureNode._check_can_be_a_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L254-L261`](../../../../../cramph/src/cramph/composites.py#L254-L261) (8 LOC)

```python
def _check_can_be_a_child(self, *, node: StatechartNode) -> None
```

**Explanation:** Rejects a node that cannot be a child of this goal, before it joins the
statechart. Accepts every node unless overridden.

**Parameters:**
- `node`: `StatechartNode` — The node the caller handed over.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overridden by: `cramph.composites.ControlStructureNodeRunningItsChildrenInTurn._check_can_be_a_child`, `cramph.composites.Sequence._check_can_be_a_child`, `cramph.composites.TryAll._check_can_be_a_child`
- Intra-package callers: `cramph/src/cramph/composites.py:245 (ControlStructureNode.check_handed_children)`, `cramph/src/cramph/composites.py:315 (ControlStructureNode._insert_at)`

#### `ControlStructureNode._wire_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L263-L269`](../../../../../cramph/src/cramph/composites.py#L263-L269) (7 LOC)

```python
def _wire_children(self) -> None
```

**Explanation:** Wires the conditions of the current children to each other.

Wires nothing unless overridden.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overridden by: `cramph.composites.ControlStructureNodeRunningItsChildrenInTurn._wire_children`, `cramph.composites.TryAll._wire_children`
- Intra-package callers: `cramph/src/cramph/composites.py:232 (ControlStructureNode.adopt_handed_children)`, `cramph/src/cramph/composites.py:319 (ControlStructureNode._insert_at)`

#### `ControlStructureNode._has_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L271-L277`](../../../../../cramph/src/cramph/composites.py#L271-L277) (7 LOC)

```python
def _has_child(self, *, node: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to look for.

**Returns:** `bool` — Whether `node` itself is one of the children, whatever other child it compares equal to.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:158 (ControlStructureNode.add_node)`, `cramph/src/cramph/composites.py:297 (ControlStructureNode._check_is_not_a_child)`

#### `ControlStructureNode._position_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L279-L290`](../../../../../cramph/src/cramph/composites.py#L279-L290) (12 LOC)

```python
def _position_of(self, *, reference: StatechartNode) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reference`: `StatechartNode` — A child of this goal, or a node below one.

**Returns:** `int` — The position of the child that is `reference` or holds it.

**Implementation Details:**
- Key calls: `self.nodes.index`, `NodeIsNotAChildError`, `reference.find_upwards`
- Raises: `NodeIsNotAChildError` (If no child is or holds `reference`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:173 (ControlStructureNode.insert_before)`, `cramph/src/cramph/composites.py:184 (ControlStructureNode.insert_after)`

#### `ControlStructureNode._check_is_not_a_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L292-L298`](../../../../../cramph/src/cramph/composites.py#L292-L298) (7 LOC)

```python
def _check_is_not_a_child(self, *, node: StatechartNode) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node about to become a child of this goal.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._has_child`, `NodeAlreadyAChildError`
- Raises: `NodeAlreadyAChildError` (If `node` is a child of this goal already.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:311 (ControlStructureNode._insert_at)`

#### `ControlStructureNode._insert_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L300-L321`](../../../../../cramph/src/cramph/composites.py#L300-L321) (22 LOC)

```python
def _insert_at(self, *, position: int, node: StatechartNode) -> None
```

**Explanation:** Core insertion routine that wraps `Match` inputs via `_as_node()`, rejects duplicate children via `_check_is_not_a_child`, and inserts `node` at `position`. If this composite is not yet in a statechart, simply calls `insert_child`; otherwise validates `_check_can_be_a_child` and `_check_accepts_children`, inserts the child, adopts it into the statechart, rewires sibling conditions via `_wire_children()`, and schedules a rebuild if the compiler already covered this node.

**Contract (Docstring):** Runs `node` at `position` among the children.

**Parameters:**
- `position`: `int` — The index among the children `node` takes.
- `node`: `StatechartNode` — The node to insert, or a statement of it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.statechart.compiler.latest_compile_covers`, `self.statechart.request_rebuild`, `self._wire_children`, `self._add_listed_child_to_statechart`, `self.insert_child`, `self._check_accepts_children`, `self._check_can_be_a_child`, `self.belongs_to_statechart`, `self._check_is_not_a_child`, `self._as_node`
- Raises: `NodeAlreadyAChildError` (If `node` is a child of this goal already.); `StatechartAlreadyCompiledError` (If this goal accepts no children any more, see `_check_accepts_children`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:735 (CartesianPose.expand)`
- Intra-package callers: `cramph/src/cramph/composites.py:161 (ControlStructureNode.add_node)`, `cramph/src/cramph/composites.py:173 (ControlStructureNode.insert_before)`, `cramph/src/cramph/composites.py:184 (ControlStructureNode.insert_after)`

### Class `ControlStructureNodeRunningItsChildrenInTurn`

**Source:** [`cramph/src/cramph/composites.py:L325-L358`](../../../../../cramph/src/cramph/composites.py#L325-L358) | **Bases:** `ControlStructureNode`, `CompositeNodeEndingItsChildren`, `ABC` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 5 prod, 0 test

A plan language construct that starts each child only once the one before it ended
in a way it defines.

#### `ControlStructureNodeRunningItsChildrenInTurn._check_can_be_a_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L333-L334`](../../../../../cramph/src/cramph/composites.py#L333-L334) (2 LOC)

```python
def _check_can_be_a_child(self, *, node: StatechartNode) -> None
```

**Explanation (Inherited from `cramph.composites.ControlStructureNode._check_can_be_a_child`):** Rejects a node that cannot be a child of this goal, before it joins the
statechart. Accepts every node unless overridden.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `StatechartNode` — The node the caller handed over.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_can_decide`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `cramph.composites.ControlStructureNode._check_can_be_a_child`
- Overridden by: `cramph.composites.Sequence._check_can_be_a_child`
- Intra-package callers: `cramph/src/cramph/composites.py:381 (Sequence._check_can_be_a_child)`

#### `ControlStructureNodeRunningItsChildrenInTurn._wire_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L336-L351`](../../../../../cramph/src/cramph/composites.py#L336-L351) (16 LOC)

```python
def _wire_children(self) -> None
```

**Explanation:** Starts the first child right away, and every other one once the child before it
ended the way `_start_condition_after` asks for.

A child whose owner decides its success ends once it observes True.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Scalar.const_true`, `self._start_condition_after`, `self._succeed_children_at_their_goals`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.composites.ControlStructureNode._wire_children`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:715 (Statechart.replace)`

#### `ControlStructureNodeRunningItsChildrenInTurn._start_condition_after`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L354-L358`](../../../../../cramph/src/cramph/composites.py#L354-L358) (5 LOC)

```python
@abstractmethod
def _start_condition_after(self, *, previous: StatechartNode) -> Scalar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `previous`: `StatechartNode` — The child that runs before the next one.

**Returns:** `Scalar` — The condition that starts the child after `previous`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.Sequence._start_condition_after`, `cramph.composites.TryInOrder._start_condition_after`
- Intra-package callers: `cramph/src/cramph/composites.py:349 (ControlStructureNodeRunningItsChildrenInTurn._wire_children)`

### Class `Sequence`

**Source:** [`cramph/src/cramph/composites.py:L362-L410`](../../../../../cramph/src/cramph/composites.py#L362-L410) | **Bases:** `ControlStructureNodeRunningItsChildrenInTurn` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 50 prod, 50 test

Runs a list of nodes one after another.

Its observation turns True once the last step succeeded, and False as soon as a step
ended without succeeding, so a step that was given up on fails the sequence rather
than leaving it waiting forever.

> **Note:** corresponds to the RPL's SEQ. (McDermott, Drew. A reactive plan language, 1991)

#### `Sequence._check_can_be_a_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L373-L381`](../../../../../cramph/src/cramph/composites.py#L373-L381) (9 LOC)

```python
def _check_can_be_a_child(self, *, node: StatechartNode) -> None
```

**Explanation:** A node that ends the statechart may be a step although it belongs to no other
node's life cycle, see `ControlStructureNode._check_can_be_a_child`.

**Parameters:**
- `node`: `StatechartNode` — The node the caller handed over.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._check_can_be_a_child`, `super`, `isinstance`, `self._check_caller_wired_no_transitions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.composites.ControlStructureNodeRunningItsChildrenInTurn._check_can_be_a_child`, `cramph.composites.ControlStructureNode._check_can_be_a_child`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:700 (Statechart.replace)`

#### `Sequence._start_condition_after`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L383-L388`](../../../../../cramph/src/cramph/composites.py#L383-L388) (6 LOC)

```python
def _start_condition_after(self, *, previous: StatechartNode) -> Scalar
```

**Explanation:** The next step waits for the outcome the previous one earned, because only an
outcome outlasts the step that reached it.

**Parameters:**
- `previous`: `StatechartNode` — The child that runs before the next one.

**Returns:** `Scalar` — The condition that starts the child after `previous`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ControlStructureNodeRunningItsChildrenInTurn._start_condition_after) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ControlStructureNodeRunningItsChildrenInTurn._start_condition_after`

#### `Sequence.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L390-L410`](../../../../../cramph/src/cramph/composites.py#L390-L410) (21 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Report success, a failed step, or neither, all read off the steps' outcomes.

A step that is still running has not failed, it has not arrived yet, so only a
step that ended decides anything.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `trinary_logic_or`, `Scalar.const_false`, `Scalar.const_true`, `Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
- Test references: `test/cramph_test/test_statechart/test_statechart_executor.py:317 (NodeRequiringACountingContext.build_artifacts)`

### Class `Parallel`

**Source:** [`cramph/src/cramph/composites.py:L414-L528`](../../../../../cramph/src/cramph/composites.py#L414-L528) | **Bases:** `EndedByOwner`, `ControlStructureNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 42 prod, 50 test

Holds a list of nodes at once until enough of them are at their goals together.

Its observation turns True once at least `minimum_success` of them are at
their goals on the same tick.

Unlike the goals that run steps, this one ends none of its nodes and reads what they
observe now, because releasing a node that reached its goal would let a sibling undo
what it reached. For the same reason its own owner decides when it succeeded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_success` | `int \| None` | `None` | How many nodes must have reached their goals for this goal to be achieved.  Defaults to None, which means all of them. |

#### `Parallel.required_successes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L434-L441`](../../../../../cramph/src/cramph/composites.py#L434-L441) (8 LOC)

```python
@property
def required_successes(self) -> int
```

**Explanation:** Computes and returns the `required_successes` value via `len`.

**Returns:** `int` — How many nodes have to reach their goals, which is all of them unless `minimum_success` says otherwise.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:491 (Parallel._cannot_arrive_any_more)`, `cramph/src/cramph/composites.py:527 (Parallel.build_artifacts)`

#### `Parallel.rebuilt_by`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L443-L462`](../../../../../cramph/src/cramph/composites.py#L443-L462) (20 LOC)

```python
def rebuilt_by(self, *, rebuild: NodeRebuild) -> Self | None
```

**Explanation:** Differs from `cramph.node.StatechartNode.rebuilt_by` in needing one
success fewer for every child left out that did not end without succeeding,
which counts as having reached its goal.

**Parameters:**
- `rebuild`: `NodeRebuild` — Builds the nodes this node holds anew and rebinds what it refers to.

**Returns:** `Self | None` — A node of no statechart constructed like this one, holding every node and every list of nodes among its constructor arguments built anew, or None if `rebuild` leaves out such a node or every node of such a list.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `max`, `len`, `rebuild.rebuilt`, `super().rebuilt_by`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.rebuilt_by) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.rebuilt_by`

#### `Parallel.inherent_fail_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L465-L475`](../../../../../cramph/src/cramph/composites.py#L465-L475) (11 LOC)

```python
@property
def inherent_fail_condition(self) -> Scalar
```

**Explanation:** Fails as well once too few of its nodes can still reach their goals, see
`cramph.node.StatechartNode.inherent_fail_condition`.

Observing False means the nodes are not at their goals, which is not a failure
and is left to its owner. A node that ended without
succeeding is different: nothing brings it back, so once too few are left this
goal can no longer arrive and says so rather than holding its owner open forever.

**Returns:** `Scalar` — The expression by which this node fails whatever is written as its `fail_condition`.

**Implementation Details:**
- Key calls: `logic_or`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_fail_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.inherent_fail_condition`

#### `Parallel._cannot_arrive_any_more`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L478-L504`](../../../../../cramph/src/cramph/composites.py#L478-L504) (27 LOC)

```python
@property
def _cannot_arrive_any_more(self) -> Scalar
```

**Explanation:** Builds a symbolic boolean `Scalar` that evaluates to `True` as soon as enough children have ended in `FAILED` or `INTERRUPTED` that `required_successes` can no longer be reached. Computes `k = len(self.nodes) - self.required_successes + 1` (short-circuiting to `const_true()` if `k <= 0` or `const_false()` if `k > len(self.nodes)`) and constructs a disjunction of conjunctions over all `k`-element subsets (`itertools.combinations`) so the expression remains printable as a logical transition condition.

**Contract (Docstring):** Asks whether so many nodes ended without succeeding that
`required_successes` is out of reach.

Counting would say this in one line, but a transition condition has to render
back into the expression it was written as, which only leaves the logic
operators: the question becomes which groups of nodes ending without succeeding
are enough, one term per group.

**Returns:** `Scalar` — True once too few nodes are left to reach `required_successes`.

**Implementation Details:**
- Key calls: `logic_or`, `logic_and`, `combinations`, `len`, `Scalar.const_false`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:475 (Parallel.inherent_fail_condition)`

#### `Parallel.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L506-L528`](../../../../../cramph/src/cramph/composites.py#L506-L528) (23 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Count the nodes that are at their goals against `required_successes`.

This goal ends none of its nodes, so a node that keeps running is counted by
what it observes now and stops counting once it observes False again. A node that
succeeded on its own is counted by the last observation it took, which outlasts
it; one that ended without succeeding stops counting, because the reading it kept
says where it was cut off rather than where it is.

Observing False means the nodes are not at their goals, not that anything went
wrong: whether that is worth giving up on is decided outside, by its owner.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sum`, `trinary_logic_and`, `trinary_logic_not`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `RepeatUntil`

**Source:** [`cramph/src/cramph/composites.py:L535-L636`](../../../../../cramph/src/cramph/composites.py#L535-L636) | **Bases:** `CompositeNodeEndingItsChildren` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 21 test

Runs a task again from the start whenever an attempt at it fails.

Its observation turns True once the task succeeds and False once
`stop_retry_monitor` calls the retrying off, so a caller can tell "eventually
worked" from "gave up".

What counts as a failed attempt is stated on the task itself, through its fail
condition. A task that cannot fail on its own is rejected, since it would never be
retried.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task` | `StatechartNode` | *(required)* | The node to run, and to run again after every failed attempt.  Resetting a goal resets everything below it, so a composite task starts over as a unit. |
| `stop_retry_monitor` | `StatechartNode` | *(required)* | Stops the retrying once it observes True, which makes this goal observe False. |
| `exception` | `DataclassException \| None` | `None` | The failure that ends the statechart once `stop_retry_monitor` calls the retrying off, or None to only observe False then. |

#### `RepeatUntil.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L567-L591`](../../../../../cramph/src/cramph/composites.py#L567-L591) (25 LOC)

```python
def expand(self) -> None
```

**Explanation:** Wires the retry loop by checking `_check_can_decide(node=self.task)`, adding `self.task` (with `_succeed_at_its_goal`) and `self.stop_retry_monitor` as children, and binding `task.start_condition = ~retrying_stopped`, `task.reset_condition = task.is_failed & ~retrying_stopped`, and `task.interrupt_condition = retrying_stopped` where `retrying_stopped` reads `stop_retry_monitor.last_observed_true`. Optionally adds a `CancelStatechart` child triggered by `retrying_stopped` if `self.exception` is configured.

**Contract (Docstring):** Wire the retry loop.

The task declares its own failure, and that outcome is what starts the next
try: a node takes at most one transition triggered by its own conditions per
tick, so the reset lands the tick after the failure rather than on it.

The stop monitor is asked whether its last observation is True, which outlasts a
monitor that ends itself on reaching what it counts, and which a monitor that has
not observed anything yet has not reached either.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._end_statechart_once_retrying_stops`, `logic_and`, `logic_not`, `self._add_child_to_statechart`, `self._succeed_at_its_goal`, `self._check_can_decide`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `RepeatUntil.check_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L593-L597`](../../../../../cramph/src/cramph/composites.py#L593-L597) (5 LOC)

```python
def check_children(self) -> None
```

**Explanation:** Rejects a task that cannot fail, since it would never be retried.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_child_can_fail`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.CompositeNode.check_children`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:226 (StatechartCompiler._compile_nodes)`

#### `RepeatUntil._retrying_stopped`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L600-L605`](../../../../../cramph/src/cramph/composites.py#L600-L605) (6 LOC)

```python
@property
def _retrying_stopped(self) -> Scalar
```

**Explanation:** Read-only property returning `self.stop_retry_monitor.last_observed_true`.

**Returns:** `Scalar` — True once `stop_retry_monitor` observed True, even if it ended since; false while it has not.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:584 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:618 (RepeatUntil._end_statechart_once_retrying_stops)`, `cramph/src/cramph/composites.py:632 (RepeatUntil.build_artifacts)`

#### `RepeatUntil._end_statechart_once_retrying_stops`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L607-L618`](../../../../../cramph/src/cramph/composites.py#L607-L618) (12 LOC)

```python
def _end_statechart_once_retrying_stops(self) -> None
```

**Explanation:** Add the node that ends the statechart with `exception` once
`stop_retry_monitor` calls the retrying off.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_child_to_statechart`, `CancelStatechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:591 (RepeatUntil.expand)`

#### `RepeatUntil.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L620-L636`](../../../../../cramph/src/cramph/composites.py#L620-L636) (17 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Report success, giving up, or neither.

Both children are read through something that outlasts them: the task through
its outcome, which the reset that starts the next try clears again, and the stop
monitor through its last observation.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `Scalar.const_true`, `Scalar.const_false`, `Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `TryAll`

**Source:** [`cramph/src/cramph/composites.py:L643-L686`](../../../../../cramph/src/cramph/composites.py#L643-L686) | **Bases:** `ControlStructureNode`, `CompositeNodeEndingItsChildren` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 2 prod, 22 test

Runs a list of alternatives at once and takes the first one that works.

Its observation turns True as soon as an alternative succeeded, and False only once
every one of them ended without doing so.

#### `TryAll._check_can_be_a_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L651-L652`](../../../../../cramph/src/cramph/composites.py#L651-L652) (2 LOC)

```python
def _check_can_be_a_child(self, *, node: StatechartNode) -> None
```

**Explanation (Inherited from `cramph.composites.ControlStructureNode._check_can_be_a_child`):** Rejects a node that cannot be a child of this goal, before it joins the
statechart. Accepts every node unless overridden.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `StatechartNode` — The node the caller handed over.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._check_can_decide`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.composites.ControlStructureNode._check_can_be_a_child`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:700 (Statechart.replace)`

#### `TryAll._wire_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L654-L659`](../../../../../cramph/src/cramph/composites.py#L654-L659) (6 LOC)

```python
def _wire_children(self) -> None
```

**Explanation:** Every alternative runs side by side with the others, and one whose owner decides
its success ends once it observes True.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._succeed_children_at_their_goals`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.composites.ControlStructureNode._wire_children`
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:715 (Statechart.replace)`

#### `TryAll.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L661-L686`](../../../../../cramph/src/cramph/composites.py#L661-L686) (26 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Returns `NodeArtifacts` whose trinary observation expression (`trinary_if_cases`) becomes `TRUE` as soon as any alternative child in `self.nodes` has `is_succeeded`, becomes `FALSE` only once every alternative satisfies `is_failed_or_interrupted`, and remains `UNKNOWN` while alternatives are still running or unstarted.

**Contract (Docstring):** Report the first alternative that worked, or that none of them did.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `trinary_logic_or`, `Scalar.const_true`, `trinary_logic_and`, `Scalar.const_false`, `Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `TryInOrder`

**Source:** [`cramph/src/cramph/composites.py:L690-L747`](../../../../../cramph/src/cramph/composites.py#L690-L747) | **Bases:** `ControlStructureNodeRunningItsChildrenInTurn` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 4 prod, 33 test

Tries a list of alternatives one after another, short-circuiting on the first
success.

The next alternative only starts once the previous one has ended without
succeeding. Its observation turns True as soon as an alternative succeeds and False
only once every one of them is over, so it stays unknown while any is still running.

Each alternative decides for itself when to give up, through its fail condition,
which is why this goal reduces to ordering. An alternative that cannot fail is rejected anywhere but last, since the
alternatives after it could never start.

> **Note:** corresponds to the RPL's TRY-IN-ORDER. (McDermott, Drew. A reactive plan language, 1991)

#### `TryInOrder._start_condition_after`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L706-L711`](../../../../../cramph/src/cramph/composites.py#L706-L711) (6 LOC)

```python
def _start_condition_after(self, *, previous: StatechartNode) -> Scalar
```

**Explanation:** The next alternative starts once the previous one ended without succeeding,
which short-circuits on the first success.

**Parameters:**
- `previous`: `StatechartNode` — The child that runs before the next one.

**Returns:** `Scalar` — The condition that starts the child after `previous`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ControlStructureNodeRunningItsChildrenInTurn._start_condition_after) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ControlStructureNodeRunningItsChildrenInTurn._start_condition_after`

#### `TryInOrder.check_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L713-L720`](../../../../../cramph/src/cramph/composites.py#L713-L720) (8 LOC)

```python
def check_children(self) -> None
```

**Explanation:** Rejects an alternative that cannot fail before the last one, since the
alternatives after it could never start.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._check_child_can_fail`, `super().check_children`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.composites.ControlStructureNode.check_children`, `cramph.node.CompositeNode.check_children`
- Polymorphic/dynamic production references: `cramph/src/cramph/compiler.py:226 (StatechartCompiler._compile_nodes)`

#### `TryInOrder.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L722-L747`](../../../../../cramph/src/cramph/composites.py#L722-L747) (26 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Returns `NodeArtifacts` whose trinary observation expression (`trinary_if_cases`) evaluates to `TRUE` when any alternative in `self.nodes` reaches `is_succeeded`, `FALSE` once all alternatives have reached `is_failed_or_interrupted`, and `UNKNOWN` otherwise. Pairs with `_start_condition_after` (which chains each alternative after `previous.is_failed_or_interrupted`) to implement short-circuiting sequential fallback.

**Contract (Docstring):** Report the alternative that worked, or that none of them did.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `trinary_logic_or`, `Scalar.const_true`, `trinary_logic_and`, `Scalar.const_false`, `Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `MonitoredCompositeNode`

**Source:** [`cramph/src/cramph/composites.py:L754-L808`](../../../../../cramph/src/cramph/composites.py#L754-L808) | **Bases:** `EndedByOwner`, `CompositeNode`, `ABC` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 4 prod, 7 test

Runs a monitored node next to the monitor observing it.

What it observes is what the monitored node has reached, so nothing here ever
concludes either: the goal holding it ends it once it observes True.

The two are siblings, which is what lets the monitor's observation drive the
monitored node's life cycle: a transition condition may only reference the owning
node or a sibling of it. Neither node is chained to the other, so the monitor
observes from the moment this goal starts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `monitor` | `StatechartNode` | *(required)* | The node whose observation controls the monitored node. |
| `monitored_node` | `StatechartNode \| None` | `None` | The node placed under the monitor's control. |

#### `MonitoredCompositeNode.expand`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L777-L783`](../../../../../cramph/src/cramph/composites.py#L777-L783) (7 LOC)

```python
def expand(self) -> None
```

**Explanation:** Add the monitor and the monitored node, and wire the monitor.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.wire_monitor`, `self._add_child_to_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`
- Overridden by: `cramph.composites.CancelledWhenTrue.expand`
- Intra-package callers: `cramph/src/cramph/composites.py:942 (CancelledWhenTrue.expand)`

#### `MonitoredCompositeNode.inherent_fail_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L786-L795`](../../../../../cramph/src/cramph/composites.py#L786-L795) (10 LOC)

```python
@property
def inherent_fail_condition(self) -> Scalar
```

**Explanation:** Fails as well once the monitored node ended without succeeding, because it can
no longer arrive, see
`cramph.node.StatechartNode.inherent_fail_condition`.

**Returns:** `Scalar` — The expression by which this node fails whatever is written as its `fail_condition`.

**Implementation Details:**
- Key calls: `logic_or`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_fail_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.inherent_fail_condition`

#### `MonitoredCompositeNode.wire_monitor`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L798-L801`](../../../../../cramph/src/cramph/composites.py#L798-L801) (4 LOC)

```python
@abstractmethod
def wire_monitor(self) -> None
```

**Explanation:** Connect the monitor's observation to the monitored node's life cycle.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.composites.PausedWhileTrue.wire_monitor`, `cramph.composites.PausedUntilTrue.wire_monitor`, `cramph.composites.StartedWhenTrue.wire_monitor`, `cramph.composites.StoppedWhenTrue.wire_monitor`
- Intra-package callers: `cramph/src/cramph/composites.py:783 (MonitoredCompositeNode.expand)`

#### `MonitoredCompositeNode.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L803-L808`](../../../../../cramph/src/cramph/composites.py#L803-L808) (6 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** The monitored node is read through its last observation, which outlasts it,
because a node that ended observes nothing any more.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
- Overridden by: `cramph.composites.StoppedWhenTrue.build_artifacts`
- Test references: `test/cramph_test/test_statechart/test_monitor_templates.py:84 (observation_for)`

### Class `PausedWhileTrue`

**Source:** [`cramph/src/cramph/composites.py:L812-L822`](../../../../../cramph/src/cramph/composites.py#L812-L822) | **Bases:** `MonitoredCompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 20 test

Holds the monitored node for as long as the monitor observes True, and lets it
continue once the monitor turns False again.

#### `PausedWhileTrue.wire_monitor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L818-L822`](../../../../../cramph/src/cramph/composites.py#L818-L822) (5 LOC)

```python
def wire_monitor(self) -> None
```

**Explanation (Inherited from `cramph.composites.MonitoredCompositeNode.wire_monitor`):** Connect the monitor's observation to the monitored node's life cycle.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logic_or`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.MonitoredCompositeNode.wire_monitor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.MonitoredCompositeNode.wire_monitor`

### Class `PausedUntilTrue`

**Source:** [`cramph/src/cramph/composites.py:L826-L839`](../../../../../cramph/src/cramph/composites.py#L826-L839) | **Bases:** `MonitoredCompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 5 prod, 20 test

Holds the monitored node until the monitor observes True, and lets it continue from
then on.

A monitor that has not observed anything yet has not turned True either, so it holds
the monitored node as well.

#### `PausedUntilTrue.wire_monitor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L835-L839`](../../../../../cramph/src/cramph/composites.py#L835-L839) (5 LOC)

```python
def wire_monitor(self) -> None
```

**Explanation (Inherited from `cramph.composites.MonitoredCompositeNode.wire_monitor`):** Connect the monitor's observation to the monitored node's life cycle.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logic_or`, `logic_not`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.MonitoredCompositeNode.wire_monitor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.MonitoredCompositeNode.wire_monitor`

### Class `StartedWhenTrue`

**Source:** [`cramph/src/cramph/composites.py:L843-L857`](../../../../../cramph/src/cramph/composites.py#L843-L857) | **Bases:** `MonitoredCompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 3 prod, 10 test

Starts the monitored node only once the monitor observes True, and lets it run from
then on, whatever the monitor observes afterwards.

Unlike `PausedUntilTrue`, which starts the monitored node paused, nothing the
monitored node does when it starts happens before, such as putting collision rules
in force.

#### `StartedWhenTrue.wire_monitor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L853-L857`](../../../../../cramph/src/cramph/composites.py#L853-L857) (5 LOC)

```python
def wire_monitor(self) -> None
```

**Explanation (Inherited from `cramph.composites.MonitoredCompositeNode.wire_monitor`):** Connect the monitor's observation to the monitored node's life cycle.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logic_and`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.MonitoredCompositeNode.wire_monitor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.MonitoredCompositeNode.wire_monitor`

### Class `StoppedWhenTrue`

**Source:** [`cramph/src/cramph/composites.py:L861-L918`](../../../../../cramph/src/cramph/composites.py#L861-L918) | **Bases:** `MonitoredCompositeNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 1 prod, 20 test

Interrupts the monitored node as soon as the monitor observes True.

It observes True while the monitored node observes True or once it succeeded, False
once the monitor stopped it, whatever it observed, and Unknown otherwise. Stopping
the monitored node interrupts it, so this goal fails the way every monitored
composite node does once its monitored node ended without succeeding.

The monitor is read through its last observation, which outlasts a monitor that ends
itself on firing, unlike the pausing goals, which need the reading it takes right
now.

#### `StoppedWhenTrue.wire_monitor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L875-L879`](../../../../../cramph/src/cramph/composites.py#L875-L879) (5 LOC)

```python
def wire_monitor(self) -> None
```

**Explanation (Inherited from `cramph.composites.MonitoredCompositeNode.wire_monitor`):** Connect the monitor's observation to the monitored node's life cycle.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logic_or`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.MonitoredCompositeNode.wire_monitor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.MonitoredCompositeNode.wire_monitor`

#### `StoppedWhenTrue.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L881-L901`](../../../../../cramph/src/cramph/composites.py#L881-L901) (21 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** The monitored node's observation counts only while it has not ended; after that,
only its success does.

A node that ended keeps the observation it ended on until the next tick, so a
node the monitor stopped is told apart from one that succeeded by its life cycle
rather than by that observation.

**Returns:** `NodeArtifacts` — Returns `NodeArtifacts(observation=trinary_if_cases([(self._monitored_node_observing_true_or_succeeded, Scalar.const_true()), (self.monitor.last_observed_true, Scalar.const_false())], Scala`.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `Scalar.const_true`, `Scalar.const_false`, `Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.MonitoredCompositeNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `StoppedWhenTrue._monitored_node_observing_true_or_succeeded`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L904-L918`](../../../../../cramph/src/cramph/composites.py#L904-L918) (15 LOC)

```python
@property
def _monitored_node_observing_true_or_succeeded(self) -> Scalar
```

**Explanation:** Read-only property returning `trinary_logic_or(observing_true_while_running, self.monitored_node.is_succeeded)`.

**Returns:** `Scalar` — True while the monitored node has not ended and observes True, and once it succeeded; false otherwise.

**Implementation Details:**
- Key calls: `trinary_logic_or`, `trinary_logic_and`, `trinary_logic_not`, `LifeCyclePredicate.IS_TERMINATED.expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:894 (StoppedWhenTrue.build_artifacts)`

### Class `CancelledWhenTrue`

**Source:** [`cramph/src/cramph/composites.py:L922-L947`](../../../../../cramph/src/cramph/composites.py#L922-L947) | **Bases:** `StoppedWhenTrue` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 0 prod, 15 test

Interrupts the monitored node as soon as the monitor observes True, and ends the
statechart with it.

Nothing in a plan waits for a node that failed, so a monitor that gives up on its
subtree has to end the statechart rather than leave the rest of the plan waiting for
a subtree that will never succeed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exception` | `DataclassException` | *(required)* | The failure reported once the monitor ends the statechart. |

#### `CancelledWhenTrue.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L937-L947`](../../../../../cramph/src/cramph/composites.py#L937-L947) (11 LOC)

```python
def expand(self) -> None
```

**Explanation:** Add the monitor and the monitored node, and the node that ends the statechart
once the monitor observes True.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._add_child_to_statechart`, `CancelStatechart`, `super().expand`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.MonitoredCompositeNode.expand, cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.MonitoredCompositeNode.expand`, `cramph.node.CompositeNode.expand`

### Class `ChildChooser`

**Source:** [`cramph/src/cramph/composites.py:L959-L1022`](../../../../../cramph/src/cramph/composites.py#L959-L1022) | **Bases:** `Generic[GenericChoosingNode]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 24 test

Decides which child the nodes of `node_type` run next.

#### `ChildChooser.node_type`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L965-L970`](../../../../../cramph/src/cramph/composites.py#L965-L970) (6 LOC)

```python
@classproperty
def node_type(cls) -> type[GenericChoosingNode]
```

**Explanation:** Class-level property returning `cls.get_type_of_generic_parameter(parameter=GenericChoosingNode)`.

**Returns:** `type[GenericChoosingNode]` — The kind of `CompositeNodeChoosingItsChild` this chooser chooses the children of.

**Implementation Details:**
- Key calls: `cls.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 8)
- Polymorphic/dynamic production references: `cramph/src/cramph/composites.py:1052 (ChildChooserAccess.chooser_for)`, `cramph/src/cramph/composites.py:1050 (ChildChooserAccess.chooser_for)`, `cramph/src/cramph/exceptions.py:755 (NoChildChooserForNodeError.error_message)`
- Test references: `test/coraplex_test/test_plan/test_node_json_round_trips.py:562 (case)`, `test/cramph_test/test_statechart/test_node_json_round_trips.py:237 (case)`, `test/giskardpy_test/test_motion_statechart/test_node_json_round_trips.py:897 (case)`, `test/giskardpy_test/test_ros2_stuff/test_franka_gripper_tasks.py:256 (case)`, `test/giskardpy_test/test_ros2_stuff/test_node_json_round_trips.py:149 (case)` (+3 more)

#### `ChildChooser.has_choice_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L972-L978`](../../../../../cramph/src/cramph/composites.py#L972-L978) (7 LOC)

```python
def has_choice_for(self, *, node: GenericChoosingNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GenericChoosingNode` — The node asking for its next child.

**Returns:** `bool` — Whether `choose_child` can answer `node` now; if not, `node` asks again on the next tick.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `giskardpy.middleware.ros2.child_choices.ChildSentByClient.has_choice_for`
- Intra-package callers: `cramph/src/cramph/composites.py:1239 (CompositeNodeChoosingItsChild.choose_child_with)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:510 (test_a_choice_made_later_waits_for_the_one_made_before_it)`

#### `ChildChooser.choose_child`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L981-L985`](../../../../../cramph/src/cramph/composites.py#L981-L985) (5 LOC)

```python
@abstractmethod
def choose_child(self, *, node: GenericChoosingNode) -> StatechartNode | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `GenericChoosingNode` — The node asking for its next child.

**Returns:** `StatechartNode | None` — The child `node` runs next, or None if no child is left.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Overridden by: `coraplex.plans.underspecified.CandidateHandOver.choose_child`, `coraplex.plans.underspecified.UnderspecifiedChildChooser.choose_child`, `giskardpy.middleware.ros2.child_choices.ChildSentByClient.choose_child`
- Intra-package callers: `cramph/src/cramph/composites.py:1241 (CompositeNodeChoosingItsChild.choose_child_with)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:121 (ChooserGivingUpOnItsFirstChild.choose_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:197 (ChooserGivingAParallelOfBranchesThatChose.choose_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:916 (ChooserGroundingTheBranchesTogether.choose_child)`

#### `ChildChooser.prepare_chosen_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L987-L1000`](../../../../../cramph/src/cramph/composites.py#L987-L1000) (14 LOC)

```python
def prepare_chosen_child(self, *, node: GenericChoosingNode, child: StatechartNode) -> None
```

**Explanation:** Finishes a chosen child once it joined the statechart and expanded, before its
failure monitors are asked for.

**Parameters:**
- `node`: `GenericChoosingNode` — The node that chose `child`.
- `child`: `StatechartNode` — The child just chosen.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.underspecified.PlanChildChooser.prepare_chosen_child`, `coraplex.plans.underspecified.CandidateHandOver.prepare_chosen_child`
- Intra-package callers: `cramph/src/cramph/composites.py:1246 (CompositeNodeChoosingItsChild.choose_child_with)`

#### `ChildChooser.failure_monitors_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1002-L1015`](../../../../../cramph/src/cramph/composites.py#L1002-L1015) (14 LOC)

```python
def failure_monitors_for(self, *, node: GenericChoosingNode, child: StatechartNode) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `GenericChoosingNode` — The node that chose `child`.
- `child`: `StatechartNode` — The child just chosen and prepared, see `prepare_chosen_child`.

**Returns:** `list[StatechartNode]` — The nodes whose observing True gives up on `child`, any one of which is enough. None unless overridden, so `child` runs until it ends on its own.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.underspecified.PlanChildChooser.failure_monitors_for`
- Intra-package callers: `cramph/src/cramph/composites.py:1249 (CompositeNodeChoosingItsChild.choose_child_with)`

#### `ChildChooser.cleanup`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1017-L1022`](../../../../../cramph/src/cramph/composites.py#L1017-L1022) (6 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Releases what the chooser acquired to choose children, once the statechart
stopped running.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `coraplex.plans.underspecified.UnderspecifiedChildChooser.cleanup`, `giskardpy.middleware.ros2.child_choices.ChildSentByClient.cleanup`
- Polymorphic/dynamic production references: `cramph/src/cramph/composites.py:1063 (ChildChooserAccess.cleanup)`

### Class `ChildChooserAccess`

**Source:** [`cramph/src/cramph/composites.py:L1026-L1063`](../../../../../cramph/src/cramph/composites.py#L1026-L1063) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 47 test

Gives every `CompositeNodeChoosingItsChild` of a statechart the chooser of
its kind of node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `choosers` | `list[ChildChooser]` | *(required)* | The choosers of the statechart, each asked by the nodes of its `ChildChooser.node_type`. |

#### `ChildChooserAccess.chooser_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1038-L1059`](../../../../../cramph/src/cramph/composites.py#L1038-L1059) (22 LOC)

```python
def chooser_for(self, *, node: CompositeNodeChoosingItsChild) -> ChildChooser
```

**Explanation:** Selects the most specific `ChildChooser` registered in `self.choosers` matching `isinstance(node, chooser.node_type)` by ranking candidates with `mro_depth(chooser.node_type)` via `sole_maximum`. Raises `NoChildChooserForNodeError` if no chooser matches or `SeveralChildChoosersForNodeError` if multiple equally specific choosers collide; called by `CompositeNodeChoosingItsChild.choose_child` and `giskardpy`/`coraplex` child-choice bridges.

**Parameters:**
- `node`: `CompositeNodeChoosingItsChild` — The node asking for its next child.

**Returns:** `ChildChooser` — The chooser whose node type is the most specific one `node` is of.

**Implementation Details:**
- Key calls: `NoChildChooserForNodeError`, `sole_maximum`, `isinstance`, `mro_depth`, `SeveralChildChoosersForNodeError`
- Raises: `NoChildChooserForNodeError` (If `node` is of the node type of no chooser.); `SeveralChildChoosersForNodeError` (If several choosers are equally specific for `node`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:431 (ChildChoiceClient._choose)`

#### `ChildChooserAccess.cleanup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1061-L1063`](../../../../../cramph/src/cramph/composites.py#L1061-L1063) (3 LOC)

```python
def cleanup(self) -> None
```

**Explanation (Inherited from `cramph.context.ContextExtension.cleanup`):** Releases what the extension acquired while the statechart was running.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `chooser.cleanup`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.context.ContextExtension.cleanup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.context.ContextExtension.cleanup`

### Class `CompositeNodeChoosingItsChild`

**Source:** [`cramph/src/cramph/composites.py:L1067-L1343`](../../../../../cramph/src/cramph/composites.py#L1067-L1343) | **Bases:** `SucceedsOnObservingTrue`, `CompositeNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 35 prod, 50 test

Runs a child that is only chosen once this node runs, against the world as the nodes
before it left it.

It asks the `ChildChooser` of its context when it starts, and again whenever
its latest child ended without succeeding. It succeeds with the first child that
succeeds, and fails once the chooser has no child left.

The chooser may hand a child failure monitors, which this node runs beside the child
and which fail the child once one of them observes True, so a child that would never
end on its own is given up on and the next one chosen. A child that reaches its goal
on the tick a monitor fires succeeds all the same.

A reset puts it back to choosing: the children it chose before never run again, and
it asks the chooser anew once it starts again.

> **Note:** A chosen child joins the statechart after it compiled, which compiles it
    again, see `cramph.statechart.Statechart.modify`. So does a reset of a
    node that had chosen a child or had none left.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `accepts_children_after_compile` | `bool` | `field(init=False, default=True)` |  |
| `_out_of_children` | `bool` | `field(default=False, init=False, repr=False)` | Whether the chooser said that no child is left. |
| `_children_of_earlier_runs` | `int` | `field(default=0, init=False, repr=False)` | How many of `nodes` were added before the latest reset. |
| `_chosen_children` | `list[StatechartNode]` | `field(default_factory=list, init=False, repr=False)` | The children the chooser chose, in the order it chose them, without their failure monitors. |
| `_chosen_before_latest_reset` | `int` | `field(default=0, init=False, repr=False)` | How many of `chosen_children` were chosen before the latest reset. |

#### `CompositeNodeChoosingItsChild.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1115-L1116`](../../../../../cramph/src/cramph/composites.py#L1115-L1116) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (ChildChooserAccess,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `CompositeNodeChoosingItsChild.ran_out_of_children`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1119-L1124`](../../../../../cramph/src/cramph/composites.py#L1119-L1124) (6 LOC)

```python
@property
def ran_out_of_children(self) -> bool
```

**Explanation:** Returns the internal `_out_of_children` boolean indicating whether the `ChildChooser` reported no remaining child (`give_up()`) since the node's most recent reset. Checked by `coraplex` plan executors to diagnose candidate shortages.

**Returns:** `bool` — Whether the chooser said that no child is left, since the latest reset.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/executors.py:419 (PlanExecutor._candidate_shortage)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:428 (ChildChoiceClient._choose)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:446 (ChildChoiceClient._choose)`
- Test references: `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:873 (test_a_node_that_ran_out_of_children_chooses_again_after_a_reset)`

#### `CompositeNodeChoosingItsChild.inherent_fail_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1127-L1134`](../../../../../cramph/src/cramph/composites.py#L1127-L1134) (8 LOC)

```python
@property
def inherent_fail_condition(self) -> Scalar
```

**Explanation:** Fails as well once the chooser has no child left, see
`cramph.node.StatechartNode.inherent_fail_condition`.

**Returns:** `Scalar` — The expression by which this node fails whatever is written as its `fail_condition`.

**Implementation Details:**
- Key calls: `super`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_fail_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.inherent_fail_condition`

#### `CompositeNodeChoosingItsChild.can_fail_on_its_own`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1137-L1143`](../../../../../cramph/src/cramph/composites.py#L1137-L1143) (7 LOC)

```python
@property
def can_fail_on_its_own(self) -> bool
```

**Explanation:** Always, because the chooser may run out of children at any choice, which no
condition says before it happens, see
`cramph.node.StatechartNode.can_fail_on_its_own`.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.can_fail_on_its_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.can_fail_on_its_own`

#### `CompositeNodeChoosingItsChild.chosen_children`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1146-L1151`](../../../../../cramph/src/cramph/composites.py#L1146-L1151) (6 LOC)

```python
@property
def chosen_children(self) -> list[StatechartNode]
```

**Explanation:** Read-only property returning `list(self._chosen_children)`.

**Returns:** `list[StatechartNode]` — The children the chooser chose, in the order it chose them, without their failure monitors.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 21)
- Intra-package callers: `cramph/src/cramph/composites.py:1482 (StatementNode.grounded_nodes)`, `cramph/src/cramph/statechart_changes.py:563 (PendingChosenChildrenChange.named_nodes)`, `cramph/src/cramph/statechart_changes.py:566 (PendingChosenChildrenChange.create_change)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:605 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:442 (test_isolation_rejected_candidate_never_touches_real_world)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1346 (test_statements_side_by_side_are_grounded_together)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1375 (test_nodes_beside_statements_are_part_of_their_trial)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1405 (test_a_candidate_grounding_a_statement_of_its_own_is_tried_beside_the_others)` (+16 more)

#### `CompositeNodeChoosingItsChild.latest_child`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1154-L1161`](../../../../../cramph/src/cramph/composites.py#L1154-L1161) (8 LOC)

```python
@property
def latest_child(self) -> StatechartNode | None
```

**Explanation:** Returns the most recently chosen child from `_chosen_children` since the latest reset, or `None` if `len(self._chosen_children) == self._chosen_before_latest_reset` (no child has been chosen in the current run). Used by `build_artifacts`, `is_waiting_for_a_child`, and cross-package plan/ROS bridges.

**Returns:** `StatechartNode | None` — The child chosen last since the latest reset, or None before the first such choice.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 6, tests: 8)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:363 (SubtreeRebuild._rebuild_running_child)`
- Intra-package callers: `cramph/src/cramph/composites.py:1216 (CompositeNodeChoosingItsChild.is_waiting_for_a_child)`, `cramph/src/cramph/composites.py:1338 (CompositeNodeChoosingItsChild.build_artifacts)`
- Test references: `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:542 (ChooserAnsweringOnceAnotherNodeChose.has_choice_for)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:605 (test_a_choice_another_choice_enables_is_taken_on_the_same_tick)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:604 (test_a_choice_another_choice_enables_is_taken_on_the_same_tick)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:784 (test_the_failure_monitors_of_a_child_are_not_among_the_chosen_children)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:843 (test_branches_that_chose_before_they_were_sent_start_together_unasked)` (+3 more)

#### `CompositeNodeChoosingItsChild.failure_monitors_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1163-L1172`](../../../../../cramph/src/cramph/composites.py#L1163-L1172) (10 LOC)

```python
def failure_monitors_of(self, *, child: StatechartNode) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child`: `StatechartNode` — One of `chosen_children`.

**Returns:** `list[StatechartNode]` — The failure monitors the chooser handed `child`, which follow it among `nodes` up to the next chosen child.

**Implementation Details:**
- Key calls: `list`, `takewhile`, `self.nodes.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/composites.py:1191 (CompositeNodeChoosingItsChild.failure_reasons_of)`
- Test references: `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:397 (test_a_drive_chosen_while_running_is_watched_for_stalling_as_it_is_driven)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:783 (test_the_failure_monitors_of_a_child_are_not_among_the_chosen_children)`

#### `CompositeNodeChoosingItsChild.failure_reasons_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1174-L1193`](../../../../../cramph/src/cramph/composites.py#L1174-L1193) (20 LOC)

```python
def failure_reasons_of(self, *, child: StatechartNode) -> list[StatechartNode]
```

**Explanation:** Which failure monitors gave up on `child`, which is what turns its failure into
a reason.

They are read through their last observation, because a monitor ends with its
child and a node that ended observes nothing any more.

**Parameters:**
- `child`: `StatechartNode` — One of `chosen_children`.

**Returns:** `list[StatechartNode]` — The failure monitors of `child` that fired, in the order the chooser handed them, and nothing at all unless `child` failed. Empty as well for a child that failed on its own, which no monitor is the reason for.

**Implementation Details:**
- Key calls: `self.failure_monitors_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `cramph/src/cramph/composites.py:1204 (CompositeNodeChoosingItsChild.failure_reasons)`
- Test references: `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:800 (test_the_failure_reasons_are_the_monitors_that_gave_up_on_a_child)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:801 (test_the_failure_reasons_are_the_monitors_that_gave_up_on_a_child)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:818 (test_a_child_failing_on_its_own_has_no_failure_reasons)`

#### `CompositeNodeChoosingItsChild.failure_reasons`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1196-L1205`](../../../../../cramph/src/cramph/composites.py#L1196-L1205) (10 LOC)

```python
@property
def failure_reasons(self) -> list[StatechartNode]
```

**Explanation:** Aggregates all failure monitor nodes that fired (`last_observation_state == TRUE`) across every failed child in `self._chosen_children`, in child-then-monitor order via `failure_reasons_of`. Allows downstream failure diagnosis in `coraplex` to inspect why earlier candidate attempts were aborted.

**Returns:** `list[StatechartNode]` — The failure monitors that gave up on any of `chosen_children`, child by child, see `failure_reasons_of`.

**Implementation Details:**
- Key calls: `self.failure_reasons_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:353 (_q_why_did_you_fail)`
- Test references: `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:747 (test_a_child_reaching_its_goal_succeeds_although_a_monitor_fires_on_that_tick)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:802 (test_the_failure_reasons_are_the_monitors_that_gave_up_on_a_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:571 (test_the_running_side_gives_up_on_a_child_the_client_handed_failure_monitors)`

#### `CompositeNodeChoosingItsChild.is_waiting_for_a_child`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1208-L1220`](../../../../../cramph/src/cramph/composites.py#L1208-L1220) (13 LOC)

```python
@property
def is_waiting_for_a_child(self) -> bool
```

**Explanation:** Returns `True` when this node is currently `RUNNING`, has not run out of children (`not self._out_of_children`), and either has no `latest_child` yet or its `latest_child` has ended in `FAILED` or `INTERRUPTED`. Polled by `Statechart.tick` and external choice drivers to detect when a `ChildChooser` must be consulted.

**Returns:** `bool` — Whether this node runs without a child that could still succeed.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:910 (Statechart._let_waiting_nodes_choose_their_child)`, `cramph/src/cramph/statechart.py:934 (Statechart._choose_children_of)`, `cramph/src/cramph/statechart.py:931 (Statechart._choose_children_of)`, `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:148 (ActionFeedbackPublisher._nodes_waiting_for_a_child)`

#### `CompositeNodeChoosingItsChild.choose_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1222-L1230`](../../../../../cramph/src/cramph/composites.py#L1222-L1230) (9 LOC)

```python
def choose_child(self) -> None
```

**Explanation:** Ask the chooser of `context` for the next child and follow its answer.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.choose_child_with`, `self.context.require_extension(extension_type=ChildChooserAccess).chooser_for`, `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart.py:932 (Statechart._choose_children_of)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:121 (ChooserGivingUpOnItsFirstChild.choose_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:197 (ChooserGivingAParallelOfBranchesThatChose.choose_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:916 (ChooserGroundingTheBranchesTogether.choose_child)`

#### `CompositeNodeChoosingItsChild.choose_child_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1232-L1251`](../../../../../cramph/src/cramph/composites.py#L1232-L1251) (20 LOC)

```python
def choose_child_with(self, *, chooser: ChildChooser) -> bool
```

**Explanation:** Queries `chooser.has_choice_for(node=self)` and returns `False` immediately if no decision is ready yet (deferring to a later tick). Otherwise obtains `child = chooser.choose_child(node=self)`, either calling `give_up()` if `child is None` or adopting the child (`adopt_chosen_child`), preparing it (`chooser.prepare_chosen_child`), and wiring its sibling failure monitors (`give_up_on_child_when`), returning `True`.

**Contract (Docstring):** Run the child `chooser` chooses next, or fail if it has no child left.

**Parameters:**
- `chooser`: `ChildChooser` — The chooser to ask.

**Returns:** `bool` — Whether `chooser` answered, rather than having no choice yet.

**Implementation Details:**
- Key calls: `self.give_up_on_child_when`, `chooser.failure_monitors_for`, `chooser.prepare_chosen_child`, `self.adopt_chosen_child`, `self.give_up`, `chooser.choose_child`, `chooser.has_choice_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:430 (ChildChoiceClient._choose)`
- Intra-package callers: `cramph/src/cramph/composites.py:1226 (CompositeNodeChoosingItsChild.choose_child)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1296 (test_a_statement_that_chose_is_grounded_alone_until_its_parallel_is_reset)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1083 (test_the_opening_joins_the_sequence_a_grounded_pick_up_is_a_child_of)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:522 (ChooserHandingTheOthersTheirChildren.choose_child)`, `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:889 (test_a_chosen_child_is_still_chosen_after_a_json_round_trip)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:218 (ChooserGivingAParallelOfBranchesThatChose.prepare_chosen_child)` (+1 more)

#### `CompositeNodeChoosingItsChild.adopt_chosen_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1253-L1263`](../../../../../cramph/src/cramph/composites.py#L1253-L1263) (11 LOC)

```python
def adopt_chosen_child(self, *, child: StatechartNode) -> None
```

**Explanation:** Run `child` next, succeeding once it succeeds.

**Parameters:**
- `child`: `StatechartNode` — The child the chooser chose.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.success_condition`
- Key calls: `self.statechart.request_rebuild`, `logic_or`, `self._structure_change_recorder._record_changed_chosen_children`, `self._chosen_children.append`, `self._add_child_to_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/composites.py:1245 (CompositeNodeChoosingItsChild.choose_child_with)`
- Test references: `test/cramph_test/test_statechart/test_nodes_ticked_by_other_frameworks.py:112 (statechart_with_a_perception_node_that_chose_its_child)`

#### `CompositeNodeChoosingItsChild.restore_chosen_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1265-L1273`](../../../../../cramph/src/cramph/composites.py#L1265-L1273) (9 LOC)

```python
def restore_chosen_children(self, *, children: list[StatechartNode]) -> None
```

**Explanation:** Take `children` as the children this node chose, as written by the statechart it
was sent from, whose conditions already wire them.

**Parameters:**
- `children`: `list[StatechartNode]` — Children of this node, in the order they were chosen.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._chosen_children`
- Key calls: `self._structure_change_recorder._record_changed_chosen_children`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/statechart_changes.py:405 (ChosenChildrenChange.apply)`

#### `CompositeNodeChoosingItsChild._record_structure`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1275-L1280`](../../../../../cramph/src/cramph/composites.py#L1275-L1280) (6 LOC)

```python
def _record_structure(self, *, recorder: StructureChangeRecorder) -> None
```

**Explanation:** Also records the chosen children, see `CompositeNode._record_structure`.

**Parameters:**
- `recorder`: `StructureChangeRecorder`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `recorder._record_changed_chosen_children`, `super()._record_structure`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode._record_structure) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode._record_structure`, `cramph.node.CompositeNode._record_structure`

#### `CompositeNodeChoosingItsChild.give_up_on_child_when`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1282-L1303`](../../../../../cramph/src/cramph/composites.py#L1282-L1303) (22 LOC)

```python
def give_up_on_child_when(self, *, child: StatechartNode, failure_monitors: list[StatechartNode]) -> None
```

**Explanation:** Run `failure_monitors` beside `child`, failing it once one of them observes True
and ending them once it ended.

A monitor is read through its last observation, so one that ends itself on
firing still gives up on the child.

**Parameters:**
- `child`: `StatechartNode` — The child just chosen.
- `failure_monitors`: `list[StatechartNode]` — The monitors that give up on `child`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logic_or`, `self._add_children_to_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:1247 (CompositeNodeChoosingItsChild.choose_child_with)`

#### `CompositeNodeChoosingItsChild.give_up`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1305-L1310`](../../../../../cramph/src/cramph/composites.py#L1305-L1310) (6 LOC)

```python
def give_up(self) -> None
```

**Explanation:** Fail, because no child is left to run.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._out_of_children`
- Key calls: `self.statechart.request_rebuild`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:1243 (CompositeNodeChoosingItsChild.choose_child_with)`

#### `CompositeNodeChoosingItsChild.on_reset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1312-L1331`](../../../../../cramph/src/cramph/composites.py#L1312-L1331) (20 LOC)

```python
def on_reset(self) -> None
```

**Explanation:** Go back to choosing: the children chosen so far never start again, and a node
that had no child left may be given one again.

> **Warning:** Unlike `cramph.node.StatechartNode.on_reset` this compiles
    the statechart again, unless nothing was chosen since the latest reset,
    which waits until every `cramph.compiler.RecompileCallback` is at
    rest, see `cramph.compiler.StatechartCompiler.compile`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._children_of_earlier_runs`, `self._chosen_before_latest_reset`, `self._out_of_children`
- Key calls: `self.statechart.modify`, `Scalar.const_false`, `len`, `self.statechart.request_rebuild`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_reset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_reset`

#### `CompositeNodeChoosingItsChild.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1333-L1343`](../../../../../cramph/src/cramph/composites.py#L1333-L1343) (11 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Report what the latest child observed last, which outlasts it, because a node
that ended observes nothing any more.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `Scalar`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `StatementNode`

**Source:** [`cramph/src/cramph/composites.py:L1350-L1494`](../../../../../cramph/src/cramph/composites.py#L1350-L1494) | **Bases:** `CompositeNodeChoosingItsChild` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 50 test

Runs a node described by an underspecified `a(...)` / `an(...)` statement.

The statement is grounded only when this node starts, against the world the nodes
before it left behind; the chooser of the context decides which of its candidates
run. A control structure node handed a statement takes such a node as its child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statement` | `Match` | `field(metadata=JSONMetadata(serialize=False).as_dict())` | The underspecified statement the children are grounded from.  Not serialized: a process ticking the statechart elsewhere receives the chosen children rather than grounding them itself. |
| `candidate_limit` | `int \| None` | `field(default=None, init=False, repr=False)` | How many candidates the current run through the statement yields at most, None before the first run. |
| `_candidates` | `Generator[Any, None, None] \| None` | `field(default=None, init=False, repr=False)` | The candidates of the statement, open from the first pull until they are exhausted or released by `stop_grounding`. |
| `_candidates_pulled` | `int` | `field(default=0, init=False, repr=False)` | How many candidates the current run through the statement has yielded. |

#### `StatementNode.reached_candidate_limit`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1387-L1395`](../../../../../cramph/src/cramph/composites.py#L1387-L1395) (9 LOC)

```python
@property
def reached_candidate_limit(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the last run through the statement stopped because it yielded `candidate_limit` candidates, which a statement that never ran through its statement did not.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `cramph/src/cramph/composites.py:1416 (StatementNode.next_candidate)`
- Test references: `test/cramph_test/test_statechart/test_statement_node.py:182 (test_a_statement_yields_no_more_candidates_than_the_default_limit)`, `test/cramph_test/test_statechart/test_statement_node.py:203 (test_a_statement_that_ran_out_of_candidates_did_not_reach_its_limit)`, `test/cramph_test/test_statechart/test_statement_node.py:212 (test_a_statement_that_never_grounded_did_not_reach_its_limit)`, `test/cramph_test/test_statechart/test_statements_grounded_together.py:122 (test_a_statement_going_on_counts_only_its_own_candidate_towards_its_limit)`

#### `StatementNode.next_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1397-L1424`](../../../../../cramph/src/cramph/composites.py#L1397-L1424) (28 LOC)

```python
def next_candidate(self, *, query_backend: QueryBackend, default_candidate_limit: int) -> Any | None
```

**Explanation:** Lazily initializes candidate grounding by evaluating `self.statement` against `query_backend` (respecting `self.statement._limit_` or falling back to `default_candidate_limit`), then pulls and returns the next candidate while incrementing `_candidates_pulled`. When `reached_candidate_limit` is hit, calls `stop_grounding()` and returns `None`; when the generator exhausts naturally, clears `_candidates` and returns `None`. Used by `coraplex` underspecified-plan choosers and `StatementsGroundedTogether`.

**Contract (Docstring):** Grounds the statement into its next candidate, against the world as it is now.

The statement is left suspended in between, so the next call resumes where this
one stopped.

**Parameters:**
- `query_backend`: `QueryBackend` — The backend answering the statement.
- `default_candidate_limit`: `int` — How many candidates a run through a statement without a limit of its own yields.

**Returns:** `Any | None` — The next candidate, or None once the statement is exhausted or `candidate_limit` candidates were yielded.

**Implementation Details:**
- Mutates state: `self._candidates`, `self._candidates_pulled`, `self.candidate_limit`
- Key calls: `next`, `self.stop_grounding`, `query_backend.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 12)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:702 (UnderspecifiedChildChooser._candidate_alone)`, `coraplex/src/coraplex/plans/underspecified.py:714 (UnderspecifiedChildChooser._candidate_alone)`
- Test references: `test/cramph_test/test_statechart/test_statement_node.py:42 (ChooserRunningEveryCandidate.choose_child)`, `test/cramph_test/test_statechart/test_statement_node.py:178 (test_a_statement_yields_no_more_candidates_than_the_default_limit)`, `test/cramph_test/test_statechart/test_statement_node.py:181 (test_a_statement_yields_no_more_candidates_than_the_default_limit)`, `test/cramph_test/test_statechart/test_statement_node.py:189 (test_the_limit_of_a_statement_outranks_the_default_limit)`, `test/cramph_test/test_statechart/test_statement_node.py:200 (test_a_statement_that_ran_out_of_candidates_did_not_reach_its_limit)` (+7 more)

#### `StatementNode.go_on_after`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1426-L1437`](../../../../../cramph/src/cramph/composites.py#L1426-L1437) (12 LOC)

```python
def go_on_after(self, *, read: list[Any], taken: Any) -> None
```

**Explanation:** Lets the next candidates be the others of `read`, in their order, then those
beyond them, as if only `taken` had been yielded so far.

**Parameters:**
- `read`: `list[Any]` — Candidates the statement yielded last, in their order, `taken` among them.
- `taken`: `Any` — The candidate of `read` this node runs.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._candidates`, `self._candidates_pulled`
- Key calls: `self._chained`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/composites.py:1561 (StatementsGroundedTogether.take)`

#### `StatementNode._chained`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1440-L1451`](../../../../../cramph/src/cramph/composites.py#L1440-L1451) (12 LOC)

```python
@staticmethod
def _chained(*, first: list[Any], rest: Generator[Any, None, None] | None) -> Generator[Any, None, None]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first`: `list[Any]` — The candidates yielded first.
- `rest`: `Generator[Any, None, None] | None` — The candidates yielded after `first`, none if None.

**Returns:** `Generator[Any, None, None]` — `first`, then `rest`, as a generator, which `stop_grounding` closes, `rest` with it.

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/composites.py:1437 (StatementNode.go_on_after)`

#### `StatementNode.stop_grounding`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1453-L1465`](../../../../../cramph/src/cramph/composites.py#L1453-L1465) (13 LOC)

```python
def stop_grounding(self) -> None
```

**Explanation:** Closes the suspended `_candidates` generator (if open) and resets `_candidates` to `None` so resources held in the generator frame are released immediately. Called automatically upon reaching `candidate_limit`, on node `cleanup()`, and by `coraplex` choosers when a statement is finished or rebuilt.

**Contract (Docstring):** Releases the candidates of the statement once no further child will be asked
for.

A suspended generator keeps every value its frame holds alive, so closing it
frees whatever the statement only holds to ground candidates with. The next
`next_candidate` grounds the statement anew.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._candidates`
- Key calls: `self._candidates.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 2, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:718 (UnderspecifiedChildChooser._candidate_alone)`
- Intra-package callers: `cramph/src/cramph/composites.py:1417 (StatementNode.next_candidate)`, `cramph/src/cramph/composites.py:1468 (StatementNode.cleanup)`
- Test references: `test/cramph_test/test_statechart/test_statement_node.py:220 (test_grounding_again_after_stopping_starts_from_the_first_candidate)`

#### `StatementNode.cleanup`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/composites.py:L1467-L1468`](../../../../../cramph/src/cramph/composites.py#L1467-L1468) (2 LOC)

```python
def cleanup(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.cleanup`):** Triggered after an EndStatechart or CancelStatechart was triggered.
Place code here to clean up after execution.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.stop_grounding`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.node.StatechartNode.cleanup`
- Polymorphic/dynamic production references: `cramph/src/cramph/composites.py:1063 (ChildChooserAccess.cleanup)`

#### `StatementNode.grounded_nodes`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1471-L1483`](../../../../../cramph/src/cramph/composites.py#L1471-L1483) (13 LOC)

```python
@property
def grounded_nodes(self) -> list[StatechartNode]
```

**Explanation:** Searches each adopted child in `self.chosen_children` (scanning `[child, *child.descendants]`) for the first node that is an instance of `self.statement._type_` and returns those grounded nodes in choice order. Allows callers to retrieve the underlying action or goal node even when the chooser wrapped it inside auxiliary monitor/recovery nodes.

**Returns:** `list[StatechartNode]` — The node of the statement's type each child chosen so far holds, in the order they were chosen, each found below whatever holds it.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 1, tests: 20)
- Cross-package callers: `coraplex/src/coraplex/training_environments/training_environment.py:162 (TrainingEnvironment.generate_episode)`, `coraplex/src/coraplex/training_environments/training_environment.py:163 (TrainingEnvironment.generate_episode)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:604 (test_a_pick_up_failing_after_its_grasp_grasps_the_held_box_again)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:365 (test_underspecified_action)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:385 (test_underspecified_action_with_ellipsis)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:443 (test_isolation_rejected_candidate_never_touches_real_world)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:515 (test_real_failure_keeps_state_and_next_trial_reflects_it)` (+15 more)

#### `StatementNode.deserialized_type`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/composites.py:L1486-L1491`](../../../../../cramph/src/cramph/composites.py#L1486-L1491) (6 LOC)

```python
@classproperty
def deserialized_type(cls) -> type[CompositeNodeChoosingItsChild]
```

**Explanation:** Class-level property returning `CompositeNodeChoosingItsChild`.

**Returns:** `type[CompositeNodeChoosingItsChild]` — The node choosing its child that this is, since the statement is not sent, see `cramph.node.StatechartNode.deserialized_type`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.deserialized_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.deserialized_type`

#### `StatementNode.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/composites.py:L1493-L1494`](../../../../../cramph/src/cramph/composites.py#L1493-L1494) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns the unqualified class name of the target type queried by the statement (`self.statement._type_.__name__`), giving concise readable labels in logs, tracebacks, and statechart visualizations.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__repr__`

### Class `StatementsGroundedTogether`

**Source:** [`cramph/src/cramph/composites.py:L1501-L1561`](../../../../../cramph/src/cramph/composites.py#L1501-L1561) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Grounds several statements into combinations of their candidates, one candidate of
each, the combinations of the candidates every statement ranks first coming first,
see `krrood.patterns.cartesian_product.CartesianProductByRankSum`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statements` | `list[StatementNode]` | *(required)* | The statements grounded together. |
| `query_backend` | `QueryBackend` | *(required)* | The backend answering the statements. |
| `default_candidate_limit` | `int` | *(required)* | How many candidates a statement without a limit of its own yields. |
| `_product` | `CartesianProductByRankSum` | `field(init=False, repr=False)` | The cartesian product of the candidates of `statements`. |

#### `StatementsGroundedTogether.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/composites.py:L1528-L1541`](../../../../../cramph/src/cramph/composites.py#L1528-L1541) (14 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Constructs a `CartesianProductByRankSum` (`self._product`) whose factor iterators pull lazily from each `StatementNode.next_candidate` via `iter(partial(..., query_backend=..., default_candidate_limit=...), None)`. Ensures joint candidate combinations across multiple statements are enumerated in increasing rank-sum order without eagerly materializing all candidates.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._product`
- Key calls: `CartesianProductByRankSum`, `iter`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatementsGroundedTogether.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/composites.py:L1543-L1550`](../../../../../cramph/src/cramph/composites.py#L1543-L1550) (8 LOC)

```python
def __iter__(self) -> Iterator[dict[StatementNode, Any]]
```

**Explanation:** Returns an iterator over the elements of this object.

**Returns:** `Iterator[dict[StatementNode, Any]]` — The combinations, each holding one candidate of every statement, each statement grounded against the world as it is when a combination first reaches a candidate of it.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `dict`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StatementsGroundedTogether.take`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/composites.py:L1552-L1561`](../../../../../cramph/src/cramph/composites.py#L1552-L1561) (10 LOC)

```python
def take(self, *, combination: dict[StatementNode, Any]) -> None
```

**Explanation:** Commits a chosen `combination` mapping each `StatementNode` to its selected candidate by calling `statement.go_on_after(read=read, taken=combination[statement])` with the candidates already pulled from `_product.read`. Re-queues unread/unselected candidates ahead of each statement's remaining generator so subsequent retries after a failure continue seamlessly from the unused alternatives.

**Contract (Docstring):** Lets every statement go on from the candidates read for the combinations so far
that `combination` does not hold, once its candidate of `combination` failed,
see `StatementNode.go_on_after`.

**Parameters:**
- `combination`: `dict[StatementNode, Any]` — The combination the statements run.

**Returns:** `None`

**Implementation Details:**
- Key calls: `zip`, `statement.go_on_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `coraplex/src/coraplex/plans/underspecified.py:752 (UnderspecifiedChildChooser._candidate_together)`
- Test references: `test/cramph_test/test_statechart/test_statements_grounded_together.py:86 (test_a_statement_goes_on_with_the_candidates_read_before_its_own)`, `test/cramph_test/test_statechart/test_statements_grounded_together.py:114 (test_a_statement_going_on_counts_only_its_own_candidate_towards_its_limit)`
