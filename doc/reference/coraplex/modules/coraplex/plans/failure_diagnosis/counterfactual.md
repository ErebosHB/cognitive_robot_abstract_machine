[Master Index](../../../../../README.md) / [Package Guide (`coraplex`)](../../../../README.md)

# Module `coraplex.plans.failure_diagnosis.counterfactual`

- **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py) (372 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 7 classes, 1 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Implements counterfactual simulation probes (`StallCounterfactual`, `TaskWithChainFromWorldRoot`, `TaskWithJointsUnwound`, `TaskFromEarlierPositions`, and the `PositionLimitRetry` hierarchy) used during stall diagnosis. By rebuilding a stalled task onto a copied world with either an unrestricted kinematic chain from `world.root`, revolute joints unwound by a full turn (`math.tau`) away from their blocking limits, or blocked joints restored to their pre-mover start positions, it distinguishes genuine upstream causal interference from locally unsolvable goals.

> **Module docstring:** Asks of a task that stopped approaching its goal whether it would have reached it had it
been free to move the degrees of freedom an earlier node left where they are, or had its
joints at a position limit been turned a full turn back from it or put back where they
were before an earlier node moved them.

## Contents

- **Top-Level Functions:** [`retry_task_with_chain_from_world_root`](#retry_task_with_chain_from_world_root)
- **Classes:** [`StallCounterfactual`](#class-stallcounterfactual) (0 methods), [`TaskWithChainFromWorldRoot`](#class-taskwithchainfromworldroot) (2 methods), [`TaskWithJointsUnwound`](#class-taskwithjointsunwound) (4 methods), [`TaskFromEarlierPositions`](#class-taskfromearlierpositions) (2 methods), [`PositionLimitRetry`](#class-positionlimitretry) (4 methods), [`RetryWithJointsUnwound`](#class-retrywithjointsunwound) (3 methods), [`RetryFromEarlierPositions`](#class-retryfromearlierpositions) (3 methods)

## Top-Level Functions

### `retry_task_with_chain_from_world_root`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L87-L99`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L87-L99) (13 LOC)

```python
def retry_task_with_chain_from_world_root(*, task: StatechartNode, trial: ActionTrial | None) -> StallCounterfactual
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `task`: `StatechartNode` — A task that stopped approaching its goal.
- `trial`: `ActionTrial | None` — The trial to try it in, None if the plan has none.

**Returns:** `StallCounterfactual` — Whether the task reaches its goal once free to move its whole chain.

**Implementation Details:**
- Key calls: `trial.succeeds`, `TaskWithChainFromWorldRoot`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:420 (FailureDiagnoser.find_causes_of_stall)`

## Classes

### Class `StallCounterfactual`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L30-L54`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L30-L54) | **Bases:** `StrEnum` | **Class references:** 20 prod, 7 test

What trying a stalled task again, free to move what it only read or with its joints
moved away from the position limits blocking it, showed.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TaskWithChainFromWorldRoot`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L61-L84`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L61-L84) | **Bases:** `SubtreeRebuild` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Rebuilds a stalled task alone onto a copy of the world, with its kinematic chain
reaching down to the root of that world, so it may move every degree of freedom
between the root and its tip.

#### `TaskWithChainFromWorldRoot.build_for_trial`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L68-L78`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L68-L78) (11 LOC)

```python
def build_for_trial(self, *, world: World) -> StatechartNode
```

**Explanation:** Differs from
`coraplex.plans.underspecified.SubtreeRebuild.build_for_trial` in letting
the rebuilt task move its whole chain from the root of `world`.

**Parameters:**
- `world`: `World` — The copy the rebuilt nodes are tried in.

**Returns:** `StatechartNode` — `root` rebuilt onto `world` to be tried: a statement runs its candidate in its place, so a failing candidate fails the trial, and every branch ends before its first statement without a candidate, since what follows that statement depends on how it is grounded.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `KinematicChain`, `super().build_for_trial`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.underspecified.SubtreeRebuild.build_for_trial, coraplex.plans.underspecified.TrialBuilder.build_for_trial) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.underspecified.SubtreeRebuild.build_for_trial`, `coraplex.plans.underspecified.TrialBuilder.build_for_trial`

#### `TaskWithChainFromWorldRoot.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L80-L84`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L80-L84) (5 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns a human-readable string representation of the instance.

**Returns:** `str` — The stalled task and that it may move its whole chain.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.underspecified.SubtreeRebuild.__str__`

### Class `TaskWithJointsUnwound`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L106-L182`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L106-L182) | **Bases:** `SubtreeRebuild` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Rebuilds a stalled task, with the tasks running beside it, onto a copy of the world,
with each revolute joint that blocks it at a position limit turned a full turn back
from that limit, which leaves the robot in the same geometric configuration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `blocked_position_limits` | `list[BlockedPositionLimit]` | *(required)* | The position limits the joints are turned back from, each of a revolute joint whose range spans a full turn. |

#### `TaskWithJointsUnwound.build_for_trial`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L119-L132`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L119-L132) (14 LOC)

```python
def build_for_trial(self, *, world: World) -> StatechartNode
```

**Explanation:** Differs from
`coraplex.plans.underspecified.SubtreeRebuild.build_for_trial` in first
turning each joint of `blocked_position_limits` in `world` a full turn back
from its limit.

**Parameters:**
- `world`: `World` — The copy the rebuilt nodes are tried in.

**Returns:** `StatechartNode` — `root` rebuilt onto `world` to be tried: a statement runs its candidate in its place, so a failing candidate fails the trial, and every branch ends before its first statement without a candidate, since what follows that statement depends on how it is grounded.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().build_for_trial`, `super`, `world.batch_state_changes`, `self.find_blocked_joint`, `math.copysign`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.underspecified.SubtreeRebuild.build_for_trial, coraplex.plans.underspecified.TrialBuilder.build_for_trial) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.plans.underspecified.SubtreeRebuild.build_for_trial`, `coraplex.plans.underspecified.TrialBuilder.build_for_trial`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:839 (test_unwinding_the_wrist_where_the_turn_stalled_lets_the_turn_reach_its_goal)`

#### `TaskWithJointsUnwound.find_blocked_joint`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L135-L153`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L135-L153) (19 LOC)

