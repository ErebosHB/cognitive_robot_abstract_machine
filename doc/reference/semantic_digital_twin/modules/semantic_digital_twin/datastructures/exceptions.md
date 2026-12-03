[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py) (49 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ConnectionNotInJointStateError`, raised when querying a `JointState` for a connection that has no target value.

> **Module docstring:** Exceptions raised by the data structures of the semantic digital twin.

## Contents

- **Classes:** [`ConnectionNotInJointStateError`](#class-connectionnotinjointstateerror) (2 methods)

## Classes

### Class `ConnectionNotInJointStateError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py:L23-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py#L23-L49) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a joint state is asked for the target value of a connection it sets no
target value for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_state` | `JointState` | *(required)* | The joint state that was asked. |
| `connection` | `ActiveConnection1DOF` | *(required)* | The connection the joint state sets no target value for. |

#### `ConnectionNotInJointStateError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py:L39-L43`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py#L39-L43) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConnectionNotInJointStateError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py:L45-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/exceptions.py#L45-L49) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
