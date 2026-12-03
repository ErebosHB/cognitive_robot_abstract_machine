[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.datastructures.ros_image_encoding`

- **Source:** [`robokudo/src/robokudo/datastructures/ros_image_encoding.py`](../../../../../../robokudo/src/robokudo/datastructures/ros_image_encoding.py) (32 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `ROSImageEncoding` `StrEnum` (`BGR8 = 'bgr8'`, `UINT16_SINGLE_CHANNEL = '16UC1'`, `FLOAT32_SINGLE_CHANNEL = '32FC1'`) shared across camera interfaces and `CVBridgeWorkaround` to avoid bare encoding string literals.

> **Module docstring:** ROS image encoding names shared by RoboKudo sensor interfaces.

## Contents

- **Classes:** [`ROSImageEncoding`](#class-rosimageencoding) (0 methods)

## Classes

### Class `ROSImageEncoding`

**Source:** [`robokudo/src/robokudo/datastructures/ros_image_encoding.py:L14-L32`](../../../../../../robokudo/src/robokudo/datastructures/ros_image_encoding.py#L14-L32) | **Bases:** `StrEnum` | **Class references:** 12 prod, 10 test

ROS image layouts independent of the physical units of their samples.

*No methods defined directly on this class (pure data/enum/marker class).*
