[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.plans.underspecified`

- **Source:** [`coraplex/src/coraplex/plans/underspecified.py`](../../../../../../coraplex/src/coraplex/plans/underspecified.py) (816 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 7 classes, 0 top-level functions, 32 total functions/methods (32 active, 0 test-only, 0 unreferenced)

## Overview

Implements trial-based online grounding of underspecified `StatementNode` queries in a copy of the world before committing a candidate to the real plan. It defines `PlanChildChooser`, `CandidateHandOver`, `TrialBuilder`/`FailedTrial`, `SubtreeRebuild` (rebuilding unfinished subtrees and carrying over transition conditions while cutting branches at ungrounded statements), `ActionTrial` (maintaining an incrementally replayed world copy with version rollback and optional RViz debug visualization), and `UnderspecifiedChildChooser` (grounding statements alone or jointly across parallel branches via `StatementsGroundedTogether`).

> **Module docstring:** Trying the candidates of underspecified statements of a plan in a copy of the world,
before the plan commits to one.

## Contents

- **Classes:** [`PlanChildChooser`](#class-planchildchooser) (2 methods), [`CandidateHandOver`](#class-candidatehandover) (2 methods), [`TrialBuilder`](#class-trialbuilder) (2 methods), [`FailedTrial`](#class-failedtrial) (0 methods), [`SubtreeRebuild`](#class-subtreerebuild) (11 methods), [`ActionTrial`](#class-actiontrial) (8 methods), [`UnderspecifiedChildChooser`](#class-underspecifiedchildchooser) (7 methods)

## Classes

### Class `PlanChildChooser`

**Source:** [`coraplex/src/coraplex/plans/underspecified.py:L55-L89`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L55-L89) | **Bases:** `ChildChooser[GenericChoosingNode]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Chooses children that are part of a plan: each is rewritten by the plan
transformations of its statechart, and given up on once it stops approaching its
goal, so the node that chose it can choose the next one.

#### `PlanChildChooser.prepare_chosen_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L62-L75`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L62-L75) (14 LOC)

```python
def prepare_chosen_child(self, *, node: GenericChoosingNode, child: StatechartNode) -> None
```

**Explanation:** Rewrites `child` with the plan transformations of `context`, before the monitor
watching it for a stall collects what it watches, see
`cramph.composites.ChildChooser.prepare_chosen_child`.

**Parameters:**
- `node`: `GenericChoosingNode` — The node that chose `child`.
- `child`: `StatechartNode` — The child just chosen.

**Returns:** `None`

**Implementation Details:**
- Key calls: `rewriting.rewrite`, `node.context.get_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ChildChooser.prepare_chosen_child`
- Overridden by: `coraplex.plans.underspecified.CandidateHandOver.prepare_chosen_child`
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:124 (CandidateHandOver.prepare_chosen_child)`

#### `PlanChildChooser.failure_monitors_for`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L77-L89`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L77-L89) (13 LOC)

```python
def failure_monitors_for(self, *, node: GenericChoosingNode, child: StatechartNode) -> list[StatechartNode]
```

**Explanation:** Differs from `cramph.composites.ChildChooser.failure_monitors_for` in
giving up on `child` once nothing below it approaches its goal.

**Parameters:**
- `node`: `GenericChoosingNode` — The node that chose `child`.
- `child`: `StatechartNode` — The child just chosen and prepared, see `prepare_chosen_child`.

**Returns:** `list[StatechartNode]` — A monitor firing once nothing below `child` approaches its goal.

**Implementation Details:**
- Key calls: `Stalled`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ChildChooser.failure_monitors_for) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ChildChooser.failure_monitors_for`

### Class `CandidateHandOver`

**Source:** [`coraplex/src/coraplex/plans/underspecified.py:L96-L127`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L96-L127) | **Bases:** `PlanChildChooser[StatementNode]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Hands a statement the candidate it was grounded to beforehand, prepared and watched
for a stall like a candidate the statement grounds itself.

The statement counts as grounded then, so the plan transformations rewriting
statements leave it alone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `candidate` | `Action` | *(required)* | The candidate the statement runs. |

#### `CandidateHandOver.choose_child`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L110-L115`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L110-L115) (6 LOC)

```python
def choose_child(self, *, node: StatementNode) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatementNode` — The node asking for its next child.

**Returns:** `StatechartNode | None` — `candidate`, in a sequence of its own for the nodes a plan transformation puts beside it.