```python
@staticmethod
def find_blocked_joint(*, world: World, blocked: BlockedPositionLimit) -> ScrewAxisConnection | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — A world holding the degree of freedom of `blocked`.
- `blocked`: `BlockedPositionLimit` — A position limit blocking a task.

**Returns:** `ScrewAxisConnection | None` — The connection of `world` whose position is that degree of freedom, None if no screw axis connection has it.

**Implementation Details:**
- Key calls: `next`, `world.get_connections_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:128 (TaskWithJointsUnwound.build_for_trial)`, `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:167 (TaskWithJointsUnwound.unwindable)`

#### `TaskWithJointsUnwound.unwindable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L156-L175`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L156-L175) (20 LOC)

```python
@classmethod
def unwindable(cls, *, world: World, blocked_position_limits: list[BlockedPositionLimit]) -> list[BlockedPositionLimit]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the blocked degrees of freedom belong to.
- `blocked_position_limits`: `list[BlockedPositionLimit]` — Position limits blocking a task.

**Returns:** `list[BlockedPositionLimit]` — Those of a revolute joint whose range spans a full turn, so that the joint can be turned a full turn back from the limit.

**Implementation Details:**
- Key calls: `cls.find_blocked_joint`, `abs`, `unwindable.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:311 (RetryWithJointsUnwound.rebuild_for)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:992 (test_only_a_revolute_joint_whose_range_spans_a_full_turn_is_unwound)`

#### `TaskWithJointsUnwound.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L177-L182`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L177-L182) (6 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns a human-readable string representation of the instance.

**Returns:** `str` — The stalled task and that its joints were turned away from their limits.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.underspecified.SubtreeRebuild.__str__`

### Class `TaskFromEarlierPositions`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L189-L217`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L189-L217) | **Bases:** `SubtreeRebuild` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Rebuilds a stalled task, with the tasks running beside it, onto a copy of the world,
with the joints that block it at a position limit put back where they were before an
earlier node moved them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `earlier_positions` | `dict[DegreeOfFreedom, float]` | *(required)* | Each blocked degree of freedom, and its position before the earlier node moved it. |

#### `TaskFromEarlierPositions.build_for_trial`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L201-L211`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L201-L211) (11 LOC)

```python
def build_for_trial(self, *, world: World) -> StatechartNode
```

**Explanation:** Differs from
`coraplex.plans.underspecified.SubtreeRebuild.build_for_trial` in first
putting each degree of freedom of `earlier_positions` in `world` back at
its earlier position.

**Parameters:**
- `world`: `World` — The copy the rebuilt nodes are tried in.

