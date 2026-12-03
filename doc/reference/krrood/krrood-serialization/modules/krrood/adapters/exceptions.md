[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-serialization`)](../../../README.md)

# Module `krrood.adapters.exceptions`

- **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py) (178 lines)
- **Package / Subpackage:** `krrood/krrood-serialization`
- **Definitions:** 11 classes, 0 top-level functions, 17 total functions/methods (17 active, 0 test-only, 0 unreferenced)

## Overview

Declares the `JSONSerializationError` hierarchy of `DataclassException` subclasses covering missing or malformed `__json_type__` discriminators (`MissingTypeError`, `InvalidTypeFormatError`, `UnknownModuleError`, `ClassNotFoundError`), missing serializer registrations (`ClassNotSerializableError`, `ClassNotDeserializableError`), unresolved cross-references (`UntrackedObjectError`), and unsupported NumPy dtypes (`ArrayElementTypeSerializationError`, `ObjectArraySerializationError`, `StructuredArraySerializationError`).

## Contents

- **Classes:** [`JSONSerializationError`](#class-jsonserializationerror) (0 methods), [`MissingTypeError`](#class-missingtypeerror) (2 methods), [`InvalidTypeFormatError`](#class-invalidtypeformaterror) (2 methods), [`UnknownModuleError`](#class-unknownmoduleerror) (2 methods), [`ClassNotFoundError`](#class-classnotfounderror) (2 methods), [`ClassNotSerializableError`](#class-classnotserializableerror) (2 methods), [`ClassNotDeserializableError`](#class-classnotdeserializableerror) (2 methods), [`UntrackedObjectError`](#class-untrackedobjecterror) (2 methods), [`ArrayElementTypeSerializationError`](#class-arrayelementtypeserializationerror) (1 methods), [`ObjectArraySerializationError`](#class-objectarrayserializationerror) (1 methods), [`StructuredArraySerializationError`](#class-structuredarrayserializationerror) (1 methods)

## Classes

### Class `JSONSerializationError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L15-L18`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L15-L18) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 0 test

Base exception for JSON (de)serialization errors.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MissingTypeError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L22-L31`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L22-L31) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when `JSONField.TYPE` is missing in the JSON data.

#### `MissingTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L27-L28`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L27-L28) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L30-L31`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L30-L31) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidTypeFormatError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L35-L46`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L35-L46) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the value of `JSONField.TYPE` is not a fully qualified class name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `invalid_type_value` | `str` | *(required)* |  |

#### `InvalidTypeFormatError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L42-L43`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L42-L43) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidTypeFormatError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L45-L46`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L45-L46) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownModuleError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L50-L61`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L50-L61) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the module named by `JSONField.TYPE` cannot be imported.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `module_name` | `str` | *(required)* |  |

#### `UnknownModuleError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L57-L58`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L57-L58) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownModuleError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L60-L61`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L60-L61) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ClassNotFoundError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L65-L77`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L65-L77) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the class named by `JSONField.TYPE` cannot be found in the module.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_name` | `str` | *(required)* |  |
| `module_name` | `str` | *(required)* |  |

#### `ClassNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L73-L74`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L73-L74) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ClassNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L76-L77`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L76-L77) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ClassNotSerializableError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L81-L92`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L81-L92) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when the class specified cannot be JSON-serialized.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `type` | *(required)* |  |

#### `ClassNotSerializableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L88-L89`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L88-L89) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ClassNotSerializableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L91-L92`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L91-L92) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ClassNotDeserializableError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L96-L107`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L96-L107) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when the class specified cannot be JSON-deserialized.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `type` | *(required)* |  |

#### `ClassNotDeserializableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L103-L104`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L103-L104) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ClassNotDeserializableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L106-L107`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L106-L107) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UntrackedObjectError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L111-L137`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L111-L137) | **Bases:** `JSONSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 8 test

Raised when a JSON document refers to an object by a key that no object was
deserialized with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `Any` | *(required)* | The key the document refers to the object with. |
| `name` | `Any` | `None` | The name the reference to the object went by, which says which object was meant. |

#### `UntrackedObjectError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L127-L131`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L127-L131) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `semantic_digital_twin.exceptions.WorldEntityWithIDNotInKwargs.error_message`

#### `UntrackedObjectError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L133-L137`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L133-L137) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `semantic_digital_twin.exceptions.WorldEntityWithIDNotInKwargs.suggest_correction`

### Class `ArrayElementTypeSerializationError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L141-L153`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L141-L153) | **Bases:** `JSONSerializationError`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a numpy array is serialized whose element type the serializer cannot
write down faithfully.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `element_type` | `np.dtype` | *(required)* | The element type of the array. |

#### `ArrayElementTypeSerializationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L152-L153`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L152-L153) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `ObjectArraySerializationError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L157-L164`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L157-L164) | **Bases:** `ArrayElementTypeSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a numpy array of Python objects is serialized, whose bytes are
references rather than values.

#### `ObjectArraySerializationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L163-L164`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L163-L164) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StructuredArraySerializationError`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L168-L178`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L168-L178) | **Bases:** `ArrayElementTypeSerializationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a numpy array of records is serialized, whose field names its element
type's byte layout does not carry.

#### `StructuredArraySerializationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/exceptions.py:L174-L178`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py#L174-L178) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
