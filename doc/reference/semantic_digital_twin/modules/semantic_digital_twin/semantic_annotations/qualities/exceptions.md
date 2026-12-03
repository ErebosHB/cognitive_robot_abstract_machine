[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.qualities.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py) (85 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines custom dataclass exceptions for semantic annotation qualities: `QualityOutsideScale` (when a quality's interval exceeds its legal scale) and `RipenessInNoSingleStage` (when a ripeness interval straddles multiple `RipenessStage` boundaries).

> **Module docstring:** The exceptions raised by the qualities of semantic annotations.

## Contents

- **Classes:** [`QualityOutsideScale`](#class-qualityoutsidescale) (2 methods), [`RipenessInNoSingleStage`](#class-ripenessinnosinglestage) (2 methods)

## Classes

### Class `QualityOutsideScale`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py:L27-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py#L27-L57) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 7 test

Raised when a quality is given a value that reaches beyond the scale it lies on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `quality` | `Quality` | *(required)* | The quality with the value outside the scale. |
| `value` | `SimpleInterval` | *(required)* | The value that reaches beyond `scale`. |
| `scale` | `SimpleInterval` | *(required)* | The scale the value has to lie within. |

#### `QualityOutsideScale.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py:L47-L51`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py#L47-L51) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `QualityOutsideScale.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py:L53-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py#L53-L57) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RipenessInNoSingleStage`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py:L64-L85`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py#L64-L85) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the stage of a ripeness is asked for, but no single stage holds its
whole value, because the value reaches into several stages.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ripeness` | `Ripeness` | *(required)* | The ripeness whose stage was asked for. |

#### `RipenessInNoSingleStage.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py:L75-L79`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py#L75-L79) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RipenessInNoSingleStage.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py:L81-L85`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/exceptions.py#L81-L85) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
