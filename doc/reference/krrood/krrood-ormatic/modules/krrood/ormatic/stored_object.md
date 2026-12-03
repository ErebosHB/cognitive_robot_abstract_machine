[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.stored_object`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object.py) (31 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Declares `StoredObjectDAO`, the shared SQLAlchemy root table (`StoredObjectDAO`) inheriting from `Base` and `StoredObjectRow` that every ORMatic-persisted object shares a row in across all generated interfaces. Stores the global integer primary key `database_id` and the `polymorphic_type` table-name discriminator used to instantiate the concrete DAO subclass on load.

> **Module docstring:** The table every stored object has a row in, which every generated interface shares.

## Contents

- **Classes:** [`StoredObjectDAO`](#class-storedobjectdao) (0 methods)

## Classes

### Class `StoredObjectDAO`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object.py:L16-L31`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object.py#L16-L31) | **Bases:** `Base`, `StoredObjectRow` | **Class references:** 19 prod, 12 test

The row every stored object has, whatever its class and whichever interface maps it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `database_id` | `Mapped[int]` | `mapped_column(Integer, primary_key=True)` | The id of the object, which its rows in all other tables share. |
| `polymorphic_type` | `Mapped[str]` | `mapped_column(String(255), nullable=False)` | The table name of the DAO class the object is loaded as. |

*No methods defined directly on this class (pure data/enum/marker class).*
