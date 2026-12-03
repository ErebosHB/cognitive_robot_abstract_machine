[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.ros2_to_semdt_converters`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py) (299 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 13 classes, 0 top-level functions, 18 total functions/methods (18 active, 0 test-only, 0 unreferenced)

## Overview

Implements 13 concrete `Ros2ToSemDTConverter` subclasses converting ROS 2 `geometry_msgs` (Transform, TransformStamped, Pose, PoseStamped, PointStamped, Vector3Stamped, etc.) into Semantic Digital Twin spatial types.

## Contents

- **Classes:** [`TransformToSemDTConverter`](#class-transformtosemdtconverter) (1 methods), [`TransformStampedToSemDTConverter`](#class-transformstampedtosemdtconverter) (1 methods), [`PoseStampedToSemDTConverter`](#class-posestampedtosemdtconverter) (1 methods), [`PoseToSemDTConverter`](#class-posetosemdtconverter) (1 methods), [`PointStampedToSemDTConverter`](#class-pointstampedtosemdtconverter) (1 methods), [`Vector3StampedToSemDTConverter`](#class-vector3stampedtosemdtconverter) (1 methods), [`QuaternionToSemDTConverter`](#class-quaterniontosemdtconverter) (1 methods), [`ColorToSemDTConverter`](#class-colortosemdtconverter) (1 methods), [`CubeMarkerToSemDTConverter`](#class-cubemarkertosemdtconverter) (2 methods), [`CylinderMarkerToSemDTConverter`](#class-cylindermarkertosemdtconverter) (2 methods), [`SphereMarkerToSemDTConverter`](#class-spheremarkertosemdtconverter) (2 methods), [`MeshMarkerToSemDTConverter`](#class-meshmarkertosemdtconverter) (3 methods), [`LaserScanToSemDTConverter`](#class-laserscantosemdtconverter) (1 methods)

## Classes

### Class `TransformToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L40-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L40-L60) | **Bases:** `Ros2ToSemDTConverter[geometry_msgs.Transform, HomogeneousTransformationMatrix]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

Converts a transform that names no frames into a transformation matrix without
reference and child frame.

#### `TransformToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L49-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L49-L60) (12 LOC)

```python
@classmethod
def convert(cls, data: geometry_msgs.Transform, world: World) -> HomogeneousTransformationMatrix
```

**Explanation:** Converts a `geometry_msgs.Transform` message into a `HomogeneousTransformationMatrix` via `from_xyz_quaternion`, mapping translation `(x, y, z)` and rotation quaternion `(x, y, z, w)`. Used cross-package by `robokudo`'s `ROSCameraInterface`.

**Inherited Contract (`semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

**Parameters:**
- `data`: `geometry_msgs.Transform` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `HomogeneousTransformationMatrix` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:588 (ROSCameraInterface.world_T_camera_from_tf)`, `robokudo/src/robokudo/io/camera_interface.py:612 (ROSCameraInterface.warn_if_world_disagrees_with_tf)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:78 (TransformStampedToSemDTConverter.convert)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:930 (test_cached_sample_is_bound_as_the_camera_pose)`, `test/robokudo_test/test_camera_interface_observation.py:992 (warnings_after_comparing_with_tf)`

### Class `TransformStampedToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L64-L87`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L64-L87) | **Bases:** `Ros2ToSemDTConverter[geometry_msgs.TransformStamped, HomogeneousTransformationMatrix]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a transform into a transformation matrix between the bodies of the world
that its header and child frame name; a frame left empty stays unset.

#### `TransformStampedToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L75-L87`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L75-L87) (13 LOC)

```python
@classmethod
def convert(cls, data: geometry_msgs.TransformStamped, world: World) -> HomogeneousTransformationMatrix
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `geometry_msgs.TransformStamped` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `HomogeneousTransformationMatrix` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `TransformToSemDTConverter.convert`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `PoseStampedToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L91-L109`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L91-L109) | **Bases:** `Ros2ToSemDTConverter[geometry_msgs.PoseStamped, Pose]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `PoseStampedToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L95-L109`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L95-L109) (15 LOC)

