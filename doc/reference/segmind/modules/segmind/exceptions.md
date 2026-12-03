[Master Index](../../../README.md) / [Package Guide (`segmind`)](../../README.md)

# Module `segmind.exceptions`

- **Source:** [`segmind/src/segmind/exceptions.py`](../../../../../segmind/src/segmind/exceptions.py) (30 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines SegMind's domain-specific exception hierarchy, currently containing `NoSemanticAnnotationToWatch` (a `krrood.exceptions.DataclassException` subclass). Raised by `Segmind.create_for_semantic_annotation_types` when a requested `SemanticAnnotation` type has no matching instances in the target `World`, formatting both a diagnostic `error_message` and actionable `suggest_correction`.

> **Module docstring:** Errors SegMind raises when it is asked for something it cannot do.

## Contents

- **Classes:** [`NoSemanticAnnotationToWatch`](#class-nosemanticannotationtowatch) (2 methods)

## Classes

### Class `NoSemanticAnnotationToWatch`

**Source:** [`segmind/src/segmind/exceptions.py:L15-L30`](../../../../../segmind/src/segmind/exceptions.py#L15-L30) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Raised when a run asks for every semantic annotation of a type to be watched and the
world holds none of that type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation_type` | `type[SemanticAnnotation]` | *(required)* | The type asked for. |

#### `NoSemanticAnnotationToWatch.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/exceptions.py:L26-L27`](../../../../../segmind/src/segmind/exceptions.py#L26-L27) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoSemanticAnnotationToWatch.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/exceptions.py:L29-L30`](../../../../../segmind/src/segmind/exceptions.py#L29-L30) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
