[Master Index](../../../../../README.md) / [Package Guide (`coraplex`)](../../../../README.md)

# Module `coraplex.plans.failure_diagnosis.diagnosis`

- **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py) (600 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 23 total functions/methods (21 active, 2 test-only, 0 unreferenced)

## Overview

Implements `FailureDiagnoser`, which explains why a plan failed by tracing from reported `NodeRun` instances through `RunCausalGraph` to the innermost `origin_run` and classifying it via `FailureDiagnosis` subclasses (`TaskStalled`, `TaskCollided`, `StatementRanOutOfCandidates`, `NodeFailedByACondition`, `NodeFailedOnItsOwn`). It uses `@singledispatchmethod` to extract stalled tasks, blocked position limits, colliding degrees of freedom, or exhausted `StatementNode` runs from typed `PlanFailure` exceptions, and correlates both real-plan runs and `ActionTrial.failed_trials` counterfactual histories.

> **Module docstring:** Explains the failure of a plan by the nodes that caused it, from the causal graph of its
statechart.

## Contents

- **Classes:** [`FailureDiagnoser`](#class-failurediagnoser) (23 methods)

## Classes

### Class `FailureDiagnoser`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L55-L600`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L55-L600) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 16 test

Diagnoses failures of a statechart from its causal graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `causal_graph` | `RunCausalGraph` | *(required)* | The causal graph of the statechart. |
| `action_trial` | `ActionTrial \| None` | `None` | The trial the plan tries its candidates in, which also tries the counterfactuals of a diagnosis; None if the plan has none. |
| `position_limit_retries` | `list[PositionLimitRetry]` | `field(default_factory=list)` | The ways to retry a task stalled at position limits, tried in this order until one reaches its goal. |
| `stalled_nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False)` | The nodes a motion failure reported as no longer approaching their goal. |
| `colliding_nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False)` | The nodes moving bodies a motion failure reported as too close to each other. |
| `colliding_degrees_of_freedom` | `frozenset[DegreeOfFreedom]` | `field(default=frozenset(), init=False)` | The degrees of freedom that moved the bodies a motion failure reported as too close to each other. |
| `blocked_position_limits` | `list[BlockedPositionLimit]` | `field(default_factory=list, init=False)` | The position limits a motion failure reported as blocking the stalled nodes. |
| `diagnosis_kinds` | `list[type[FailureDiagnosis]]` | `field(default_factory=lambda: [TaskStalled, TaskCollided, StatementRanOutOfCandidates, NodeFailedByACondition])` | The ways an origin can fail, tried in order; an origin that fails none of these ways failed on its own, see `NodeFailedOnItsOwn`. |

#### `FailureDiagnoser.from_statechart`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L116-L150`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L116-L150) (35 LOC)

```python
@classmethod
def from_statechart(cls, *, statechart: Statechart) -> FailureDiagnoser
```

**Explanation:** Factory method that builds a `FailureDiagnoser` directly from a statechart's recorded history and context extensions. It extracts the active `UnderspecifiedChildChooser.trial` from `ChildChooserAccess` (if present), constructs `RunCausalGraph.from_statechart`, initializes `position_limit_retries` with `RetryWithJointsUnwound` for the statechart's world, and appends `RetryFromEarlierPositions` whenever `RunStartPositions` was recorded in the context.

**Parameters:**
- `statechart`: `Statechart` — A statechart that ran, at least in part.

**Returns:** `FailureDiagnoser` — A diagnoser over its causal graph, trying counterfactuals in the trial its plan tries candidates in, from where its runs found what they move.

**Implementation Details:**
- Key calls: `cls`, `retries.append`, `RetryFromEarlierPositions`, `statechart.context.get_extension`, `RetryWithJointsUnwound`, `RunCausalGraph.from_statechart`, `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (14 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 14)
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:170 (RecoveryByRootCause.recover)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:274 (test_a_stalled_reach_is_blamed_on_the_navigation_that_placed_the_base)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:312 (test_a_failed_gripper_check_is_blamed_on_the_action_that_closed_that_gripper)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:345 (test_a_task_stalled_by_another_driving_its_joint_is_blamed_on_it)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:414 (test_a_task_failed_by_a_condition_is_blamed_on_what_its_condition_read)` (+9 more)

#### `FailureDiagnoser.runs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L153-L157`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L153-L157) (5 LOC)

```python
@property
def runs(self) -> StatechartRuns
```

**Explanation:** Read-only property returning `self.causal_graph.runs`.

**Returns:** `StatechartRuns` — The runs of the statechart.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 1, tests: 5)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:202 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:223 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:235 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:244 (FailureDiagnoser.diagnose_node)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:254 (FailureDiagnoser.innermost_failed_runs)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:253 (FailureDiagnoser.innermost_failed_runs)` (+5 more)
- Test references: `test/coraplex_test/test_plan/test_failure_recovery.py:61 (StepFailingItsFirstRuns.on_start)`, `test/coraplex_test/test_plan/test_failure_recovery.py:64 (StepFailingItsFirstRuns.on_tick)`, `test/coraplex_test/test_plan/test_failure_recovery.py:125 (GripperIsOpen.on_start)`, `test/coraplex_test/test_plan/test_failure_recovery.py:309 (test_a_pick_up_whose_grasp_failed_is_run_again_until_it_holds_the_milk)`, `test/coraplex_test/test_plan/test_failure_recovery.py:357 (test_an_inserted_action_lets_the_failed_step_succeed)`

#### `FailureDiagnoser.diagnose_failure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L161-L173`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L161-L173) (13 LOC)

```python
def diagnose_failure(self, *, failure: Exception | None) -> list[FailureDiagnosis]
```

**Explanation:** Forgets what an earlier failure reported before reading `failure`.

**Parameters:**
- `failure`: `Exception | None` — What the plan failed with, None if it ended without an exception.

**Returns:** `list[FailureDiagnosis]` — One diagnosis per run the failure is reported for.

**Implementation Details:**
- Mutates state: `self.blocked_position_limits`, `self.colliding_degrees_of_freedom`, `self.colliding_nodes`, `self.stalled_nodes`
- Key calls: `self.diagnose_reported_runs`, `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 13)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:548 (FailureDiagnoser.find_causes_of_trial)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:274 (test_a_stalled_reach_is_blamed_on_the_navigation_that_placed_the_base)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:312 (test_a_failed_gripper_check_is_blamed_on_the_action_that_closed_that_gripper)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:345 (test_a_task_stalled_by_another_driving_its_joint_is_blamed_on_it)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:384 (test_tasks_on_different_joints_at_once_are_not_in_conflict)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:414 (test_a_task_failed_by_a_condition_is_blamed_on_what_its_condition_read)` (+8 more)

#### `FailureDiagnoser.diagnose_reported_runs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L177-L187`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L177-L187) (11 LOC)

```python
@singledispatchmethod
@called_positionally
def diagnose_reported_runs(self, failure: Exception | None) -> list[FailureDiagnosis]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `failure`: `Exception | None` — What the plan failed with, None if it ended without an exception.

