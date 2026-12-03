[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ontomatic`)](../../../README.md)

# Module `krrood.ontomatic.exceptions`

- **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py) (144 lines)
- **Package / Subpackage:** `krrood/krrood-ontomatic`
- **Definitions:** 4 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines domain-specific exception dataclasses raised during OWL ontology extraction and runtime property-descriptor fact maintenance. Includes `UnMonitoredContainerTypeForDescriptor` (plain `Exception` subclass raised when a descriptor-backed field uses an unsupported container type not registered in `monitored_type_map`) and three `DataclassException` subclasses with actionable `error_message` and `suggest_correction` implementations: `NoObjectOfIndividualDeclaresProperty`, `AmbiguousDescribedClass`, and `UnsupportedClassExpression`.

> **Module docstring:** The errors raised while reading an ontology and while keeping its facts on Python
objects.

## Contents

- **Classes:** [`UnMonitoredContainerTypeForDescriptor`](#class-unmonitoredcontainertypefordescriptor) (1 methods), [`NoObjectOfIndividualDeclaresProperty`](#class-noobjectofindividualdeclaresproperty) (2 methods), [`AmbiguousDescribedClass`](#class-ambiguousdescribedclass) (2 methods), [`UnsupportedClassExpression`](#class-unsupportedclassexpression) (2 methods)

## Classes

### Class `UnMonitoredContainerTypeForDescriptor`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L23-L54`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L23-L54) | **Bases:** `Exception` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a descriptor is used on a field with a container type that is not
monitored (i.e., is not a subclass of MonitoredContainer).

This happens when your type hint of the field is using a container type that is not
supported.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `type` | *(required)* | The class whose field uses the container type. |
| `field_name` | `str` | *(required)* | The name of the field. |
| `container_type` | `type` | *(required)* | The container type that is not monitored. |

#### `UnMonitoredContainerTypeForDescriptor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L47-L54`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L47-L54) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Set the message from the class, field and container type.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `NoObjectOfIndividualDeclaresProperty`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L58-L84`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L58-L84) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a fact is stored for an individual none of whose objects, its root role
taker and its roles, has the field of the property.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `individual_object` | `Symbol` | *(required)* | An object of the individual. |
| `property_descriptor_class` | `type[PropertyDescriptor]` | *(required)* | The property of the fact. |

#### `NoObjectOfIndividualDeclaresProperty.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L74-L78`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L74-L78) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoObjectOfIndividualDeclaresProperty.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L80-L84`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L80-L84) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousDescribedClass`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L88-L114`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L88-L114) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when an anonymous class expression is declared under, or over, more than one
named class, so it describes no single class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_expression_name` | `str` | *(required)* | The name given to the anonymous class expression. |
| `candidates` | `list[str]` | *(required)* | The names of the named classes the expression could describe. |

#### `AmbiguousDescribedClass.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L104-L108`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L104-L108) (5 LOC)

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

#### `AmbiguousDescribedClass.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L110-L114`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L110-L114) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedClassExpression`

**Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L118-L144`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L118-L144) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a blank node is named as an anonymous class expression but is none of
the kinds of class expression known to the converter.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `rdflib.BNode` | *(required)* | The blank node. |
| `predicates` | `list[rdflib.URIRef]` | *(required)* | The predicates stated on the blank node. |

#### `UnsupportedClassExpression.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L134-L138`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L134-L138) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`, `map`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedClassExpression.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py:L140-L144`](../../../../../../../krrood/krrood-ontomatic/src/krrood/ontomatic/exceptions.py#L140-L144) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
