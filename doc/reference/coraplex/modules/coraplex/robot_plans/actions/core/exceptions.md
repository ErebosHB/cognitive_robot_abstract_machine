[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.core.exceptions`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/exceptions.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py) (69 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines custom `DataclassException` types raised during expansion of core robot actions when required inputs are missing or physically impossible. `DetectionTargetMissing` is raised by `DetectAction._build_query` when neither `object_sem_annotation` nor `detection_box` is supplied, and `WidthBeyondGripperOpening` is raised by `MoveFingersToWidthAction.create_goal` when the requested fingertip width exceeds `two_finger_gripper.separation_when_open`.

> **Module docstring:** The exceptions raised by the core actions.

## Contents

- **Classes:** [`DetectionTargetMissing`](#class-detectiontargetmissing) (2 methods), [`WidthBeyondGripperOpening`](#class-widthbeyondgripperopening) (2 methods)

## Classes

### Class `DetectionTargetMissing`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/exceptions.py:L21-L36`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py#L21-L36) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a detection is given neither the type of object to look for nor the box
to look in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance` | `DetectAction` | *(required)* | The detection that has no target. |

#### `DetectionTargetMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/exceptions.py:L32-L33`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py#L32-L33) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DetectionTargetMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/exceptions.py:L35-L36`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py#L35-L36) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WidthBeyondGripperOpening`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/exceptions.py:L43-L69`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py#L43-L69) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the fingers of a gripper are sent to a width wider than the gripper
opens.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gripper` | `HasTwoFingers` | *(required)* | The gripper whose fingers were sent. |
| `width` | `float` | *(required)* | How far apart the fingertips' facing surfaces were sent to stand, in metres. |

#### `WidthBeyondGripperOpening.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/exceptions.py:L59-L63`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py#L59-L63) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WidthBeyondGripperOpening.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/exceptions.py:L65-L69`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py#L65-L69) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