**Implementation Details:**
- Key calls: `Sequence`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ChildChooser.choose_child) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ChildChooser.choose_child`

#### `CandidateHandOver.prepare_chosen_child`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L117-L127`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L117-L127) (11 LOC)

```python
def prepare_chosen_child(self, *, node: StatementNode, child: StatechartNode) -> None
```

**Explanation:** Differs from `PlanChildChooser.prepare_chosen_child` in also keeping the
plan transformations from rewriting `node`.

**Parameters:**
- `node`: `StatementNode`
- `child`: `StatechartNode`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `rewriting.treat_as_offered`, `node.context.get_extension`, `super().prepare_chosen_child`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.underspecified.PlanChildChooser.prepare_chosen_child, cramph.composites.ChildChooser.prepare_chosen_child) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.underspecified.PlanChildChooser.prepare_chosen_child`, `cramph.composites.ChildChooser.prepare_chosen_child`

### Class `TrialBuilder`

**Source:** [`coraplex/src/coraplex/plans/underspecified.py:L133-L150`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L133-L150) | **Bases:** `ABC` | **Class references:** 3 prod, 0 test

Builds what an `ActionTrial` tries in its copy of the world.

#### `TrialBuilder.build_for_trial`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L139-L143`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L139-L143) (5 LOC)

```python
@abstractmethod
def build_for_trial(self, *, world: World) -> StatechartNode
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `world`: `World` — The copy the built nodes are tried in.

**Returns:** `StatechartNode` — The node to try, built onto `world`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.counterfactual.TaskWithChainFromWorldRoot.build_for_trial`, `coraplex.plans.failure_diagnosis.counterfactual.TaskWithJointsUnwound.build_for_trial`, `coraplex.plans.failure_diagnosis.counterfactual.TaskFromEarlierPositions.build_for_trial`, `coraplex.plans.underspecified.SubtreeRebuild.build_for_trial`
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:518 (ActionTrial.succeeds)`

#### `TrialBuilder.carry_over_conditions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L146-L150`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L146-L150) (5 LOC)

```python
@abstractmethod
def carry_over_conditions(self) -> None
```

**Explanation:** Gives the nodes built by the latest `build_for_trial` the transition
conditions they need, once they joined a statechart.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.underspecified.SubtreeRebuild.carry_over_conditions`
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:520 (ActionTrial.succeeds)`

### Class `FailedTrial`

**Source:** [`coraplex/src/coraplex/plans/underspecified.py:L154-L182`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L154-L182) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

A trial that failed, kept so the failure can be explained afterwards.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `builder` | `TrialBuilder` | *(required)* | What built the nodes that were tried. |
| `statechart` | `Statechart` | *(required)* | The statechart the trial ran, with its history. |
| `failure` | `ExecutionFailure` | *(required)* | What the trial failed with. |
| `tried_statements` | `frozenset[StatementNode]` | *(required)* | The statements whose candidates the trial tried. |
| `tick_in_plan` | `int` | *(required)* | The tick of the plan's statechart the trial ran at. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SubtreeRebuild`

**Source:** [`coraplex/src/coraplex/plans/underspecified.py:L189-L404`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L189-L404) | **Bases:** `NodeRebuild`, `TrialBuilder` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 5 test

Rebuilds a node of a plan and everything below it onto a world to be tried, putting
candidates in for its statements.

Every node is built anew from the arguments it is constructed with, see
`cramph.node.StatechartNode.rebuilt_by`, an action from its parameters, see
`coraplex.robot_plans.actions.base.Action.rebound_to`, a statement as the
candidate it is put in for, and any other node choosing its child as the child it
runs now.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `StatechartNode` | *(required)* | The node rebuilt with everything below it. |
| `candidates` | `dict[StatementNode, Action]` | *(required)* | The candidate each statement of `root` runs once rebuilt; the branch of a statement without one ends before it. |
| `left_out` | `set[StatechartNode]` | `field(default_factory=set)` | The nodes below `root` left out of the rebuilt one, with everything below them. |
| `_world` | `World \| None` | `field(default=None, init=False, repr=False)` | The world the current `build_for_trial` rebuilds the nodes onto. |
| `_rebuilt` | `dict[StatechartNode, StatechartNode \| None]` | `field(default_factory=dict, init=False, repr=False)` | Every node the current rebuild rebuilt so far, so that a node referred to twice is rebuilt once. |
| `_cut` | `bool` | `field(default=False, init=False, repr=False)` | Whether a branch was cut below the node rebuilt last. |

