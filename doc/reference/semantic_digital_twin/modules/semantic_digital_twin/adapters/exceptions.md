[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py) (85 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines shared adapter exceptions (`UnsupportedFBXAxis`, `UnexpectedArrayShape`, and `ScrewJointUnsupportedByMujocoError`) raised by file parsers and simulator exporters.

> **Module docstring:** Exceptions of the adapters that read worlds from files and export them to simulators.

## Contents

- **Classes:** [`UnsupportedFBXAxis`](#class-unsupportedfbxaxis) (2 methods), [`UnexpectedArrayShape`](#class-unexpectedarrayshape) (2 methods), [`ScrewJointUnsupportedByMujocoError`](#class-screwjointunsupportedbymujocoerror) (2 methods)

## Classes

### Class `UnsupportedFBXAxis`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L14-L33`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L14-L33) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the global settings of an FBX file name an axis that does not exist.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis_index` | `int` | `field(kw_only=True)` | The index of the axis. |
| `sign` | `int` | `field(kw_only=True)` | The direction of the axis. |

#### `UnsupportedFBXAxis.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L29-L30`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L29-L30) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedFBXAxis.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L32-L33`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L32-L33) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnexpectedArrayShape`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L37-L61`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L37-L61) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Raised when an array does not have the shape its use requires.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `array_name` | `str` | `field(kw_only=True)` | The name of the array. |
| `expected_shape` | `str` | `field(kw_only=True)` | The shape the array must have, with letters standing for any size. |
| `actual_shape` | `list[int]` | `field(kw_only=True)` | The shape the array has. |

#### `UnexpectedArrayShape.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L57-L58`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L57-L58) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnexpectedArrayShape.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L60-L61`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L60-L61) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ScrewJointUnsupportedByMujocoError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L65-L85`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L65-L85) | **Bases:** `UsageError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a connection that rotates and translates at once is exported to MuJoCo,
which has hinge and slide joints but no helical joint.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection_name` | `PrefixedName` | *(required)* | The name of the helical connection that was exported. |

#### `ScrewJointUnsupportedByMujocoError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L76-L79`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L76-L79) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ScrewJointUnsupportedByMujocoError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py:L81-L85`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/exceptions.py#L81-L85) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
