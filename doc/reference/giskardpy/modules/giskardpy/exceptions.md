[Master Index](../../../README.md) / [Package Guide (`giskardpy`)](../../README.md)

# Module `giskardpy.exceptions`

- **Source:** [`giskardpy/src/giskardpy/exceptions.py`](../../../../../giskardpy/src/giskardpy/exceptions.py) (169 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 10 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines the shared `DataclassException` hierarchy used across `giskardpy` subpackages, rooted at `GiskardException` with `SetupException` and `PlanningException` branches. Covers kinematic-chain parameter mismatches (`UnpairedKinematicChainParametersError`), missing controlled joints (`NoControlledJointsError`), action result/outcome lifecycle violations (`MissingActionResultError`, `MissingGoalOutcomeError`), duplicate constraint names (`DuplicateNameException`), trajectory length exhaustion (`MaxTrajectoryLengthException`), and self-collision violations (`SelfCollisionViolatedException`).

> **Module docstring:** Exceptions shared across giskardpy's subpackages.

## Contents

- **Classes:** [`GiskardException`](#class-giskardexception) (0 methods), [`SetupException`](#class-setupexception) (0 methods), [`UnpairedKinematicChainParametersError`](#class-unpairedkinematicchainparameterserror) (2 methods), [`PlanningException`](#class-planningexception) (0 methods), [`MissingActionResultError`](#class-missingactionresulterror) (2 methods), [`MissingGoalOutcomeError`](#class-missinggoaloutcomeerror) (2 methods), [`DuplicateNameException`](#class-duplicatenameexception) (2 methods), [`NoControlledJointsError`](#class-nocontrolledjointserror) (2 methods), [`MaxTrajectoryLengthException`](#class-maxtrajectorylengthexception) (2 methods), [`SelfCollisionViolatedException`](#class-selfcollisionviolatedexception) (2 methods)

## Classes

### Class `GiskardException`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L13-L16`](../../../../../giskardpy/src/giskardpy/exceptions.py#L13-L16) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 0 test

Base class for all errors raised by Giskard.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SetupException`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L20-L23`](../../../../../giskardpy/src/giskardpy/exceptions.py#L20-L23) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 0 test

Base class for errors that occur while configuring Giskard.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnpairedKinematicChainParametersError`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L27-L51`](../../../../../giskardpy/src/giskardpy/exceptions.py#L27-L51) | **Bases:** `SetupException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when the `root_links` and `tip_links` parameters differ in length, so
their entries cannot be paired into kinematic chains.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_links` | `list[str]` | *(required)* | The root link names that were declared. |
| `tip_links` | `list[str]` | *(required)* | The tip link names that were declared. |

#### `UnpairedKinematicChainParametersError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L43-L48`](../../../../../giskardpy/src/giskardpy/exceptions.py#L43-L48) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnpairedKinematicChainParametersError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L50-L51`](../../../../../giskardpy/src/giskardpy/exceptions.py#L50-L51) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PlanningException`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L55-L58`](../../../../../giskardpy/src/giskardpy/exceptions.py#L55-L58) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Base class for errors that occur while planning a motion.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MissingActionResultError`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L62-L83`](../../../../../giskardpy/src/giskardpy/exceptions.py#L62-L83) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a result message is requested before one has been set.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_server_name` | `str` | *(required)* | The name of the action server whose result was requested. |
| `goal_id` | `int` | *(required)* | The id of the goal whose result was requested. |

#### `MissingActionResultError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L77-L80`](../../../../../giskardpy/src/giskardpy/exceptions.py#L77-L80) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingActionResultError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L82-L83`](../../../../../giskardpy/src/giskardpy/exceptions.py#L82-L83) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingGoalOutcomeError`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L87-L112`](../../../../../giskardpy/src/giskardpy/exceptions.py#L87-L112) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when a goal is answered without having been marked succeeded, aborted or
canceled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_server_name` | `str` | *(required)* | The name of the action server whose goal is being answered. |
| `goal_id` | `int` | *(required)* | The id of the goal that is being answered. |

#### `MissingGoalOutcomeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L103-L107`](../../../../../giskardpy/src/giskardpy/exceptions.py#L103-L107) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingGoalOutcomeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L109-L112`](../../../../../giskardpy/src/giskardpy/exceptions.py#L109-L112) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DuplicateNameException`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L116-L130`](../../../../../giskardpy/src/giskardpy/exceptions.py#L116-L130) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Raised when a name that must be unique is used more than once.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name that already exists. |

#### `DuplicateNameException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L126-L127`](../../../../../giskardpy/src/giskardpy/exceptions.py#L126-L127) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DuplicateNameException.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L129-L130`](../../../../../giskardpy/src/giskardpy/exceptions.py#L129-L130) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoControlledJointsError`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L134-L143`](../../../../../giskardpy/src/giskardpy/exceptions.py#L134-L143) | **Bases:** `SetupException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when no joint is flagged as controlled.

#### `NoControlledJointsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L139-L140`](../../../../../giskardpy/src/giskardpy/exceptions.py#L139-L140) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoControlledJointsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L142-L143`](../../../../../giskardpy/src/giskardpy/exceptions.py#L142-L143) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MaxTrajectoryLengthException`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L147-L156`](../../../../../giskardpy/src/giskardpy/exceptions.py#L147-L156) | **Bases:** `PlanningException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Raised when a planned trajectory exceeds the maximum allowed length.

#### `MaxTrajectoryLengthException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L152-L153`](../../../../../giskardpy/src/giskardpy/exceptions.py#L152-L153) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MaxTrajectoryLengthException.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L155-L156`](../../../../../giskardpy/src/giskardpy/exceptions.py#L155-L156) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SelfCollisionViolatedException`

**Source:** [`giskardpy/src/giskardpy/exceptions.py:L160-L169`](../../../../../giskardpy/src/giskardpy/exceptions.py#L160-L169) | **Bases:** `PlanningException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when a self-collision constraint is violated during planning.

#### `SelfCollisionViolatedException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L165-L166`](../../../../../giskardpy/src/giskardpy/exceptions.py#L165-L166) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SelfCollisionViolatedException.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/exceptions.py:L168-L169`](../../../../../giskardpy/src/giskardpy/exceptions.py#L168-L169) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