#### `SubtreeRebuild.root_around`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L237-L252`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L237-L252) (16 LOC)

```python
@staticmethod
def root_around(*, node: StatechartNode) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of a running plan.

**Returns:** `StatechartNode` — The node holding everything that runs beside `node`: the outermost parallel above it with no action in between, or `node` itself if there is none. A parallel that is an action, and one above an action, are left out, because a trial builds an action anew from its parameters, which grounds what it runs anew.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:317 (RetryWithJointsUnwound.rebuild_for)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:369 (RetryFromEarlierPositions.rebuild_for)`, `coraplex/src/coraplex/plans/underspecified.py:683 (UnderspecifiedChildChooser.choose_child)`

#### `SubtreeRebuild.unfinished_nodes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L255-L281`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L255-L281) (27 LOC)

```python
@classmethod
def unfinished_nodes(cls, *, root: StatechartNode, proposals: dict[StatementNode, Action]) -> SubtreeRebuild
```

**Explanation:** Classmethod that creates a `SubtreeRebuild` capturing only what still remains to execute under a running `root` node when testing candidate `proposals` for one or more statements. It puts every descendant in a terminal `LifeCycleValue` into `left_out` (since its effects are already reflected in the world), retains the currently active `grounded_nodes[-1]` for any other non-terminal `StatementNode` running alongside, and overlays `proposals` into `candidates`.

**Parameters:**
- `root`: `StatechartNode` — A running node of a plan.
- `proposals`: `dict[StatementNode, Action]` — The candidate proposed for each statement being grounded, below `root` or `root` itself.

**Returns:** `SubtreeRebuild` — The rebuild of what is left to run of `root`: the nodes that ended are left out, since what they did is in the world already, a statement running a candidate keeps running it, and each statement of `proposals` runs its proposal.

**Implementation Details:**
- Key calls: `cls`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:708 (UnderspecifiedChildChooser._candidate_alone)`, `coraplex/src/coraplex/plans/underspecified.py:746 (UnderspecifiedChildChooser._candidate_together)`

#### `SubtreeRebuild.build_for_trial`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L283-L294`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L283-L294) (12 LOC)

```python
def build_for_trial(self, *, world: World) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The copy the rebuilt nodes are tried in.

**Returns:** `StatechartNode` — `root` rebuilt onto `world` to be tried: a statement runs its candidate in its place, so a failing candidate fails the trial, and every branch ends before its first statement without a candidate, since what follows that statement depends on how it is grounded.

**Implementation Details:**
- Mutates state: `self._cut`, `self._rebuilt`, `self._world`
- Key calls: `self.rebuilt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Overrides: `coraplex.plans.underspecified.TrialBuilder.build_for_trial`
- Overridden by: `coraplex.plans.failure_diagnosis.counterfactual.TaskWithChainFromWorldRoot.build_for_trial`, `coraplex.plans.failure_diagnosis.counterfactual.TaskWithJointsUnwound.build_for_trial`, `coraplex.plans.failure_diagnosis.counterfactual.TaskFromEarlierPositions.build_for_trial`
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:74 (TaskWithChainFromWorldRoot.build_for_trial)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:132 (TaskWithJointsUnwound.build_for_trial)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:211 (TaskFromEarlierPositions.build_for_trial)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:828 (test_unwinding_the_wrist_where_the_turn_stalled_lets_the_turn_reach_its_goal)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:1076 (test_a_task_rebuilt_without_its_action_reaches_the_goal_the_action_set)`

#### `SubtreeRebuild.carry_over_conditions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L296-L320`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L296-L320) (25 LOC)

```python
def carry_over_conditions(self) -> None
```

**Explanation:** Transfers all `TransitionKind` conditions from original nodes in `self._rebuilt` onto their newly rebuilt trial counterparts after they have been added to the trial statechart. It skips `self.root` (which inherits its trial wrapper's conditions) and any `CompositeNodeChoosingItsChild` (which was substituted with its concrete child), rewriting condition expressions via `DerivedConditionVariable.reading_counterparts` so references point to rebuilt counterparts or the frozen state of omitted nodes.

**Contract (Docstring):** Gives every node rebuilt by the latest `build_for_trial` as a node of its
own kind the transition conditions of the node it was rebuilt from, once it
joined a statechart: reading the nodes rebuilt from those they read, and the
current state of those left out. The rebuilt `root` keeps the conditions
of what holds it, and a statement or another node choosing its child, which
is rebuilt as something else, keeps those it was given there.

**Returns:** `None`

**Implementation Details:**
- Key calls: `counterparts.items`, `isinstance`, `rebuilt.set_condition`, `DerivedConditionVariable.reading_counterparts`, `node.get_condition`, `self._rebuilt.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.underspecified.TrialBuilder.carry_over_conditions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.underspecified.TrialBuilder.carry_over_conditions`

#### `SubtreeRebuild.rebuilt`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L322-L329`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L322-L329) (8 LOC)

