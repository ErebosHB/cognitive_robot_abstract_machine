[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.exceptions`

- **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py) (312 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 14 classes, 0 top-level functions, 21 total functions/methods (21 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `DataclassException` hierarchy for QP setup, construction, and solver failures under `QPSolverException`, `SetupException`, and `GiskardException`. Includes solver failures (`SolverReturnedFailureError`, `InfeasibleException`, `EmptyProblemException`, `QuadraticObjectiveUnsupportedError`), horizon/braking setup checks (`PredictionHorizonTooShortError`, `PredictionHorizonTooShortForDerivativeError`, `BrakingExceedsHorizonError`, `BrakingTimeExceedsHorizonError`, `DegreeOfFreedomBrakingExceedsHorizonError`), and assembly validation errors (`MismatchedLimitLengthsError`, `MissingCruiseVelocityError`, `ConstraintTypeMismatchError`, `NoFactoryForQPDataTypeError`). `InfeasibleException` is wrapped cross-package by `coraplex`'s `MotionWasInfeasible` failure.

> **Module docstring:** Exceptions raised while building and solving the quadratic program.

## Contents

- **Classes:** [`QPSolverException`](#class-qpsolverexception) (0 methods), [`SolverReturnedFailureError`](#class-solverreturnedfailureerror) (2 methods), [`InfeasibleException`](#class-infeasibleexception) (2 methods), [`QuadraticObjectiveUnsupportedError`](#class-quadraticobjectiveunsupportederror) (2 methods), [`PredictionHorizonTooShortError`](#class-predictionhorizontooshorterror) (0 methods), [`PredictionHorizonTooShortForDerivativeError`](#class-predictionhorizontooshortforderivativeerror) (2 methods), [`BrakingExceedsHorizonError`](#class-brakingexceedshorizonerror) (1 methods), [`BrakingTimeExceedsHorizonError`](#class-brakingtimeexceedshorizonerror) (1 methods), [`DegreeOfFreedomBrakingExceedsHorizonError`](#class-degreeoffreedombrakingexceedshorizonerror) (2 methods), [`EmptyProblemException`](#class-emptyproblemexception) (1 methods), [`MismatchedLimitLengthsError`](#class-mismatchedlimitlengthserror) (2 methods), [`MissingCruiseVelocityError`](#class-missingcruisevelocityerror) (2 methods), [`ConstraintTypeMismatchError`](#class-constrainttypemismatcherror) (2 methods), [`NoFactoryForQPDataTypeError`](#class-nofactoryforqpdatatypeerror) (2 methods)

## Classes

### Class `QPSolverException`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L24-L27`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L24-L27) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Base class for errors raised by the QP solvers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SolverReturnedFailureError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L31-L45`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L31-L45) | **Bases:** `QPSolverException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Raised when a QP solver returns a non-optimal status.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `solver_status` | `str` | *(required)* | The solver-specific status describing the failure. |

#### `SolverReturnedFailureError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L41-L42`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L41-L42) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SolverReturnedFailureError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L44-L45`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L44-L45) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InfeasibleException`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L49-L63`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L49-L63) | **Bases:** `QPSolverException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 4 test

Raised when the QP has no feasible solution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `solver_status` | `str` | `''` | The solver-specific status describing the infeasibility. |

#### `InfeasibleException.error_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L59-L60`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L59-L60) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats the diagnostic error string `'QP is infeasible. Solver status: <solver_status>'` describing why the QP solver declared the optimization problem infeasible. Invoked both during exception formatting inside `giskardpy` and cross-package by `coraplex.plans.failures.MotionWasInfeasible.error_message`.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `giskardpy.qp.exceptions.EmptyProblemException.error_message`
- Cross-package callers: `coraplex/src/coraplex/plans/failures.py:174 (MotionWasInfeasible.error_message)`

#### `InfeasibleException.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L62-L63`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L62-L63) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an empty remediation string (`''`) fulfilling the `DataclassException` contract because QP infeasibility has no single generic user-level fix without inspecting the active constraints. Delegated to cross-package by `coraplex.plans.failures.MotionWasInfeasible.suggest_correction`.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Cross-package callers: `coraplex/src/coraplex/plans/failures.py:177 (MotionWasInfeasible.suggest_correction)`

### Class `QuadraticObjectiveUnsupportedError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L67-L81`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L67-L81) | **Bases:** `QPSolverException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a linear program solver is given a problem with a quadratic objective.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `solver_name` | `str` | *(required)* | The name of the solver that only accepts linear objectives. |

#### `QuadraticObjectiveUnsupportedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L77-L78`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L77-L78) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `QuadraticObjectiveUnsupportedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L80-L81`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L80-L81) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PredictionHorizonTooShortError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L85-L99`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L85-L99) | **Bases:** `SetupException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the prediction horizon of the QP controller is shorter than the
configuration requires.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `prediction_horizon` | `int` | *(required)* | The prediction horizon of the QP controller. |
| `minimum_prediction_horizon` | `int` | *(required)* | The shortest prediction horizon the configuration allows. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PredictionHorizonTooShortForDerivativeError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L103-L125`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L103-L125) | **Bases:** `PredictionHorizonTooShortError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the explicitly set prediction horizon has too few steps to integrate the
highest derivative the QP optimizes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_derivative` | `Derivatives` | *(required)* | The highest derivative the QP optimizes. |

#### `PredictionHorizonTooShortForDerivativeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L114-L119`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L114-L119) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PredictionHorizonTooShortForDerivativeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L121-L125`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L121-L125) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `BrakingExceedsHorizonError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L129-L139`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L129-L139) | **Bases:** `PredictionHorizonTooShortError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a braking from the velocity limit to rest does not fit into the
prediction horizon, which every plan must end at rest within.

#### `BrakingExceedsHorizonError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L135-L139`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L135-L139) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `giskardpy.qp.exceptions.DegreeOfFreedomBrakingExceedsHorizonError.suggest_correction`

### Class `BrakingTimeExceedsHorizonError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L143-L165`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L143-L165) | **Bases:** `BrakingExceedsHorizonError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the configured braking time needs more steps than the explicitly set
prediction horizon provides.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `braking_time` | `timedelta` | *(required)* | The configured braking time. |
| `time_step` | `timedelta` | *(required)* | The duration of one step of the prediction horizon. |

#### `BrakingTimeExceedsHorizonError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L159-L165`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L159-L165) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.braking_time.total_seconds`, `self.time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `DegreeOfFreedomBrakingExceedsHorizonError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L169-L202`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L169-L202) | **Bases:** `BrakingExceedsHorizonError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the jerk limit of a degree of freedom is too low to brake from its
velocity limit to rest within the prediction horizon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degree_of_freedom_name` | `str` | *(required)* | The name of the degree of freedom whose braking does not fit. |
| `velocity_limit` | `float` | *(required)* | The velocity limit the degree of freedom brakes from. |
| `jerk_limit` | `float` | *(required)* | The jerk limit the degree of freedom brakes with. |

#### `DegreeOfFreedomBrakingExceedsHorizonError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L190-L196`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L190-L196) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DegreeOfFreedomBrakingExceedsHorizonError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L198-L202`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L198-L202) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.exceptions.BrakingExceedsHorizonError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyProblemException`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L206-L214`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L206-L214) | **Bases:** `InfeasibleException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the QP problem has no free variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `print_stack_trace` | `bool` | `field(default=False, kw_only=True)` |  |

#### `EmptyProblemException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L213-L214`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L213-L214) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.exceptions.InfeasibleException.error_message, krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.exceptions.InfeasibleException.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `MismatchedLimitLengthsError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L218-L233`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L218-L233) | **Bases:** `GiskardException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the bounds, weights, and names of a DirectLimits do not all share the
same length.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_lengths` | `dict[str, int]` | *(required)* | The length of each DirectLimits field, keyed by field name. |

#### `MismatchedLimitLengthsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L229-L230`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L229-L230) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MismatchedLimitLengthsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L232-L233`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L232-L233) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingCruiseVelocityError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L237-L255`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L237-L255) | **Bases:** `QPSolverException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a constraint on the position of its expression has no cruise velocity to
derive the change it may demand within the control horizon from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `constraint_name` | `str` | *(required)* | The name of the constraint without a cruise velocity. |

#### `MissingCruiseVelocityError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L248-L249`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L248-L249) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingCruiseVelocityError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L251-L255`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L251-L255) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConstraintTypeMismatchError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L259-L292`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L259-L292) | **Bases:** `QPSolverException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when an enforcement strategy receives a constraint of the wrong type for the
requested bounds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `strategy_name` | `str` | *(required)* | The name of the enforcement strategy that received the constraint. |
| `expected_type` | `type[GiskardConstraint]` | *(required)* | The constraint type the strategy expected. |
| `actual_type` | `type[GiskardConstraint]` | *(required)* | The constraint type that was actually received. |
| `constraint_name` | `str` | *(required)* | The name of the offending constraint. |

#### `ConstraintTypeMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L285-L289`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L285-L289) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConstraintTypeMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L291-L292`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L291-L292) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoFactoryForQPDataTypeError`

**Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L296-L312`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L296-L312) | **Bases:** `QPSolverException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when no registered factory handles the requested QPData type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `qp_data_type` | `type[QPData]` | *(required)* | The QPData type for which no factory is registered. |

#### `NoFactoryForQPDataTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L306-L309`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L306-L309) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoFactoryForQPDataTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/exceptions.py:L311-L312`](../../../../../../giskardpy/src/giskardpy/qp/exceptions.py#L311-L312) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
