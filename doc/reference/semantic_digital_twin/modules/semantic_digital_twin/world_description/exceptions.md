[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py) (125 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Provides domain-specific `DataclassException` types raised when validating world description primitives: invalid color channels, array shape mismatches, negative/asymmetric inertia tensors, and non-uniformly scaled rotated mesh files.

> **Module docstring:** Exceptions raised while describing the bodies of a world and their properties.

## Contents

- **Classes:** [`InvalidColorChannelCount`](#class-invalidcolorchannelcount) (2 methods), [`ArrayShapeError`](#class-arrayshapeerror) (2 methods), [`NegativeMomentOfInertiaError`](#class-negativemomentofinertiaerror) (2 methods), [`AsymmetricInertiaTensorError`](#class-asymmetricinertiatensorerror) (2 methods), [`MeshFileNotPlaceableByAPose`](#class-meshfilenotplaceablebyapose) (2 methods)

## Classes

### Class `InvalidColorChannelCount`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L20-L32`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L20-L32) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

A channel sequence cannot describe an RGB or RGBA color.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `channel_count` | `int` | *(required)* | Number of supplied color channels. |

#### `InvalidColorChannelCount.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L28-L29`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L28-L29) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidColorChannelCount.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L31-L32`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L31-L32) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ArrayShapeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L39-L58`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L39-L58) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

An array does not have the shape of the vector or matrix it is meant to be.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_shape` | `tuple[int, ...]` | *(required)* | The shape the array must have. |
| `shape` | `tuple[int, ...]` | *(required)* | The shape the array has. |

#### `ArrayShapeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L54-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L54-L55) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ArrayShapeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L57-L58`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L57-L58) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NegativeMomentOfInertiaError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L62-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L62-L76) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

An inertia tensor has a negative moment of inertia on its diagonal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `moments` | `NDArray` | *(required)* | The moments of inertia about the x, y and z axes. |

#### `NegativeMomentOfInertiaError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L72-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L72-L73) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NegativeMomentOfInertiaError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L75-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L75-L76) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AsymmetricInertiaTensorError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L80-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L80-L94) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The matrix of an inertia tensor is not symmetric.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `matrix` | `NDArray` | *(required)* | The matrix of the tensor. |

#### `AsymmetricInertiaTensorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L90-L91`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L90-L91) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AsymmetricInertiaTensorError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L93-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L93-L94) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MeshFileNotPlaceableByAPose`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L101-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L101-L125) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A mesh turned within its file and scaled unevenly cannot be shown by placing its
scaled file at a pose, because the scale stretches the mesh along the turned axes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_name` | `str` | *(required)* | The mesh's file. |
| `scale` | `NDArray[np.float64]` | *(required)* | The scale along the mesh's x, y and z axes. |

#### `MeshFileNotPlaceableByAPose.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L117-L122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L117-L122) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MeshFileNotPlaceableByAPose.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py:L124-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/exceptions.py#L124-L125) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
