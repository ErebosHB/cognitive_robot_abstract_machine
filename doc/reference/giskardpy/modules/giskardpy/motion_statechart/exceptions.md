[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.exceptions`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py) (432 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 17 classes, 0 top-level functions, 32 total functions/methods (32 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `MotionStatechartError` and `DataclassException` hierarchy for statechart construction and runtime failures, including `CollisionViolatedError`, `NoProgressError`, `PositionLimitBlockedError`, `WorldStateArrayReplacedError`, `MissingErrorSignalError`, Griplink validation errors, `ActionClientTypeMismatchError`, `RobotWithoutMobileBaseError`, and `MarkerPublishingThreadEndedError`. Directly consumed cross-package by `coraplex` failure wrappers.

> **Module docstring:** The errors a motion statechart raises while it is built or run.

## Contents

- **Classes:** [`CollisionViolatedError`](#class-collisionviolatederror) (2 methods), [`MotionStatechartError`](#class-motionstatecharterror) (0 methods), [`WorldStateArrayReplacedError`](#class-worldstatearrayreplacederror) (2 methods), [`UnexpectedWorldEntityCountError`](#class-unexpectedworldentitycounterror) (2 methods), [`EmptyGoalStateError`](#class-emptygoalstateerror) (2 methods), [`EmptyDegreesOfFreedomError`](#class-emptydegreesoffreedomerror) (2 methods), [`GoalPointsReferenceFrameMismatchError`](#class-goalpointsreferenceframemismatcherror) (2 methods), [`MissingErrorSignalError`](#class-missingerrorsignalerror) (2 methods), [`NoProgressError`](#class-noprogresserror) (2 methods), [`PositionLimitBlockedError`](#class-positionlimitblockederror) (2 methods), [`InvalidConstraintExpressionShapeError`](#class-invalidconstraintexpressionshapeerror) (2 methods), [`UnknownGriplinkActionError`](#class-unknowngriplinkactionerror) (2 methods), [`NoGriplinkEndpoint`](#class-nogriplinkendpoint) (2 methods), [`GriplinkParameterOutOfRangeError`](#class-griplinkparameteroutofrangeerror) (2 methods), [`ActionClientTypeMismatchError`](#class-actionclienttypemismatcherror) (2 methods), [`RobotWithoutMobileBaseError`](#class-robotwithoutmobilebaseerror) (2 methods), [`MarkerPublishingThreadEndedError`](#class-markerpublishingthreadendederror) (2 methods)

## Classes

### Class `CollisionViolatedError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L32-L51`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L32-L51) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 9 test

Raised when bodies came closer to each other than their collision threshold allows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `violated_collisions` | `list[ViolatedCollision]` | *(required)* | Every collision that came closer than its violated distance. |

#### `CollisionViolatedError.error_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L42-L48`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L42-L48) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats a multi-line message listing every `ViolatedCollision` in `self.violated_collisions` with both body names, their measured closest-point distance, and the violated threshold distance. Invoked cross-package by `coraplex` (`MotionViolatedCollisionAvoidance.error_message`).

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `''.join`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Cross-package callers: `coraplex/src/coraplex/plans/failures.py:151 (MotionViolatedCollisionAvoidance.error_message)`

#### `CollisionViolatedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L50-L51`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L50-L51) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an empty correction hint string for `CollisionViolatedError`, fulfilling the `DataclassException` interface and called cross-package by `coraplex` (`MotionViolatedCollisionAvoidance.suggest_correction`).

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Cross-package callers: `coraplex/src/coraplex/plans/failures.py:154 (MotionViolatedCollisionAvoidance.suggest_correction)`

### Class `MotionStatechartError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L55-L58`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L55-L58) | **Bases:** `StatechartError`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Base class for errors in the motion statechart that concern motion control.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldStateArrayReplacedError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L62-L91`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L62-L91) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the world replaced its state array while a motion statechart was
compiled against it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `compiled_degrees_of_freedom` | `int` | *(required)* | Number of degrees of freedom the motion statechart was compiled against. |
| `current_degrees_of_freedom` | `int` | *(required)* | Number of degrees of freedom the world holds now. |

