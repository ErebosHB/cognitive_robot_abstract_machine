[Master Index](../../../../../README.md) / [Package Guide (`coraplex`)](../../../../README.md)

# Module `coraplex.plans.failure_diagnosis.exceptions`

- **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py) (291 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 7 classes, 0 top-level functions, 20 total functions/methods (20 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Verdict` enum and the `FailureDiagnosis` exception hierarchy (`TaskStalled`, `TaskCollided`, `StatementRanOutOfCandidates`, `NodeFailedByACondition`, `NodeFailedOnItsOwn`) representing structured causal explanations of plan failures. Each diagnosis subclass provides a `diagnose_if_failed_this_way` matcher, a verb-phrase `failure_description`, and structured multi-line reporting (`report_lines`, `error_message`, `suggest_correction`) that traces ranked `RootCause` edges back to enclosing `Action` names.

> **Module docstring:** The diagnoses of a plan failure: each says how the run where the failure started failed,
and which other runs caused it.

## Contents

- **Classes:** [`Verdict`](#class-verdict) (0 methods), [`FailureDiagnosis`](#class-failurediagnosis) (8 methods), [`TaskStalled`](#class-taskstalled) (4 methods), [`TaskCollided`](#class-taskcollided) (2 methods), [`StatementRanOutOfCandidates`](#class-statementranoutofcandidates) (2 methods), [`NodeFailedByACondition`](#class-nodefailedbyacondition) (2 methods), [`NodeFailedOnItsOwn`](#class-nodefailedonitsown) (2 methods)

## Classes

### Class `Verdict`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L30-L37`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L30-L37) | **Bases:** `StrEnum` | **Class references:** 4 prod, 6 test

What a diagnosis could say about the cause.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FailureDiagnosis`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L44-L147`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L44-L147) | **Bases:** `PlanFailure`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 4 test

Why a run of a plan failed, in terms of other runs.

Each subclass is one way the run where the failure started can fail.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reported_run` | `NodeRun` | *(required)* | The run the failure was reported for. |
| `origin_run` | `NodeRun` | *(required)* | The run where the failure started. |
| `root_causes` | `list[RootCause]` | *(required)* | The runs that caused the failure, the most likely first. |

#### `FailureDiagnosis.diagnose_if_failed_this_way`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L68-L77`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L68-L77) (10 LOC)

```python
@classmethod
@abstractmethod
def diagnose_if_failed_this_way(cls, *, reported_run: NodeRun, origin_run: NodeRun, diagnoser: FailureDiagnoser) -> Self | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `reported_run`: `NodeRun` — A run a failure is reported for.
- `origin_run`: `NodeRun` — The run where that failure started.
- `diagnoser`: `FailureDiagnoser` — The diagnoser of the statechart the runs belong to.

**Returns:** `Self | None` — The diagnosis of the failure if `origin_run` failed this way, else None.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.exceptions.TaskStalled.diagnose_if_failed_this_way`, `coraplex.plans.failure_diagnosis.exceptions.TaskCollided.diagnose_if_failed_this_way`, `coraplex.plans.failure_diagnosis.exceptions.StatementRanOutOfCandidates.diagnose_if_failed_this_way`, `coraplex.plans.failure_diagnosis.exceptions.NodeFailedByACondition.diagnose_if_failed_this_way`, `coraplex.plans.failure_diagnosis.exceptions.NodeFailedOnItsOwn.diagnose_if_failed_this_way`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:329 (FailureDiagnoser.diagnose_run)`

#### `FailureDiagnosis.failure_description`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L81-L84`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L81-L84) (4 LOC)

```python
@classproperty
@abstractmethod
def failure_description(cls) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — How the origin failed, as the verb phrase following it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.exceptions.TaskStalled.failure_description`, `coraplex.plans.failure_diagnosis.exceptions.TaskCollided.failure_description`, `coraplex.plans.failure_diagnosis.exceptions.StatementRanOutOfCandidates.failure_description`, `coraplex.plans.failure_diagnosis.exceptions.NodeFailedByACondition.failure_description`, `coraplex.plans.failure_diagnosis.exceptions.NodeFailedOnItsOwn.failure_description`
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:126 (FailureDiagnosis.report_lines)`

#### `FailureDiagnosis.verdict`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L87-L96`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L87-L96) (10 LOC)

```python
@property
def verdict(self) -> Verdict
```

**Explanation:** Computes and returns the `verdict` value via `len`.

**Returns:** `Verdict` — What this diagnosis could say about the cause.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:134 (FailureDiagnosis.error_message)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:282 (test_a_stalled_reach_is_blamed_on_the_navigation_that_placed_the_base)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:320 (test_a_failed_gripper_check_is_blamed_on_the_action_that_closed_that_gripper)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:471 (test_a_step_failing_on_its_own_inside_a_handled_pick_up_is_its_own_origin)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:550 (test_a_goal_out_of_reach_from_anywhere_is_blamed_on_no_other_node)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:921 (test_a_turn_stalled_at_a_limit_the_joint_started_at_is_blamed_on_no_other_node)`

#### `FailureDiagnosis.degrees_of_freedom_left_by_earlier_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L98-L106`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L98-L106) (9 LOC)

```python
def degrees_of_freedom_left_by_earlier_nodes(self, *, access: WorldAccess) -> frozenset[DegreeOfFreedom]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `access`: `WorldAccess` — What the node of `origin_run` does to the world.

