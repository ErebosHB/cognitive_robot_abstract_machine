[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.exceptions`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py) (176 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 7 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Declares seven `DataclassException` classes for class-diagram introspection and reflection: `ClassIsUnMappedInClassDiagram`, `FieldIsUnMappedInClassDiagram`, `MissingContainedTypeOfContainer`, `CouldNotResolveType`, `MockedClassInstantiationError`, `FactoryMethodDecoratorError`, and `ArgumentsPassableOnlyByPosition`.

## Contents

- **Classes:** [`ClassIsUnMappedInClassDiagram`](#class-classisunmappedinclassdiagram) (2 methods), [`MissingContainedTypeOfContainer`](#class-missingcontainedtypeofcontainer) (2 methods), [`CouldNotResolveType`](#class-couldnotresolvetype) (2 methods), [`MockedClassInstantiationError`](#class-mockedclassinstantiationerror) (2 methods), [`FactoryMethodDecoratorError`](#class-factorymethoddecoratorerror) (2 methods), [`ArgumentsPassableOnlyByPosition`](#class-argumentspassableonlybyposition) (2 methods), [`FieldIsUnMappedInClassDiagram`](#class-fieldisunmappedinclassdiagram) (2 methods)

## Classes

### Class `ClassIsUnMappedInClassDiagram`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L9-L23`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L9-L23) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 0 test

Raised when a class is not mapped in the class diagram.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_` | `type` | *(required)* | The class that is not mapped in the class diagram. |

#### `ClassIsUnMappedInClassDiagram.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L19-L20`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L19-L20) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ClassIsUnMappedInClassDiagram.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L22-L23`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L22-L23) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingContainedTypeOfContainer`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L27-L56`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L27-L56) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a container type is missing its contained type.

For example, List without a specified type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_` | `type` | *(required)* | The class that is missing the contained type. |
| `field_name` | `str` | *(required)* | The name of the field that is missing the contained type. |
| `container_type` | `type` | *(required)* | The container type that is missing its contained type. |

#### `MissingContainedTypeOfContainer.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L49-L53`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L49-L53) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingContainedTypeOfContainer.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L55-L56`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L55-L56) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CouldNotResolveType`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L60-L84`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L60-L84) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 3 test

Raised when a type cannot be resolved.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_name` | `str` | *(required)* | The name of the type that could not be resolved. |
| `error` | `Exception \| None` | `None` | The exception that was raised when resolving the type. |
| `extra_information` | `str` | `''` | Additional information about the error. |

#### `CouldNotResolveType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L80-L81`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L80-L81) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CouldNotResolveType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L83-L84`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L83-L84) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MockedClassInstantiationError`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L88-L97`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L88-L97) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when an attempt is made to instantiate a MockedClass.

#### `MockedClassInstantiationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L93-L94`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L93-L94) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MockedClassInstantiationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L96-L97`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L96-L97) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `FactoryMethodDecoratorError`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L101-L120`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L101-L120) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when `@factory_method` does not wrap a `classmethod`.

The decorator records the factory through Python's `__set_name__` descriptor hook,
which a `classmethod` does not forward to the object it wraps. The marker must
therefore be the outermost decorator, applied above `@classmethod`; any other
placement would skip registration silently, so it is rejected here instead.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `decorated_name` | `str` | *(required)* | The name of the function the marker was applied to. |

#### `FactoryMethodDecoratorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L116-L117`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L116-L117) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `FactoryMethodDecoratorError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L119-L120`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L119-L120) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ArgumentsPassableOnlyByPosition`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L124-L151`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L124-L151) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a call has to be written with keyword arguments alone, but some of its
arguments go to parameters that take them only by position.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameters` | `inspect.Signature` | *(required)* | The parameters of the callee. |
| `parameter_names` | `tuple[str, ...]` | *(required)* | The parameters that received arguments they take only by position. |

#### `ArgumentsPassableOnlyByPosition.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L140-L145`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L140-L145) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ArgumentsPassableOnlyByPosition.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L147-L151`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L147-L151) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `FieldIsUnMappedInClassDiagram`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L155-L176`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L155-L176) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a class in the class diagram has no field of a given name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_` | `type` | *(required)* | The class that has no such field. |
| `field_name` | `str` | *(required)* | The name of the field it does not have. |

#### `FieldIsUnMappedInClassDiagram.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L170-L173`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L170-L173) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `FieldIsUnMappedInClassDiagram.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:L175-L176`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py#L175-L176) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