```python
def rebuilt(self, *, node: StatechartNode) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node a node being built anew holds or refers to.

**Returns:** `StatechartNode | None` — `node` rebuilt onto `_world`, or None if it is left out, if a branch is cut at it, or if it cannot be rebuilt without what is left out.

**Implementation Details:**
- Key calls: `self._rebuild_anew`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeRebuild.rebuilt`
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:294 (SubtreeRebuild.build_for_trial)`, `coraplex/src/coraplex/plans/underspecified.py:365 (SubtreeRebuild._rebuild_running_child)`, `coraplex/src/coraplex/plans/underspecified.py:385 (SubtreeRebuild.rebuilt_children)`

#### `SubtreeRebuild._rebuild_anew`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L331-L343`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L331-L343) (13 LOC)

```python
def _rebuild_anew(self, *, node: StatechartNode) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode`

**Returns:** `StatechartNode | None` — `node` rebuilt onto `_world`, see `rebuilt`.

**Implementation Details:**
- Key calls: `node.rebuilt_by`, `isinstance`, `node.rebound_to`, `self._rebuild_running_child`, `self._rebuild_statement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:328 (SubtreeRebuild.rebuilt)`

#### `SubtreeRebuild._rebuild_statement`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L345-L354`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L345-L354) (10 LOC)

```python
def _rebuild_statement(self, *, statement: StatementNode) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `StatementNode`

**Returns:** `StatechartNode | None` — The candidate of `statement` from `candidates`, or None if it has none, which cuts the branch.

**Implementation Details:**
- Mutates state: `self._cut`
- Key calls: `candidate.rebound_to`, `self.candidates.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:338 (SubtreeRebuild._rebuild_anew)`

#### `SubtreeRebuild._rebuild_running_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L356-L367`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L356-L367) (12 LOC)

```python
def _rebuild_running_child(self, *, node: CompositeNodeChoosingItsChild) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `CompositeNodeChoosingItsChild`

**Returns:** `StatechartNode | None` — The child `node` runs now, rebuilt, or None if it runs none, which cuts the branch, since what `node` will run is not chosen yet.

**Implementation Details:**
- Mutates state: `self._cut`
- Key calls: `self.rebuilt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:340 (SubtreeRebuild._rebuild_anew)`

#### `SubtreeRebuild.rebuilt_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L369-L394`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L369-L394) (26 LOC)

```python
def rebuilt_children(self, *, owner: StatechartNode, children: list[StatechartNode]) -> list[StatechartNode]
```

**Explanation:** Rebuilds an ordered list of child nodes onto `self._world` while respecting branch-cutting semantics when an ungrounded `StatementNode` or unchosen composite is encountered. It tracks whether any child set `self._cut`, appends non-`None` rebuilt children, and if `owner` is a `ControlStructureNodeRunningItsChildrenInTurn` (such as `Sequence`), immediately stops rebuilding subsequent children after the first cut because downstream steps depend on how that ungrounded statement is resolved.

**Contract (Docstring):** Differs from `cramph.node.NodeRebuild.rebuilt_children` in also leaving
out, if `owner` runs its children in turn, every child after the first one a
branch was cut in.

**Parameters:**
- `owner`: `StatechartNode` — The node holding `children`.
- `children`: `list[StatechartNode]` — The nodes `owner` holds, in their order.

**Returns:** `list[StatechartNode]` — `children` built anew, without those left out.

**Implementation Details:**
- Mutates state: `self._cut`
- Key calls: `self.rebuilt`, `rebuilt_children.append`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeRebuild.rebuilt_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeRebuild.rebuilt_children`

#### `SubtreeRebuild.rebound`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L396-L400`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L396-L400) (5 LOC)