**Returns:** `frozenset[DegreeOfFreedom]` — What `origin_run` read whose state its statechart was given from before it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.exceptions.TaskStalled.degrees_of_freedom_left_by_earlier_nodes`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:556 (FailureDiagnoser.find_causes_of_trial)`

#### `FailureDiagnosis.describe_run`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L109-L117`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L109-L117) (9 LOC)

```python
@staticmethod
def describe_run(*, run: NodeRun) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `NodeRun` — A run.

**Returns:** `str` — `run`, with the action holding its node if that is another node.

**Implementation Details:**
- Key calls: `str`, `Action.enclosing_action_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:125 (FailureDiagnosis.report_lines)`, `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:124 (FailureDiagnosis.report_lines)`, `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:136 (FailureDiagnosis.error_message)`

#### `FailureDiagnosis.report_lines`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L119-L127`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L119-L127) (9 LOC)

```python
def report_lines(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — The reported run, the origin run and how it failed, one per line.

**Implementation Details:**
- Key calls: `self.describe_run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.exceptions.TaskStalled.report_lines`
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:134 (FailureDiagnosis.error_message)`, `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:195 (TaskStalled.report_lines)`

#### `FailureDiagnosis.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L129-L142`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L129-L142) (14 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — The reported run, the origin run and how it failed, the verdict and each cause with the edges from it to the origin run, one per line.

**Implementation Details:**
- Key calls: `'\n'.join`, `enumerate`, `lines.append`, `self.describe_run`, `lines.extend`, `edge.describe_relation`, `self.report_lines`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `FailureDiagnosis.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L144-L147`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L144-L147) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TaskStalled`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L154-L198`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L154-L198) | **Bases:** `FailureDiagnosis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

The origin is a motion task that stopped approaching its goal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `counterfactual` | `StallCounterfactual \| None` | `None` | What trying the task again, free to move what an earlier node left or with its joints moved away from the position limits blocking it, showed; None if it was not tried again. |

#### `TaskStalled.diagnose_if_failed_this_way`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L167-L178`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L167-L178) (12 LOC)

```python
@classmethod
def diagnose_if_failed_this_way(cls, *, reported_run: NodeRun, origin_run: NodeRun, diagnoser: FailureDiagnoser) -> Self | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reported_run`: `NodeRun` — A run a failure is reported for.
- `origin_run`: `NodeRun` — The run where that failure started.
- `diagnoser`: `FailureDiagnoser` — The diagnoser of the statechart the runs belong to.

**Returns:** `Self | None` — The diagnosis of the failure if `origin_run` failed this way, else None.

**Implementation Details:**
- Key calls: `cls`, `diagnoser.find_causes_of_stall`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.diagnose_if_failed_this_way`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:329 (FailureDiagnoser.diagnose_run)`

#### `TaskStalled.failure_description`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L181-L182`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L181-L182) (2 LOC)

```python
@classproperty
def failure_description(cls) -> str
```

**Explanation:** Class-level property returning `'stopped approaching its goal'`.

**Returns:** `str` — How the origin failed, as the verb phrase following it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description`

#### `TaskStalled.degrees_of_freedom_left_by_earlier_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L184-L192`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L184-L192) (9 LOC)

```python
def degrees_of_freedom_left_by_earlier_nodes(self, *, access: WorldAccess) -> frozenset[DegreeOfFreedom]
```

**Explanation:** Differs from
`FailureDiagnosis.degrees_of_freedom_left_by_earlier_nodes` in leaving
out what the task moves or holds itself.

**Parameters:**
- `access`: `WorldAccess` — What the node of `origin_run` does to the world.

**Returns:** `frozenset[DegreeOfFreedom]` — What `origin_run` read whose state its statechart was given from before it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.degrees_of_freedom_left_by_earlier_nodes`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:556 (FailureDiagnoser.find_causes_of_trial)`

#### `TaskStalled.report_lines`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L194-L198`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L194-L198) (5 LOC)

```python
def report_lines(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — The reported run, the origin run and how it failed, one per line.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `lines.append`, `super().report_lines`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.report_lines) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.report_lines`

### Class `TaskCollided`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L202-L221`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L202-L221) | **Bases:** `FailureDiagnosis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The origin moved bodies closer to each other than collision avoidance allows.

#### `TaskCollided.diagnose_if_failed_this_way`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L208-L217`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L208-L217) (10 LOC)

