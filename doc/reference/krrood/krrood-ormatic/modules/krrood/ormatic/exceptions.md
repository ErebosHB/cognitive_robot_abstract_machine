[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.exceptions`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py) (296 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 13 classes, 0 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Defines thirteen domain-specific exceptions raised during ORM code generation, DAO conversion, schema inspection, and EQL-to-SQLAlchemy query translation. Covers missing DAO lookups (`NoDAOFoundError`, `NoDAOFoundForTypeError`, `NoDAOFoundForSelectionError`, `NoDAOFoundDuringParsingError`), unsupported persistence inputs (`QueryCannotBePersisted`, `UnsupportedRelationshipError`, `UncallableFunction`, `UnsupportedColumnType`, `ZoneInfoWithoutKey`), topological ordering cycles (`ConversionOrderCycle`), and loading/schema integrity errors (`StoredObjectTableNotUniqueError`, `PartOfDetachedObjectNotLoadedError`, `UnsupportedResultLoadingError`).

> **Module docstring:** Errors raised while generating ORM interfaces and while converting between domain
objects and their data access objects.

## Contents

- **Classes:** [`NoDAOFoundError`](#class-nodaofounderror) (2 methods), [`QueryCannotBePersisted`](#class-querycannotbepersisted) (2 methods), [`NoDAOFoundForTypeError`](#class-nodaofoundfortypeerror) (1 methods), [`NoDAOFoundForSelectionError`](#class-nodaofoundforselectionerror) (1 methods), [`NoDAOFoundDuringParsingError`](#class-nodaofoundduringparsingerror) (1 methods), [`UnsupportedRelationshipError`](#class-unsupportedrelationshiperror) (2 methods), [`UncallableFunction`](#class-uncallablefunction) (1 methods), [`UnsupportedColumnType`](#class-unsupportedcolumntype) (2 methods), [`ZoneInfoWithoutKey`](#class-zoneinfowithoutkey) (2 methods), [`ConversionOrderCycle`](#class-conversionordercycle) (2 methods), [`StoredObjectTableNotUniqueError`](#class-storedobjecttablenotuniqueerror) (2 methods), [`PartOfDetachedObjectNotLoadedError`](#class-partofdetachedobjectnotloadederror) (2 methods), [`UnsupportedResultLoadingError`](#class-unsupportedresultloadingerror) (2 methods)

## Classes

### Class `NoDAOFoundError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L25-L48`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L25-L48) | **Bases:** `DataclassException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Represents an error raised when no DAO (Data Access Object) class is found for a
given class.

This exception is typically used when an attempt to convert a class into a
corresponding DAO fails. It provides information about the class and the DAO
involved.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `obj` | `Any` | *(required)* | The class that no dao was found for. |

#### `NoDAOFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L40-L41`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L40-L41) (2 LOC)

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
- Overridden by: `krrood.ormatic.exceptions.NoDAOFoundForTypeError.error_message`, `krrood.ormatic.exceptions.NoDAOFoundForSelectionError.error_message`, `krrood.ormatic.exceptions.NoDAOFoundDuringParsingError.error_message`

#### `NoDAOFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L43-L48`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L43-L48) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `QueryCannotBePersisted`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L52-L70`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L52-L70) | **Bases:** `DataclassException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when an object that is to be stored holds an entity query language query in
place of a value.

A query describes the objects that would satisfy it rather than one of them, so
there is nothing to store until it is answered.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Any` | *(required)* | The query that was to be stored. |

#### `QueryCannotBePersisted.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L66-L67`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L66-L67) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `QueryCannotBePersisted.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L69-L70`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L69-L70) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `NoDAOFoundForTypeError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L74-L85`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L74-L85) | **Bases:** `NoDAOFoundError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Raised when no DAO class is found for a domain *type* rather than for a concrete
instance.

Type-driven lookups (such as EQL translation, which resolves DAOs from variable
types) store the offending type itself in `obj`, so the message reports it
directly instead of its metaclass.

#### `NoDAOFoundForTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L84-L85`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L84-L85) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.exceptions.NoDAOFoundError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `NoDAOFoundForSelectionError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L89-L96`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L89-L96) | **Bases:** `NoDAOFoundError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when none of the selected expressions of a query resolve to a DAO-bearing
type.

#### `NoDAOFoundForSelectionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L95-L96`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L95-L96) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.exceptions.NoDAOFoundError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `NoDAOFoundDuringParsingError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L100-L117`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L100-L117) | **Bases:** `NoDAOFoundError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dao` | `type` | *(required)* | The DAO class that tried to convert the cls to a DAO if any. |
| `relationship` | `RelationshipProperty` | *(required)* | The relationship that tried to create the DAO. |

#### `NoDAOFoundDuringParsingError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L111-L117`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L111-L117) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.exceptions.NoDAOFoundError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

### Class `UnsupportedRelationshipError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L121-L135`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L121-L135) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Raised when a relationship direction is not supported by the ORM mapping.

This error indicates that the relationship configuration could not be interpreted
into a domain mapping.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relationship` | `RelationshipProperty` | *(required)* |  |

#### `UnsupportedRelationshipError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L131-L132`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L131-L132) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedRelationshipError.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L134-L135`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L134-L135) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `UncallableFunction`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L139-L153`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L139-L153) | **Bases:** `NotImplementedError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when anonymous functions are reconstructed and then called.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `function_mapping` | `FunctionMapping` | *(required)* | The mapping that was used to reconstruct the function. |

