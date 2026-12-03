[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.procthor.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py) (48 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `UnpairedProcthorWalls` and `ProcthorDoorWallNotFound` exceptions raised when ProcTHOR house JSON wall/door geometry is inconsistent.

## Contents

- **Classes:** [`UnpairedProcthorWalls`](#class-unpairedprocthorwalls) (2 methods), [`ProcthorDoorWallNotFound`](#class-procthordoorwallnotfound) (2 methods)

## Classes

### Class `UnpairedProcthorWalls`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py:L9-L25`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py#L9-L25) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the walls of a house that hold no door do not come in pairs.

Each wall is described once from either side, so its walls are always paired.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wall_count` | `int` | `field(kw_only=True)` | The number of walls without a door. |

#### `UnpairedProcthorWalls.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py:L21-L22`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py#L21-L22) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnpairedProcthorWalls.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py:L24-L25`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py#L24-L25) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ProcthorDoorWallNotFound`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py:L29-L48`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py#L29-L48) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a door refers to a wall that the house does not describe.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `door_id` | `str` | `field(kw_only=True)` | The identifier of the door. |
| `wall_id` | `str \| None` | `field(kw_only=True)` | The identifier of the wall the door refers to, or None if it refers to none. |

#### `ProcthorDoorWallNotFound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py:L44-L45`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py#L44-L45) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ProcthorDoorWallNotFound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py:L47-L48`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/exceptions.py#L47-L48) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
