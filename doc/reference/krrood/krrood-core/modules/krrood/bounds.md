[Master Index](../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../README.md)

# Module `krrood.bounds`

- **Source:** [`krrood/krrood-core/src/krrood/bounds.py`](../../../../../../krrood/krrood-core/src/krrood/bounds.py) (45 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the generic axis-aligned region abstractions `BoundsInterface[T]` (an `Interface` combining `Generic[T]` and `SubClassSafeGeneric`) and its concrete dataclass implementation `Bounds[T]`. Both declare `lower: T` and `upper: T` corners representing minimum and maximum coordinates across every axis, allowing geometry and spatial-reasoning packages to standardize bounding boxes without committing to a single coordinate storage representation.

## Contents

- **Classes:** [`BoundsInterface`](#class-boundsinterface) (0 methods), [`Bounds`](#class-bounds) (0 methods)

## Classes

### Class `BoundsInterface`

**Source:** [`krrood/krrood-core/src/krrood/bounds.py:L15-L28`](../../../../../../krrood/krrood-core/src/krrood/bounds.py#L15-L28) | **Bases:** `Generic[T]`, `SubClassSafeGeneric`, `Interface` | **Class references:** 3 prod, 5 test

The lower and upper corner of an axis-aligned region.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower` | `T` | *(required)* | The corner with the smallest coordinate on every axis. |
| `upper` | `T` | *(required)* | The corner with the largest coordinate on every axis. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Bounds`

**Source:** [`krrood/krrood-core/src/krrood/bounds.py:L32-L45`](../../../../../../krrood/krrood-core/src/krrood/bounds.py#L32-L45) | **Bases:** `BoundsInterface[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 37 prod, 29 test

The lower and upper corner of an axis-aligned region, stored as given.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower` | `T` | *(required)* | The corner with the smallest coordinate on every axis. |
| `upper` | `T` | *(required)* | The corner with the largest coordinate on every axis. |

*No methods defined directly on this class (pure data/enum/marker class).*