```python
def rebound(self, *, value: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A node of no statechart, or anything it was constructed with.

**Returns:** `Any` — `value` referring to `_world`.

**Implementation Details:**
- Key calls: `self._world.rebind_world_entities`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.NodeRebuild.rebound) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.NodeRebuild.rebound`

#### `SubtreeRebuild.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L402-L404`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L402-L404) (3 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats a concise human-readable description of a trial rebuild by joining the string representations of all proposed candidate actions in `self.candidates.values()` with `" beside "` and appending `" in <root.name>"`. Used in informational log messages when `ActionTrial.succeeds` reports why a candidate failed its trial.

**Returns:** `str`

**Implementation Details:**
- Key calls: `' beside '.join`, `map`, `self.candidates.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.counterfactual.TaskWithChainFromWorldRoot.__str__`, `coraplex.plans.failure_diagnosis.counterfactual.TaskWithJointsUnwound.__str__`, `coraplex.plans.failure_diagnosis.counterfactual.TaskFromEarlierPositions.__str__`

### Class `ActionTrial`

**Source:** [`coraplex/src/coraplex/plans/underspecified.py:L408-L630`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L408-L630) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 13 test

Tries grounded actions against a copy of the world, to check that a candidate can
succeed before it is attempted for real.

One copy serves every candidate: after each attempt its model is rolled back and its
state restored, and when the executor's world has changed since, the copy replays
those model and state changes instead of being taken anew. Collision rules changed
after the copy was taken are not carried over.

Trials never publish to a synchronizer and always run simulated, in an executor of
`trial_executor_type` over the copy, with the context extensions of
`executor` rebound to the copy, and the base put where a candidate drives it
by `plan_adaptations`.
While the executor is debugging, the copy is shown in RViz under its own frame
prefix and marker topic.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `executor` | `PlanExecutor` | *(required)* | The executor the candidates are grounded for.  Only ever read from: a trial never mutates its world, and the candidates themselves are left untouched too, so they can still run for real afterwards. |
| `trial_executor_type` | `type[PlanExecutor]` | *(required)* | The executor that runs a candidate in the copy, which simulates the robot. |
| `plan_adaptations` | `list[PlanTransformation]` | `field(default_factory=lambda: [WriteTheOdometryInsteadOfDriving(), KeepStretchInFrontOfTheContainerItCloses()], kw_only=True)` | The plan transformations adapting every candidate to being tried, in place of the plan adaptations of `trial_executor_type`. |
| `copy_marker_alpha` | `float` | `field(default=0.9, kw_only=True)` | The opacity the copy is drawn with while debugging, so it can be told apart from the world it copies where the two overlap. |
| `_copied_world` | `World \| None` | `field(default=None, init=False, repr=False)` | The copy candidates are tried against. |
| `_source_versions` | `tuple[int, int] \| None` | `field(default=None, init=False, repr=False)` | The model and state versions of the executor's world when the copy last matched it, used to notice that it has moved on and the copy has to be caught up. |
| `_replayed_modification_blocks` | `int` | `field(default=0, init=False, repr=False)` | How many of the modification blocks of the executor's world the copy already holds. |
| `failed_trials` | `list[FailedTrial]` | `field(default_factory=list, init=False)` | Every trial of a statement's candidates that failed, in the order they ran. |

#### `ActionTrial.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L481-L485`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L481-L485) (5 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** Read-only property returning `self.executor.context.world`.

