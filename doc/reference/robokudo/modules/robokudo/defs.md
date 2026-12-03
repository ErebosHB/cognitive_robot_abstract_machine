[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.defs`

- **Source:** [`robokudo/src/robokudo/defs.py`](../../../../../robokudo/src/robokudo/defs.py) (82 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines package-wide identifiers (such as `PACKAGE_NAME`, test ROS node name, and logger names) alongside `Region3DWithName` (and its nested `PoseType` enum) representing a named 3D oriented bounding volume in a reference frame.

> **Module docstring:** Names shared across RoboKudo: the package, its test ROS node and its loggers, and
`Region3DWithName`.

## Contents

- **Classes:** [`Region3DWithName`](#class-region3dwithname) (0 methods), [`Region3DWithName.PoseType`](#class-region3dwithnameposetype) (0 methods)

## Classes

### Class `Region3DWithName`

**Source:** [`robokudo/src/robokudo/defs.py:L30-L82`](../../../../../robokudo/src/robokudo/defs.py#L30-L82) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A named 3D region with position, orientation and size.

This class represents a 3D region in space with a name identifier.
It includes position coordinates, quaternion orientation, and size
dimensions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `''` | Identifier for this region |
| `position_x` | `float` | `0.0` | X coordinate of the region's position |
| `position_y` | `float` | `0.0` | Y coordinate of the region's position |
| `position_z` | `float` | `0.0` | Z coordinate of the region's position |
| `orientation_x` | `float` | `0.0` | X component of the euler or quaternion orientation |
| `orientation_y` | `float` | `0.0` | Y component of the euler or quaternion orientation |
| `orientation_z` | `float` | `0.0` | Z component of the euler or quaternion orientation |
| `orientation_w` | `float` | `1.0` | W component of the quaternion orientation, unused when `pose_type` is `PoseType.EULER` |
| `x_size` | `float` | `0.0` | Size of the region in X dimension |
| `y_size` | `float` | `0.0` | Size of the region in Y dimension |
| `z_size` | `float` | `0.0` | Size of the region in Z dimension |
| `frame` | `str` | `''` | The reference frame this region is defined in. |
| `pose_type` | `PoseType` | `PoseType.QUATERNION` | Type of the pose defining the regions orientation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Region3DWithName.PoseType`

**Source:** [`robokudo/src/robokudo/defs.py:L39-L43`](../../../../../robokudo/src/robokudo/defs.py#L39-L43) | **Bases:** `Enum` | **Class references:** 1 prod, 0 test

Enum representing the supported pose types for regions.

*No methods defined directly on this class (pure data/enum/marker class).*
