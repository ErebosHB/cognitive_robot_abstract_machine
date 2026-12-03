[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.identifier_and_name`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/identifier_and_name.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/identifier_and_name.py) (41 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Declares two foundational identity interfaces: `HasID(Mixin, Interface)` specifying a unique `id: UUID` attribute for non-owning reference tracking (consumed by `krrood-serialization`'s `ObjectReference` and domain entities across CRAM) and `HasName[NameT](Generic[NameT], SubClassSafeGeneric, Mixin, Interface)` specifying a human-readable `name: NameT` attribute whose type narrows automatically in concrete subclasses.

## Contents

- **Classes:** [`HasID`](#class-hasid) (0 methods), [`HasName`](#class-hasname) (0 methods)

## Classes

### Class `HasID`

**Source:** [`krrood/krrood-core/src/krrood/patterns/identifier_and_name.py:L14-L23`](../../../../../../../krrood/krrood-core/src/krrood/patterns/identifier_and_name.py#L14-L23) | **Bases:** `Mixin`, `Interface` | **Class references:** 7 prod, 9 test

Gives an object an identifier, which tells it apart from every other object, so that
others can refer to it by the identifier instead of holding a copy of it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `UUID` | *(required)* | The identifier that tells this object apart from every other object. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasName`

**Source:** [`krrood/krrood-core/src/krrood/patterns/identifier_and_name.py:L32-L41`](../../../../../../../krrood/krrood-core/src/krrood/patterns/identifier_and_name.py#L32-L41) | **Bases:** `Generic[NameT]`, `SubClassSafeGeneric`, `Mixin`, `Interface` | **Class references:** 6 prod, 8 test

Gives an object a name that people call it by, which need not tell it apart from
other objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `NameT` | *(required)* | What the object is called. |

*No methods defined directly on this class (pure data/enum/marker class).*