**Returns:** `list[FailureDiagnosis]` — One diagnosis per run the failure is reported for.

**Implementation Details:**
- Key calls: `self.diagnose_run`, `self.innermost_failed_runs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:173 (FailureDiagnoser.diagnose_failure)`

#### `FailureDiagnoser._`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L191-L204`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L191-L204) (14 LOC)

```python
@diagnose_reported_runs.register
@called_positionally
def _(self, failure: MotionMadeNoProgress) -> list[FailureDiagnosis]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `failure`: `MotionMadeNoProgress`

**Returns:** `list[FailureDiagnosis]` — One diagnosis per task the failure reports as no longer approaching its goal.

**Implementation Details:**
- Mutates state: `self.blocked_position_limits`, `self.stalled_nodes`
- Key calls: `self.diagnose_run`, `self.runs.latest_run_of_node`, `isinstance`, `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FailureDiagnoser._`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L208-L225`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L208-L225) (18 LOC)

```python
@diagnose_reported_runs.register
@called_positionally
def _(self, failure: MotionViolatedCollisionAvoidance) -> list[FailureDiagnosis]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `failure`: `MotionViolatedCollisionAvoidance`

**Returns:** `list[FailureDiagnosis]` — One diagnosis per run moving a body the failure reports as too close to another.

**Implementation Details:**
- Mutates state: `self.colliding_degrees_of_freedom`, `self.colliding_nodes`
- Key calls: `self.diagnose_run`, `self.runs.latest_run_of_node`, `self.active_runs_moving`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FailureDiagnoser._`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L229-L237`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L229-L237) (9 LOC)

```python
@diagnose_reported_runs.register
@called_positionally
def _(self, failure: EmptyUnderspecified) -> list[FailureDiagnosis]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `failure`: `EmptyUnderspecified`

