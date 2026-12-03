[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.plans.failures`

- **Source:** [`coraplex/src/coraplex/plans/failures.py`](../../../../../../coraplex/src/coraplex/plans/failures.py) (302 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 11 classes, 0 top-level functions, 23 total functions/methods (23 active, 0 test-only, 0 unreferenced)

## Overview

Defines `PlanFailure` (subclassing `cramph.exceptions.ExecutionFailure`) and all recoverable runtime plan failure dataclasses reported when a motion or grounding attempt does not succeed. It wraps low-level GiskardPy/QP errors (`MotionMadeNoProgress`, `MotionViolatedCollisionAvoidance`, `MotionWasInfeasible`), simulation timeouts (`MotionExceededSimulationTimeLimit`), underspecified candidate exhaustion (`EmptyUnderspecified`, `CandidateLimitReached`), and navigation/manipulation failures (`RobotInCollision`, `NavigationGoalNotReachedError`, `BodyUnfetchable`, `EndEffectorDidNotReachTarget`) so plans and trials can catch `PlanFailure` uniformly.

> **Module docstring:** The failures a plan reports when it cannot go on, or when an attempt did not work.

## Contents

- **Classes:** [`PlanFailure`](#class-planfailure) (2 methods), [`MotionMadeNoProgress`](#class-motionmadenoprogress) (2 methods), [`MotionExceededSimulationTimeLimit`](#class-motionexceededsimulationtimelimit) (2 methods), [`MotionViolatedCollisionAvoidance`](#class-motionviolatedcollisionavoidance) (3 methods), [`MotionWasInfeasible`](#class-motionwasinfeasible) (2 methods), [`EmptyUnderspecified`](#class-emptyunderspecified) (2 methods), [`CandidateLimitReached`](#class-candidatelimitreached) (2 methods), [`RobotInCollision`](#class-robotincollision) (2 methods), [`NavigationGoalNotReachedError`](#class-navigationgoalnotreachederror) (2 methods), [`BodyUnfetchable`](#class-bodyunfetchable) (2 methods), [`EndEffectorDidNotReachTarget`](#class-endeffectordidnotreachtarget) (2 methods)

## Classes

### Class `PlanFailure`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L29-L40`](../../../../../../coraplex/src/coraplex/plans/failures.py#L29-L40) | **Bases:** `ExecutionFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 24 prod, 23 test

Base class for all exceptions that are related to plan errors.

Can also be raised directly as a generic plan failure.

#### `PlanFailure.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L36-L37`](../../../../../../coraplex/src/coraplex/plans/failures.py#L36-L37) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `coraplex.exceptions.MotionDidNotFinish.error_message`, `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.error_message`, `coraplex.plans.failures.MotionMadeNoProgress.error_message`, `coraplex.plans.failures.MotionExceededSimulationTimeLimit.error_message`, `coraplex.plans.failures.MotionViolatedCollisionAvoidance.error_message`, `coraplex.plans.failures.MotionWasInfeasible.error_message`, `coraplex.plans.failures.EmptyUnderspecified.error_message`, `coraplex.plans.failures.CandidateLimitReached.error_message` (+4 more)
- Test references: `test/coraplex_test/test_failure_handling.py:54 (test_a_stalled_motion_reports_what_the_stall_reported)`

#### `PlanFailure.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L39-L40`](../../../../../../coraplex/src/coraplex/plans/failures.py#L39-L40) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `coraplex.exceptions.MotionDidNotFinish.suggest_correction`, `coraplex.plans.failure_diagnosis.exceptions.FailureDiagnosis.suggest_correction`, `coraplex.plans.failures.MotionMadeNoProgress.suggest_correction`, `coraplex.plans.failures.MotionExceededSimulationTimeLimit.suggest_correction`, `coraplex.plans.failures.MotionViolatedCollisionAvoidance.suggest_correction`, `coraplex.plans.failures.MotionWasInfeasible.suggest_correction`, `coraplex.plans.failures.EmptyUnderspecified.suggest_correction`, `coraplex.plans.failures.CandidateLimitReached.suggest_correction` (+4 more)
- Test references: `test/coraplex_test/test_failure_handling.py:55 (test_a_stalled_motion_reports_what_the_stall_reported)`

### Class `MotionMadeNoProgress`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L47-L67`](../../../../../../coraplex/src/coraplex/plans/failures.py#L47-L67) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 21 test

Raised when a motion stopped approaching its goal.

The chart cancels itself with a
`giskardpy.motion_statechart.exceptions.NoProgressError`, which says this
attempt did not work rather than that the plan cannot go on. Wrapping it where it
crosses into a plan is what lets a plan choose an alternative by catching
`PlanFailure` alone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `no_progress` | `NoProgressError` | *(required)* | The stall the motion reported, which names the tasks that stopped converging. |

#### `MotionMadeNoProgress.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L63-L64`](../../../../../../coraplex/src/coraplex/plans/failures.py#L63-L64) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.no_progress.error_message`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Test references: `test/coraplex_test/test_failure_handling.py:54 (test_a_stalled_motion_reports_what_the_stall_reported)`

#### `MotionMadeNoProgress.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L66-L67`](../../../../../../coraplex/src/coraplex/plans/failures.py#L66-L67) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `self.no_progress.suggest_correction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Test references: `test/coraplex_test/test_failure_handling.py:55 (test_a_stalled_motion_reports_what_the_stall_reported)`

### Class `MotionExceededSimulationTimeLimit`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L71-L97`](../../../../../../coraplex/src/coraplex/plans/failures.py#L71-L97) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 7 test

Raised when a simulated plan ran for longer than the actions it started are allowed
to take together.

The chart's stall monitor ends a motion that stopped approaching its goal, but one
that keeps creeping towards it, or that is held and so never counts as stalled,
would tick forever without this limit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `time_limit` | `timedelta` | *(required)* | The simulated time the plan was allowed. |

#### `MotionExceededSimulationTimeLimit.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L86-L90`](../../../../../../coraplex/src/coraplex/plans/failures.py#L86-L90) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.time_limit.total_seconds`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MotionExceededSimulationTimeLimit.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L92-L97`](../../../../../../coraplex/src/coraplex/plans/failures.py#L92-L97) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MotionViolatedCollisionAvoidance`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L101-L154`](../../../../../../coraplex/src/coraplex/plans/failures.py#L101-L154) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 6 test

Raised when a motion brought bodies closer to each other than collision avoidance
allows.

Like `MotionMadeNoProgress`, this says the attempt did not work from where it
started rather than that the plan cannot go on, so a plan can try another candidate
by catching `PlanFailure` alone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `violation` | `CollisionViolatedError` | *(required)* | The violation the motion reported, which names the body pairs that came too close. |
| `degrees_of_freedom_moving_colliding_bodies` | `frozenset[DegreeOfFreedom]` | `frozenset()` | The degrees of freedom that moved one of the bodies that came too close relative to the root of the world, when the violation was reported; empty if not known. |

#### `MotionViolatedCollisionAvoidance.from_violation_in_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L123-L148`](../../../../../../coraplex/src/coraplex/plans/failures.py#L123-L148) (26 LOC)

```python
@classmethod
def from_violation_in_world(cls, *, violation: CollisionViolatedError, world: World) -> Self
```

**Explanation:** Classmethod constructor that wraps a GiskardPy `CollisionViolatedError` together with the causal degrees of freedom moving the colliding bodies in `world`. It collects every unique `body_a` and `body_b` from `violation.violated_collisions`, traverses `world.compute_chain_of_connections(world.root, body)` for each body, and stores the union of connection `dofs` in `degrees_of_freedom_moving_colliding_bodies` for collision root-cause diagnosis.

**Parameters:**
- `violation`: `CollisionViolatedError` — The violation a motion in `world` reported.
- `world`: `World` — The world the motion ran in.

**Returns:** `Self` — The failure, with the degrees of freedom that move the bodies that came too close in `world` as it is now.

**Implementation Details:**
- Key calls: `cls`, `frozenset`, `world.compute_chain_of_connections`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:351 (PlanExecutor.attempt)`

#### `MotionViolatedCollisionAvoidance.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L150-L151`](../../../../../../coraplex/src/coraplex/plans/failures.py#L150-L151) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.violation.error_message`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MotionViolatedCollisionAvoidance.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L153-L154`](../../../../../../coraplex/src/coraplex/plans/failures.py#L153-L154) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `self.violation.suggest_correction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MotionWasInfeasible`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L158-L177`](../../../../../../coraplex/src/coraplex/plans/failures.py#L158-L177) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the motion controller found no motion that satisfies every constraint at
once, such as when a motion starts closer to something than collision avoidance
allows.

Like `MotionMadeNoProgress`, this says the attempt did not work from where it
started rather than that the plan cannot go on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `infeasibility` | `InfeasibleException` | *(required)* | The infeasibility the solver reported. |

#### `MotionWasInfeasible.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L173-L174`](../../../../../../coraplex/src/coraplex/plans/failures.py#L173-L174) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.infeasibility.error_message`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MotionWasInfeasible.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L176-L177`](../../../../../../coraplex/src/coraplex/plans/failures.py#L176-L177) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `self.infeasibility.suggest_correction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyUnderspecified`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L181-L195`](../../../../../../coraplex/src/coraplex/plans/failures.py#L181-L195) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 13 test

Raised when an underspecified statement yields no action that succeeds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node whose statement ran out of actions. |

#### `EmptyUnderspecified.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L191-L192`](../../../../../../coraplex/src/coraplex/plans/failures.py#L191-L192) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `coraplex.plans.failures.CandidateLimitReached.error_message`

#### `EmptyUnderspecified.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L194-L195`](../../../../../../coraplex/src/coraplex/plans/failures.py#L194-L195) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `coraplex.plans.failures.CandidateLimitReached.suggest_correction`

### Class `CandidateLimitReached`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L199-L220`](../../../../../../coraplex/src/coraplex/plans/failures.py#L199-L220) | **Bases:** `EmptyUnderspecified` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an underspecified step has tried as many candidates as it may without
one of them succeeding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `candidate_limit` | `int` | *(required)* | How many candidates it was allowed to try. |

#### `CandidateLimitReached.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L210-L214`](../../../../../../coraplex/src/coraplex/plans/failures.py#L210-L214) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.EmptyUnderspecified.error_message`, `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CandidateLimitReached.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L216-L220`](../../../../../../coraplex/src/coraplex/plans/failures.py#L216-L220) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.EmptyUnderspecified.suggest_correction`, `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RobotInCollision`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L224-L233`](../../../../../../coraplex/src/coraplex/plans/failures.py#L224-L233) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Thrown when the robot is in collision with the environment.

#### `RobotInCollision.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L229-L230`](../../../../../../coraplex/src/coraplex/plans/failures.py#L229-L230) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RobotInCollision.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L232-L233`](../../../../../../coraplex/src/coraplex/plans/failures.py#L232-L233) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NavigationGoalNotReachedError`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L237-L256`](../../../../../../coraplex/src/coraplex/plans/failures.py#L237-L256) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Thrown when the navigation goal is not reached.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `current_pose` | `Pose` | *(required)* | The current pose of the robot. |
| `goal_pose` | `Pose` | *(required)* | The goal pose of the robot. |

#### `NavigationGoalNotReachedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L252-L253`](../../../../../../coraplex/src/coraplex/plans/failures.py#L252-L253) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NavigationGoalNotReachedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L255-L256`](../../../../../../coraplex/src/coraplex/plans/failures.py#L255-L256) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `BodyUnfetchable`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L260-L279`](../../../../../../coraplex/src/coraplex/plans/failures.py#L260-L279) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when a body cannot be fetched from an arm.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body that cannot be fetched. |
| `arm` | `Arm` | *(required)* | The arm from which the body cannot be fetched. |

#### `BodyUnfetchable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L275-L276`](../../../../../../coraplex/src/coraplex/plans/failures.py#L275-L276) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `BodyUnfetchable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L278-L279`](../../../../../../coraplex/src/coraplex/plans/failures.py#L278-L279) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EndEffectorDidNotReachTarget`

**Source:** [`coraplex/src/coraplex/plans/failures.py:L283-L302`](../../../../../../coraplex/src/coraplex/plans/failures.py#L283-L302) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when an end effector did not reach its target during a motion.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector that did not reach its target. |
| `target` | `Pose` | *(required)* | The target pose that the end effector did not reach. |

#### `EndEffectorDidNotReachTarget.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L298-L299`](../../../../../../coraplex/src/coraplex/plans/failures.py#L298-L299) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EndEffectorDidNotReachTarget.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failures.py:L301-L302`](../../../../../../coraplex/src/coraplex/plans/failures.py#L301-L302) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
