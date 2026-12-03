[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.exceptions`

- **Source:** [`robokudo/src/robokudo/annotators/exceptions.py`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py) (201 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 8 classes, 0 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Defines annotator-layer `RoboKudoError` dataclass exceptions (`InvalidCollectionReaderParent`, `InvalidAnalysisData`, `EmptyAnalysisScope`, `NotAPoseModelException`, `DuplicateObjectClassMesh`, `ImageResolutionMismatch`, `CameraPoseOutsideWorldError`, `QueryServerNotStarted`), each implementing `error_message` and `suggest_correction`.

> **Module docstring:** Exceptions raised by RoboKudo annotators.

## Contents

- **Classes:** [`InvalidCollectionReaderParent`](#class-invalidcollectionreaderparent) (2 methods), [`InvalidAnalysisData`](#class-invalidanalysisdata) (2 methods), [`EmptyAnalysisScope`](#class-emptyanalysisscope) (2 methods), [`NotAPoseModelException`](#class-notaposemodelexception) (2 methods), [`DuplicateObjectClassMesh`](#class-duplicateobjectclassmesh) (2 methods), [`ImageResolutionMismatch`](#class-imageresolutionmismatch) (2 methods), [`CameraPoseOutsideWorldError`](#class-cameraposeoutsideworlderror) (2 methods), [`QueryServerNotStarted`](#class-queryservernotstarted) (2 methods)

## Classes

### Class `InvalidCollectionReaderParent`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L17-L32`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L17-L32) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A collection reader has no parent sequence to initialize.

#### `InvalidCollectionReaderParent.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L22-L26`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L22-L26) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Identify the invalid reader placement.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidCollectionReaderParent.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L28-L32`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L28-L32) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Describe valid placement of the reader.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidAnalysisData`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L37-L56`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L37-L56) | **Bases:** `RoboKudoError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Analysis data does not satisfy its required type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_type` | `type` | *(required)* | Type required by the analysis operation. |
| `actual_type` | `type` | *(required)* | Type of the supplied data. |

#### `InvalidAnalysisData.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L52-L53`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L52-L53) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidAnalysisData.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L55-L56`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L55-L56) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyAnalysisScope`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L60-L74`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L60-L74) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

An analysis scope selects no data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `analysis_scope` | `object` | *(required)* | Scope that selected no analysis data. |

#### `EmptyAnalysisScope.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L70-L71`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L70-L71) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyAnalysisScope.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L73-L74`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L73-L74) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotAPoseModelException`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L81-L100`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L81-L100) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an annotator that reads body keypoints loaded a model reporting none.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotator_name` | `str` | *(required)* | Name of the annotator whose model reports no keypoints. |
| `model` | `str` | *(required)* | The model the annotator loaded. |

#### `NotAPoseModelException.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L96-L97`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L96-L97) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotAPoseModelException.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L99-L100`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L99-L100) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DuplicateObjectClassMesh`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L107-L121`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L107-L121) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when more than one mesh is configured for an object class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_name` | `str` | *(required)* | The object class with more than one mesh. |

#### `DuplicateObjectClassMesh.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L117-L118`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L117-L118) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DuplicateObjectClassMesh.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L120-L121`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L120-L121) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ImageResolutionMismatch`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L125-L147`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L125-L147) | **Bases:** `RoboKudoError`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the color and the depth image of a frame differ in resolution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_image_resolution` | `CameraResolution` | *(required)* | Resolution of the color image. |
| `depth_image_resolution` | `CameraResolution` | *(required)* | Resolution of the depth image. |

#### `ImageResolutionMismatch.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L140-L144`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L140-L144) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ImageResolutionMismatch.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L146-L147`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L146-L147) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CameraPoseOutsideWorldError`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L154-L176`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L154-L176) | **Bases:** `RoboKudoError`, `LookupError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the camera pose of a pass is measured against a body that is not part of
the world RoboKudo perceives into.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_frame_name` | `str` | *(required)* | The name of the body the camera pose is measured against. |

#### `CameraPoseOutsideWorldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L165-L170`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L165-L170) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CameraPoseOutsideWorldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L172-L176`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L172-L176) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `QueryServerNotStarted`

**Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L180-L201`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L180-L201) | **Bases:** `RoboKudoError`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a query annotator is updated before its initialisation connected it to
the query action server.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotator_name` | `str` | *(required)* | The name of the annotator that was updated too early. |

#### `QueryServerNotStarted.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L191-L195`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L191-L195) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `QueryServerNotStarted.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/exceptions.py:L197-L201`](../../../../../../robokudo/src/robokudo/annotators/exceptions.py#L197-L201) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