**Returns:** `list[FailureDiagnosis]` — The diagnosis of the statement that ran out of candidates.

**Implementation Details:**
- Key calls: `self.diagnose_run`, `self.runs.latest_run_of_node`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FailureDiagnoser.diagnose_node`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L239-L244`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L239-L244) (6 LOC)

```python
def diagnose_node(self, *, node: StatechartNode) -> FailureDiagnosis
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node whose latest run failed.

**Returns:** `FailureDiagnosis` — Why it failed.

**Implementation Details:**
- Key calls: `self.diagnose_run`, `self.runs.latest_run_of_node`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:170 (RecoveryByRootCause.recover)`

#### `FailureDiagnoser.innermost_failed_runs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L246-L259`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L246-L259) (14 LOC)

```python
def innermost_failed_runs(self) -> list[NodeRun]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[NodeRun]` — The failed runs no failed run of a node they hold explains and no later run of their node replaced, the earliest first.

**Implementation Details:**
- Key calls: `sorted`, `self.failed_runs_below`, `self.runs.latest_run_of_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:186 (FailureDiagnoser.diagnose_reported_runs)`

#### `FailureDiagnoser.failed_runs_below`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L261-L277`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L261-L277) (17 LOC)

```python
def failed_runs_below(self, *, run: NodeRun) -> list[NodeRun]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `NodeRun` — A run.

**Returns:** `list[NodeRun]` — The failed runs of nodes below `run`'s node within it, the earliest first.

**Implementation Details:**
- Key calls: `sorted`, `run.contains`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:257 (FailureDiagnoser.innermost_failed_runs)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:316 (FailureDiagnoser.failure_origin_of)`

#### `FailureDiagnoser.active_runs_moving`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L279-L304`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L279-L304) (26 LOC)

```python
def active_runs_moving(self, *, degrees_of_freedom: frozenset[DegreeOfFreedom]) -> list[NodeRun]
```

**Explanation:** Identifies the node runs that were active at `self.runs.newest_tick` and command at least one degree of freedom (`moved_degrees_of_freedom` non-empty). It filters those active runs to the subset whose moved DoFs intersect the given colliding `degrees_of_freedom`, falling back to all active moving runs if no direct DoF overlap is found.

**Parameters:**
- `degrees_of_freedom`: `frozenset[DegreeOfFreedom]` — The degrees of freedom that moved bodies that came too close to each other.

**Returns:** `list[NodeRun]` — The runs active at the newest tick that move one of them, or every active run that moves anything if none does.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:218 (FailureDiagnoser._)`

#### `FailureDiagnoser.failure_origin_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L308-L319`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L308-L319) (12 LOC)

```python
def failure_origin_of(self, *, run: NodeRun) -> NodeRun
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `NodeRun` — A run the failure is reported for.

**Returns:** `NodeRun` — The run where the failure started: the earliest failed run below it that no failed run below that one explains, `run` itself if there is none.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self.failure_origin_of`, `self.failed_runs_below`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:327 (FailureDiagnoser.diagnose_run)`

#### `FailureDiagnoser.diagnose_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L321-L336`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L321-L336) (16 LOC)

```python
def diagnose_run(self, *, reported_run: NodeRun) -> FailureDiagnosis
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reported_run`: `NodeRun` — A run the failure is reported for.

**Returns:** `FailureDiagnosis` — Why it failed, by the first of `diagnosis_kinds` its origin failed in.

**Implementation Details:**
- Key calls: `NodeFailedOnItsOwn.diagnose_if_failed_this_way`, `kind.diagnose_if_failed_this_way`, `self.failure_origin_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:186 (FailureDiagnoser.diagnose_reported_runs)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:202 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:223 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:234 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:244 (FailureDiagnoser.diagnose_node)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:487 (FailureDiagnoser.find_causes_shared_by_candidates)`

#### `FailureDiagnoser.edges_from_conditions_that_ended`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L338-L358`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L338-L358) (21 LOC)

```python
def edges_from_conditions_that_ended(self, *, run: NodeRun) -> list[ConditionEdge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `NodeRun` — A run.

**Returns:** `list[ConditionEdge]` — The control edges into `run` from its fail and interrupt conditions that held on the tick it ended.

**Implementation Details:**
- Key calls: `self.causal_graph.edges_into_run`, `isinstance`, `condition.was_true_at_tick`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:461 (FailureDiagnoser.find_causes_of_failing_condition)`, `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:259 (NodeFailedByACondition.diagnose_if_failed_this_way)`

