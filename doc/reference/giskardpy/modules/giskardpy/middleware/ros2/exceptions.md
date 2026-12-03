[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.exceptions`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py) (516 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 22 classes, 0 top-level functions, 40 total functions/methods (40 active, 0 test-only, 0 unreferenced)

## Overview

Defines the ROS 2 middleware `DataclassException` hierarchy spanning setup errors (`UnknownMinimumVelocityJointError`, `ControllersNotLoadedError`, `ControllersNotActiveError`, `NoUniqueDriveError`), expected external interruptions (`InterruptedExecutionException`, `ExecutionCanceledException`, `ClientDisconnectedError`, `WorldModelModifiedDuringMotionError`, world-sync timeouts), and action/statechart execution faults (`GoalRequestNotAnsweredError`, `ActionClientClosedError`, `StatechartOutOfStepError`, `UnserializableGoalError`, etc.).

> **Module docstring:** Exceptions raised while executing a trajectory on a robot.

## Contents

- **Classes:** [`UnknownMinimumVelocityJointError`](#class-unknownminimumvelocityjointerror) (2 methods), [`ControllersNotLoadedError`](#class-controllersnotloadederror) (2 methods), [`ControllersNotActiveError`](#class-controllersnotactiveerror) (2 methods), [`NoUniqueDriveError`](#class-nouniquedriveerror) (2 methods), [`ExecutionException`](#class-executionexception) (0 methods), [`InterruptedExecutionException`](#class-interruptedexecutionexception) (0 methods), [`NoActiveGoalToCancelError`](#class-noactivegoaltocancelerror) (2 methods), [`ExecutionCanceledException`](#class-executioncanceledexception) (2 methods), [`ClientDisconnectedError`](#class-clientdisconnectederror) (2 methods), [`NoWatchedClientError`](#class-nowatchedclienterror) (2 methods), [`WorldModelModifiedDuringMotionError`](#class-worldmodelmodifiedduringmotionerror) (2 methods), [`RequiredWorldUpdateNotReceivedError`](#class-requiredworldupdatenotreceivederror) (2 methods), [`RequiredWorldUpdateNotAppliedError`](#class-requiredworldupdatenotappliederror) (2 methods), [`GiskardWorldUpdateNotReceivedError`](#class-giskardworldupdatenotreceivederror) (2 methods), [`ExecutionAbortedException`](#class-executionabortedexception) (2 methods), [`GoalRequestNotAnsweredError`](#class-goalrequestnotanswerederror) (2 methods), [`ActionClientClosedError`](#class-actionclientclosederror) (2 methods), [`UnexpectedGoalStatusError`](#class-unexpectedgoalstatuserror) (2 methods), [`UnserializableGoalError`](#class-unserializablegoalerror) (2 methods), [`StatechartOutOfStepError`](#class-statechartoutofsteperror) (2 methods), [`StatechartNotEndedByResultError`](#class-statechartnotendedbyresulterror) (2 methods), [`MotionServerThreadStillRunningError`](#class-motionserverthreadstillrunningerror) (2 methods)

## Classes

### Class `UnknownMinimumVelocityJointError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L19-L41`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L19-L41) | **Bases:** `SetupException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when a minimum velocity override names a joint that is not commanded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_name` | `str` | *(required)* | The joint the override was written for. |
| `commanded_joint_names` | `list[str]` | *(required)* | The joints the publisher actually commands. |

#### `UnknownMinimumVelocityJointError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L34-L38`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L34-L38) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownMinimumVelocityJointError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L40-L41`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L40-L41) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ControllersNotLoadedError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L45-L68`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L45-L68) | **Bases:** `SetupException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when controllers Giskard was told to use are not loaded by their controller
manager.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `controller_manager_name` | `str` | *(required)* | The controller manager that was asked. |
| `missing_controllers` | `list[str]` | *(required)* | The requested controllers the manager does not report. |

#### `ControllersNotLoadedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L61-L65`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L61-L65) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ControllersNotLoadedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L67-L68`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L67-L68) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ControllersNotActiveError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L72-L95`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L72-L95) | **Bases:** `SetupException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when controllers Giskard was told to use are loaded by their controller
manager but do not run.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `controller_manager_name` | `str` | *(required)* | The controller manager that was asked. |
| `inactive_controllers` | `list[str]` | *(required)* | The requested controllers the manager reports in another state than active. |

