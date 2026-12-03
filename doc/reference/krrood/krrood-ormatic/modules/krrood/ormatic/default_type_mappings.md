[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.default_type_mappings`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/default_type_mappings.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/default_type_mappings.py) (121 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the frozen `TypeMapping` dataclass and `DefaultTypeMapping` enum cataloging every default Python-to-SQLAlchemy column type mapping applied by `ORMatic` when a caller supplies no explicit override. Covers builtin/stdlib types (`type`, `Enum`, `SubclassJSONSerializer`, `UUID`, `Path`, `JSONData`, `NoneType`, `date`/`time`/`timedelta`/`datetime`/`ZoneInfo`, `Decimal`, `Fraction`, `complex`, IPv4/IPv6 addresses/networks, `bytearray`) and NumPy array/scalar/datetime64 types.

## Contents

- **Classes:** [`TypeMapping`](#class-typemapping) (0 methods), [`DefaultTypeMapping`](#class-defaulttypemapping) (0 methods)

## Classes

### Class `TypeMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/default_type_mappings.py:L49-L62`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/default_type_mappings.py#L49-L62) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

A Python type and the SQLAlchemy column type that stores its values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `python_type` | `type` | *(required)* | The type of the values. |
| `column_type` | `type[sqlalchemy.types.TypeEngine]` | *(required)* | The column type that stores the values. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DefaultTypeMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/default_type_mappings.py:L65-L121`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/default_type_mappings.py#L65-L121) | **Bases:** `TypeMapping`, `enum.Enum` | **Class references:** 2 prod, 3 test

The type mappings ORMatic uses for every type the caller gives no mapping for.

Each member is a `TypeMapping` of its Python type and column type.

*No methods defined directly on this class (pure data/enum/marker class).*