**Returns:** `StatechartNode` — `root` rebuilt onto `world` to be tried: a statement runs its candidate in its place, so a failing candidate fails the trial, and every branch ends before its first statement without a candidate, since what follows that statement depends on how it is grounded.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().build_for_trial`, `super`, `world.notify_state_change`, `self.earlier_positions.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.underspecified.SubtreeRebuild.build_for_trial, coraplex.plans.underspecified.TrialBuilder.build_for_trial) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.underspecified.SubtreeRebuild.build_for_trial`, `coraplex.plans.underspecified.TrialBuilder.build_for_trial`

#### `TaskFromEarlierPositions.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L213-L217`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L213-L217) (5 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns a human-readable string representation of the instance.

**Returns:** `str` — The stalled task and that its joints were put back.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.underspecified.SubtreeRebuild.__str__`

### Class `PositionLimitRetry`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L224-L282`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L224-L282) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

One way to try a task stalled at position limits again with the joints that block it
moved, which shows whether where those joints were made it stall.

#### `PositionLimitRetry.reached`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L232-L235`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L232-L235) (4 LOC)

```python
@property
@abstractmethod
def reached(self) -> StallCounterfactual
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StallCounterfactual` — What the retry showed when the task reached its goal.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.counterfactual.RetryWithJointsUnwound.reached`, `coraplex.plans.failure_diagnosis.counterfactual.RetryFromEarlierPositions.reached`
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:281 (PositionLimitRetry.try_in)`

#### `PositionLimitRetry.still_stalled`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L239-L242`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L239-L242) (4 LOC)

```python
@property
@abstractmethod
def still_stalled(self) -> StallCounterfactual
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StallCounterfactual` — What the retry showed when the task stalled again.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.counterfactual.RetryWithJointsUnwound.still_stalled`, `coraplex.plans.failure_diagnosis.counterfactual.RetryFromEarlierPositions.still_stalled`
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:282 (PositionLimitRetry.try_in)`

#### `PositionLimitRetry.rebuild_for`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L245-L256`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L245-L256) (12 LOC)

```python
@abstractmethod
def rebuild_for(self, *, stalled: NodeRun, blocked_position_limits: list[BlockedPositionLimit]) -> SubtreeRebuild | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `stalled`: `NodeRun` — The run that stopped approaching its goal.
- `blocked_position_limits`: `list[BlockedPositionLimit]` — The position limits blocking it.

**Returns:** `SubtreeRebuild | None` — The rebuild of its task, with the tasks running beside it and the blocking joints moved; None if this retry can move none of them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.counterfactual.RetryWithJointsUnwound.rebuild_for`, `coraplex.plans.failure_diagnosis.counterfactual.RetryFromEarlierPositions.rebuild_for`
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:275 (PositionLimitRetry.try_in)`

#### `PositionLimitRetry.try_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L258-L282`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L258-L282) (25 LOC)

```python
def try_in(self, *, trial: ActionTrial | None, stalled: NodeRun, blocked_position_limits: list[BlockedPositionLimit]) -> StallCounterfactual | None
```

**Explanation:** Executes a position-limit counterfactual retry inside an `ActionTrial` world copy to test whether a stalled task would succeed once blocking joints are repositioned. It returns `None` immediately if `trial is None` or `self.rebuild_for(...)` yields `None` (indicating no blocking joint can be adjusted by this strategy); otherwise it calls `trial.succeeds(rebuild=rebuild)` and maps the boolean outcome to `self.reached` or `self.still_stalled`.

**Parameters:**
- `trial`: `ActionTrial | None` — The trial to try the task in, None if the plan has none.
- `stalled`: `NodeRun` — The run that stopped approaching its goal.
- `blocked_position_limits`: `list[BlockedPositionLimit]` — The position limits blocking it.

**Returns:** `StallCounterfactual | None` — Whether the task reached its goal once retried, None if it was not tried because the plan has no trial or this retry can move no blocking joint.

**Implementation Details:**
- Key calls: `trial.succeeds`, `self.rebuild_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:398 (FailureDiagnoser.find_causes_of_stall)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:872 (test_unwinding_a_joint_that_does_not_block_the_turn_leaves_it_stalled)`

### Class `RetryWithJointsUnwound`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L286-L320`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L286-L320) | **Bases:** `PositionLimitRetry` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Retries the task with each blocking revolute joint whose range spans a full turn
turned a full turn back from its limit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world the task ran in. |

