[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.datastructures.trajectory`

- **Source:** [`coraplex/src/coraplex/datastructures/trajectory.py`](../../../../../../coraplex/src/coraplex/datastructures/trajectory.py) (21 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `PoseTrajectory` dataclass wrapping an ordered `list[Pose]` of 3D waypoints consumed by `FollowToolCenterPointPathAction`.

> **Module docstring:** Sequences of poses that a motion passes through in order.

## Contents

- **Classes:** [`PoseTrajectory`](#class-posetrajectory) (0 methods)

## Classes

### Class `PoseTrajectory`

**Source:** [`coraplex/src/coraplex/datastructures/trajectory.py:L13-L21`](../../../../../../coraplex/src/coraplex/datastructures/trajectory.py#L13-L21) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Immutable wrapper for a sequence of waypoint poses.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `poses` | `list[Pose]` | *(required)* | Ordered waypoint poses. |

*No methods defined directly on this class (pure data/enum/marker class).*
