[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.part_finding.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py) (57 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `PartFindingServerUnknownError` (missing server URL configuration) and `PartFindingServerError` (HTTP/remote execution failures) for the part-finding client-server adapter.

## Contents

- **Classes:** [`PartFindingServerUnknownError`](#class-partfindingserverunknownerror) (2 methods), [`PartFindingServerError`](#class-partfindingservererror) (2 methods)

## Classes

### Class `PartFindingServerUnknownError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py:L10-L27`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py#L10-L27) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a part finding client is given no server to ask.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `str` | `field(kw_only=True)` | The environment variable that names the server by default. |

#### `PartFindingServerUnknownError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py:L20-L21`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py#L20-L21) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PartFindingServerUnknownError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py:L23-L27`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py#L23-L27) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PartFindingServerError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py:L31-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py#L31-L57) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Raised when a part finding server does not answer a query with the parts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `url` | `str` | `field(kw_only=True)` | The address that was requested. |
| `status_code` | `int` | `field(kw_only=True)` | The status the server answered with. |

#### `PartFindingServerError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py:L46-L47`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py#L46-L47) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PartFindingServerError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py:L49-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/exceptions.py#L49-L57) (9 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
