[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.ros2_node`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_node.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_node.py) (19 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `HasROS2Node` dataclass mixin carrying a `node: rclpy.node.Node` field for ROS 2 adapter components.

## Contents

- **Classes:** [`HasROS2Node`](#class-hasros2node) (0 methods)

## Classes

### Class `HasROS2Node`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_node.py:L11-L19`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_node.py#L11-L19) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 20 prod, 3 test

Base class for everything that communicates over a ROS2 node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Node` | `field(kw_only=True)` | The node the communication happens on. |

*No methods defined directly on this class (pure data/enum/marker class).*
