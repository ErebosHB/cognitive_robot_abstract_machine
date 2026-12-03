[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.msg_converter`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py) (121 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (8 active, 0 test-only, 1 unreferenced)

## Overview

Defines the abstract `MessageConverter` dispatch registry along with `Ros2ToSemDTConverter` and `SemDTToRos2Converter` base classes for bidirectional ROS 2 <-> Semantic Digital Twin message conversion.

## Contents

- **Classes:** [`MessageConverter`](#class-messageconverter) (5 methods), [`Ros2ToSemDTConverter`](#class-ros2tosemdtconverter) (2 methods), [`SemDTToRos2Converter`](#class-semdttoros2converter) (2 methods)

## Classes

### Class `MessageConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L24-L77`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L24-L77) | **Bases:** `ABC`, `Generic[InputType, OutputType]` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Base class for converters between ROS2 messages and their semDT representation.

If you want to add a new converter, subclass one of the two directions below and
override the convert method. No registration is necessary.

#### `MessageConverter.input_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L34-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L34-L38) (5 LOC)

```python
@classmethod
@property
def input_type(cls) -> type[InputType]
```

**Explanation:** The type this converter reads.

**Returns:** `type[InputType]` — Returns `get_args(cls.__orig_bases__[0])[0]`.

**Implementation Details:**
- Key calls: `get_args`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:65 (MessageConverter.can_convert)`

#### `MessageConverter.output_type`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L42-L46`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L42-L46) (5 LOC)

```python
@classmethod
@property
def output_type(cls) -> type[OutputType]
```

**Explanation:** The type this converter writes.

**Returns:** `type[OutputType]` — Returns `get_args(cls.__orig_bases__[0])[1]`.

**Implementation Details:**
- Key calls: `get_args`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MessageConverter.conversion_error`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L50-L53`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L50-L53) (4 LOC)

```python
@classmethod
@abstractmethod
def conversion_error(cls) -> type[ROS2ConversionError]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `type[ROS2ConversionError]` — The error raised when no converter of this direction fits.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.conversion_error`, `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.conversion_error`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:77 (MessageConverter.get_to_converter)`

#### `MessageConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L56-L65`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L56-L65) (10 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation:** Checks whether this converter can convert the given object.

Override this if you want to customize the conversion check.

**Parameters:**
- `data`: `Any` — The object to check conversion for.

**Returns:** `bool` — True if this converter can handle the conversion, False otherwise.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.CubeMarkerToSemDTConverter.can_convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.CylinderMarkerToSemDTConverter.can_convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.SphereMarkerToSemDTConverter.can_convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.MeshMarkerToSemDTConverter.can_convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:194 (CubeMarkerToSemDTConverter.can_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:213 (CylinderMarkerToSemDTConverter.can_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:233 (SphereMarkerToSemDTConverter.can_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:252 (MeshMarkerToSemDTConverter.can_convert)`

#### `MessageConverter.get_to_converter`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L68-L77`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L68-L77) (10 LOC)

```python
@classmethod
def get_to_converter(cls, input_obj: Any) -> type[MessageConverter]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `input_obj`: `Any` — The object to find a converter for.

**Returns:** `type[MessageConverter]` — The subclass of this direction that converts the given object.

**Implementation Details:**
- Key calls: `cls.conversion_error()`, `cls.conversion_error`, `type`, `recursive_subclasses`, `sub_class.can_convert`
- Raises: `ROS2ConversionError` (If no converter of this direction fits.); `cls.conversion_error()`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:99 (Ros2ToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:121 (SemDTToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_ros/converter_lookup_from_cold_import.py:24 (main)`, `test/semantic_digital_twin_test/test_ros/converter_lookup_from_cold_import.py:26 (main)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:126 (test_converter_is_found_by_the_registry)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:491 (test_a_message_no_converter_handles_is_reported_as_unconvertible_to_semdt)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:496 (test_an_object_no_converter_handles_is_reported_as_unconvertible_to_ros2)`

### Class `Ros2ToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L81-L99`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L81-L99) | **Bases:** `MessageConverter[InputType, OutputType]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 14 prod, 21 test

Base class for converters that convert ROS2 messages to their semDT representation.

#### `Ros2ToSemDTConverter.conversion_error`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L87-L88`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L87-L88) (2 LOC)

```python
@classmethod
def conversion_error(cls) -> type[ROS2ConversionError]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[ROS2ConversionError]` — The error raised when no converter of this direction fits.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.conversion_error) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.conversion_error`

#### `Ros2ToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L91-L99`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L91-L99) (9 LOC)

```python
@classmethod
def convert(cls, data: InputType, world: World) -> OutputType
```

**Explanation:** Converts the given ROS2 message to its semDT representation.

**Parameters:**
- `data`: `InputType` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `OutputType` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `cls.get_to_converter(data).convert`, `cls.get_to_converter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 15)
- Overridden by: `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.TransformToSemDTConverter.convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.TransformStampedToSemDTConverter.convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.PoseStampedToSemDTConverter.convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.PoseToSemDTConverter.convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.PointStampedToSemDTConverter.convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.Vector3StampedToSemDTConverter.convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.QuaternionToSemDTConverter.convert`, `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters.ColorToSemDTConverter.convert` (+5 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:121 (SemDTToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:61 (test_convert_transform)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:96 (test_convert_transform_without_frames)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:119 (test_convert_transform_stamped_without_a_child_frame)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:139 (test_convert_point_stamped)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:160 (test_convert_quaternion)` (+10 more)

### Class `SemDTToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L103-L121`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L103-L121) | **Bases:** `MessageConverter[InputType, OutputType]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 27 test

Base class for converters that convert semDT objects to their ROS2 message
representation.

#### `SemDTToRos2Converter.conversion_error`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L110-L111`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L110-L111) (2 LOC)

```python
@classmethod
def conversion_error(cls) -> type[ROS2ConversionError]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[ROS2ConversionError]` — The error raised when no converter of this direction fits.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.conversion_error) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.conversion_error`

#### `SemDTToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py:L114-L121`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/msg_converter.py#L114-L121) (8 LOC)

```python
@classmethod
def convert(cls, data: InputType) -> OutputType
```

**Explanation:** Converts the given semDT object to its ROS2 message representation.

**Parameters:**
- `data`: `InputType` — The semDT object to convert.

**Returns:** `OutputType` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `cls.get_to_converter(data).convert`, `cls.get_to_converter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 23)
- Overridden by: `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.HomogeneousTransformationMatrixToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.PoseToRos2StampedConverter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.PoseToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.Point3ToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.Vector3ToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.QuaternionToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ColorToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert` (+4 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:300 (VizMarkerPublisher._add_markers_for_shapes)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:81 (test_convert_transform)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:148 (test_convert_point_stamped)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:170 (test_convert_quaternion)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:190 (test_convert_vector3)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:221 (test_convert_pose_stamped)` (+18 more)
