[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.utils`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/utils.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/utils.py) (24 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides lightweight ROS 2 message reflection utilities (`is_ros2_message` and `is_ros2_message_class`) used by serializers and converters.

## Contents

- **Top-Level Functions:** [`is_ros2_message`](#is_ros2_message), [`is_ros2_message_class`](#is_ros2_message_class)

## Top-Level Functions

### `is_ros2_message`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/utils.py:L6-L13`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/utils.py#L6-L13) (8 LOC)

```python
def is_ros2_message(obj: Any) -> bool
```

**Explanation:** Determines if the given object is a ROS 2 message.

**Parameters:**
- `obj`: `Any` — The object to be checked.

**Returns:** `bool` — True if the object is from a ROS 2 message module; False otherwise.

**Implementation Details:**
- Key calls: `hasattr`, `inspect.getmodule`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/utils.py:24 (is_ros2_message_class)`

### `is_ros2_message_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/utils.py:L16-L24`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/utils.py#L16-L24) (9 LOC)

```python
def is_ros2_message_class(clazz: type) -> bool
```

**Explanation:** Checks if a class is a ROS2 message based on its slots and field types and hope
nothing else has the same.

**Parameters:**
- `clazz`: `type` — class to check

**Returns:** `bool` — whether it's a ros2 message

**Implementation Details:**
- Key calls: `inspect.isclass`, `is_ros2_message`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:79 (Ros2MessageJSONSerializer.matches_generic_type)`