```python
@classmethod
def convert(cls, data: geometry_msgs.PoseStamped, world: World) -> Pose
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `geometry_msgs.PoseStamped` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Pose` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Pose.from_xyz_quaternion`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `PoseToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L113-L125`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L113-L125) | **Bases:** `Ros2ToSemDTConverter[geometry_msgs.Pose, Pose]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

#### `PoseToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L115-L125`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L115-L125) (11 LOC)

```python
@classmethod
def convert(cls, data: geometry_msgs.Pose, world: World) -> Pose
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `geometry_msgs.Pose` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Pose` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `Pose.from_xyz_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:199 (CubeMarkerToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:218 (CylinderMarkerToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:238 (SphereMarkerToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:267 (MeshMarkerToSemDTConverter.convert)`

### Class `PointStampedToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L129-L143`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L129-L143) | **Bases:** `Ros2ToSemDTConverter[geometry_msgs.PointStamped, Point3]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `PointStampedToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L133-L143`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L133-L143) (11 LOC)

```python
@classmethod
def convert(cls, data: OutputType, world: World) -> InputType
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `OutputType` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `InputType` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Point3`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `Vector3StampedToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L147-L161`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L147-L161) | **Bases:** `Ros2ToSemDTConverter[geometry_msgs.Vector3Stamped, Vector3]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `Vector3StampedToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L151-L161`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L151-L161) (11 LOC)

```python
@classmethod
def convert(cls, data: geometry_msgs.Vector3Stamped, world: World) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `geometry_msgs.Vector3Stamped` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Vector3` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Vector3`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `QuaternionToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L165-L180`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L165-L180) | **Bases:** `Ros2ToSemDTConverter[geometry_msgs.QuaternionStamped, Quaternion]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `QuaternionToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L169-L180`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L169-L180) (12 LOC)

```python
@classmethod
def convert(cls, data: geometry_msgs.QuaternionStamped, world: World) -> Quaternion
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `geometry_msgs.QuaternionStamped` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Quaternion` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Quaternion`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `ColorToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L184-L187`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L184-L187) | **Bases:** `Ros2ToSemDTConverter[ColorRGBA, Color]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

#### `ColorToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L186-L187`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L186-L187) (2 LOC)

```python
@classmethod
def convert(cls, data: OutputType, world: World) -> InputType
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `OutputType` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `InputType` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `Color.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:200 (CubeMarkerToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:219 (CylinderMarkerToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:239 (SphereMarkerToSemDTConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:268 (MeshMarkerToSemDTConverter.convert)`

### Class `CubeMarkerToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L191-L206`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L191-L206) | **Bases:** `Ros2ToSemDTConverter[Marker, Box]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `CubeMarkerToSemDTConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L193-L194`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L193-L194) (2 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`):** Checks whether this converter can convert the given object.

Override this if you want to customize the conversion check.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Any` — The object to check conversion for.

**Returns:** `bool` — True if this converter can handle the conversion, False otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().can_convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`

#### `CubeMarkerToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L197-L206`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L197-L206) (10 LOC)

```python
@classmethod
def convert(cls, data: Marker, world: World) -> Box
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Marker` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Box` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Box`, `PoseToSemDTConverter.convert`, `ColorToSemDTConverter.convert`, `Scale`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `CylinderMarkerToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L210-L226`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L210-L226) | **Bases:** `Ros2ToSemDTConverter[Marker, Cylinder]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `CylinderMarkerToSemDTConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L212-L213`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L212-L213) (2 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`):** Checks whether this converter can convert the given object.

Override this if you want to customize the conversion check.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Any` — The object to check conversion for.

**Returns:** `bool` — True if this converter can handle the conversion, False otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().can_convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`

#### `CylinderMarkerToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L216-L226`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L216-L226) (11 LOC)