#### `FailureDiagnoser.find_causes_of_stall`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L362-L425`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L362-L425) (64 LOC)

```python
def find_causes_of_stall(self, *, stalled: NodeRun) -> tuple[list[RootCause], StallCounterfactual | None]
```

**Explanation:** Diagnoses why a motion task run `stalled` stopped converging by checking three ordered hypotheses. First, it looks for concurrent `ConflictEdge` edges overlapping `access.moved_degrees_of_freedom` and returns them immediately if found. Second, it runs each `PositionLimitRetry` against any `blocked_position_limits` for `stalled.node`; if a retry reaches the goal, it blames `last_plan_runs_moving` on the blocked DoFs and returns that counterfactual result. Third, it gathers upstream `WorldStateEdge` causes for read-but-unmovable DoFs (`read - moved_or_held`), sorted latest-first, and validates them via `retry_task_with_chain_from_world_root`, returning no causes if the freed task still stalls.

**Contract (Docstring):** A task stalls when another task drives its degrees of freedom at once, when an
earlier run left a joint it moves at a position limit, or when an earlier run
left degrees of freedom it cannot move where they are. The latter two hold only
if the task, retried with that joint moved back or free to move them, succeeds.

**Parameters:**
- `stalled`: `NodeRun` — The run that stopped approaching its goal.

**Returns:** `tuple[list[RootCause], StallCounterfactual | None]` — The runs that made it stall, the most likely first, and what trying it free of what an earlier run left showed, None if that was not asked.

**Implementation Details:**
- Key calls: `retry_task_with_chain_from_world_root`, `RootCause`, `self.sorted_by_latest_cause`, `isinstance`, `retry.try_in`, `self.last_plan_runs_moving`, `frozenset`, `self.causal_graph.edges_into_run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:172 (TaskStalled.diagnose_if_failed_this_way)`

#### `FailureDiagnoser.find_causes_of_collision`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L427-L439`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L427-L439) (13 LOC)

```python
def find_causes_of_collision(self, *, colliding: NodeRun) -> list[RootCause]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `colliding`: `NodeRun` — A run moving a body that came too close to another.

**Returns:** `list[RootCause]` — The last runs before it that moved a degree of freedom moving one of the bodies that came too close, among those it does not drive itself.

**Implementation Details:**
- Key calls: `self.last_plan_runs_moving`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:216 (TaskCollided.diagnose_if_failed_this_way)`

#### `FailureDiagnoser.find_causes_of_observation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L441-L452`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L441-L452) (12 LOC)

```python
def find_causes_of_observation(self, *, run: NodeRun) -> list[RootCause]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `NodeRun` — A run that failed on what it observed or aimed for.

**Returns:** `list[RootCause]` — The runs that left what it read where it was, the latest first.

**Implementation Details:**
- Key calls: `RootCause`, `self.sorted_by_latest_cause`, `self.causal_graph.edges_into_run`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:462 (FailureDiagnoser.find_causes_of_failing_condition)`, `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:286 (NodeFailedOnItsOwn.diagnose_if_failed_this_way)`

#### `FailureDiagnoser.find_causes_of_failing_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L454-L475`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L454-L475) (22 LOC)

```python
def find_causes_of_failing_condition(self, *, run: NodeRun) -> list[RootCause]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `NodeRun` — A run a fail or interrupt condition ended.

**Returns:** `list[RootCause]` — The runs that caused what the condition read, through the nodes it read; a read node that nothing else explains is the cause itself.

**Implementation Details:**
- Key calls: `self.edges_from_conditions_that_ended`, `self.find_causes_of_observation`, `root_causes.append`, `RootCause`, `root_causes.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:264 (NodeFailedByACondition.diagnose_if_failed_this_way)`

#### `FailureDiagnoser.find_causes_shared_by_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L477-L512`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L477-L512) (36 LOC)

```python
def find_causes_shared_by_candidates(self, *, statement: NodeRun) -> list[RootCause]
```

**Explanation:** Computes root causes for an exhausted `StatementNode` run by collecting diagnosed `root_causes` for every failed child run executed directly under `statement` together with causes extracted from all `failed_trials_during(statement)` via `find_causes_of_trial`. It computes the intersection of causing nodes shared across all failed candidates; if a non-empty shared set exists it keeps only those shared causes (otherwise all collected causes) and deduplicates by `causing_run`.

**Parameters:**
- `statement`: `NodeRun` — A run of a statement that ran out of candidates.

**Returns:** `list[RootCause]` — The causes every failed candidate shares, whether it failed in the plan or in its trial, or the causes of any of them if they share none.

**Implementation Details:**
- Key calls: `list`, `{root.causing_run: root for root in kept}.values`, `set.intersection`, `set`, `self.diagnose_run`, `statement.contains`, `self.find_causes_of_trial`, `self.failed_trials_during`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:239 (StatementRanOutOfCandidates.diagnose_if_failed_this_way)`