**Returns:** `World` — The world the candidates are grounded in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 2, tests: 16)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:589 (ActionTrial._copy)`, `coraplex/src/coraplex/plans/underspecified.py:588 (ActionTrial._copy)`, `coraplex/src/coraplex/plans/underspecified.py:602 (ActionTrial._take_copy)`, `coraplex/src/coraplex/plans/underspecified.py:604 (ActionTrial._take_copy)`, `coraplex/src/coraplex/plans/underspecified.py:617 (ActionTrial._catch_up)`, `coraplex/src/coraplex/plans/underspecified.py:622 (ActionTrial._catch_up)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:178 (RecordingAction._record_attempt)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:251 (ClaimSlot.run)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:448 (test_isolation_rejected_candidate_never_touches_real_world)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:450 (test_isolation_rejected_candidate_never_touches_real_world)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:453 (test_isolation_rejected_candidate_never_touches_real_world)` (+11 more)

#### `ActionTrial.succeeds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L487-L540`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L487-L540) (54 LOC)

```python
def succeeds(self, *, rebuild: TrialBuilder, tried_statements: frozenset[StatementNode]=frozenset()) -> bool
```

**Explanation:** Simulates a `TrialBuilder` (typically a `SubtreeRebuild`) in an isolated, incrementally synced copy of `self.world` to test whether a candidate grounding succeeds before executing it on the real world. Inside `world.reset_state_context()`, it records the current world model `version`, wraps `rebuild.build_for_trial(world=world)` in a `Sequence` inside a fresh `Statechart`, calls `rebuild.carry_over_conditions()`, compiles and executes it with `_trial_executor`, logs and appends a `FailedTrial` (including `tick_in_plan`) if `ExecutionFailure` is raised, and always rolls back world model modifications in `finally` before state restoration.

**Contract (Docstring):** Run what `rebuild` builds for a trial against the copy, see
`TrialBuilder.build_for_trial`, and restore the copy afterwards. A trial
that tries candidates of statements and fails is kept in `failed_trials`.

It is rebuilt onto the copy because an action that modifies the model (attaching
a grasped body, say) requires the entities it is given to belong to the world
being modified, and because a statechart node belongs to one statechart only.
The version to roll back to is read here rather than when the copy is taken, so
each attempt undoes only its own modifications.

**Parameters:**
- `rebuild`: `TrialBuilder` — Builds what is tried.
- `tried_statements`: `frozenset[StatementNode]` = `frozenset()` — The statements whose candidates `rebuild` tries.

**Returns:** `bool` — True if what `rebuild` builds runs to completion without raising an `cramph.exceptions.ExecutionFailure`.

**Implementation Details:**
- Key calls: `world.reset_state_context`, `self._trial_executor`, `Statechart`, `statechart.add_node`, `Sequence`, `rebuild.build_for_trial`, `rebuild.carry_over_conditions`, `executor.compile`, `executor.execute`, `logger.info` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:97 (retry_task_with_chain_from_world_root)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:280 (PositionLimitRetry.try_in)`, `coraplex/src/coraplex/plans/underspecified.py:707 (UnderspecifiedChildChooser._candidate_alone)`, `coraplex/src/coraplex/plans/underspecified.py:745 (UnderspecifiedChildChooser._candidate_together)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1062 (test_a_trial_tries_an_action_that_already_belongs_to_a_plan)`

#### `ActionTrial._trial_executor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L542-L562`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L542-L562) (21 LOC)

```python
def _trial_executor(self, *, world: World) -> PlanExecutor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The copy a candidate is tried in.

**Returns:** `PlanExecutor` — An executor running a candidate in `world`, configured like `executor`, the robot and everything else its context extensions refer to rebound to `world`, adapting the candidate with `plan_adaptations`, and showing `world` in RViz while it is debugging.

**Implementation Details:**
- Key calls: `self.trial_executor_type`, `StatechartContext.with_extensions`, `world.rebind_world_entities`, `self._trial_visualizations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:513 (ActionTrial.succeeds)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:839 (_compiled_trial_executor)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:925 (test_a_trial_publishes_nothing_without_debugging)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:945 (test_a_trial_adapts_a_candidate_to_the_robot_as_its_executor_does)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:964 (test_a_trial_keeps_how_its_executor_drives_a_differentially_driven_base)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:983 (test_a_trial_puts_a_differentially_driven_base_at_its_goal)` (+2 more)

#### `ActionTrial._trial_visualizations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L564-L580`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L564-L580) (17 LOC)

```python
def _trial_visualizations(self) -> list[ExecutorExtension]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ExecutorExtension]` — The RViz visualization of the copy, through the ROS node of `executor`, under its own frame prefix and marker topic, while the executor is debugging; empty otherwise.

**Implementation Details:**
- Key calls: `RvizVisualization`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:561 (ActionTrial._trial_executor)`

#### `ActionTrial._copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L582-L596`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L582-L596) (15 LOC)

```python
def _copy(self) -> World
```

**Explanation:** Implementation defined in source.

**Returns:** `World` — The copy to try candidates against, caught up with the executor's world if that has changed since the copy last matched it.

**Implementation Details:**
- Mutates state: `self._source_versions`
- Key calls: `self._take_copy`, `self._catch_up`, `self.world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:509 (ActionTrial.succeeds)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:669 (test_a_trial_catches_its_copy_up_with_what_the_world_gained)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:675 (test_a_trial_catches_its_copy_up_with_what_the_world_gained)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:838 (_compiled_trial_executor)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:925 (test_a_trial_publishes_nothing_without_debugging)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:945 (test_a_trial_adapts_a_candidate_to_the_robot_as_its_executor_does)` (+4 more)

