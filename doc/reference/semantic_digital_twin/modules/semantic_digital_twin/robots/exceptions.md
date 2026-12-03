[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py) (340 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 18 classes, 0 top-level functions, 26 total functions/methods (26 active, 0 test-only, 0 unreferenced)

## Overview

Catalog of robot validation exceptions (`RobotPartValidationError`, `MissingEndEffectorError`, `MissingMobileBaseError`, `MissingTorsoError`, `TooFewFingersError`, etc.) raised when robot part hierarchies violate structural constraints.

## Contents

- **Classes:** [`RobotPartValidationError`](#class-robotpartvalidationerror) (2 methods), [`MissingEndEffectorError`](#class-missingendeffectorerror) (1 methods), [`MissingMobileBaseError`](#class-missingmobilebaseerror) (1 methods), [`MissingTorsoError`](#class-missingtorsoerror) (1 methods), [`MissingNeckError`](#class-missingneckerror) (1 methods), [`MissingLidarError`](#class-missinglidarerror) (1 methods), [`MissingSensorsError`](#class-missingsensorserror) (1 methods), [`TooFewFingersError`](#class-toofewfingerserror) (2 methods), [`UnexpectedFingerCountError`](#class-unexpectedfingercounterror) (1 methods), [`TooFewArmsError`](#class-toofewarmserror) (2 methods), [`UnexpectedArmCountError`](#class-unexpectedarmcounterror) (1 methods), [`MissingInputSourceError`](#class-missinginputsourceerror) (2 methods), [`UnexpectedInputSourceError`](#class-unexpectedinputsourceerror) (1 methods), [`UndeclaredTopicError`](#class-undeclaredtopicerror) (2 methods), [`MissingDriveConnectionError`](#class-missingdriveconnectionerror) (1 methods), [`InvalidRobotAnnotation`](#class-invalidrobotannotation) (2 methods), [`RobotDescriptionMissingError`](#class-robotdescriptionmissingerror) (2 methods), [`StartPoseWithoutMobileBaseError`](#class-startposewithoutmobilebaseerror) (2 methods)

## Classes

### Class `RobotPartValidationError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L19-L33`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L19-L33) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 14 prod, 0 test

Raised when a robot part does not carry what one of its mixins assumes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_part` | `RobotPartMixin` | *(required)* | The part whose assumption does not hold. |

#### `RobotPartValidationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L29-L30`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L29-L30) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `semantic_digital_twin.robots.exceptions.MissingEndEffectorError.error_message`, `semantic_digital_twin.robots.exceptions.MissingMobileBaseError.error_message`, `semantic_digital_twin.robots.exceptions.MissingTorsoError.error_message`, `semantic_digital_twin.robots.exceptions.MissingNeckError.error_message`, `semantic_digital_twin.robots.exceptions.MissingLidarError.error_message`, `semantic_digital_twin.robots.exceptions.MissingSensorsError.error_message`, `semantic_digital_twin.robots.exceptions.TooFewFingersError.error_message`, `semantic_digital_twin.robots.exceptions.UnexpectedFingerCountError.error_message` (+6 more)

#### `RobotPartValidationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L32-L33`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L32-L33) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `semantic_digital_twin.robots.exceptions.TooFewFingersError.suggest_correction`, `semantic_digital_twin.robots.exceptions.TooFewArmsError.suggest_correction`, `semantic_digital_twin.robots.exceptions.MissingInputSourceError.suggest_correction`, `semantic_digital_twin.robots.exceptions.UndeclaredTopicError.suggest_correction`

### Class `MissingEndEffectorError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L40-L46`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L40-L46) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part has no end effector attached.

#### `MissingEndEffectorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L45-L46`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L45-L46) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `MissingMobileBaseError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L50-L56`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L50-L56) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Raised when a robot part has no mobile base attached.

#### `MissingMobileBaseError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L55-L56`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L55-L56) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `MissingTorsoError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L60-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L60-L66) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part has no torso attached.

#### `MissingTorsoError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L65-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L65-L66) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `MissingNeckError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L70-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L70-L76) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Raised when a robot part has no neck attached.

#### `MissingNeckError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L75-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L75-L76) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `MissingLidarError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L80-L86`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L80-L86) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Raised when a robot part has no lidar attached.

#### `MissingLidarError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L85-L86`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L85-L86) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `MissingSensorsError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L90-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L90-L96) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part has no sensors attached.

#### `MissingSensorsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L95-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L95-L96) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `TooFewFingersError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L103-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L103-L125) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part has fewer fingers than its mixin allows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_count` | `int` | *(required)* | How many fingers the mixin requires at least. |
| `actual_count` | `int` | *(required)* | How many fingers are attached. |

#### `TooFewFingersError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L118-L122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L118-L122) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TooFewFingersError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L124-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L124-L125) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnexpectedFingerCountError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L129-L148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L129-L148) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part has a different number of fingers than its mixin allows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_count` | `int` | *(required)* | How many fingers the mixin requires. |
| `actual_count` | `int` | *(required)* | How many fingers are attached. |

#### `UnexpectedFingerCountError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L144-L148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L144-L148) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `TooFewArmsError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L152-L177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L152-L177) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part has fewer arms than its mixin allows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_count` | `int` | *(required)* | How many arms the mixin requires at least. |
| `actual_count` | `int` | *(required)* | How many arms are attached. |

#### `TooFewArmsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L167-L171`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L167-L171) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `TooFewArmsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L173-L177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L173-L177) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnexpectedArmCountError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L181-L200`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L181-L200) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Raised when a robot part has a different number of arms than its mixin allows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_count` | `int` | *(required)* | How many arms the mixin requires. |
| `actual_count` | `int` | *(required)* | How many arms are attached. |

#### `UnexpectedArmCountError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L196-L200`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L196-L200) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `MissingInputSourceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L207-L219`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L207-L219) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 6 test

Raised when nothing says where a robot part is read from.

#### `MissingInputSourceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L212-L213`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L212-L213) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingInputSourceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L215-L219`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L215-L219) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnexpectedInputSourceError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L223-L243`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L223-L243) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Raised when a robot part is handed a source of a kind it cannot be read from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `InputSource` | *(required)* | The source the part was handed. |
| `expected_source_family` | `type[InputSource]` | *(required)* | The kind of source the part can be read from. |

#### `UnexpectedInputSourceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L238-L243`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L238-L243) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `UndeclaredTopicError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L247-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L247-L263) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot part is switched onto its robot without naming a topic, and its
description declares none.

#### `UndeclaredTopicError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L253-L257`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L253-L257) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UndeclaredTopicError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L259-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L259-L263) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingDriveConnectionError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L267-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L267-L274) | **Bases:** `RobotPartValidationError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the drive of a mobile base is needed, but its robot is not attached to
its parent by a drive.

#### `MissingDriveConnectionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L273-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L273-L274) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.exceptions.RobotPartValidationError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `InvalidRobotAnnotation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L279-L293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L279-L293) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A robot annotation violates a world or part ownership constraint.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | Constraint violated by the robot annotation. |

#### `InvalidRobotAnnotation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L289-L290`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L289-L290) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidRobotAnnotation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L292-L293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L292-L293) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RobotDescriptionMissingError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L300-L318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L300-L318) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Raised when a robot is read from its description, but its class declares no
description file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_class` | `type[AbstractRobot]` | *(required)* | The robot class that declares no description file. |

#### `RobotDescriptionMissingError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L311-L312`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L311-L312) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RobotDescriptionMissingError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L314-L318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L314-L318) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StartPoseWithoutMobileBaseError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L322-L340`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L322-L340) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot without a mobile base is given a start pose relative to an
odometry frame it does not have.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_class` | `type[AbstractRobot]` | *(required)* | The robot class without a mobile base. |

#### `StartPoseWithoutMobileBaseError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L333-L337`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L333-L337) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StartPoseWithoutMobileBaseError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py:L339-L340`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/exceptions.py#L339-L340) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