#### `FailureDiagnoser.failed_trials_during`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L514-L527`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L514-L527) (14 LOC)

```python
def failed_trials_during(self, *, statement: NodeRun) -> list[FailedTrial]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `NodeRun` — A run of a statement.

**Returns:** `list[FailedTrial]` — The failed trials that tried candidates of the statement during this run.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:497 (FailureDiagnoser.find_causes_shared_by_candidates)`

#### `FailureDiagnoser.find_causes_of_trial`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L529-L562`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L529-L562) (34 LOC)

```python
def find_causes_of_trial(self, *, failed_trial: FailedTrial, statement: NodeRun) -> list[RootCause]
```

**Explanation:** Explains why a candidate failed inside a sandboxed `ActionTrial` by instantiating an offline `FailureDiagnoser` over `failed_trial.statechart` without re-running any trials. For each diagnosis whose failure has no internal `root_causes` within the trial itself, it inspects the trial origin node's `WorldAccess`, asks `diagnosis.degrees_of_freedom_left_by_earlier_nodes(access=access)` which DoFs came from the pre-trial world state, and maps those DoFs back to the real plan's earlier runs via `self.last_plan_runs_moving`.

**Contract (Docstring):** A trial starts from the world the plan left, so what it read and no node of its
own changed was left by the plan's runs before the statement. Only the recorded
history of the trial is read; no trial runs again.

**Parameters:**
- `failed_trial`: `FailedTrial` — A failed trial of a candidate of `statement`.
- `statement`: `NodeRun` — The run of the statement.

**Returns:** `list[RootCause]` — The runs of the plan that left what the trial read, for every failure of the trial no node of its own explains.

**Implementation Details:**
- Key calls: `trial_diagnoser.diagnose_failure`, `root_causes.extend`, `self.last_plan_runs_moving`, `diagnosis.degrees_of_freedom_left_by_earlier_nodes`, `FailureDiagnoser`, `RunCausalGraph.from_statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:494 (FailureDiagnoser.find_causes_shared_by_candidates)`

#### `FailureDiagnoser.last_plan_runs_moving`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L564-L593`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L564-L593) (30 LOC)

```python
def last_plan_runs_moving(self, *, degrees_of_freedom: frozenset[DegreeOfFreedom], statement: NodeRun) -> list[RootCause]
```

**Explanation:** Maps a set of `DegreeOfFreedom` instances (potentially originating from a copied trial world) back to the real plan's causal history by querying `self.causal_graph.world_changes.last_run_that_moved` by `degree_of_freedom.id` prior to `statement`. It groups the matched DoFs by their last moving `NodeRun` and wraps each mover in a `RootCause` connected to `statement` via a synthetic `WorldStateEdge`.

**Parameters:**
- `degrees_of_freedom`: `frozenset[DegreeOfFreedom]` — Degrees of freedom of a copy of the plan's world.
- `statement`: `NodeRun` — A run of the plan.

**Returns:** `list[RootCause]` — The last runs of the plan before `statement` that moved them, matched by their ids.

**Implementation Details:**
- Key calls: `RootCause`, `WorldStateEdge`, `frozenset`, `left_by.items`, `changes.last_run_that_moved`, `left_by.setdefault(mover, set()).add`, `left_by.setdefault`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:406 (FailureDiagnoser.find_causes_of_stall)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:433 (FailureDiagnoser.find_causes_of_collision)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:555 (FailureDiagnoser.find_causes_of_trial)`

#### `FailureDiagnoser.sorted_by_latest_cause`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:L596-L600`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py#L596-L600) (5 LOC)

```python
@staticmethod
def sorted_by_latest_cause(*, edges: list[CausalEdge]) -> list[CausalEdge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `edges`: `list[CausalEdge]`

**Returns:** `list[CausalEdge]` — `edges`, those from the latest cause first.

**Implementation Details:**
- Key calls: `sorted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:415 (FailureDiagnoser.find_causes_of_stall)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:448 (FailureDiagnoser.find_causes_of_observation)`
