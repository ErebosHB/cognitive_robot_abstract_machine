[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.ros`

- **Source:** [`robokudo/src/robokudo/types/ros.py`](../../../../../../robokudo/src/robokudo/types/ros.py) (141 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines pure-Python equivalents of standard ROS camera and header message types (`Header`, `RegionOfInterest`, `CameraInfo`) inheriting from `robokudo.types.core.Type` for ROS-independent storage and serialization.

> **Module docstring:** ROS message type definitions.

This module provides Python class representations of common ROS message types.
These classes are used to maintain compatibility with ROS message structures
while working in pure Python environments.

The module includes:

* Standard ROS header
* Camera-related message types
* Region of interest definitions

## Contents

- **Classes:** [`Header`](#class-header) (0 methods), [`RegionOfInterest`](#class-regionofinterest) (0 methods), [`CameraInfo`](#class-camerainfo) (0 methods)

## Classes

### Class `Header`

**Source:** [`robokudo/src/robokudo/types/ros.py:L21-L41`](../../../../../../robokudo/src/robokudo/types/ros.py#L21-L41) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

ROS message header type.

Standard ROS message header containing sequence number, timestamp,
and coordinate frame information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seq` | `int` | `0` | Sequence number |
| `frame_id` | `str` | `str('')` | Coordinate frame identifier |
| `stamp` | `float` | `0.0` | Time stamp in seconds |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RegionOfInterest`

**Source:** [`robokudo/src/robokudo/types/ros.py:L45-L74`](../../../../../../robokudo/src/robokudo/types/ros.py#L45-L74) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

ROS region of interest message type.

Defines a rectangular region within an image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x_offset` | `int` | `0` | X coordinate of top-left corner |
| `y_offset` | `int` | `0` | Y coordinate of top-left corner |
| `height` | `int` | `0` | Height of region in pixels |
| `width` | `int` | `0` | Width of region in pixels |
| `do_rectify` | `bool` | `False` | Whether to rectify the region |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CameraInfo`

**Source:** [`robokudo/src/robokudo/types/ros.py:L78-L141`](../../../../../../robokudo/src/robokudo/types/ros.py#L78-L141) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

ROS camera calibration and metadata message type.

Contains camera calibration data and image metadata including:
* Image dimensions
* Distortion model and parameters
* Camera matrices (K, R, P)
* ROI and binning information

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `header` | `Header` | `field(default_factory=Header)` | Message header |
| `height` | `int` | `0` | Image height in pixels |
| `width` | `int` | `0` | Image width in pixels |
| `distortion_model` | `str` | `str('')` | Name of distortion model |
| `D` | `list[float]` | `field(default_factory=list)` | Distortion parameters |
| `K` | `list[float]` | `field(default_factory=list)` | Intrinsic camera matrix (3x3) |
| `R` | `list[float]` | `field(default_factory=list)` | Rotation matrix (3x3) |
| `P` | `list[float]` | `field(default_factory=list)` | Projection matrix (3x4) |
| `binning_x` | `int` | `0` | Horizontal binning factor |
| `binning_y` | `int` | `0` | Vertical binning factor |
| `roi` | `RegionOfInterest` | `field(default_factory=RegionOfInterest)` | Region of interest |

*No methods defined directly on this class (pure data/enum/marker class).*