#### `UncallableFunction.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L149-L153`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L149-L153) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that formats the `NotImplementedError` message explaining that an anonymous lambda reconstructed from `self.function_mapping` cannot be called again and forwards it to `super().__init__`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `UnsupportedColumnType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L157-L169`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L157-L169) | **Bases:** `DataclassException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Exception raised when a column type is neither a type_mapping nor a builtin
sqlalchemy type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `column_type` | `type` | *(required)* |  |

#### `UnsupportedColumnType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L165-L166`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L165-L166) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedColumnType.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L168-L169`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L168-L169) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `ZoneInfoWithoutKey`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L173-L190`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L173-L190) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a timezone that has no IANA key, such as one read from a file, is
written to the database, where timezones are stored by their key.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `zone` | `zoneinfo.ZoneInfo` | *(required)* | The timezone that has no key. |

#### `ZoneInfoWithoutKey.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L184-L185`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L184-L185) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ZoneInfoWithoutKey.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L187-L190`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L187-L190) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `ConversionOrderCycle`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L194-L214`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L194-L214) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the alternative mappings of a conversion cannot be put in any order,
because the orders they ask for form a cycle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cycle` | `list[ConversionOrderConstraint]` | *(required)* | The constraints that close the cycle, each one putting its earlier mapping type before its later one. |

#### `ConversionOrderCycle.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L206-L208`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L206-L208) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `'; '.join`, `constraint.description`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConversionOrderCycle.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L210-L214`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L210-L214) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `'; '.join`, `constraint.suggest_correction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `StoredObjectTableNotUniqueError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L218-L240`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L218-L240) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when not exactly one class maps the table every stored object has a row in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `table_classes` | `list[type]` | *(required)* | The classes mapping that table in the process. |

#### `StoredObjectTableNotUniqueError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L228-L234`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L228-L234) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StoredObjectTableNotUniqueError.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L236-L240`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L236-L240) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `PartOfDetachedObjectNotLoadedError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L244-L271`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L244-L271) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a DAO outside any session is asked for a part it never loaded, so the
fields of that secondary base cannot be read.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data_access_object` | `Any` | *(required)* | The DAO asked for the part. |
| `part_class` | `type` | *(required)* | The class of the part that was never loaded. |

#### `PartOfDetachedObjectNotLoadedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L260-L265`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L260-L265) (6 LOC)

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

#### `PartOfDetachedObjectNotLoadedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L267-L271`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L267-L271) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`

### Class `UnsupportedResultLoadingError`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L275-L296`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L275-L296) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a `krrood.entity_query_language.factories.set_of` query is asked
to load its rows otherwise than as it selects them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `result_loading` | `ResultLoading` | *(required)* | The result loading the query was asked to evaluate with. |

#### `UnsupportedResultLoadingError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L286-L290`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L286-L290) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedResultLoadingError.suggest_correction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:L292-L296`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py#L292-L296) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py:212 (ConversionOrderCycle.suggest_correction)`