#### `RetryWithJointsUnwound.reached`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L298-L299`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L298-L299) (2 LOC)

```python
@property
def reached(self) -> StallCounterfactual
```

**Explanation:** Read-only property returning `StallCounterfactual.REACHED_UNWOUND`.

**Returns:** `StallCounterfactual` — What the retry showed when the task reached its goal.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.reached`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:405 (FailureDiagnoser.find_causes_of_stall)`

#### `RetryWithJointsUnwound.still_stalled`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L302-L303`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L302-L303) (2 LOC)

```python
@property
def still_stalled(self) -> StallCounterfactual
```

**Explanation:** Read-only property returning `StallCounterfactual.STILL_STALLED_UNWOUND`.

**Returns:** `StallCounterfactual` — What the retry showed when the task stalled again.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.still_stalled) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.still_stalled`

#### `RetryWithJointsUnwound.rebuild_for`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L305-L320`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L305-L320) (16 LOC)

```python
def rebuild_for(self, *, stalled: NodeRun, blocked_position_limits: list[BlockedPositionLimit]) -> SubtreeRebuild | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stalled`: `NodeRun` — The run that stopped approaching its goal.
- `blocked_position_limits`: `list[BlockedPositionLimit]` — The position limits blocking it.

**Returns:** `SubtreeRebuild | None` — The rebuild of its task, with the tasks running beside it and the blocking joints moved; None if this retry can move none of them.

**Implementation Details:**
- Key calls: `TaskWithJointsUnwound`, `SubtreeRebuild.root_around`, `TaskWithJointsUnwound.unwindable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.rebuild_for) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.rebuild_for`

### Class `RetryFromEarlierPositions`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L324-L372`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L324-L372) | **Bases:** `PositionLimitRetry` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Retries the task with each blocking joint put back where it was when the last
earlier run that moved it started.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_changes` | `WorldChanges` | *(required)* | What each run of the statechart changed in the world. |
| `run_start_positions` | `RunStartPositions` | *(required)* | Where each run of the statechart found the degrees of freedom it moves. |

#### `RetryFromEarlierPositions.reached`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L341-L342`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L341-L342) (2 LOC)

```python
@property
def reached(self) -> StallCounterfactual
```

**Explanation:** Read-only property returning `StallCounterfactual.REACHED_FROM_EARLIER_POSITIONS`.

**Returns:** `StallCounterfactual` — What the retry showed when the task reached its goal.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.reached`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:405 (FailureDiagnoser.find_causes_of_stall)`

#### `RetryFromEarlierPositions.still_stalled`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L345-L346`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L345-L346) (2 LOC)

```python
@property
def still_stalled(self) -> StallCounterfactual
```

**Explanation:** Read-only property returning `StallCounterfactual.STILL_STALLED_FROM_EARLIER_POSITIONS`.

**Returns:** `StallCounterfactual` — What the retry showed when the task stalled again.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.still_stalled) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.still_stalled`

#### `RetryFromEarlierPositions.rebuild_for`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:L348-L372`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py#L348-L372) (25 LOC)

```python
def rebuild_for(self, *, stalled: NodeRun, blocked_position_limits: list[BlockedPositionLimit]) -> SubtreeRebuild | None
```

**Explanation:** Constructs a `TaskFromEarlierPositions` rebuild for a stalled run by finding, for each `BlockedPositionLimit`, the last earlier run that moved `limit.degree_of_freedom.id` via `self.world_changes.last_run_that_moved` and looking up that degree of freedom's recorded starting value in `self.run_start_positions.position_at_start_of`. If at least one blocking joint has a recorded pre-mover position, it returns a `TaskFromEarlierPositions` rooted at `SubtreeRebuild.root_around(node=stalled.node)`; otherwise it returns `None`.

**Parameters:**
- `stalled`: `NodeRun` — The run that stopped approaching its goal.
- `blocked_position_limits`: `list[BlockedPositionLimit]` — The position limits blocking it.

**Returns:** `SubtreeRebuild | None` — The rebuild of its task, with the tasks running beside it and the blocking joints moved; None if this retry can move none of them.

**Implementation Details:**
- Key calls: `TaskFromEarlierPositions`, `SubtreeRebuild.root_around`, `self.world_changes.last_run_that_moved`, `self.run_start_positions.position_at_start_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.rebuild_for) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.counterfactual.PositionLimitRetry.rebuild_for`