#### `WorldStateArrayReplacedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L78-L84`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L78-L84) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldStateArrayReplacedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L86-L91`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L86-L91) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnexpectedWorldEntityCountError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L95-L121`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L95-L121) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Raised when a node searches the world for entities and finds a different number than
it can work with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_count` | `int \| str` | *(required)* | The number of entities the node needs, either as a number or as a textual description of the accepted range. |
| `actual_count` | `int` | *(required)* | The number of matching entities that were found in the world. |
| `entity_type` | `type \| str \| tuple[type, ...]` | *(required)* | The type of entity that was searched for. |

#### `UnexpectedWorldEntityCountError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L117-L118`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L117-L118) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnexpectedWorldEntityCountError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L120-L121`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L120-L121) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyGoalStateError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L125-L134`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L125-L134) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a node is given a goal state that names no degree of freedom.

#### `EmptyGoalStateError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L130-L131`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L130-L131) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyGoalStateError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L133-L134`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L133-L134) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyDegreesOfFreedomError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L138-L147`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L138-L147) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a node is explicitly given an empty list of degrees of freedom.

#### `EmptyDegreesOfFreedomError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L143-L144`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L143-L144) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyDegreesOfFreedomError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L146-L147`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L146-L147) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GoalPointsReferenceFrameMismatchError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L151-L171`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L151-L171) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the goal points of a node are expressed in more than one reference
frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_frame_a` | `KinematicStructureEntity` | *(required)* | The reference frame of the first goal point. |
| `reference_frame_b` | `KinematicStructureEntity` | *(required)* | The reference frame that differs from `reference_frame_a`. |

#### `GoalPointsReferenceFrameMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L167-L168`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L167-L168) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GoalPointsReferenceFrameMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L170-L171`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L170-L171) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingErrorSignalError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L175-L190`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L175-L190) | **Bases:** `NodeInitializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when a converging task builds artifacts that carry no error signal.

#### `MissingErrorSignalError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L180-L184`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L180-L184) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingErrorSignalError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L186-L190`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L186-L190) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoProgressError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L194-L220`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L194-L220) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 9 test

Raised when the watched tasks stopped approaching their goal for too long.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `progress_monitor` | `StillProgressing` | *(required)* | The monitor that detected the stall. |
| `stalled_tasks` | `list[ConvergingTask]` | `field(default_factory=list)` | The tasks that had stopped approaching their goal when the stall was detected. |

#### `NoProgressError.error_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L209-L214`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L209-L214) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats an error message naming the stalled tasks in `self.stalled_tasks` (falling back to `progress_monitor.monitored_node.unique_name` if empty) and the `progress_monitor.timeout` duration without progress. Called cross-package by `coraplex` (`MotionMadeNoProgress.error_message`).

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `giskardpy.motion_statechart.exceptions.PositionLimitBlockedError.error_message`
- Cross-package callers: `coraplex/src/coraplex/plans/failures.py:64 (MotionMadeNoProgress.error_message)`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/exceptions.py:245 (PositionLimitBlockedError.error_message)`
- Test references: `test/coraplex_test/test_failure_handling.py:54 (test_a_stalled_motion_reports_what_the_stall_reported)`

#### `NoProgressError.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L216-L220`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L216-L220) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns a diagnostic suggestion advising operators to verify goal reachability, conflicting equal/higher-weight tasks, or active joint limits. Called cross-package by `coraplex` (`MotionMadeNoProgress.suggest_correction`).

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `giskardpy.motion_statechart.exceptions.PositionLimitBlockedError.suggest_correction`
- Cross-package callers: `coraplex/src/coraplex/plans/failures.py:67 (MotionMadeNoProgress.suggest_correction)`
- Test references: `test/coraplex_test/test_failure_handling.py:55 (test_a_stalled_motion_reports_what_the_stall_reported)`

### Class `PositionLimitBlockedError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L224-L257`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L224-L257) | **Bases:** `NoProgressError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 11 test

