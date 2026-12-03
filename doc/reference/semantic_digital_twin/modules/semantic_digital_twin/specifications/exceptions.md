[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.specifications.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py) (41 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `VisualCollisionBackupDisabledError`, raised by world/robot specifications when visual-as-collision fallback is requested while disabled.

> **Module docstring:** Exceptions raised by specifications of things placed into a world.

## Contents

- **Classes:** [`VisualCollisionBackupDisabledError`](#class-visualcollisionbackupdisablederror) (2 methods)

## Classes

### Class `VisualCollisionBackupDisabledError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py:L20-L41`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py#L20-L41) | **Bases:** `UsageError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a robot whose description leaves parts without collision geometry is
given a parser that does not let those parts collide with their visual geometry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_class` | `type[AbstractRobot]` | *(required)* | The robot class that needs its visual geometry as collision backup. |

#### `VisualCollisionBackupDisabledError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py:L31-L35`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py#L31-L35) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `VisualCollisionBackupDisabledError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py:L37-L41`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/exceptions.py#L37-L41) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
