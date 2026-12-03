[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.core`

- **Source:** [`robokudo/src/robokudo/types/core.py`](../../../../../../robokudo/src/robokudo/types/core.py) (88 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 6 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the root of RoboKudo's UIMA-inspired type system: `Type`, `Identifiable`, `Nameable`, `Query`, `Annotation` (carrying `source`), and `IdentifiableAnnotation`.

> **Module docstring:** Core type definitions for Robokudo.

This module provides the base type hierarchy for Robokudo's type system.
It is comparable to uima.cas.TOP in uimacpp and provides the foundation
for all other types in the system.

The module defines:

* Base Type class
* Common type mixins (Identifiable, Nameable)
* Query and Annotation types

## Contents

- **Classes:** [`Type`](#class-type) (0 methods), [`Identifiable`](#class-identifiable) (0 methods), [`Nameable`](#class-nameable) (0 methods), [`Query`](#class-query) (0 methods), [`Annotation`](#class-annotation) (0 methods), [`IdentifiableAnnotation`](#class-identifiableannotation) (0 methods)

## Classes

### Class `Type`

**Source:** [`robokudo/src/robokudo/types/core.py:L18-L25`](../../../../../../robokudo/src/robokudo/types/core.py#L18-L25) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 17 prod, 0 test

Base class for all Robokudo types.

This is the root of the type hierarchy, comparable to uima.cas.TOP in uimacpp.
All other types in the system should inherit from this class.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Identifiable`

**Source:** [`robokudo/src/robokudo/types/core.py:L29-L38`](../../../../../../robokudo/src/robokudo/types/core.py#L29-L38) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Mixin class for types that need unique identification.

Adds an ID field to types that need to be uniquely identified.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `str` | `str('')` | Unique identifier string |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Nameable`

**Source:** [`robokudo/src/robokudo/types/core.py:L42-L51`](../../../../../../robokudo/src/robokudo/types/core.py#L42-L51) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Mixin class for types that need a name.

Adds a name field to types that need to be named.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `str('')` | Name of the instance |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Query`

**Source:** [`robokudo/src/robokudo/types/core.py:L55-L64`](../../../../../../robokudo/src/robokudo/types/core.py#L55-L64) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Type representing a query in the system.

Encapsulates query information for processing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `str` | `str('')` | Query string to be processed |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Annotation`

**Source:** [`robokudo/src/robokudo/types/core.py:L68-L77`](../../../../../../robokudo/src/robokudo/types/core.py#L68-L77) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 16 test

Base class for all annotations.

Represents metadata or annotations added to data during processing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `str` | `''` | Name of the annotator that created the annotation |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IdentifiableAnnotation`

**Source:** [`robokudo/src/robokudo/types/core.py:L81-L88`](../../../../../../robokudo/src/robokudo/types/core.py#L81-L88) | **Bases:** `Annotation`, `Identifiable` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Annotation type with unique identification.

Combines annotation capabilities with unique identification.
Inherits source from Annotation and id from Identifiable.

*No methods defined directly on this class (pure data/enum/marker class).*