#### `ActionTrial._take_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L598-L605`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L598-L605) (8 LOC)

```python
def _take_copy(self) -> None
```

**Explanation:** Copy the executor's world.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._copied_world`, `self._replayed_modification_blocks`
- Key calls: `len`, `self.world.get_world_model_manager`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:592 (ActionTrial._copy)`

#### `ActionTrial._catch_up`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L607-L623`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L607-L623) (17 LOC)

```python
def _catch_up(self) -> None
```

**Explanation:** Bring the copy up to date with the executor's world: replay the modifications
made to it since, the way copying it replays all of them, and take over its
state.

The copy's own modifications are all rolled back by then, so it still matches
the world as it was when it last caught up.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._replayed_modification_blocks`
- Key calls: `len`, `self._copied_world.modify_world`, `block.update_references_for_world_and_apply`, `self._copied_world.state.merge_state`, `self.world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:594 (ActionTrial._copy)`

#### `ActionTrial.discard`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L625-L630`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L625-L630) (6 LOC)

```python
def discard(self) -> None
```

**Explanation:** Release the copy, so the next trial takes a fresh one.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._copied_world`, `self._source_versions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 12)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:816 (UnderspecifiedChildChooser.cleanup)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:679 (test_a_trial_catches_its_copy_up_with_what_the_world_gained)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:863 (test_a_trial_publishes_its_copy_while_debugging)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:889 (test_a_trial_publishes_its_copy_apart_from_the_world_it_copies)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:909 (test_a_trial_copy_is_drawn_see_through)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:929 (test_a_trial_publishes_nothing_without_debugging)` (+7 more)

### Class `UnderspecifiedChildChooser`

**Source:** [`coraplex/src/coraplex/plans/underspecified.py:L637-L816`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L637-L816) | **Bases:** `PlanChildChooser[StatementNode]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 4 test

Grounds the statement of every `cramph.composites.StatementNode` of a
statechart into the action it runs next, in a sequence of its own for the nodes a
plan transformation puts beside it.

The statements that start with a parallel are grounded together, each into a
candidate that suits the others, by the first of them that asks; every other one is
handed its candidate then. A statement whose candidate failed grounds a candidate of
its own.

A candidate is tried out first, in what is left to run around it, see
`SubtreeRebuild.unfinished_nodes`, so one that fails its trial is discarded
without ever touching the real world, and a bad parameterization cannot poison a
later attempt.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `executor` | `PlanExecutor` | *(required)* | The executor whose statechart holds the nodes, which also tries their candidates. |
| `trial_executor_type` | `type[PlanExecutor]` | *(required)* | The executor the candidates are tried in, see `ActionTrial`. |
| `trial` | `ActionTrial` | `field(init=False)` | The trial every node tries its candidates against, so they all try them in one copy of the world. |

#### `UnderspecifiedChildChooser.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L670-L673`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L670-L673) (4 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes `self.trial` as a shared `ActionTrial` bound to `self.executor` and `self.trial_executor_type`. Sharing a single `ActionTrial` across all `StatementNode` groundings lets every candidate trial reuse and incrementally replay one world copy instead of deep-copying the world on every query.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.trial`
- Key calls: `ActionTrial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UnderspecifiedChildChooser.choose_child`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L675-L689`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L675-L689) (15 LOC)

```python
def choose_child(self, *, node: StatementNode) -> StatechartNode | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatementNode` — The node asking for its next child.

**Returns:** `StatechartNode | None` — The sequence holding the next candidate of `node` that succeeds its trial, beside the candidates handed to the statements grounded together with it, see `statements_grounded_with`; or None once no candidate, or no combination of them, is left that succeeds its trial.

**Implementation Details:**
- Key calls: `self._candidate_together`, `len`, `self._candidate_alone`, `self.statements_grounded_with`, `SubtreeRebuild.root_around`, `node.context.require_extension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ChildChooser.choose_child) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ChildChooser.choose_child`

#### `UnderspecifiedChildChooser._candidate_alone`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L691-L719`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L691-L719) (29 LOC)

```python
def _candidate_alone(self, *, node: StatementNode, root: StatechartNode, grounding: StatementGrounding) -> StatechartNode | None
```