```python
@classmethod
def diagnose_if_failed_this_way(cls, *, reported_run: NodeRun, origin_run: NodeRun, diagnoser: FailureDiagnoser) -> Self | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reported_run`: `NodeRun` — A run a failure is reported for.
- `origin_run`: `NodeRun` — The run where that failure started.
- `diagnoser`: `FailureDiagnoser` — The diagnoser of the statechart the runs belong to.

**Returns:** `Self | None` — The diagnosis of the failure if `origin_run` failed this way, else None.

**Implementation Details:**
- Key calls: `cls`, `diagnoser.find_causes_of_collision`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.diagnose_if_failed_this_way`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:329 (FailureDiagnoser.diagnose_run)`

#### `TaskCollided.failure_description`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L220-L221`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L220-L221) (2 LOC)

```python
@classproperty
def failure_description(cls) -> str
```

**Explanation:** Class-level property returning `'brought bodies closer than collision avoidance allows'`.

**Returns:** `str` — How the origin failed, as the verb phrase following it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description`

### Class `StatementRanOutOfCandidates`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L225-L246`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L225-L246) | **Bases:** `FailureDiagnosis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The origin is an underspecified statement none of whose candidates succeeded.

#### `StatementRanOutOfCandidates.diagnose_if_failed_this_way`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L231-L242`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L231-L242) (12 LOC)

```python
@classmethod
def diagnose_if_failed_this_way(cls, *, reported_run: NodeRun, origin_run: NodeRun, diagnoser: FailureDiagnoser) -> Self | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reported_run`: `NodeRun` — A run a failure is reported for.
- `origin_run`: `NodeRun` — The run where that failure started.
- `diagnoser`: `FailureDiagnoser` — The diagnoser of the statechart the runs belong to.

**Returns:** `Self | None` — The diagnosis of the failure if `origin_run` failed this way, else None.

**Implementation Details:**
- Key calls: `cls`, `diagnoser.find_causes_shared_by_candidates`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.diagnose_if_failed_this_way`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:329 (FailureDiagnoser.diagnose_run)`

#### `StatementRanOutOfCandidates.failure_description`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L245-L246`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L245-L246) (2 LOC)

```python
@classproperty
def failure_description(cls) -> str
```

**Explanation:** Class-level property returning `'ran out of candidates to try'`.

**Returns:** `str` — How the origin failed, as the verb phrase following it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description`

### Class `NodeFailedByACondition`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L250-L269`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L250-L269) | **Bases:** `FailureDiagnosis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The origin was failed or interrupted by a condition reading another node.

#### `NodeFailedByACondition.diagnose_if_failed_this_way`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L256-L265`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L256-L265) (10 LOC)

```python
@classmethod
def diagnose_if_failed_this_way(cls, *, reported_run: NodeRun, origin_run: NodeRun, diagnoser: FailureDiagnoser) -> Self | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reported_run`: `NodeRun` — A run a failure is reported for.
- `origin_run`: `NodeRun` — The run where that failure started.
- `diagnoser`: `FailureDiagnoser` — The diagnoser of the statechart the runs belong to.

**Returns:** `Self | None` — The diagnosis of the failure if `origin_run` failed this way, else None.

**Implementation Details:**
- Key calls: `cls`, `diagnoser.find_causes_of_failing_condition`, `diagnoser.edges_from_conditions_that_ended`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.diagnose_if_failed_this_way`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:329 (FailureDiagnoser.diagnose_run)`

#### `NodeFailedByACondition.failure_description`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L268-L269`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L268-L269) (2 LOC)

```python
@classproperty
def failure_description(cls) -> str
```

**Explanation:** Class-level property returning `'was failed by a condition reading another node'`.

**Returns:** `str` — How the origin failed, as the verb phrase following it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description`

### Class `NodeFailedOnItsOwn`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L273-L291`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L273-L291) | **Bases:** `FailureDiagnosis` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The origin failed on what it observed itself; this way of failing applies to every
origin.

#### `NodeFailedOnItsOwn.diagnose_if_failed_this_way`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L280-L287`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L280-L287) (8 LOC)

```python
@classmethod
def diagnose_if_failed_this_way(cls, *, reported_run: NodeRun, origin_run: NodeRun, diagnoser: FailureDiagnoser) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reported_run`: `NodeRun` — A run a failure is reported for.
- `origin_run`: `NodeRun` — The run where that failure started.
- `diagnoser`: `FailureDiagnoser` — The diagnoser of the statechart the runs belong to.

**Returns:** `Self` — The diagnosis of the failure if `origin_run` failed this way, else None.

**Implementation Details:**
- Key calls: `cls`, `diagnoser.find_causes_of_observation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.diagnose_if_failed_this_way`
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:334 (FailureDiagnoser.diagnose_run)`

#### `NodeFailedOnItsOwn.failure_description`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:L290-L291`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py#L290-L291) (2 LOC)

```python
@classproperty
def failure_description(cls) -> str
```

**Explanation:** Class-level property returning `'failed on what it observed itself'`.

**Returns:** `str` — How the origin failed, as the verb phrase following it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.failure_description`
