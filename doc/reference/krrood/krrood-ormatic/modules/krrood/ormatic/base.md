[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.base`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/base.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/base.py) (7 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the shared SQLAlchemy `DeclarativeBase` subclass `Base` inherited by `StoredObjectDAO` and every generated ORMatic DAO model across the workspace. Exposes a `type_mappings` attribute so all generated ORM interfaces register into a single unified SQLAlchemy `MetaData` registry.

## Contents

- **Classes:** [`Base`](#class-base) (0 methods)

## Classes

### Class `Base`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/base.py:L4-L7`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/base.py#L4-L7) | **Bases:** `DeclarativeBase` | **Class references:** 8 prod, 0 test

The single declarative base every generated ormatic interface shares.

*No methods defined directly on this class (pure data/enum/marker class).*