**Explanation:** Grounds a single `StatementNode` sequentially by pulling actions from `node.next_candidate` using `grounding.query_backend` and `grounding.candidates_to_try`. Each candidate is tested via `self.trial.succeeds` using `SubtreeRebuild.unfinished_nodes(root=root, proposals={node: candidate})`; the first succeeding candidate is returned wrapped in a `Sequence` (allowing subsequent `PlanTransformation` insertions beside it), or `node.stop_grounding()` is called and `None` is returned when candidates are exhausted.

**Parameters:**
- `node`: `StatementNode`
- `root`: `StatechartNode`
- `grounding`: `StatementGrounding`

**Returns:** `StatechartNode | None` — The sequence holding the next candidate of `node` that succeeds its trial, or None once there is none.

**Implementation Details:**
- Key calls: `node.stop_grounding`, `self.trial.succeeds`, `SubtreeRebuild.unfinished_nodes`, `frozenset`, `Sequence`, `node.next_candidate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:686 (UnderspecifiedChildChooser.choose_child)`

#### `UnderspecifiedChildChooser._candidate_together`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L721-L764`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L721-L764) (44 LOC)

```python
def _candidate_together(self, *, node: StatementNode, statements: list[StatementNode], root: StatechartNode, grounding: StatementGrounding) -> StatechartNode | None
```

**Explanation:** Jointly grounds all `StatementNode` instances starting together inside an enclosing `Parallel` block so that concurrent actions (e.g., dual-arm tasks) receive mutually compatible parameterizations. It resets prior grounding generators on all `statements`, iterates joint assignments from `StatementsGroundedTogether`, tests each combination in `self.trial.succeeds`, commits the first passing combination via `combinations.take`, installs a `CandidateHandOver` chooser on every sibling statement, and returns the requesting node's candidate wrapped in a `Sequence` (or stops grounding and calls `give_up()` on siblings if none succeeds).

**Contract (Docstring):** Grounds `statements` anew, into the first combination of their candidates that
succeeds its trial, and hands every statement but `node` its candidate of it.
Once no combination is left, every one of `statements` gives up.

**Parameters:**
- `node`: `StatementNode`
- `statements`: `list[StatementNode]`
- `root`: `StatechartNode`
- `grounding`: `StatementGrounding`

**Returns:** `StatechartNode | None` — The sequence holding the candidate of `node` of that combination, or None once there is none.

**Implementation Details:**
- Key calls: `statement.stop_grounding`, `statement.give_up`, `self.trial.succeeds`, `SubtreeRebuild.unfinished_nodes`, `frozenset`, `combinations.take`, `statement.choose_child_with`, `CandidateHandOver`, `Sequence`, `StatementsGroundedTogether`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:687 (UnderspecifiedChildChooser.choose_child)`

#### `UnderspecifiedChildChooser.statements_grounded_with`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L767-L786`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L767-L786) (20 LOC)

```python
@classmethod
def statements_grounded_with(cls, *, node: StatementNode) -> list[StatementNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatementNode` — A statement asking for its next child.

**Returns:** `list[StatementNode]` — The statements that start with the outermost parallel `node` starts with and that have chosen no child since their latest reset, `node` among them, whether they run yet or not; just `node` if it starts with no parallel or chose a child before.

**Implementation Details:**
- Key calls: `cls.statements_starting_with`, `next`, `reversed`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:684 (UnderspecifiedChildChooser.choose_child)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:1142 (_grounded_with)`

#### `UnderspecifiedChildChooser.statements_starting_with`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L789-L810`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L789-L810) (22 LOC)

```python
@classmethod
def statements_starting_with(cls, *, node: StatechartNode) -> list[StatementNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode`

**Returns:** `list[StatementNode]` — The statements that start when `node` starts and have chosen no child since their latest reset: `node` itself, or those of every child of a parallel and of the first child of a node running its children in turn. None in an action, which grounds its own.

**Implementation Details:**
- Recursive implementation.
- Key calls: `cls.statements_starting_with`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/underspecified.py:780 (UnderspecifiedChildChooser.statements_grounded_with)`, `coraplex/src/coraplex/plans/underspecified.py:786 (UnderspecifiedChildChooser.statements_grounded_with)`

#### `UnderspecifiedChildChooser.cleanup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/underspecified.py:L812-L816`](../../../../../../coraplex/src/coraplex/plans/underspecified.py#L812-L816) (5 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Release the trial's world copy.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.trial.discard`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.composites.ChildChooser.cleanup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.composites.ChildChooser.cleanup`
