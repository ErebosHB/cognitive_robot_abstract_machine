[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.tf`

- **Source:** [`robokudo/src/robokudo/types/tf.py`](../../../../../../robokudo/src/robokudo/types/tf.py) (88 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines 3D spatial transformation and pose data classes for RoboKudo's type system: `Pose` (quaternion `[x, y, z, w]` and translation), `Position`, `StampedPose`, `StampedPosition`, and `StampedTransform` (adding `child_frame`).

> **Module docstring:** Transform and pose types for Robokudo.

This module provides types for representing poses, positions, and transforms
in 3D space. It includes both timestamped and non-timestamped variants.

The module supports:

* 6-DOF poses (translation and rotation)
* 3-DOF positions (translation only)
* Reference frame specifications
* Timestamped variants
* Parent-child frame relationships

## Contents

- **Classes:** [`Pose`](#class-pose) (0 methods), [`Position`](#class-position) (0 methods), [`StampedPose`](#class-stampedpose) (0 methods), [`StampedPosition`](#class-stampedposition) (0 methods), [`StampedTransform`](#class-stampedtransform) (0 methods)

## Classes

### Class `Pose`

**Source:** [`robokudo/src/robokudo/types/tf.py:L21-L37`](../../../../../../robokudo/src/robokudo/types/tf.py#L21-L37) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 7 test

6-DOF pose representation.

Represents a full 6-degree-of-freedom pose with:
* 3D translation (x,y,z)
* 3D rotation as quaternion (x,y,z,w)

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rotation` | `list[float]` | `field(default_factory=list)` | Quaternion rotation of the pose in x,y,z,w order |
| `translation` | `list[float]` | `field(default_factory=list)` | Translation of the pose in x,y,z order |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Position`

**Source:** [`robokudo/src/robokudo/types/tf.py:L41-L48`](../../../../../../robokudo/src/robokudo/types/tf.py#L41-L48) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

3-DOF position representation.

Represents a 3-degree-of-freedom position with:
* 3D translation (x,y,z)

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `translation` | `list[float]` | `field(default_factory=list)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StampedPose`

**Source:** [`robokudo/src/robokudo/types/tf.py:L52-L60`](../../../../../../robokudo/src/robokudo/types/tf.py#L52-L60) | **Bases:** `Pose` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Timestamped 6-DOF pose with reference frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frame` | `str` | `str('')` | Reference frame identifier |
| `timestamp` | `Time` | `field(default_factory=Time)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StampedPosition`

**Source:** [`robokudo/src/robokudo/types/tf.py:L64-L72`](../../../../../../robokudo/src/robokudo/types/tf.py#L64-L72) | **Bases:** `Position` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Timestamped 3-DOF position with reference frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frame` | `str` | `str('')` | Reference frame identifier |
| `timestamp` | `Time` | `field(default_factory=Time)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StampedTransform`

**Source:** [`robokudo/src/robokudo/types/tf.py:L76-L88`](../../../../../../robokudo/src/robokudo/types/tf.py#L76-L88) | **Bases:** `StampedPose` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 3 test

Timestamped transform between coordinate frames.

Extends StampedPose with:
* Child frame ID for specifying transform target

Used to represent coordinate transformations between frames.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child_frame` | `str` | `str('')` | Target frame identifier |

*No methods defined directly on this class (pure data/enum/marker class).*