```python
@classmethod
def convert(cls, data: Marker, world: World) -> Cylinder
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Marker` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Cylinder` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Cylinder`, `PoseToSemDTConverter.convert`, `ColorToSemDTConverter.convert`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `SphereMarkerToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L230-L245`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L230-L245) | **Bases:** `Ros2ToSemDTConverter[Marker, Sphere]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `SphereMarkerToSemDTConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L232-L233`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L232-L233) (2 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`):** Checks whether this converter can convert the given object.

Override this if you want to customize the conversion check.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Any` — The object to check conversion for.

**Returns:** `bool` — True if this converter can handle the conversion, False otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().can_convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`

#### `SphereMarkerToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L236-L245`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L236-L245) (10 LOC)

```python
@classmethod
def convert(cls, data: Marker, world: World) -> Sphere
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Marker` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Sphere` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Sphere`, `PoseToSemDTConverter.convert`, `ColorToSemDTConverter.convert`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `MeshMarkerToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L249-L275`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L249-L275) | **Bases:** `Ros2ToSemDTConverter[Marker, Mesh]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### `MeshMarkerToSemDTConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L251-L252`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L251-L252) (2 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`):** Checks whether this converter can convert the given object.

Override this if you want to customize the conversion check.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Any` — The object to check conversion for.

**Returns:** `bool` — True if this converter can handle the conversion, False otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().can_convert`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.MessageConverter.can_convert`

#### `MeshMarkerToSemDTConverter.local_filename_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L255-L262`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L255-L262) (8 LOC)

```python
@classmethod
def local_filename_of(cls, mesh_resource: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mesh_resource`: `str`

**Returns:** `str` — The path of the marker's mesh on this machine: `package://` URIs are resolved in the local install, a `file://` prefix is dropped.

**Implementation Details:**
- Key calls: `mesh_resource.removeprefix`, `mesh_resource.startswith`, `PackageUriResolver().resolve`, `PackageUriResolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:270 (MeshMarkerToSemDTConverter.convert)`

#### `MeshMarkerToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L265-L275`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L265-L275) (11 LOC)

```python
@classmethod
def convert(cls, data: Marker, world: World) -> Mesh
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Marker` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `Mesh` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `world.get_kinematic_structure_entity_by_name`, `Mesh`, `PoseToSemDTConverter.convert`, `ColorToSemDTConverter.convert`, `Scale`, `cls.local_filename_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`

### Class `LaserScanToSemDTConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L279-L299`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L279-L299) | **Bases:** `Ros2ToSemDTConverter[LaserScan, LidarReading]` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 10 test

#### `LaserScanToSemDTConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:L281-L299`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py#L281-L299) (19 LOC)

```python
@classmethod
def convert(cls, data: LaserScan, world: World) -> LidarReading
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`):** Converts the given ROS2 message to its semDT representation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `LaserScan` — The ROS2 message to convert.
- `world`: `World` — The world in which the semDT object exists.

**Returns:** `LidarReading` — The semDT representation of the given ROS2 message.

**Implementation Details:**
- Key calls: `LidarReading`, `np.asarray`, `len`, `LaserScanBeamCountMismatch`, `ScanPattern`, `world.get_kinematic_structure_entity_by_name`
- Raises: `LaserScanBeamCountMismatch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Overrides: `semantic_digital_twin.adapters.ros.msg_converter.Ros2ToSemDTConverter.convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/lidar.py:38 (SubscribedLidarSource.get_lidar_reading)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:77 (test_converted_scan_keeps_the_ranges_of_the_message)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:85 (test_converted_scan_holds_the_distances_a_reading_is_typed_to_hold)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:93 (test_converted_scan_is_expressed_in_the_body_named_by_its_header)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:103 (test_converted_scan_carries_the_pattern_the_message_declares)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:118 (test_scan_whose_range_count_disagrees_with_its_angles_is_rejected)` (+1 more)
