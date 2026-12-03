[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.ros_msg_serializer`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py) (146 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements `Ros2MessageJSONSerializer`, `QoSProfileJSONSerializer`, and `DurationJSONSerializer` integrating arbitrary ROS 2 messages, QoS profiles, and durations with `krrood`'s JSON serializer.

> **Module docstring:** JSON serialization of ROS2 messages.

> **Note:** Set the `ROS_PYTHON_CHECK_FIELDS` environment variable to `"1"` to see why
    message parsing fails.

## Contents

- **Classes:** [`Ros2MessageJSONSerializer`](#class-ros2messagejsonserializer) (4 methods), [`QoSProfileJSONSerializer`](#class-qosprofilejsonserializer) (2 methods), [`DurationJSONSerializer`](#class-durationjsonserializer) (2 methods)

## Classes

### Class `Ros2MessageJSONSerializer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L34-L79`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L34-L79) | **Bases:** `ExternalClassJSONSerializer[None]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

Json serializer for ROS2 messages.

Since there is no common superclass for ROS2 messages, we need to rely on checking
class fields instead. That's also why T is set to None.

#### `Ros2MessageJSONSerializer._ACCEPTED_CONVERT_KWARGS`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L44-L50`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L44-L50) (7 LOC)

```python
@classproperty
@lru_cache
def _ACCEPTED_CONVERT_KWARGS(cls) -> set[str]
```

**Explanation:** Accepted keyword arguments for convert_dictionary_to_ros_message.

**Returns:** `set[str]` — Returns `set(inspect.signature(convert_dictionary_to_ros_message).parameters.keys())`.

**Implementation Details:**
- Key calls: `set`, `inspect.signature(convert_dictionary_to_ros_message).parameters.keys`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:70 (Ros2MessageJSONSerializer.from_json)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros_msg_serializer.py:14 (test_ros2_message_serializer_accepted_kwargs_cached_property)`, `test/semantic_digital_twin_test/test_ros/test_ros_msg_serializer.py:19 (test_ros2_message_serializer_accepted_kwargs_cached_property)`, `test/semantic_digital_twin_test/test_ros/test_ros_msg_serializer.py:20 (test_ros2_message_serializer_accepted_kwargs_cached_property)`

#### `Ros2MessageJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L53-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L53-L60) (8 LOC)

```python
@classmethod
def to_json(cls, *, instance: Any, **kwargs) -> dict[str, Any]
```

**Explanation:** Serialize a ROS 2 message into a JSON-compatible dictionary.

**Parameters:**
- `instance`: `Any` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `convert_ros_message_to_dictionary`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `Ros2MessageJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L63-L72`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L63-L72) (10 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type, **kwargs: Any) -> Any
```

**Explanation:** Deserialize a JSON-compatible dictionary into a ROS 2 message.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type` — The class type to instantiate.
- `**kwargs`: `Any` — Additional keyword arguments for instantiation.

**Returns:** `Any` — The instantiated class object.

**Implementation Details:**
- Key calls: `convert_dictionary_to_ros_message`, `kwargs.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`

#### `Ros2MessageJSONSerializer.matches_generic_type`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L75-L79`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L75-L79) (5 LOC)

```python
@classmethod
def matches_generic_type(cls, *, clazz: type) -> bool
```

**Explanation:** Check if the given class is a ROS 2 message class.

**Parameters:**
- `clazz`: `type` — The class type to compare against the original class type.

**Returns:** `bool` — A boolean value indicating whether the provided class type matches the original class type.

**Implementation Details:**
- Key calls: `is_ros2_message_class`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.matches_generic_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.matches_generic_type`

### Class `QoSProfileJSONSerializer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L86-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L86-L119) | **Bases:** `ExternalClassJSONSerializer[QoSProfile]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A serializer class for converting a QoSProfile instance to and from JSON format.

All fields of the QoSProfile are saved in its `__slots__` attribute with a `_`
prefix.

#### `QoSProfileJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L95-L105`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L95-L105) (11 LOC)

```python
@classmethod
def to_json(cls, *, instance: QoSProfile, **kwargs) -> dict[str, Any]
```

**Explanation:** Serialize a QoSProfile into a JSON-compatible dictionary.

**Parameters:**
- `instance`: `QoSProfile` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_full_class_name`, `to_json`, `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `QoSProfileJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L108-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L108-L119) (12 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[QoSProfile], **kwargs) -> Any
```

**Explanation:** Deserialize a JSON-compatible dictionary into a QoSProfile.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[QoSProfile]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `Any` — The instantiated class object.

**Implementation Details:**
- Recursive implementation.
- Key calls: `clazz`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`

### Class `DurationJSONSerializer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L126-L146`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L126-L146) | **Bases:** `ExternalClassJSONSerializer[Duration]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Serializer for converting Duration objects to and from JSON format.

#### `DurationJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L132-L139`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L132-L139) (8 LOC)

```python
@classmethod
def to_json(cls, *, instance: Duration, **kwargs) -> dict[str, Any]
```

**Explanation:** Serialize a Duration into a JSON-compatible dictionary.

**Parameters:**
- `instance`: `Duration` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `DurationJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py:L142-L146`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_msg_serializer.py#L142-L146) (5 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type, **kwargs) -> Any
```

**Explanation:** Deserialize a JSON-compatible dictionary into a Duration.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `Any` — The instantiated class object.

**Implementation Details:**
- Key calls: `clazz`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
