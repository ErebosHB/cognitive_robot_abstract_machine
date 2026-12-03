[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.exceptions`

- **Source:** [`coraplex/src/coraplex/exceptions.py`](../../../../../coraplex/src/coraplex/exceptions.py) (376 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 19 classes, 0 top-level functions, 34 total functions/methods (34 active, 0 test-only, 0 unreferenced)

## Overview

Defines cross-cutting `DataclassException` and `PlanFailure` error types raised across `coraplex`: plan execution lifecycle guards (`PlanNotCompiled`, `DebuggingWithoutRosNode`, `MotionDidNotFinish`), transformation structural validation errors (`CannotMatchOnType`, `ClosingGoalNotFound`, `ReachHasNoFinalApproach`, `GraspHasNoClosingGoal`, `ToolPathNotFound`), action input/geometry errors (`MissingWaypoints`, `WipingTargetMissing`, `MissingToolFrame`), perception error hierarchy (`PerceptionException`, `PerceptionExceptionWithSemanticAnnotation`, `PerceivedObjectNotInWorld`, `AmbiguousDetection`, `UnidentifiedDetections`, `PerceptionSourceUnavailable`), and floor/level navigation errors (`NoFloorBelowRobot`, `NotOnASingleLevelException`).

> **Module docstring:** The exceptions raised across coraplex: by plan execution, by the actions building their
motions, by perception and by navigation between floors.

## Contents

- **Classes:** [`PlanNotCompiled`](#class-plannotcompiled) (2 methods), [`DebuggingWithoutRosNode`](#class-debuggingwithoutrosnode) (2 methods), [`CannotMatchOnType`](#class-cannotmatchontype) (2 methods), [`ClosingGoalNotFound`](#class-closinggoalnotfound) (2 methods), [`ReachHasNoFinalApproach`](#class-reachhasnofinalapproach) (2 methods), [`GraspHasNoClosingGoal`](#class-grasphasnoclosinggoal) (2 methods), [`ToolPathNotFound`](#class-toolpathnotfound) (2 methods), [`MissingWaypoints`](#class-missingwaypoints) (2 methods), [`WipingTargetMissing`](#class-wipingtargetmissing) (2 methods), [`MissingToolFrame`](#class-missingtoolframe) (2 methods), [`MotionDidNotFinish`](#class-motiondidnotfinish) (2 methods), [`PerceptionException`](#class-perceptionexception) (0 methods), [`PerceptionExceptionWithSemanticAnnotation`](#class-perceptionexceptionwithsemanticannotation) (0 methods), [`PerceivedObjectNotInWorld`](#class-perceivedobjectnotinworld) (2 methods), [`AmbiguousDetection`](#class-ambiguousdetection) (2 methods), [`UnidentifiedDetections`](#class-unidentifieddetections) (2 methods), [`PerceptionSourceUnavailable`](#class-perceptionsourceunavailable) (2 methods), [`NoFloorBelowRobot`](#class-nofloorbelowrobot) (2 methods), [`NotOnASingleLevelException`](#class-notonasinglelevelexception) (2 methods)

## Classes

### Class `PlanNotCompiled`

**Source:** [`coraplex/src/coraplex/exceptions.py:L26-L35`](../../../../../coraplex/src/coraplex/exceptions.py#L26-L35) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a plan executor is asked to execute before it compiled a plan.

#### `PlanNotCompiled.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L31-L32`](../../../../../coraplex/src/coraplex/exceptions.py#L31-L32) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PlanNotCompiled.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L34-L35`](../../../../../coraplex/src/coraplex/exceptions.py#L34-L35) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DebuggingWithoutRosNode`

**Source:** [`coraplex/src/coraplex/exceptions.py:L39-L49`](../../../../../coraplex/src/coraplex/exceptions.py#L39-L49) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A plan executor is created in debug mode without a ROS node to show the worlds its
candidates are tried in.

#### `DebuggingWithoutRosNode.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L45-L46`](../../../../../coraplex/src/coraplex/exceptions.py#L45-L46) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DebuggingWithoutRosNode.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L48-L49`](../../../../../coraplex/src/coraplex/exceptions.py#L48-L49) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CannotMatchOnType`

**Source:** [`coraplex/src/coraplex/exceptions.py:L53-L76`](../../../../../coraplex/src/coraplex/exceptions.py#L53-L76) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a plan transformation is bound to a type that is neither a plan node nor
a designator, leaving no rule by which it could select the nodes it rewrites.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transformation` | `type` | *(required)* | The transformation class that carries the binding. |
| `matched_type` | `type` | *(required)* | The type it is bound to. |

#### `CannotMatchOnType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L69-L73`](../../../../../coraplex/src/coraplex/exceptions.py#L69-L73) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CannotMatchOnType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L75-L76`](../../../../../coraplex/src/coraplex/exceptions.py#L75-L76) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ClosingGoalNotFound`

**Source:** [`coraplex/src/coraplex/exceptions.py:L80-L95`](../../../../../coraplex/src/coraplex/exceptions.py#L80-L95) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the goal closing the container is asked for, but no such goal lies below
the close action's node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan_node` | `StatechartNode` | *(required)* | The node of the close action. |

#### `ClosingGoalNotFound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L91-L92`](../../../../../coraplex/src/coraplex/exceptions.py#L91-L92) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ClosingGoalNotFound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L94-L95`](../../../../../coraplex/src/coraplex/exceptions.py#L94-L95) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ReachHasNoFinalApproach`

**Source:** [`coraplex/src/coraplex/exceptions.py:L99-L114`](../../../../../coraplex/src/coraplex/exceptions.py#L99-L114) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the final approach of a reach is asked for, but no tool center point
motion lies below the reach's node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan_node` | `StatechartNode` | *(required)* | The node of the reach. |

#### `ReachHasNoFinalApproach.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L110-L111`](../../../../../coraplex/src/coraplex/exceptions.py#L110-L111) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ReachHasNoFinalApproach.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L113-L114`](../../../../../coraplex/src/coraplex/exceptions.py#L113-L114) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GraspHasNoClosingGoal`

**Source:** [`coraplex/src/coraplex/exceptions.py:L118-L133`](../../../../../coraplex/src/coraplex/exceptions.py#L118-L133) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the goal a grasp closes its gripper with is asked for, but no goal that
shuts the gripper lies below the grasp's node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan_node` | `StatechartNode` | *(required)* | The node of the grasp. |

#### `GraspHasNoClosingGoal.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L129-L130`](../../../../../coraplex/src/coraplex/exceptions.py#L129-L130) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GraspHasNoClosingGoal.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L132-L133`](../../../../../coraplex/src/coraplex/exceptions.py#L132-L133) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ToolPathNotFound`

**Source:** [`coraplex/src/coraplex/exceptions.py:L137-L152`](../../../../../coraplex/src/coraplex/exceptions.py#L137-L152) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the goal moving a tool along its path is asked for, but no such goal
lies below the tool action's node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan_node` | `StatechartNode` | *(required)* | The node of the tool action. |

#### `ToolPathNotFound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L148-L149`](../../../../../coraplex/src/coraplex/exceptions.py#L148-L149) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ToolPathNotFound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L151-L152`](../../../../../coraplex/src/coraplex/exceptions.py#L151-L152) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingWaypoints`

**Source:** [`coraplex/src/coraplex/exceptions.py:L156-L170`](../../../../../coraplex/src/coraplex/exceptions.py#L156-L170) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a waypoint motion or tool action produced no waypoints to follow.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance` | `Action` | *(required)* | The designator that has no waypoints. |

#### `MissingWaypoints.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L166-L167`](../../../../../coraplex/src/coraplex/exceptions.py#L166-L167) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingWaypoints.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L169-L170`](../../../../../coraplex/src/coraplex/exceptions.py#L169-L170) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WipingTargetMissing`

**Source:** [`coraplex/src/coraplex/exceptions.py:L174-L188`](../../../../../coraplex/src/coraplex/exceptions.py#L174-L188) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a wiping action is created without a surface to wipe.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance` | `Action` | *(required)* | The wiping action that has no target. |

#### `WipingTargetMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L184-L185`](../../../../../coraplex/src/coraplex/exceptions.py#L184-L185) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WipingTargetMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L187-L188`](../../../../../coraplex/src/coraplex/exceptions.py#L187-L188) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingToolFrame`

**Source:** [`coraplex/src/coraplex/exceptions.py:L192-L211`](../../../../../coraplex/src/coraplex/exceptions.py#L192-L211) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when no tool frame is available for the requested arm.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `arm` | `Arm` | *(required)* | The arm whose tool frame was requested. |
| `robot` | `AbstractRobot` | *(required)* | The robot whose arm was searched. |

#### `MissingToolFrame.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L207-L208`](../../../../../coraplex/src/coraplex/exceptions.py#L207-L208) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingToolFrame.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L210-L211`](../../../../../coraplex/src/coraplex/exceptions.py#L210-L211) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MotionDidNotFinish`

**Source:** [`coraplex/src/coraplex/exceptions.py:L215-L234`](../../../../../coraplex/src/coraplex/exceptions.py#L215-L234) | **Bases:** `PlanFailure` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 18 test

Raised when a plan ended without succeeding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unfinished_motions` | `list[StatechartNode]` | *(required)* | The nodes that did not succeed, whether they failed, were interrupted or never ended. |

#### `MotionDidNotFinish.error_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/exceptions.py:L226-L231`](../../../../../coraplex/src/coraplex/exceptions.py#L226-L231) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.error_message`, `cramph.exceptions.ExecutionFailure.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Intra-package callers: `coraplex/src/coraplex/plans/executors.py:409 (PlanExecutor._failure_of_plan)`

#### `MotionDidNotFinish.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L233-L234`](../../../../../coraplex/src/coraplex/exceptions.py#L233-L234) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.plans.failures.PlanFailure.suggest_correction`, `cramph.exceptions.ExecutionFailure.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PerceptionException`

**Source:** [`coraplex/src/coraplex/exceptions.py:L238-L241`](../../../../../coraplex/src/coraplex/exceptions.py#L238-L241) | **Bases:** `DataclassException`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Represents a custom exception specific to perception-related errors.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PerceptionExceptionWithSemanticAnnotation`

**Source:** [`coraplex/src/coraplex/exceptions.py:L245-L253`](../../../../../coraplex/src/coraplex/exceptions.py#L245-L253) | **Bases:** `PerceptionException`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

For PerceptionExceptions that name the annotation the perception was about.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation` | `type[SemanticAnnotation]` | *(required)* | The annotation the perception was about. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PerceivedObjectNotInWorld`

**Source:** [`coraplex/src/coraplex/exceptions.py:L257-L273`](../../../../../coraplex/src/coraplex/exceptions.py#L257-L273) | **Bases:** `PerceptionExceptionWithSemanticAnnotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a detection names an object the world does not hold, so there is nothing
to write the perceived pose to.

#### `PerceivedObjectNotInWorld.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L263-L267`](../../../../../coraplex/src/coraplex/exceptions.py#L263-L267) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PerceivedObjectNotInWorld.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L269-L273`](../../../../../coraplex/src/coraplex/exceptions.py#L269-L273) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousDetection`

**Source:** [`coraplex/src/coraplex/exceptions.py:L277-L295`](../../../../../coraplex/src/coraplex/exceptions.py#L277-L295) | **Bases:** `PerceptionExceptionWithSemanticAnnotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a detection's annotation describes several bodies, so the perceived pose
cannot be assigned to one of them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body_count` | `int` | *(required)* | How many distinct bodies the annotation described. |

#### `AmbiguousDetection.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L288-L292`](../../../../../coraplex/src/coraplex/exceptions.py#L288-L292) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousDetection.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L294-L295`](../../../../../coraplex/src/coraplex/exceptions.py#L294-L295) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnidentifiedDetections`

**Source:** [`coraplex/src/coraplex/exceptions.py:L299-L322`](../../../../../coraplex/src/coraplex/exceptions.py#L299-L322) | **Bases:** `PerceptionExceptionWithSemanticAnnotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when a perception source reports several candidates it cannot tell apart.

A pipeline that localizes without classifying gives no way to choose between them,
so the choice is refused rather than made arbitrarily.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `candidate_count` | `int` | *(required)* | How many indistinguishable candidates were reported. |

#### `UnidentifiedDetections.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L312-L316`](../../../../../coraplex/src/coraplex/exceptions.py#L312-L316) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnidentifiedDetections.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L318-L322`](../../../../../coraplex/src/coraplex/exceptions.py#L318-L322) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PerceptionSourceUnavailable`

**Source:** [`coraplex/src/coraplex/exceptions.py:L326-L340`](../../../../../coraplex/src/coraplex/exceptions.py#L326-L340) | **Bases:** `PerceptionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when the perception pipeline does not answer within the configured timeout.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_name` | `str` | *(required)* | The action the source was expected on. |

#### `PerceptionSourceUnavailable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L336-L337`](../../../../../coraplex/src/coraplex/exceptions.py#L336-L337) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PerceptionSourceUnavailable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L339-L340`](../../../../../coraplex/src/coraplex/exceptions.py#L339-L340) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoFloorBelowRobot`

**Source:** [`coraplex/src/coraplex/exceptions.py:L344-L361`](../../../../../coraplex/src/coraplex/exceptions.py#L344-L361) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a robot that has to plan its way over a floor stands over none.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | *(required)* | The robot that stands over no floor. |

#### `NoFloorBelowRobot.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L354-L355`](../../../../../coraplex/src/coraplex/exceptions.py#L354-L355) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoFloorBelowRobot.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L357-L361`](../../../../../coraplex/src/coraplex/exceptions.py#L357-L361) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotOnASingleLevelException`

**Source:** [`coraplex/src/coraplex/exceptions.py:L365-L376`](../../../../../coraplex/src/coraplex/exceptions.py#L365-L376) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Raised when an entity is detected to be on None or multiple levels at the same time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message` | `str` | *(required)* |  |

#### `NotOnASingleLevelException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L372-L373`](../../../../../coraplex/src/coraplex/exceptions.py#L372-L373) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotOnASingleLevelException.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/exceptions.py:L375-L376`](../../../../../coraplex/src/coraplex/exceptions.py#L375-L376) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