#### `ControllersNotActiveError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L88-L92`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L88-L92) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ControllersNotActiveError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L94-L95`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L94-L95) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoUniqueDriveError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L99-L117`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L99-L117) | **Bases:** `SetupException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when Giskard is told to command the drive of a world without being told which
drive, and the world does not hold exactly one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `drives` | `list[WheeledDrive]` | *(required)* | The drives the world holds. |

#### `NoUniqueDriveError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L110-L114`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L110-L114) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoUniqueDriveError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L116-L117`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L116-L117) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ExecutionException`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L121-L124`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L121-L124) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 0 test

Base class for errors that occur while executing a trajectory.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InterruptedExecutionException`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L128-L137`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L128-L137) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Ends a goal because of something outside Giskard, such as a cancellation, a lost
client or a missing world update, rather than because of a fault in Giskard.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `print_stack_trace` | `bool` | `field(default=False, kw_only=True)` | Off, because the interruption is an expected outcome that its message explains. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NoActiveGoalToCancelError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L141-L150`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L141-L150) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a goal cancellation is requested but no goal is active.

#### `NoActiveGoalToCancelError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L146-L147`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L146-L147) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoActiveGoalToCancelError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L149-L150`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L149-L150) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ExecutionCanceledException`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L154-L173`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L154-L173) | **Bases:** `InterruptedExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 6 test

Raised when the execution of a goal is canceled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_server_name` | `str` | *(required)* | The name of the action server whose goal was canceled. |
| `goal_id` | `int` | *(required)* | The id of the canceled goal. |

#### `ExecutionCanceledException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L169-L170`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L169-L170) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ExecutionCanceledException.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L172-L173`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L172-L173) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ClientDisconnectedError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L177-L197`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L177-L197) | **Bases:** `InterruptedExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 5 test

Raised when the client that sent the running goal disconnected.

Nobody is waiting for the motion any more, so it is stopped instead of being run to
its end.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `client` | `Sender` | *(required)* | The client that sent the goal and is now gone. |

#### `ClientDisconnectedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L190-L194`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L190-L194) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ClientDisconnectedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L196-L197`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L196-L197) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoWatchedClientError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L201-L215`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L201-L215) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Raised when a presence check is asked about a client while it watches none.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `check_type` | `type` | *(required)* | The check that was asked. |

#### `NoWatchedClientError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L211-L212`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L211-L212) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoWatchedClientError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L214-L215`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L214-L215) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WorldModelModifiedDuringMotionError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L219-L233`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L219-L233) | **Bases:** `InterruptedExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 10 test

Raised when another process modified the world model while a motion was running.

The motion statechart and the quadratic program are compiled against the structure
of the world, so the modification cannot be applied under a running motion. The
motion is terminated instead and the modification is applied once Giskard is idle
again.

#### `WorldModelModifiedDuringMotionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L229-L230`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L229-L230) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WorldModelModifiedDuringMotionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L232-L233`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L232-L233) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RequiredWorldUpdateNotReceivedError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L237-L275`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L237-L275) | **Bases:** `InterruptedExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a goal names a change of the client's world that never arrived.

The goal refers to a world the client already changed, so executing it against the
world Giskard has would act on something else than what was asked for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `publisher_name` | `str` | *(required)* | The node whose change was waited for. |
| `current_sequence_number` | `int` | *(required)* | The position in the stream that we have. |
| `awaited_sequence_number` | `int` | *(required)* | The position in that node's stream that was waited for. |
| `timeout` | `float` | *(required)* | Seconds that were spent waiting. |

#### `RequiredWorldUpdateNotReceivedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L265-L269`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L265-L269) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RequiredWorldUpdateNotReceivedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L271-L275`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L271-L275) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RequiredWorldUpdateNotAppliedError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L279-L311`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L279-L311) | **Bases:** `InterruptedExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a goal names a change of the client's world, and an update of the client
could not be applied to Giskard's world, which may differ from it since.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `publisher_name` | `str` | *(required)* | The node whose change was waited for. |
| `failed_sequence_number` | `int` | *(required)* | The position in that node's stream of the update that could not be applied. |
| `awaited_sequence_number` | `int` | *(required)* | The position in that node's stream that was waited for. |

#### `RequiredWorldUpdateNotAppliedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L300-L305`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L300-L305) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RequiredWorldUpdateNotAppliedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L307-L311`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L307-L311) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GiskardWorldUpdateNotReceivedError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L315-L340`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L315-L340) | **Bases:** `InterruptedExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when the changes Giskard made during a goal never reached the client.

Reading the world of the client after such a goal would show a world that Giskard
has already moved on from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `awaited_sequence_number` | `int` | *(required)* | The position in Giskard's stream that was waited for. |
| `timeout` | `timedelta` | *(required)* | The time that was spent waiting. |

#### `GiskardWorldUpdateNotReceivedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L333-L337`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L333-L337) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.timeout.total_seconds`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GiskardWorldUpdateNotReceivedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L339-L340`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L339-L340) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ExecutionAbortedException`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L344-L353`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L344-L353) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 8 test

Raised when the execution is aborted by Giskard.

#### `ExecutionAbortedException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L349-L350`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L349-L350) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ExecutionAbortedException.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L352-L353`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L352-L353) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GoalRequestNotAnsweredError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L357-L385`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L357-L385) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when no action server answered a goal request in time.

A server whose node is no longer spun still advertises its action, so a client can
find it and send its goal there, where nobody will ever accept or reject it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_name` | `str` | *(required)* | The action the goal was sent to. |
| `timeout` | `timedelta` | *(required)* | How long the client waited for the answer. |

#### `GoalRequestNotAnsweredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L375-L379`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L375-L379) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.timeout.total_seconds`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GoalRequestNotAnsweredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L381-L385`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L381-L385) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ActionClientClosedError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L389-L403`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L389-L403) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a goal is sent through an action client that was closed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_name` | `str` | *(required)* | The action the closed client was built for. |

#### `ActionClientClosedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L399-L400`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L399-L400) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ActionClientClosedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L402-L403`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L402-L403) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnexpectedGoalStatusError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L407-L426`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L407-L426) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a goal ends in a status that a finished goal cannot have.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_name` | `str` | *(required)* | The action the goal was sent to. |
| `status` | `int` | *(required)* | The `action_msgs.msg.GoalStatus` the goal reported. |

#### `UnexpectedGoalStatusError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L422-L423`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L422-L423) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnexpectedGoalStatusError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L425-L426`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L425-L426) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnserializableGoalError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L430-L450`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L430-L450) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Stands in for the error a goal failed with when that error could not be serialized,
so that the client still learns what went wrong.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `error_class_name` | `str` | *(required)* | The fully qualified name of the class of the error the goal failed with. |
| `message` | `str` | *(required)* | The message of the error the goal failed with. |

#### `UnserializableGoalError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L446-L447`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L446-L447) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnserializableGoalError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L449-L450`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L449-L450) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StatechartOutOfStepError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L454-L477`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L454-L477) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when a client sends a child for a statechart that holds other nodes than the
client's copy of it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_count` | `int` | *(required)* | How many nodes the running statechart holds. |
| `first_sent_node_index` | `int` | *(required)* | The index the client gave the first node it sent. |

#### `StatechartOutOfStepError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L470-L474`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L470-L474) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StatechartOutOfStepError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L476-L477`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L476-L477) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StatechartNotEndedByResultError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L481-L494`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L481-L494) | **Bases:** `ExecutionException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the result of a goal that succeeded leaves the client's statechart in a
state that has not ended.

#### `StatechartNotEndedByResultError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L487-L488`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L487-L488) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StatechartNotEndedByResultError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L490-L494`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L490-L494) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MotionServerThreadStillRunningError`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L498-L516`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L498-L516) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a motion server's background thread does not stop in time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `timeout` | `float` | *(required)* | Seconds `giskardpy.middleware.ros2.motion_server.MotionServer.stop` waited before giving up on the thread. |

#### `MotionServerThreadStillRunningError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L509-L513`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L509-L513) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MotionServerThreadStillRunningError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/exceptions.py:L515-L516`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/exceptions.py#L515-L516) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
