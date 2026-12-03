[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.exceptions`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py) (216 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 7 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Declares seven `DataclassException` subclasses raised by `krrood.patterns` primitives: `DelegatedFactoryMethodError` and `RoleAttributeNotDeclaredError` (from `Role`), `UnmemoizableOwnerError` (from `MemoizationCache`), `KeywordNamesNoFactoryParameter` (from `HasFactoryAndKwargs`), `AmbiguousRuleError` (from `SpecificityRankedAlternative`), `InterfaceInstantiationError` (from `Interface`), and `NoGenericError` (from `HasGeneric`).

> **Module docstring:** The exceptions the patterns raise.

## Contents

- **Classes:** [`DelegatedFactoryMethodError`](#class-delegatedfactorymethoderror) (2 methods), [`RoleAttributeNotDeclaredError`](#class-roleattributenotdeclarederror) (2 methods), [`UnmemoizableOwnerError`](#class-unmemoizableownererror) (2 methods), [`KeywordNamesNoFactoryParameter`](#class-keywordnamesnofactoryparameter) (2 methods), [`AmbiguousRuleError`](#class-ambiguousruleerror) (2 methods), [`InterfaceInstantiationError`](#class-interfaceinstantiationerror) (2 methods), [`NoGenericError`](#class-nogenericerror) (2 methods)

## Classes

### Class `DelegatedFactoryMethodError`

**Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L16-L52`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L16-L52) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Raised when a role-taker factory method is invoked through a role.

A factory classmethod constructs an instance of the role taker, so delegating it
through a role would return a bare role taker and silently drop the role. The call
is refused to keep that mistake loud instead of quiet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `role_type` | `type` | *(required)* | The role type the factory method was accessed through. |
| `taker_type` | `type` | *(required)* | The role-taker type that declares the factory method. |
| `method_name` | `str` | *(required)* | The name of the delegated factory method. |

#### `DelegatedFactoryMethodError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L40-L45`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L40-L45) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DelegatedFactoryMethodError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L47-L52`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L47-L52) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RoleAttributeNotDeclaredError`

**Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L56-L85`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L56-L85) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when assigning a name that the role does not declare as one of its own
fields.

Assignments target the role itself and only its declared fields may be set, so a
write cannot silently shadow a role-taker attribute.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `role_type` | `type` | *(required)* | The role class the assignment was attempted on. |
| `attribute_name` | `str` | *(required)* | The name that was assigned. |

#### `RoleAttributeNotDeclaredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L75-L79`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L75-L79) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RoleAttributeNotDeclaredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L81-L85`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L81-L85) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnmemoizableOwnerError`

**Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L89-L117`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L89-L117) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a memoized call's owner cannot hold a cache.

A memoization cache lives exactly as long as the object whose results it caches, so
an owner whose lifetime cannot be observed has nowhere to keep one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner` | `Any` | *(required)* | The receiver of the memoized call. |
| `function_name` | `str` | *(required)* | The name of the memoized function that was called. |

#### `UnmemoizableOwnerError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L107-L111`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L107-L111) (5 LOC)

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

#### `UnmemoizableOwnerError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L113-L117`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L113-L117) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `KeywordNamesNoFactoryParameter`

**Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L121-L148`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L121-L148) | **Bases:** `DataclassException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when a keyword argument given for construction names no parameter of the
factory it is given to, which would otherwise be lost without a trace.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `factory` | `Callable[..., Any]` | *(required)* | The factory the keyword argument was given to. |
| `keyword` | `str` | *(required)* | The keyword argument that names no parameter of the factory. |

#### `KeywordNamesNoFactoryParameter.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L137-L141`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L137-L141) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `KeywordNamesNoFactoryParameter.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L143-L148`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L143-L148) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousRuleError`

**Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L152-L178`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L152-L178) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Two or more rules of a family are equally specific for the same subject, a collision
that would otherwise resolve silently by registration order.

Surfaced as an error so an accidental overlap is caught rather than masked.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subject` | `Any` | *(required)* | What the rules were asked about when the collision occurred. |
| `candidates` | `list[type]` | *(required)* | The equally specific rule classes that collided. |

#### `AmbiguousRuleError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L170-L172`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L170-L172) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousRuleError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L174-L178`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L174-L178) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InterfaceInstantiationError`

**Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L182-L196`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L182-L196) | **Bases:** `DataclassException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 10 test

Raised when an interface itself is instantiated instead of a class implementing it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interface` | `type` | *(required)* | The interface that was instantiated. |

#### `InterfaceInstantiationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L192-L193`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L192-L193) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InterfaceInstantiationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L195-L196`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L195-L196) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoGenericError`

**Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L200-L216`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L200-L216) | **Bases:** `DataclassException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 2 test

Raised when the generic argument of a class cannot be determined.

The class inherits a generic base without binding its type parameter.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `type` | *(required)* | The class whose generic argument is missing. |

#### `NoGenericError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L212-L213`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L212-L213) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoGenericError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/patterns/exceptions.py:L215-L216`](../../../../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py#L215-L216) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
