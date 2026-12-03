[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.leaf_kind`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/leaf_kind.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/leaf_kind.py) (27 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `LeafKind` enum partitioning scalar leaf types recognized by `krrood`: `JSON_SCALAR` (`int`, `float`, `str`, `bool`, `NoneType`) used by `krrood-serialization` and `ORM_SCALAR` (`int`, `float`, `str`, `Enum`, `datetime`, `bool`, `EllipsisType`) used by `krrood-ormatic`.

> **Module docstring:** The kinds of leaf values krrood recognises.

## Contents

- **Classes:** [`LeafKind`](#class-leafkind) (0 methods)

## Classes

### Class `LeafKind`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/leaf_kind.py:L14-L27`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/leaf_kind.py#L14-L27) | **Bases:** `Enum` | **Class references:** 4 prod, 3 test

A kind of leaf value, each member holding the classes of that kind.

*No methods defined directly on this class (pure data/enum/marker class).*
