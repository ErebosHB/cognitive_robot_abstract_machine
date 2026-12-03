[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py) (237 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 12 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements 12 concrete `SemDTToRos2Converter` subclasses converting Semantic Digital Twin spatial types (`HomogeneousTransformationMatrix`, `Pose`, `Point3`, `Vector3`, `Quaternion`) and `Shape`s into ROS 2 `geometry_msgs` and `visualization_msgs.Marker`.

> **Module docstring:** Converters from spatial types and shapes of the world to ROS 2 messages.

## Contents

- **Classes:** [`HomogeneousTransformationMatrixToRos2Converter`](#class-homogeneoustransformationmatrixtoros2converter) (1 methods), [`PoseToRos2StampedConverter`](#class-posetoros2stampedconverter) (1 methods), [`PoseToRos2Converter`](#class-posetoros2converter) (1 methods), [`Point3ToRos2Converter`](#class-point3toros2converter) (1 methods), [`Vector3ToRos2Converter`](#class-vector3toros2converter) (1 methods), [`QuaternionToRos2Converter`](#class-quaterniontoros2converter) (1 methods), [`ColorToRos2Converter`](#class-colortoros2converter) (1 methods), [`ShapeToRos2Converter`](#class-shapetoros2converter) (1 methods), [`BoxToRos2Converter`](#class-boxtoros2converter) (1 methods), [`CylinderToRos2Converter`](#class-cylindertoros2converter) (1 methods), [`SphereToRos2Converter`](#class-spheretoros2converter) (1 methods), [`FileMeshToRos2Converter`](#class-filemeshtoros2converter) (2 methods)

## Classes

### Class `HomogeneousTransformationMatrixToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L36-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L36-L61) | **Bases:** `SemDTToRos2Converter[HomogeneousTransformationMatrix, geometry_msgs.TransformStamped]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 3 test

#### `HomogeneousTransformationMatrixToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L42-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L42-L61) (20 LOC)

```python
@classmethod
def convert(cls, data: HomogeneousTransformationMatrix) -> geometry_msgs.TransformStamped
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `HomogeneousTransformationMatrix` — The semDT object to convert.

**Returns:** `geometry_msgs.TransformStamped` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `geometry_msgs.Quaternion`, `geometry_msgs.Vector3`, `data.rotation_matrix.quaternion.to_np`, `data.position.to_np`, `str`, `geometry_msgs.TransformStamped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:48 (test_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:122 (test_tf_publisher_ignore_robot)`

### Class `PoseToRos2StampedConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L65-L82`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L65-L82) | **Bases:** `SemDTToRos2Converter[Pose, geometry_msgs.PoseStamped]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `PoseToRos2StampedConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L67-L82`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L67-L82) (16 LOC)

```python
@classmethod
def convert(cls, data: Pose) -> geometry_msgs.PoseStamped
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Pose` — The semDT object to convert.

**Returns:** `geometry_msgs.PoseStamped` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `geometry_msgs.Quaternion`, `geometry_msgs.Point`, `data.rotation_matrix.quaternion.to_np`, `data.position.to_np`, `str`, `geometry_msgs.PoseStamped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`

### Class `PoseToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L86-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L86-L101) | **Bases:** `SemDTToRos2Converter[Pose, geometry_msgs.Pose]` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

#### `PoseToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L88-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L88-L101) (14 LOC)

```python
@classmethod
def convert(cls, data: Pose) -> geometry_msgs.Pose
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Pose` — The semDT object to convert.

**Returns:** `geometry_msgs.Pose` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `geometry_msgs.Quaternion`, `geometry_msgs.Point`, `data.rotation_matrix.quaternion.to_np`, `data.position.to_np`, `geometry_msgs.Pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:165 (ShapeToRos2Converter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:226 (FileMeshToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:249 (test_convert_pose)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:483 (test_a_mesh_turned_within_its_file_is_drawn_from_its_file_origin)`

### Class `Point3ToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L105-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L105-L115) | **Bases:** `SemDTToRos2Converter[Point3, geometry_msgs.PointStamped]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `Point3ToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L107-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L107-L115) (9 LOC)

```python
@classmethod
def convert(cls, data: Point3) -> geometry_msgs.PointStamped
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Point3` — The semDT object to convert.

**Returns:** `geometry_msgs.PointStamped` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `geometry_msgs.Point`, `data.evaluate`, `str`, `geometry_msgs.PointStamped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`

### Class `Vector3ToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L119-L131`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L119-L131) | **Bases:** `SemDTToRos2Converter[Vector3, geometry_msgs.Vector3Stamped]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `Vector3ToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L123-L131`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L123-L131) (9 LOC)

```python
@classmethod
def convert(cls, data: Vector3) -> geometry_msgs.Vector3Stamped
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Vector3` — The semDT object to convert.

**Returns:** `geometry_msgs.Vector3Stamped` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `geometry_msgs.Vector3`, `data.evaluate`, `str`, `geometry_msgs.Vector3Stamped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`

### Class `QuaternionToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L135-L147`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L135-L147) | **Bases:** `SemDTToRos2Converter[Quaternion, geometry_msgs.QuaternionStamped]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `QuaternionToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L139-L147`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L139-L147) (9 LOC)

```python
@classmethod
def convert(cls, data: Quaternion) -> geometry_msgs.QuaternionStamped
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Quaternion` — The semDT object to convert.

**Returns:** `geometry_msgs.QuaternionStamped` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `geometry_msgs.Quaternion`, `data.evaluate`, `str`, `geometry_msgs.QuaternionStamped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`

### Class `ColorToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L151-L154`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L151-L154) | **Bases:** `SemDTToRos2Converter[Color, ColorRGBA]` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

#### `ColorToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L153-L154`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L153-L154) (2 LOC)

```python
@classmethod
def convert(cls, data: Color) -> ColorRGBA
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Color` — The semDT object to convert.

**Returns:** `ColorRGBA` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `std_msgs.ColorRGBA`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:164 (ShapeToRos2Converter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:196 (SpatialTypeMarkerRenderer._base_marker)`

### Class `ShapeToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L158-L166`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L158-L166) | **Bases:** `SemDTToRos2Converter[InputType, Marker]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

#### `ShapeToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L160-L166`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L160-L166) (7 LOC)

```python
@classmethod
def convert(cls, data: InputType) -> Marker
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `InputType` — The semDT object to convert.

**Returns:** `Marker` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Key calls: `PoseToRos2Converter.convert`, `ColorToRos2Converter.convert`, `str`, `visualization_msgs.Marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`
- Overridden by: `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.BoxToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.CylinderToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.SphereToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.FileMeshToRos2Converter.convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:173 (BoxToRos2Converter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:185 (CylinderToRos2Converter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:197 (SphereToRos2Converter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:225 (FileMeshToRos2Converter.convert)`

### Class `BoxToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L170-L178`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L170-L178) | **Bases:** `ShapeToRos2Converter[Box]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

#### `BoxToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L172-L178`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L172-L178) (7 LOC)

```python
@classmethod
def convert(cls, data: Box) -> Marker
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Box` — The semDT object to convert.

**Returns:** `Marker` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert, semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`

### Class `CylinderToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L182-L190`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L182-L190) | **Bases:** `ShapeToRos2Converter[Cylinder]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `CylinderToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L184-L190`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L184-L190) (7 LOC)

```python
@classmethod
def convert(cls, data: Cylinder) -> Marker
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Cylinder` — The semDT object to convert.

**Returns:** `Marker` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert, semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`

### Class `SphereToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L194-L202`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L194-L202) | **Bases:** `ShapeToRos2Converter[Sphere]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `SphereToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L196-L202`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L196-L202) (7 LOC)

```python
@classmethod
def convert(cls, data: Sphere) -> Marker
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Sphere` — The semDT object to convert.

**Returns:** `Marker` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert, semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`

### Class `FileMeshToRos2Converter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L206-L237`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L206-L237) | **Bases:** `ShapeToRos2Converter[Mesh]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a mesh to a marker that draws its file, placed at the mesh's file origin.

#### `FileMeshToRos2Converter.mesh_resource_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L212-L221`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L212-L221) (10 LOC)

```python
@classmethod
def mesh_resource_of(cls, mesh: Mesh) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mesh`: `Mesh`

**Returns:** `str` — A `package://` URI when the mesh file lies in a package's share directory, so the receiving machine resolves it in its own install; otherwise a `file://` URI.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:228 (FileMeshToRos2Converter.convert)`

#### `FileMeshToRos2Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:L224-L237`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py#L224-L237) (14 LOC)

```python
@classmethod
def convert(cls, data: Mesh) -> Marker
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`):** Converts the given semDT object to its ROS2 message representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Mesh` — The semDT object to convert.

**Returns:** `Marker` — The ROS2 message representation of the given semDT object.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `ColorRGBA`, `cls.mesh_resource_of`, `PoseToRos2Converter.convert`, `super().convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert, semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.semdt_to_ros2_converters.ShapeToRos2Converter.convert`, `semantic_digital_twin.adapters.ros.msg_converter.SemDTToRos2Converter.convert`