Raised when the watched tasks stopped approaching their goal while degrees of
freedom lie at position limits that the tasks would have them move past.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `blocked_position_limits` | `list[BlockedPositionLimit]` | *(required)* | Every position limit blocking a stalled task, with the task it blocks. |

#### `PositionLimitBlockedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L235-L245`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L235-L245) (11 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Extends `NoProgressError.error_message` with the blocking limits.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().error_message`, `super`, `'; '.join`, `blocked_limit.side.name.lower`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.exceptions.NoProgressError.error_message, krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.exceptions.NoProgressError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PositionLimitBlockedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L247-L257`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L247-L257) (11 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Replaces the guesses of `NoProgressError.suggest_correction` with a
correction for the limits known to block the motion.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.exceptions.NoProgressError.suggest_correction, krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.exceptions.NoProgressError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidConstraintExpressionShapeError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L261-L276`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L261-L276) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Raised when a constraint expression is not a scalar.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `actual_shape` | `list[int]` | *(required)* | The shape of the offending expression. |

#### `InvalidConstraintExpressionShapeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L271-L273`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L271-L273) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `' '.join`, `map`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidConstraintExpressionShapeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L275-L276`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L275-L276) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownGriplinkActionError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L280-L295`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L280-L295) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Raised when a griplink action server task is built for a griplink action it does not
build goals for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message_type` | `type` | *(required)* | The griplink action the task was built with. |

#### `UnknownGriplinkActionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L291-L292`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L291-L292) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownGriplinkActionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L294-L295`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L294-L295) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoGriplinkEndpoint`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L299-L324`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L299-L324) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a gripper state has no griplink action server endpoint to command it on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The gripper whose state is to be commanded. |
| `state_type` | `GripperState` | *(required)* | The gripper state no griplink endpoint serves. |

#### `NoGriplinkEndpoint.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L314-L318`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L314-L318) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoGriplinkEndpoint.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L320-L324`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L320-L324) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GriplinkParameterOutOfRangeError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L328-L360`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L328-L360) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a griplink parameter lies outside the interval the gripper accepts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameter_name` | `str` | *(required)* | The name of the offending parameter. |
| `value` | `float` | *(required)* | The value the parameter was given. |
| `lower_bound` | `float` | *(required)* | The smallest value the gripper accepts. |
| `upper_bound` | `float` | *(required)* | The largest value the gripper accepts. |

#### `GriplinkParameterOutOfRangeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L353-L357`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L353-L357) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GriplinkParameterOutOfRangeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L359-L360`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L359-L360) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ActionClientTypeMismatchError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L364-L393`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L364-L393) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when an action topic is requested with a different message type than the one
its cached action client was created with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_topic` | `str` | *(required)* | The action topic that was requested with two different message types. |
| `existing_message_type` | `type` | *(required)* | The message type the cached action client for this topic was created with. |
| `requested_message_type` | `type` | *(required)* | The message type that was requested for this topic instead. |

#### `ActionClientTypeMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L385-L390`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L385-L390) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ActionClientTypeMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L392-L393`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L392-L393) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RobotWithoutMobileBaseError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L397-L411`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L397-L411) | **Bases:** `MotionStatechartError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a goal is to drive the mobile base of a robot that has none.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | *(required)* | The robot without a mobile base. |

#### `RobotWithoutMobileBaseError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L407-L408`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L407-L408) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RobotWithoutMobileBaseError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L410-L411`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L410-L411) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MarkerPublishingThreadEndedError`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L415-L432`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L415-L432) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when markers are submitted for publishing after the thread publishing them
ended because publishing raised; the exception it raised is the cause.

#### `MarkerPublishingThreadEndedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L421-L425`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L421-L425) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MarkerPublishingThreadEndedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/exceptions.py:L427-L432`](../../../../../../giskardpy/src/giskardpy/motion_statechart/exceptions.py#L427-L432) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
