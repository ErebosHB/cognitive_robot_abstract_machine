[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_spatial_math`)](../../README.md)

# Module `krrood_spatial_math.spatial_types`

- **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py) (3558 lines)
- **Package / Subpackage:** `domain_models/krrood_spatial_math`
- **Definitions:** 21 classes, 1 top-level functions, 259 total functions/methods (248 active, 10 test-only, 1 unreferenced)

## Overview

Core symbolic and numeric 3D/2D spatial mathematics library (~3,558 LOC) backed by CasADi `SX` expressions via `krrood.symbolic_math` and carrying `CartesianFrame3D` metadata. Implements `SpatialType`, `HomogeneousTransformationMatrix`, `RotationMatrix`, `Point`, `Point3`, `Point2`, `Line3`, `LineSegment3`, `OrthogonalProjection`, `Vector3`, `Quaternion`, `AxisAngle`, `VectorPair`, `Displacement`, `RigidMotionRate`, `Twist`, `ScrewAxis`, `Pose`, `Pose2D`, and cached `rotation_matrix_to_quaternion`, serving as the #1 most cross-package-called library across CRAM (`semantic_digital_twin`, `coraplex`, `giskardpy`, `robokudo`, `segmind`, `experiments`).

> **Module docstring:** Symbolic spatial types, such as points, vectors, rotations, transformations, poses,
displacements, twists and screw axes, that carry the Cartesian frames they are
expressed in.

## Contents

- **Top-Level Functions:** [`rotation_matrix_to_quaternion`](#rotation_matrix_to_quaternion)
- **Classes:** [`_ConstantMatrixParts`](#class-_constantmatrixparts) (0 methods), [`SpatialFrameKey`](#class-spatialframekey) (0 methods), [`SpatialType`](#class-spatialtype) (11 methods), [`HomogeneousTransformationMatrix`](#class-homogeneoustransformationmatrix) (30 methods), [`RotationMatrix`](#class-rotationmatrix) (24 methods), [`Point`](#class-point) (4 methods), [`Point3`](#class-point3) (21 methods), [`Point2`](#class-point2) (9 methods), [`Line3`](#class-line3) (0 methods), [`LineSegment3`](#class-linesegment3) (1 methods), [`OrthogonalProjection`](#class-orthogonalprojection) (3 methods), [`Vector3`](#class-vector3) (35 methods), [`Quaternion`](#class-quaternion) (29 methods), [`AxisAngle`](#class-axisangle) (10 methods), [`VectorPair`](#class-vectorpair) (8 methods), [`Displacement`](#class-displacement) (5 methods), [`RigidMotionRate`](#class-rigidmotionrate) (6 methods), [`Twist`](#class-twist) (6 methods), [`ScrewAxis`](#class-screwaxis) (13 methods), [`Pose`](#class-pose) (23 methods), [`Pose2D`](#class-pose2d) (20 methods)

## Top-Level Functions

### `rotation_matrix_to_quaternion`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3463-L3533`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3463-L3533) (71 LOC)

```python
@sm.substitution_cache
def rotation_matrix_to_quaternion(r: Matrix)
```

**Explanation:** Cached symbolic function (`@sm.substitution_cache`) implementing a four-branch Shepperd-style algorithm to convert a 4x4 homogeneous rotation matrix `r` (a generic `sm.Matrix`) into a 4x1 unit quaternion `sm.Vector` `(x, y, z, w)` without dividing by near-zero traces. Selects the branch with largest positive denominator among `trace(r)` and the three diagonal entries `r[0,0]`, `r[1,1]`, `r[2,2]` using nested `sm.if_greater_zero` conditionals, then scales by `0.5 / sqrt(t * r[3, 3])`. Decorated with `substitution_cache` because the four-way symbolic expression graph is large; called by `Quaternion.from_rotation_matrix`.

**Contract (Docstring):** This method constructs a quaternion representation of the provided rotation matrix.

It is designed to handle different cases of rotation matrix configurations to ensure numerical stability during computation. The resultant
quaternion adheres to the expected mathematical relationship with the given rotation matrix.

> **Note:** this method uses basic symbolic types and substitution caching, because it is building a large computational graph.

**Parameters:**
- `r`: `Matrix` — The input 3x3 matrix representing a rotation.

**Returns:** A new instance of `Vector` corresponding to the quaternion for the given rotation matrix `r`.

**Implementation Details:**
- Key calls: `sm.sqrt`, `sm.if_greater_zero`, `r.trace`, `sm.Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2201 (Quaternion.from_rotation_matrix)`

## Classes

### Class `_ConstantMatrixParts`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L42-L59`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L42-L59) | **Bases:** `ca.SX`, `Enum` | **Class references:** 4 prod, 0 test

The entries a homogeneous matrix always holds, whatever it represents.

Assigned as whole rows and columns rather than element by element, because
`SpatialType._verify_type` runs on every intermediate product and each casadi
element write costs about as much as the whole slice.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SpatialFrameKey`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L62-L74`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L62-L74) | **Bases:** `StrEnum` | **Class references:** 16 prod, 0 test

The entities a spatial type is expressed against.

Both halves of the serialization name the entity the same way, so the name lives
here rather than at every place that reads or writes one.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SpatialType`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L78-L263`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L78-L263) | **Bases:** `ValueInCartesianFrame3D`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 37 prod, 5 test

Provides functionality to associate a reference frame with an object.

This mixin class allows the inclusion of a reference frame within objects that
require spatial or kinematic context. The reference frame is represented by a
`CartesianFrame3D`, which provides the necessary structural and spatial
information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `casadi_sx` | `ca.SX` | *(required)* | Implement Symbolic Math protocol. |
| `reference_frame` | `CartesianFrame3D \| None` | `field(kw_only=True, default=None)` | The reference frame associated with the object.  Can be None if no reference frame is required or applicable. |

#### `SpatialType.transform`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L100-L111`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L100-L111) (12 LOC)

```python
def transform(self, target_frame_T_reference_frame: HomogeneousTransformationMatrix) -> Self
```

**Explanation:** This object re-expressed in `target_frame_T_reference_frame`'s reference
frame.

**Parameters:**
- `target_frame_T_reference_frame`: `HomogeneousTransformationMatrix` — The transformation from this object's reference frame to the frame it should be expressed in.

**Returns:** `Self` — The object in the transformation's reference frame.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overridden by: `krrood_spatial_math.spatial_types.Point2.transform`, `krrood_spatial_math.spatial_types.Pose2D.transform`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1606 (TestTransformationMatrix.test_a_quaternion_transforms_the_way_the_operator_multiplies)`

#### `SpatialType.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L113-L126`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L113-L126) (14 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes a `SpatialType` to a JSON dictionary by extending `SubclassJSONSerializer.to_json`, writing its `reference_frame` (and subclass-specific frames such as `child_frame`) via `_frames_to_json`, and then encoding either numeric payloads via `_constant_to_json()` if `is_constant()` holds or a symbolic `sm.ExpressionGraph` under `SymbolicMathJSONKey.EXPRESSION` otherwise. Used for cross-process ROS synchronization, persistence, and RoboKudo CAS view encoding (`HomogeneousTransformationMatrixCodec.encode`).

**Contract (Docstring):** The json of a spatial type: the frames it is expressed in, and its value, as
numbers if it is constant and as the expression computing it otherwise.

**Parameters:**
- `**kwargs`

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.is_constant`, `result.update`, `self._constant_to_json`, `sm.ExpressionGraph.from_expression(expression=self).to_json`, `sm.ExpressionGraph.from_expression`, `self._frames_to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 15)
- Cross-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:445 (HomogeneousTransformationMatrixCodec.encode)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:95 (test_axis_angle_survives_json)`, `test/krrood_spatial_math_test/test_point2.py:124 (TestPoint2JSON.test_to_json_contains_data_key)`, `test/krrood_spatial_math_test/test_pose2d.py:218 (TestPose2DJSON.test_to_json_contains_data_key)`, `test/krrood_spatial_math_test/test_spatial_types.py:69 (TestRotationMatrix.test_expression_with_structural_zeros_is_written_the_same_after_a_round_trip)`, `test/krrood_spatial_math_test/test_spatial_types.py:1470 (TestTransformationMatrix.test_json)` (+10 more)

#### `SpatialType._frames_to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L128-L137`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L128-L137) (10 LOC)

```python
def _frames_to_json(self, data: dict[str, Any]) -> None
```

**Explanation:** Put references to the frames this value is expressed in into its json.

**Parameters:**
- `data`: `dict[str, Any]` — The json of this value.

**Returns:** `None`

**Implementation Details:**
- Key calls: `CartesianFrame3DReference(subject=SpatialFrameKey.REFERENCE).write`, `CartesianFrame3DReference`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix._frames_to_json`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:119 (SpatialType.to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:354 (HomogeneousTransformationMatrix._frames_to_json)`

#### `SpatialType._constant_to_json`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L140-L143`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L140-L143) (4 LOC)

```python
@abstractmethod
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix._constant_to_json`, `krrood_spatial_math.spatial_types.RotationMatrix._constant_to_json`, `krrood_spatial_math.spatial_types.Point3._constant_to_json`, `krrood_spatial_math.spatial_types.Point2._constant_to_json`, `krrood_spatial_math.spatial_types.Vector3._constant_to_json`, `krrood_spatial_math.spatial_types.Quaternion._constant_to_json`, `krrood_spatial_math.spatial_types.AxisAngle._constant_to_json`, `krrood_spatial_math.spatial_types.VectorPair._constant_to_json` (+2 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:121 (SpatialType.to_json)`

#### `SpatialType._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L146-L157`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L146-L157) (12 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Classmethod deserialization hook extending `SubclassJSONSerializer._from_json`. When `SymbolicMathJSONKey.EXPRESSION` is absent, delegates to subclass `_from_constant_json`; otherwise reconstructs the symbolic expression from `sm.ExpressionGraph.from_json(...).to_expression(expression_type=cls)` and restores attached frame references via `_frames_from_json`.

**Contract (Docstring):** Extends `SubclassJSONSerializer._from_json` by reading a constant value
from its numbers and a symbolic one from its expression graph.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`: `Any`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `result._frames_from_json`, `sm.ExpressionGraph.from_json(data=data[sm.SymbolicMathJSONKey.EXPRESSION], **kwargs).to_expression`, `sm.ExpressionGraph.from_json`, `cls._from_constant_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SpatialType._frames_from_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L159-L168`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L159-L168) (10 LOC)

```python
def _frames_from_json(self, data: dict[str, Any], **kwargs) -> None
```

**Explanation:** Set the frames this value is expressed in from references in its json.

**Parameters:**
- `data`: `dict[str, Any]` — The json of this value.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.reference_frame`
- Key calls: `self._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix._frames_from_json`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:361 (HomogeneousTransformationMatrix._frames_from_json)`

#### `SpatialType._from_constant_json`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L172-L177`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L172-L177) (6 LOC)

```python
@classmethod
@abstractmethod
def _from_constant_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs`: `Any` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix._from_constant_json`, `krrood_spatial_math.spatial_types.RotationMatrix._from_constant_json`, `krrood_spatial_math.spatial_types.Point3._from_constant_json`, `krrood_spatial_math.spatial_types.Point2._from_constant_json`, `krrood_spatial_math.spatial_types.Vector3._from_constant_json`, `krrood_spatial_math.spatial_types.Quaternion._from_constant_json`, `krrood_spatial_math.spatial_types.AxisAngle._from_constant_json`, `krrood_spatial_math.spatial_types.VectorPair._from_constant_json` (+2 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:152 (SpatialType._from_json)`

#### `SpatialType._parse_optional_frame_from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L180-L194`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L180-L194) (15 LOC)

```python
@classmethod
def _parse_optional_frame_from_json(cls, data: dict[str, Any], frame: SpatialFrameKey, **kwargs) -> CartesianFrame3D | None
```

**Explanation:** Resolve a kinematic structure entity a serialized spatial type refers to.

**Parameters:**
- `data`: `dict[str, Any]` — parsed JSON data
- `frame`: `SpatialFrameKey` — which of its frames the spatial type is asked for
- `**kwargs` — addition kwargs of _from_json

**Returns:** `CartesianFrame3D | None` — None if the spatial type refers to no such entity.

**Implementation Details:**
- Key calls: `reference.resolve`, `data.get`, `CartesianFrame3DReference`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:166 (SpatialType._frames_from_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:313 (HomogeneousTransformationMatrix._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:316 (HomogeneousTransformationMatrix._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:362 (HomogeneousTransformationMatrix._frames_from_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:737 (RotationMatrix._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1207 (Point3._from_constant_json)` (+7 more)

#### `SpatialType._ensure_consistent_frame`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L197-L232`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L197-L232) (36 LOC)

```python
@staticmethod
def _ensure_consistent_frame(spatial_objects: list[SpatialType | None]) -> CartesianFrame3D | None
```

**Explanation:** Static validation helper that scans `spatial_objects`, ignores `None` entries and objects whose `reference_frame is None`, and verifies that all remaining objects share the exact same `CartesianFrame3D`. Returns the common frame (or `None` if none is specified), or raises `ReferenceFrameMismatchError` identifying the conflicting frames and parameter type name. Called by `HomogeneousTransformationMatrix.from_point_rotation_matrix` when no explicit `reference_frame` is provided.

**Contract (Docstring):** Ensures that all provided spatial objects have a consistent reference frame.

If a mismatch in the reference frames is detected among the non-null spatial
objects, an exception is raised. If the list contains only null objects, None is
returned.

This method is primarily used to validate the reference frames of spatial
objects before proceeding with further operations.

**Parameters:**
- `spatial_objects`: `list[SpatialType | None]` — A list containing zero or more spatial objects, which can either be instances of ReferenceFrameMixin or None.

**Returns:** `CartesianFrame3D | None` — The common reference frame of the spatial objects if consistent, or None if no valid reference frame exists.

**Implementation Details:**
- Key calls: `ReferenceFrameMismatchError`, `type`
- Raises: `ReferenceFrameMismatchError`; `SpatialTypesError` (Raised when the reference frames of provided input spatial objects are inconsistent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:396 (HomogeneousTransformationMatrix.from_point_rotation_matrix)`

#### `SpatialType._copy_with_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L234-L249`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L234-L249) (16 LOC)

```python
def _copy_with_data(self, data: ca.SX) -> Self
```

**Explanation:** Build a copy of this spatial object around already-copied matrix data.

Bypasses the constructor: `data` comes from an object of this very type, so it
already satisfies `_verify_type`, and it contains the same free variables,
which are carried over rather than re-derived from the expression graph.

**Parameters:**
- `data`: `ca.SX` — The copied matrix data the result takes ownership of.

**Returns:** `Self` — A copy of this object holding `data`.

**Implementation Details:**
- Key calls: `type(self).__new__`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix._copy_with_data`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:261 (SpatialType.__deepcopy__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:666 (HomogeneousTransformationMatrix._copy_with_data)`

#### `SpatialType.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L251-L263`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L251-L263) (13 LOC)

```python
def __deepcopy__(self, memo) -> Self
```

**Explanation:** Custom deep-copy hook that clones `self.casadi_sx` under `sm.CasadiLock()` via `_copy_with_data` while sharing `reference_frame` (and `child_frame` on `HomogeneousTransformationMatrix`) by identity. Prevents deep copying a spatial value from duplicating kinematic world entities.

**Contract (Docstring):** Copy the matrix, but share the frames.

Frames are references to kinematic structure entities, which belong to the world
rather than to this object, so a deep copy must not duplicate them.

**Parameters:**
- `memo`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `id`, `sm.CasadiLock`, `self._copy_with_data`, `deepcopy`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `HomogeneousTransformationMatrix`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L267-L693`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L267-L693) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

Represents a 4x4 transformation matrix used in kinematics and transformations.

A `TransformationMatrix` encapsulates relationships between a parent coordinate
system (reference frame) and a child coordinate system through rotation and
translation. It provides utilities to derive transformations, compute dot products,
and create transformations from various inputs such as Euler angles or quaternions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child_frame` | `CartesianFrame3D \| None` | `field(kw_only=True, default=None)` | child_frame of this transformation matrix. |

#### `HomogeneousTransformationMatrix.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L284-L302`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L284-L302) (19 LOC)

```python
def __init__(self, data: sm.MatrixData | None=None, reference_frame: CartesianFrame3D | None=None, child_frame: CartesianFrame3D | None=None)
```

**Explanation:** Initializes a 4x4 homogeneous transformation matrix carrying optional `reference_frame` (parent frame) and `child_frame` metadata. Defaults to `ca.SX.eye(4)` when `data is None`, shallow-copies `data.casadi_sx` when initialized from another `SpatialType` to avoid aliasing mutations, or converts arbitrary `MatrixData` with `sm.to_sx(data)`, then runs `super().__post_init__()` which invokes `_verify_type` to validate shape `(4, 4)` and enforce bottom row `[0, 0, 0, 1]`. Instantiated across all CRAM robotics packages.

**Parameters:**
- `data`: `sm.MatrixData | None` = `None` — A 4x4 matrix of some form that represents the rotation matrix.
- `reference_frame`: `CartesianFrame3D | None` = `None`
- `child_frame`: `CartesianFrame3D | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._casadi_sx`, `self.casadi_sx`, `self.child_frame`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `ca.SX.eye`, `isinstance`, `copy`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:254 (WorldEntityWithID._from_json)`

#### `HomogeneousTransformationMatrix._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L304-L309`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L304-L309) (6 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `HomogeneousTransformationMatrix._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L312-L324`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L312-L324) (13 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls.from_xyz_quaternion`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `HomogeneousTransformationMatrix.create_with_variables`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L327-L351`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L327-L351) (25 LOC)

```python
@classmethod
def create_with_variables(cls, name: str, resolver: Callable[[], np.ndarray] | None=None) -> Self
```

**Explanation:** Classmethod factory that constructs a 4x4 symbolic `HomogeneousTransformationMatrix` whose upper 3x4 entries are `sm.FloatVariable` instances named `{cls.__name__}_{name}[{row},{column}]` and whose bottom row is `[0, 0, 0, 1]`. When a `resolver` callback is provided, each variable's `resolve` attribute is bound to read from `resolver()[row, column]` (note the closure captures the loop indices `row`, `column`). Used by `coraplex` (`HasVariablePoses.create_variable_pose`) and `giskardpy` (`ForwardKinematicsBinding.__post_init__`) to parameterize live kinematic transforms.

**Contract (Docstring):** Creates a TransformationMatrix object with float variables variables in all
relevant entries.

**Parameters:**
- `name`: `str` — Name for the variables.
- `resolver`: `Callable[[], np.ndarray] | None` = `None` — Callable that returns the actual transformation matrix when called.

**Returns:** `Self` — TransformationMatrix object with float variables.

**Implementation Details:**
- Key calls: `cls`, `transformation_matrix.append`, `range`, `sm.FloatVariable`, `column_variables.append`, `resolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/mixins.py:683 (HasVariablePoses.create_variable_pose)`, `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:73 (ForwardKinematicsBinding.__post_init__)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:396 (DrivenBaseGoal.expand)`
- Test references: `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:139 (test_a_pose_with_its_variables_substituted_keeps_its_frame)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:156 (test_a_transformation_with_its_variables_substituted_keeps_both_frames)`, `test/krrood_spatial_math_test/test_spatial_types.py:2117 (TestTransformationMatrix.test_deepcopy_of_symbolic_matrix_keeps_free_variables)`, `test/krrood_spatial_math_test/test_spatial_types.py:2130 (TestTransformationMatrix.test_pose_of_symbolic_matrix_keeps_its_free_variables)`

#### `HomogeneousTransformationMatrix._frames_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L353-L358`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L353-L358) (6 LOC)

```python
def _frames_to_json(self, data: dict[str, Any]) -> None
```

**Explanation (Inherited from `krrood_spatial_math.spatial_types.SpatialType._frames_to_json`):** Put references to the frames this value is expressed in into its json.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `dict[str, Any]` — The json of this value.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `CartesianFrame3DReference(subject=SpatialFrameKey.CHILD).write`, `CartesianFrame3DReference`, `super()._frames_to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._frames_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._frames_to_json`

#### `HomogeneousTransformationMatrix._frames_from_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L360-L364`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L360-L364) (5 LOC)

```python
def _frames_from_json(self, data: dict[str, Any], **kwargs) -> None
```

**Explanation (Inherited from `krrood_spatial_math.spatial_types.SpatialType._frames_from_json`):** Set the frames this value is expressed in from references in its json.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `dict[str, Any]` — The json of this value.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.child_frame`
- Key calls: `self._parse_optional_frame_from_json`, `super()._frames_from_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._frames_from_json`
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:156 (SpatialType._from_json)`

#### `HomogeneousTransformationMatrix._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L366-L370`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L366-L370) (5 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.position.to_np().tolist`, `self.position.to_np`, `self.quaternion.to_np().tolist`, `self.quaternion.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `HomogeneousTransformationMatrix.from_point_rotation_matrix`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L373-L410`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L373-L410) (38 LOC)

```python
@classmethod
def from_point_rotation_matrix(cls, point: Point3 | None=None, rotation_matrix: RotationMatrix | None=None, reference_frame: CartesianFrame3D | None=None, child_frame: CartesianFrame3D | None=None) -> HomogeneousTransformationMatrix
```

**Explanation:** Classmethod factory combining an optional `Point3` translation and optional `RotationMatrix` orientation into a `HomogeneousTransformationMatrix` with `reference_frame` and `child_frame`. If `reference_frame is None`, it infers and validates a common frame from `[point, rotation_matrix]` via `_ensure_consistent_frame`; initializes the matrix from identity or `rotation_matrix`, then copies `point._casadi_sx[0..2]` directly into column 3 (`_casadi_sx[0..2, 3]`). Heavily called across `coraplex`, `giskardpy`, `robokudo`, and `semantic_digital_twin`.

**Contract (Docstring):** Constructs a TransformationMatrix object from a given point, a rotation matrix,
a reference frame, and a child frame.

**Parameters:**
- `point`: `Point3 | None` = `None` — The 3D point used to set the translation part of the transformation matrix. If None, no translation is applied.
- `rotation_matrix`: `RotationMatrix | None` = `None` — The rotation matrix defines the rotational component of the transformation. If None, the identity matrix is assumed.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The reference frame for the transformation matrix. It specifies the parent coordinate system.
- `child_frame`: `CartesianFrame3D | None` = `None` — The child or target frame for the transformation. It specifies the target coordinate system.

**Returns:** `HomogeneousTransformationMatrix` — A `TransformationMatrix` instance initialized with the provided parameters or default values.

**Implementation Details:**
- Key calls: `cls`, `cls._ensure_consistent_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (27 sites) (cross-pkg: 27, intra-pkg: 4, dynamic: 0, tests: 15)
- Cross-package callers: `coraplex/src/coraplex/perception.py:201 (Detection.apply_to)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:101 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:210 (MoveToReach.standing_pose)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:691 (CartesianOrientation.build_artifacts)`, `robokudo/src/robokudo/annotators/foundation_pose.py:370 (PoseVisualization.bounding_box)`, `robokudo/src/robokudo/annotators/static_object_detector.py:265 (StaticObjectDetectorAnnotator.detect_from_body)` (+21 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:442 (HomogeneousTransformationMatrix.from_xyz_rpy)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:481 (HomogeneousTransformationMatrix.from_xyz_quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:521 (HomogeneousTransformationMatrix.from_xyz_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3054 (Pose.__init__)`
- Test references: `test/conftest.py:786 (_elevator_world_setup)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1119 (TestCartesianTasks.test_cart_goal_left_right_chain)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2294 (test_attached_two_items)`, `test/giskardpy_test/test_motion_statechart/test_insert_cylinder.py:73 (test_insert_cylinder_with_tracy)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:57 (test_a_transformation_from_parts_in_different_frames_raises)` (+10 more)

#### `HomogeneousTransformationMatrix.from_xyz_rpy`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L413-L444`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L413-L444) (32 LOC)

```python
@classmethod
def from_xyz_rpy(cls, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, roll: sm.ScalarData=0, pitch: sm.ScalarData=0, yaw: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None, child_frame: CartesianFrame3D | None=None) -> HomogeneousTransformationMatrix
```

**Explanation:** The single most cross-package-called factory in CRAM (224 exact cross-package production sites across demos, `semantic_digital_twin`, `coraplex`, `giskardpy`, `robokudo`, and `experiments`). Constructs a `Point3(x, y, z)` and a `RotationMatrix.from_rpy(roll, pitch, yaw)` using fixed-frame XYZ / intrinsic ZYX convention (`R_z(yaw) R_y(pitch) R_x(roll)`), and delegates assembly to `from_point_rotation_matrix` with optional `reference_frame` and `child_frame`.

**Contract (Docstring):** Creates a TransformationMatrix object from position (x, y, z) and Euler angles
(roll, pitch, yaw) values. The function also accepts optional reference and
child frame parameters.

**Parameters:**
- `x`: `sm.ScalarData` = `0` — The x-coordinate of the position
- `y`: `sm.ScalarData` = `0` — The y-coordinate of the position
- `z`: `sm.ScalarData` = `0` — The z-coordinate of the position
- `roll`: `sm.ScalarData` = `0` — The rotation around the x-axis
- `pitch`: `sm.ScalarData` = `0` — The rotation around the y-axis
- `yaw`: `sm.ScalarData` = `0` — The rotation around the z-axis
- `reference_frame`: `CartesianFrame3D | None` = `None` — The reference frame for the transformation
- `child_frame`: `CartesianFrame3D | None` = `None` — The child frame associated with the transformation

**Returns:** `HomogeneousTransformationMatrix` — A TransformationMatrix object created using the provided position and orientation values

**Implementation Details:**
- Key calls: `cls.from_point_rotation_matrix`, `RotationMatrix.from_rpy`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (224 sites) (cross-pkg: 224, intra-pkg: 0, dynamic: 0, tests: 578)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:230 (BulletWorldDemonstration)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:244 (BulletWorldDemonstration)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:257 (BulletWorldDemonstration)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:270 (BulletWorldDemonstration)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:205 (Nudge.on_tick)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:358 (FailureHandlingDemonstration)` (+218 more)
- Test references: `test/conftest.py:336 (cylinder_bot_world)`, `test/conftest.py:323 (cylinder_bot_world)`, `test/conftest.py:462 (self_collision_bot_world)`, `test/conftest.py:452 (self_collision_bot_world)`, `test/conftest.py:438 (self_collision_bot_world)` (+573 more)

#### `HomogeneousTransformationMatrix.from_xyz_quaternion`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L447-L483`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L447-L483) (37 LOC)

```python
@classmethod
def from_xyz_quaternion(cls, pos_x: sm.ScalarData=0, pos_y: sm.ScalarData=0, pos_z: sm.ScalarData=0, quat_x: sm.ScalarData=0, quat_y: sm.ScalarData=0, quat_z: sm.ScalarData=0, quat_w: sm.ScalarData=1, reference_frame: CartesianFrame3D | None=None, child_frame: CartesianFrame3D | None=None) -> HomogeneousTransformationMatrix
```

**Explanation:** Classmethod factory building a `HomogeneousTransformationMatrix` from translation scalars `(pos_x, pos_y, pos_z)` and quaternion components `(quat_x, quat_y, quat_z, quat_w)` (defaulting to identity quaternion `(0, 0, 0, 1)`). Constructs a `Point3` and converts a `Quaternion` via `RotationMatrix.from_quaternion` (taking the fast NumPy path for constant values), then delegates to `from_point_rotation_matrix`. Widely used in scenario builders, ROS/simulation adapters, and `_from_constant_json`.

**Contract (Docstring):** Creates a `TransformationMatrix` instance from the provided position coordinates
and quaternion values representing rotation. This method constructs a 3D point
for the position and a rotation matrix derived from the quaternion, and
initializes the transformation matrix with these along with optional reference
and child frame entities.

**Parameters:**
- `pos_x`: `sm.ScalarData` = `0` — X coordinate of the position in space.
- `pos_y`: `sm.ScalarData` = `0` — Y coordinate of the position in space.
- `pos_z`: `sm.ScalarData` = `0` — Z coordinate of the position in space.
- `quat_x`: `sm.ScalarData` = `0` — X component of the quaternion representing rotation.
- `quat_y`: `sm.ScalarData` = `0` — Y component of the quaternion representing rotation.
- `quat_z`: `sm.ScalarData` = `0` — Z component of the quaternion representing rotation.
- `quat_w`: `sm.ScalarData` = `1` — W component of the quaternion representing rotation.
- `reference_frame`: `CartesianFrame3D | None` = `None` — Optional reference frame for the transformation matrix.
- `child_frame`: `CartesianFrame3D | None` = `None` — Optional child frame for the transformation matrix.

**Returns:** `HomogeneousTransformationMatrix` — A `TransformationMatrix` object constructed from the given parameters.

**Implementation Details:**
- Key calls: `cls.from_point_rotation_matrix`, `RotationMatrix.from_quaternion`, `Quaternion`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (23 sites) (cross-pkg: 23, intra-pkg: 1, dynamic: 0, tests: 31)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:368 (CartesianGoalScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:599 (LongSequenceScenario.build_motion_statechart)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:660 (DeeplyNestedCascadeScenario.build_motion_statechart)`, `experiments/src/experiments/querying.py:161 (build_executor)`, `experiments/src/experiments/robocasa_kitchen_demo.py:357 (_spawn_robot_and_prepare_pick_up)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:52 (main)` (+17 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:319 (HomogeneousTransformationMatrix._from_constant_json)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1532 (TestCartesianTasks.test_cartesian_position_sequence_at_build)`, `test/giskardpy_test/test_motion_statechart/test_json_parsing.py:187 (test_cart_goal_simple)`, `test/giskardpy_test/test_qp/test_mimic_joints.py:85 (test_joint_goal_on_a_mimic_joint_moves_the_joint_it_mimics)`, `test/giskardpy_test/test_ros2_stuff/test_integration_daisy.py:124 (test_joints1)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:190 (TestCartGoals.test_cart_goal_1eef)` (+26 more)

#### `HomogeneousTransformationMatrix.from_xyz_axis_angle`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L486-L526`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L486-L526) (41 LOC)

```python
@classmethod
def from_xyz_axis_angle(cls, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, axis: Vector3 | sm.NumericalVector=None, angle: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None, child_frame: CartesianFrame3D | None=None) -> Self
```

**Explanation:** Classmethod factory constructing a `HomogeneousTransformationMatrix` from translation `(x, y, z)` and an axis-angle rotation (`axis`, `angle`), defaulting `axis` to `Vector3(0, 0, 1)` when `None` or converting numeric iterables via `Vector3.from_iterable`. Converts `AxisAngle(axis, angle)` via `RotationMatrix.from_axis_angle` and combines it with `Point3(x, y, z)` through `from_point_rotation_matrix`. Used when defining revolute joint transforms and directional offsets.

**Contract (Docstring):** Creates an instance of the class from x, y, z coordinates, axis and angle.

This class method generates an object using provided spatial coordinates and a
rotation defined by an axis and angle. The resulting object is defined with a
specified reference frame and child frame.

**Parameters:**
- `x`: `sm.ScalarData` = `0` — Initial x-coordinate.
- `y`: `sm.ScalarData` = `0` — Initial y-coordinate.
- `z`: `sm.ScalarData` = `0` — Initial z-coordinate.
- `axis`: `Vector3 | sm.NumericalVector` = `None` — Vector defining the axis of rotation. Defaults to Vector3(0, 0, 1) if not specified.
- `angle`: `sm.ScalarData` = `0` — Angle of rotation around the specified axis, in radians.
- `reference_frame`: `CartesianFrame3D | None` = `None` — Reference frame entity to be associated with the object.
- `child_frame`: `CartesianFrame3D | None` = `None` — Child frame entity associated with the object.

**Returns:** `Self` — An instance of the class with the specified transformations applied.

**Implementation Details:**
- Key calls: `cls.from_point_rotation_matrix`, `Point3`, `RotationMatrix.from_axis_angle`, `AxisAngle`, `Vector3`, `isinstance`, `Vector3.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 7)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:542 (KitchenPointingScenario.build_motion_statechart)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:514 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:388 (test_move_tcp_follows_sine_waypoints)`, `test/giskardpy_test/test_ros2_stuff/test_integration_hsr.py:83 (test_move_base)`, `test/krrood_spatial_math_test/test_axis_angle.py:41 (test_axis_angle_of_a_rotation_is_the_one_it_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:1520 (TestTransformationMatrix.test_reference_frames)` (+2 more)

#### `HomogeneousTransformationMatrix.x`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L529-L530`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L529-L530) (2 LOC)

```python
@property
def x(self) -> sm.Scalar
```

**Explanation:** Property returning the x-translation component of the 4x4 transformation matrix (`self[0, 3]`) as an `sm.Scalar`. Provides direct symbolic or numeric access to the child origin's x-coordinate in `reference_frame` without allocating an intermediate `Point3`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 141, tests: 152)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1788 (VolumetricBoundingBox.x_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1998 (VolumetricBoundingBox.as_shape)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2069 (PlanarBoundingBox.x_interval)`
- Test references: `test/conftest.py:728 (_apartment_world_setup)`, `test/conftest.py:787 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:132 (test_pre_grasp_pose_clears_the_body_it_grasps)`, `test/coraplex_test/test_approach_sequence.py:194 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:222 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)` (+147 more)

#### `HomogeneousTransformationMatrix.x[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L533-L534`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L533-L534) (2 LOC)

```python
@x.setter
def x(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the x-translation entry (`self[0, 3]`) of the underlying 4x4 CasADi matrix in place to `value` (numeric or symbolic `ScalarData`).

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 141, tests: 152)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1788 (VolumetricBoundingBox.x_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1998 (VolumetricBoundingBox.as_shape)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2069 (PlanarBoundingBox.x_interval)`
- Test references: `test/conftest.py:728 (_apartment_world_setup)`, `test/conftest.py:787 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:132 (test_pre_grasp_pose_clears_the_body_it_grasps)`, `test/coraplex_test/test_approach_sequence.py:194 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:222 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)` (+147 more)

#### `HomogeneousTransformationMatrix.y`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L537-L538`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L537-L538) (2 LOC)

```python
@property
def y(self) -> sm.Scalar
```

**Explanation:** Property returning the y-translation component of the 4x4 transformation matrix (`self[1, 3]`) as an `sm.Scalar`, representing the child origin's y-coordinate expressed in `reference_frame`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 137, tests: 140)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1795 (VolumetricBoundingBox.y_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1999 (VolumetricBoundingBox.as_shape)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2076 (PlanarBoundingBox.y_interval)`
- Test references: `test/conftest.py:729 (_apartment_world_setup)`, `test/conftest.py:782 (_elevator_world_setup)`, `test/conftest.py:781 (_elevator_world_setup)`, `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_costmaps.py:251 (test_position_generation)` (+135 more)

#### `HomogeneousTransformationMatrix.y[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L541-L542`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L541-L542) (2 LOC)

```python
@y.setter
def y(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the y-translation entry (`self[1, 3]`) of the underlying 4x4 CasADi matrix in place to `value` (numeric or symbolic `ScalarData`).

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 137, tests: 140)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1795 (VolumetricBoundingBox.y_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1999 (VolumetricBoundingBox.as_shape)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2076 (PlanarBoundingBox.y_interval)`
- Test references: `test/conftest.py:729 (_apartment_world_setup)`, `test/conftest.py:782 (_elevator_world_setup)`, `test/conftest.py:781 (_elevator_world_setup)`, `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_costmaps.py:251 (test_position_generation)` (+135 more)

#### `HomogeneousTransformationMatrix.z`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L545-L546`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L545-L546) (2 LOC)

```python
@property
def z(self) -> sm.Scalar
```

**Explanation:** Property returning the z-translation component of the 4x4 transformation matrix (`self[2, 3]`) as an `sm.Scalar`, representing the child origin's z-coordinate expressed in `reference_frame`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 109, tests: 107)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1802 (VolumetricBoundingBox.z_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2000 (VolumetricBoundingBox.as_shape)`
- Test references: `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:92 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:158 (test_pre_grasp_pose_of_a_surface_grasp_only_adds_the_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)` (+102 more)

#### `HomogeneousTransformationMatrix.z[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L549-L550`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L549-L550) (2 LOC)

```python
@z.setter
def z(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the z-translation entry (`self[2, 3]`) of the underlying 4x4 CasADi matrix in place to `value` (numeric or symbolic `ScalarData`).

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 109, tests: 107)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1802 (VolumetricBoundingBox.z_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2000 (VolumetricBoundingBox.as_shape)`
- Test references: `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:92 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:158 (test_pre_grasp_pose_of_a_surface_grasp_only_adds_the_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)` (+102 more)

#### `HomogeneousTransformationMatrix.dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L552-L581`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L552-L581) (30 LOC)

```python
def dot(self, other: GenericHomogeneousSpatialType) -> GenericHomogeneousSpatialType
```

**Explanation:** Applies this 4x4 rigid transformation to `other` (`Quaternion`, `Vector3`, `Point3`, `RotationMatrix`, `HomogeneousTransformationMatrix`, or `Pose`). For `Quaternion`, it drops translation and returns `self.quaternion.multiply(other)` in `self.reference_frame`; for matrix/vector spatial types, it computes `ca.mtimes(self.casadi_sx, other.casadi_sx)`, wraps the result as `type(other)`, assigns `self.reference_frame`, and propagates `other.child_frame` when chaining two transformations (deliberately skipping inner-frame equality checks for performance). Raises `UnsupportedOperationError` for unsupported operand types.

**Contract (Docstring):** The product of this transformation and `other`.

Composing this transformation onto an orientation is the quaternion product of
the two rotations; the translation does not act on an orientation and is
dropped.

**Parameters:**
- `other`: `GenericHomogeneousSpatialType` — The right-hand operand.

**Returns:** `GenericHomogeneousSpatialType` — The product, in this transformation's reference frame.

**Implementation Details:**
- Key calls: `UnsupportedOperationError`, `isinstance`, `ca.mtimes`, `type(other).from_casadi_sx`, `type`, `self.quaternion.multiply`
- Raises: `UnsupportedOperationError` (If `other` is not a spatial type this transformation multiplies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:310 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:733 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:762 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:181 (PointingAt.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:122 (PointingCone.build_artifacts)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:584 (HomogeneousTransformationMatrix.__matmul__)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1660 (TestTransformationMatrix.test_dot)`

#### `HomogeneousTransformationMatrix.__matmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L583-L584`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L583-L584) (2 LOC)

```python
def __matmul__(self, other: GenericSpatialType) -> GenericSpatialType
```

**Explanation:** Python `@` operator hook delegating directly to `self.dot(other)`. Enables concise transformation chaining (`a_T_b @ b_T_c`) and coordinate re-expression (`a_T_b @ b_P_q`, `a_T_b @ b_V_step`) throughout forward kinematics, planning, perception, and motion control.

**Parameters:**
- `other`: `GenericSpatialType`

**Returns:** `GenericSpatialType`

**Implementation Details:**
- Key calls: `self.dot`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HomogeneousTransformationMatrix.inverse`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L586-L592`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L586-L592) (7 LOC)

```python
def inverse(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes the exact analytical SE(3) inverse `b_T_a = a_T_b^{-1}` by swapping `reference_frame` and `child_frame`, setting the upper-left 3x3 block to `R^T` (`self[:3, :3].T`), and setting the translation column to `-R^T p` (`(-inv[:3, :3]).dot(other=self[:3, 3])`). Avoids generic 4x4 symbolic matrix inversion while preserving exact orthogonality. Heavily used in `giskardpy` tasks, `robokudo` camera transforms, and `semantic_digital_twin` parsers.

**Returns:** `HomogeneousTransformationMatrix`

**Implementation Details:**
- Key calls: `(-inv[:3, :3]).dot`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (18 sites) (cross-pkg: 18, intra-pkg: 0, dynamic: 7, tests: 18)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:408 (CartesianPositionTrajectory.compile_current_point_on_tick)`, `giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:64 (Pointing.build_artifacts)`, `robokudo/src/robokudo/types/camera.py:137 (CameraObservation.camera_T_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:782 (GazeboParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:773 (GazeboParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:328 (GraspClutter6DScene._add_world_frame)` (+12 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1313 (TestCartesianTasks.test_grasp_frame_orientation)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1140 (TestArticulateGraspedMechanism.test_open)`, `test/krrood_spatial_math_test/dataset/mounted_frames.py:42 (MountedFrame.express_in_own_frame)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:81 (test_a_point_changed_there_and_back_keeps_its_coordinates)`, `test/krrood_spatial_math_test/test_spatial_types.py:1530 (TestTransformationMatrix.test_reference_frames)` (+13 more)

#### `HomogeneousTransformationMatrix.invert_numeric_matrix`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L595-L610`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L595-L610) (16 LOC)

```python
@staticmethod
def invert_numeric_matrix(f1_T_f2: np.ndarray) -> np.ndarray
```

**Explanation:** Static fast-path helper that inverts a numeric 4x4 rigid NumPy transformation matrix `f1_T_f2` using `[R^T, -R^T @ t; 0, 0, 0, 1]` without constructing any CasADi symbolic expressions. Allocates a fresh `(4, 4)` array preserving `f1_T_f2.dtype`. Used in hot simulation loops such as `MujocoWheeledDriveJoints.build` and `MujocoSynchronizer._read_6dof_from_qpos` in `semantic_digital_twin`.

**Contract (Docstring):** Invert a numeric rigid homogeneous transformation without building a symbolic
expression.

**Parameters:**
- `f1_T_f2`: `np.ndarray` — A 4x4 rigid homogeneous transformation from frame f2 to f1.

**Returns:** `np.ndarray` — f2_T_f1, a new 4x4 array of the same dtype.

**Implementation Details:**
- Key calls: `np.empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2265 (MujocoWheeledDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4673 (MujocoSynchronizer._read_6dof_from_qpos)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:219 (ForwardKinematicsManager.compute_np)`

#### `HomogeneousTransformationMatrix.position`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L613-L619`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L613-L619) (7 LOC)

```python
@property
def position(self) -> Point3
```

**Explanation:** Property extracting the translation column `self.casadi_sx[:4, 3]` as a `Point3` (which retains homogeneous entry 1) inheriting `self.reference_frame`. One of the highest-traffic spatial accessors across CRAM, used in `giskardpy` Cartesian monitors (`PoseReached`, `PositionReached`), `coraplex` perception, and `experiments`.

**Returns:** `Point3` — The translation this transformation is composed of.

**Implementation Details:**
- Key calls: `Point3.from_casadi_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (34 sites) (cross-pkg: 34, intra-pkg: 2, dynamic: 147, tests: 397)
- Cross-package callers: `coraplex/src/coraplex/perception.py:223 (Detection._frame_with_z_up_and_x_towards)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:507 (KitchenPointingScenario.build_motion_statechart)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:192 (PlacementRegionAttacher.attach)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:81 (PoseReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:114 (PositionReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:180 (PointingAt.build_artifacts)` (+28 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:368 (HomogeneousTransformationMatrix._constant_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:688 (HomogeneousTransformationMatrix.__hash__)`
- Test references: `test/coraplex_test/test_approach_sequence.py:409 (test_reaching_the_grasp_goal_leaves_the_fingers_on_the_grasp)`, `test/coraplex_test/test_bowl_and_cup.py:292 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:291 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:363 (test_the_drawer_stays_open_while_its_contents_are_carried_away)`, `test/coraplex_test/test_bowl_and_cup.py:362 (test_the_drawer_stays_open_while_its_contents_are_carried_away)` (+392 more)

#### `HomogeneousTransformationMatrix.quaternion`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L622-L626`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L622-L626) (5 LOC)

```python
@property
def quaternion(self) -> Quaternion
```

**Explanation:** Property returning the orientation of this transformation as a `Quaternion` in `self.reference_frame` by delegating to `self.rotation_matrix.quaternion`.

**Returns:** `Quaternion` — The rotation this transformation is composed of.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 11, tests: 28)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:365 (MujocoVideoRecorder._attach_overview_camera)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1192 (Connection._as_position_quaternion)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:369 (HomogeneousTransformationMatrix._constant_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:568 (HomogeneousTransformationMatrix.dot)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:689 (HomogeneousTransformationMatrix.__hash__)`
- Test references: `test/coraplex_test/test_costmaps.py:655 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:475 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:477 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:233 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:235 (test_reach_action_multi)` (+23 more)

#### `HomogeneousTransformationMatrix.axis_angle`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L629-L633`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L629-L633) (5 LOC)

```python
@property
def axis_angle(self) -> AxisAngle
```

**Explanation:** Property returning the rotational part of this transformation as an `AxisAngle` in `self.reference_frame` by delegating to `self.rotation_matrix.axis_angle`.

**Returns:** `AxisAngle` — The rotation this transformation is composed of.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 3, tests: 4)
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:624 (ROSCameraInterface.warn_if_world_disagrees_with_tf)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:377 (HomogeneousTransformationMatrixMapping.from_domain_object)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:51 (test_axis_angle_of_a_rotation_is_the_one_it_was_built_from)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:121 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_query_access_paths.py:79 (<module>)`, `test/semantic_digital_twin_test/test_orm/test_query_access_paths.py:78 (<module>)`

#### `HomogeneousTransformationMatrix.translation_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L636-L646`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L636-L646) (11 LOC)

```python
@property
def translation_matrix(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Property returning a pure-translation `HomogeneousTransformationMatrix` with the identity 3x3 rotation block and the same `(x, y, z)` translation entries (`self[0..2, 3]`). Preserves `self.reference_frame` while setting `child_frame=None` since dropping rotation no longer maps to the original child frame.

**Returns:** `HomogeneousTransformationMatrix` — This transformation with its rotation replaced by the identity.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:389 (PoseVisualization.axes_pose)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1534 (TestTransformationMatrix.test_reference_frames)`, `test/krrood_spatial_math_test/test_spatial_types.py:1724 (TestTransformationMatrix.test_trans_of)`, `test/krrood_spatial_math_test/test_spatial_types.py:1991 (TestTransformationMatrix.test_extraction_methods)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:125 (ProcTHORTestCase.test_world_T_room)`

#### `HomogeneousTransformationMatrix.rotation_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L649-L653`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L649-L653) (5 LOC)

```python
@property
def rotation_matrix(self) -> RotationMatrix
```

**Explanation:** Property extracting the 3x3 rotational component of this transformation as a 4x4 `RotationMatrix` (zeroing the translation column) while preserving `self.reference_frame`. Widely used in `giskardpy` monitors (`PoseReached`, `OrientationReached`, `VectorsAligned`), navigation tasks, and `coraplex` frame alignment.

**Returns:** `RotationMatrix` — The rotation this transformation is composed of.

**Implementation Details:**
- Key calls: `RotationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (18 sites) (cross-pkg: 18, intra-pkg: 2, dynamic: 7, tests: 31)
- Cross-package callers: `coraplex/src/coraplex/perception.py:226 (Detection._frame_with_z_up_and_x_towards)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:85 (PoseReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:140 (OrientationReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:218 (VectorsAligned.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:380 (NavigateActionServerTask.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:68 (AlignPlanes.build_artifacts)` (+12 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:626 (HomogeneousTransformationMatrix.quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:633 (HomogeneousTransformationMatrix.axis_angle)`
- Test references: `test/coraplex_test/test_approach_sequence.py:297 (test_retreat_pose_keeps_the_grasp_orientation)`, `test/coraplex_test/test_approach_sequence.py:296 (test_retreat_pose_keeps_the_grasp_orientation)`, `test/coraplex_test/test_approach_sequence.py:341 (_assert_the_gripper_approaches_along_the_grasp)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:386 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:927 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)` (+26 more)

#### `HomogeneousTransformationMatrix.pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L656-L663`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L656-L663) (8 LOC)

```python
@property
def pose(self) -> Pose
```

**Explanation:** Property converting this transformation into a `Pose` by shallow-copying `self.casadi_sx`, preserving `self.reference_frame`, and duplicating `self.pinned_free_variables` while dropping `child_frame`. Used across `coraplex`, `semantic_digital_twin`, and `giskardpy` when passing a frame's transform as a target `Pose`.

**Returns:** `Pose` — The pose this transformation moves its reference frame to.

**Implementation Details:**
- Key calls: `list`, `Pose.from_casadi_sx`, `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 94, tests: 120)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/mixins.py:687 (HasVariablePoses.create_variable_pose)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:136 (FoundationPoseEstimator.estimate_pose)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:150 (FoundationPoseEstimator.track_pose)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:226 (FileMeshToRos2Converter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:81 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:91 (SurfaceGrasp.grasp_candidate)` (+3 more)
- Test references: `test/coraplex_test/test_costmaps.py:656 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:512 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:519 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:394 (test_move_tcp_follows_sine_waypoints)`, `test/coraplex_test/test_locations.py:56 (RecordsHowItWasSampled.candidates)` (+115 more)

#### `HomogeneousTransformationMatrix._copy_with_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L665-L668`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L665-L668) (4 LOC)

```python
def _copy_with_data(self, data: ca.SX) -> HomogeneousTransformationMatrix
```

**Explanation (Inherited from `krrood_spatial_math.spatial_types.SpatialType._copy_with_data`):** Build a copy of this spatial object around already-copied matrix data.

Bypasses the constructor: `data` comes from an object of this very type, so it
already satisfies `_verify_type`, and it contains the same free variables,
which are carried over rather than re-derived from the expression graph.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `ca.SX` — The copied matrix data the result takes ownership of.

**Returns:** `HomogeneousTransformationMatrix` — A copy of this object holding `data`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._copy_with_data`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._copy_with_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._copy_with_data`

#### `HomogeneousTransformationMatrix.copy_with_new_reference_frames`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L670-L682`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L670-L682) (13 LOC)

```python
def copy_with_new_reference_frames(self, new_reference_frame: CartesianFrame3D, new_child_frame: CartesianFrame3D | None) -> HomogeneousTransformationMatrix
```

**Explanation:** Creates an independent `HomogeneousTransformationMatrix` with a deep copy of `self.casadi_sx` while rebinding `reference_frame` to `new_reference_frame` and `child_frame` to `new_child_frame`. Used in `semantic_digital_twin` (`ConnectionSpecification.connect`) and `experiments` (`RelationalCircuitExperimentObject2D.spawn`) when re-attaching or cloning geometric transforms onto newly created kinematic entities.

**Contract (Docstring):** Copies the transformation matrix and changes the reference and child frames.

**Parameters:**
- `new_reference_frame`: `CartesianFrame3D`
- `new_child_frame`: `CartesianFrame3D | None`

**Returns:** `HomogeneousTransformationMatrix`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:171 (RelationalCircuitExperimentObject2D.spawn)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:206 (ConnectionSpecification.connect)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:223 (ConnectionSpecification.connect)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:286 (RobotSpecification._reframe_localization_pose)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1905 (World.merge_world_at_pose)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1055 (Connection.update_parent_T_connection)`
- Test references: `test/krrood_spatial_math_test/dataset/mounted_frames.py:28 (MountedFrame.__post_init__)`

#### `HomogeneousTransformationMatrix.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L684-L693`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L684-L693) (10 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** The hash of the casadi expression.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__hash__`, `super`, `self.is_constant`, `hash`, `self.position.to_np().tolist`, `self.position.to_np`, `self.quaternion.to_np().tolist`, `self.quaternion.to_np`
- Raises: `UnhashableExpressionError` (If the expression is not a scalar.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__`

### Class `RotationMatrix`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L697-L1097`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L697-L1097) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

Class to represent a 4x4 symbolic rotation matrix tied to kinematic references.

This class provides methods for creating and manipulating rotation matrices within
the context of kinematic structures. It supports initialization using data such as
quaternions, axis-angle, other matrices, or directly through vector definitions. The
primary purpose is to facilitate rotational transformations and computations in a
symbolic context, particularly for applications like robotic kinematics or
mechanical engineering.

#### `RotationMatrix.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L709-L725`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L709-L725) (17 LOC)

```python
def __init__(self, data: sm.MatrixData | None=None, reference_frame: CartesianFrame3D | None=None)
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `data`: `sm.MatrixData | None` = `None` — A 4x4 matrix of some form that represents the rotation matrix.
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._casadi_sx`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `ca.SX.eye`, `to_sx`, `Matrix.eye`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RotationMatrix._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L727-L733`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L727-L733) (7 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `RotationMatrix._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L736-L743`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L736-L743) (8 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `Quaternion.from_iterable`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `RotationMatrix._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L745-L748`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L745-L748) (4 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.quaternion.to_np().tolist`, `self.quaternion.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `RotationMatrix.from_axis_angle`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L751-L780`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L751-L780) (30 LOC)

```python
@classmethod
def from_axis_angle(cls, axis_angle: AxisAngle) -> RotationMatrix
```

**Explanation:** Classmethod implementing Rodrigues' rotation formula directly on CasADi `SX` primitives to convert a unit-axis `AxisAngle` into a 4x4 `RotationMatrix`. Extracts `axis = axis_angle.casadi_sx[:3]` and `angle = axis_angle.casadi_sx[3]`, computes `ct = cos(angle)`, `st = sin(angle)`, `vt = 1 - ct`, and populates the 3x3 block of `ca.SX.eye(4)` while avoiding intermediate Python wrapper allocations. Preserves `axis_angle.reference_frame` and is used by `HomogeneousTransformationMatrix.from_xyz_axis_angle`, `AxisAngle.rotation_matrix`, and revolute joint kinematics.

**Contract (Docstring):** Conversion of unit axis and angle to 4x4 rotation matrix according to:
https://www.euclideanspace.com/maths/geometry/rotations/conversions/angleToMatrix/index.htm

**Parameters:**
- `axis_angle`: `AxisAngle` — The rotation to convert.

**Returns:** `RotationMatrix` — The rotation matrix, expressed in the frame of the axis angle.

**Implementation Details:**
- Key calls: `cls`, `ca.SX.eye`, `ca.sin`, `ca.cos`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 31)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:251 (GeometricConstraintBuilder._quaternion_error)`, `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:212 (WiggleInsert.build_artifacts)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:517 (HomogeneousTransformationMatrix.from_xyz_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2496 (AxisAngle.rotation_matrix)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_monitors.py:134 (test_orientation_reached)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:345 (peak_angle_per_tick_towards_roll_goal)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1455 (TestCartesianTasks.test_CartesianOrientation)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1660 (TestCartesianTasks.test_cartesian_orientation_sequence_at_build)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1663 (TestCartesianTasks.test_cartesian_orientation_sequence_at_build)` (+26 more)

#### `RotationMatrix._from_constant_quaternion`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L783-L806`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L783-L806) (24 LOC)

```python
@classmethod
def _from_constant_quaternion(cls, quaternion: Quaternion) -> RotationMatrix
```

**Explanation:** Build a rotation matrix from a constant (fully numeric) quaternion.

Uses numpy arithmetic instead of the symbolic CasADi path.  The symbolic path in
`from_quaternion` constructs ~36 CasADi sub-expressions even for constant
inputs; evaluating them in numpy is an order of magnitude faster and covers the
common case for values loaded from a database.

**Parameters:**
- `quaternion`: `Quaternion` — Quaternion whose underlying CasADi expression satisfies `quaternion.is_constant()`.

**Returns:** `RotationMatrix` — The corresponding rotation matrix.

**Implementation Details:**
- Key calls: `cls`, `np.array`, `quaternion.to_np().ravel`, `quaternion.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:815 (RotationMatrix.from_quaternion)`

#### `RotationMatrix.from_quaternion`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L809-L847`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L809-L847) (39 LOC)

```python
@classmethod
def from_quaternion(cls, quaternion: Quaternion) -> RotationMatrix
```

**Explanation:** Classmethod converting a unit `Quaternion` `(x, y, z, w)` into its 4x4 `RotationMatrix` representation (following the Orocos KDL convention). Dispatches to `_from_constant_quaternion` using fast NumPy arithmetic when `quaternion.is_constant()` to avoid constructing ~36 symbolic CasADi nodes for numeric loads from databases or ROS messages, and otherwise builds the quadratic symbolic expressions `w^2 + x^2 - y^2 - z^2`, `2xy ± 2wz`, etc. Preserves `quaternion.reference_frame`.

**Contract (Docstring):** Unit quaternion to 4x4 rotation matrix according to:
https://github.com/orocos/orocos_kinematics_dynamics/blob/master/orocos_kdl/src/frames.cpp#L167

**Parameters:**
- `quaternion`: `Quaternion`

**Returns:** `RotationMatrix`

**Implementation Details:**
- Key calls: `cls`, `quaternion.is_constant`, `cls._from_constant_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:478 (HomogeneousTransformationMatrix.from_xyz_quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2268 (Quaternion.rotation_matrix)`
- Test references: `test/coraplex_test/test_costmaps.py:655 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_costmaps.py:669 (test_a_candidate_faces_the_maps_origin_from_every_side)`, `test/krrood_spatial_math_test/test_spatial_types.py:203 (TestRotationMatrix.test_reference_frames)`, `test/krrood_spatial_math_test/test_spatial_types.py:302 (TestRotationMatrix.test_from_quaternion)`, `test/krrood_spatial_math_test/test_spatial_types.py:554 (TestRotationMatrix.test_to_conversions)` (+3 more)

#### `RotationMatrix.x_vector`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L849-L855`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L849-L855) (7 LOC)

```python
def x_vector(self) -> Vector3
```

**Explanation:** Extracts the first column (`self[0..2, 0]`) of the rotation matrix as a `Vector3` in `self.reference_frame`, representing the direction of the rotated frame's local x-axis expressed in the reference frame.

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `coraplex/src/coraplex/perception.py:226 (Detection._frame_with_z_up_and_x_towards)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:964 (RigidCoupling.build_artifacts)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:200 (TestRotationMatrix.test_reference_frames)`, `test/krrood_spatial_math_test/test_spatial_types.py:240 (TestRotationMatrix.test_x_y_z_vector)`

#### `RotationMatrix.y_vector`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L857-L863`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L857-L863) (7 LOC)

```python
def y_vector(self) -> Vector3
```

**Explanation:** Extracts the second column (`self[0..2, 1]`) of the rotation matrix as a `Vector3` in `self.reference_frame`, representing the direction of the rotated frame's local y-axis expressed in the reference frame.

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:970 (RigidCoupling.build_artifacts)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:201 (TestRotationMatrix.test_reference_frames)`, `test/krrood_spatial_math_test/test_spatial_types.py:241 (TestRotationMatrix.test_x_y_z_vector)`

#### `RotationMatrix.z_vector`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L865-L871`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L865-L871) (7 LOC)

```python
def z_vector(self) -> Vector3
```

**Explanation:** Extracts the third column (`self[0..2, 2]`) of the rotation matrix as a `Vector3` in `self.reference_frame`, representing the direction of the rotated frame's local z-axis expressed in the reference frame. Currently only exercised in tests, mirroring `x_vector` and `y_vector` for complete basis-axis extraction.

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/coraplex_test/test_perception.py:223 (test_an_upside_down_detection_is_flipped_without_moving_the_body)`, `test/giskardpy_test/test_motion_statechart/test_insert_cylinder.py:103 (test_insert_cylinder_with_tracy)`, `test/krrood_spatial_math_test/test_spatial_types.py:202 (TestRotationMatrix.test_reference_frames)`, `test/krrood_spatial_math_test/test_spatial_types.py:242 (TestRotationMatrix.test_x_y_z_vector)`

#### `RotationMatrix.dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L873-L896`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L873-L896) (24 LOC)

```python
def dot(self, other: GenericRotatableSpatialType) -> GenericRotatableSpatialType
```

**Explanation:** Applies this 4x4 rotation matrix to `other` (`Quaternion`, `Vector3`, `RotationMatrix`, `HomogeneousTransformationMatrix`, or `Pose`). For `Quaternion`, it delegates to `self.quaternion.multiply(other)` in `self.reference_frame`; for matrix/vector spatial types, it computes `ca.mtimes(self.casadi_sx, other.casadi_sx)`, wraps the result in `type(other)`, and sets `result.reference_frame = self.reference_frame`. Deliberately excludes `Point3` (since rotating a point around the origin is distinct from transforming frames) and raises `UnsupportedOperationError` for other types.

**Contract (Docstring):** The product of this rotation and `other`.

Composing this rotation onto an orientation is the quaternion product of the
two rotations.

**Parameters:**
- `other`: `GenericRotatableSpatialType` — The right-hand operand.

**Returns:** `GenericRotatableSpatialType` — The product, in this rotation's reference frame.

**Implementation Details:**
- Key calls: `UnsupportedOperationError`, `isinstance`, `ca.mtimes`, `type(other).from_casadi_sx`, `type`, `self.quaternion.multiply`
- Raises: `UnsupportedOperationError` (If `other` is not a spatial type this rotation multiplies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:252 (GeometricConstraintBuilder._quaternion_error)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:221 (VectorsAligned.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:218 (WiggleInsert.build_artifacts)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:901 (RotationMatrix.__matmul__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1096 (RotationMatrix.rotational_distance)`

#### `RotationMatrix.__matmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L898-L901`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L898-L901) (4 LOC)

```python
def __matmul__(self, other: GenericRotatableSpatialType) -> GenericRotatableSpatialType
```

**Explanation:** Python `@` operator hook forwarding directly to `self.dot(other)` for concise composition of rotations with vectors, poses, and transformations.

**Parameters:**
- `other`: `GenericRotatableSpatialType`

**Returns:** `GenericRotatableSpatialType`

**Implementation Details:**
- Key calls: `self.dot`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RotationMatrix.axis_angle`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L904-L908`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L904-L908) (5 LOC)

```python
@property
def axis_angle(self) -> AxisAngle
```

**Explanation:** Property converting this `RotationMatrix` into its `AxisAngle` representation via `AxisAngle.from_rotation_matrix(self)`, returning a rotation angle in `[0, pi]` and a unit axis in `self.reference_frame`.

**Returns:** `AxisAngle` — The rotation this matrix describes.

**Implementation Details:**
- Key calls: `AxisAngle.from_rotation_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 3, tests: 17)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:351 (RotationMatrixMapping.from_domain_object)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:633 (HomogeneousTransformationMatrix.axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:915 (RotationMatrix.angle)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:51 (test_axis_angle_of_a_rotation_is_the_one_it_was_built_from)`, `test/krrood_spatial_math_test/test_axis_angle.py:58 (test_axis_angle_of_the_identity_rotation_has_angle_zero)`, `test/krrood_spatial_math_test/test_axis_angle.py:64 (test_axis_angle_keeps_the_reference_frame_of_the_rotation)`, `test/krrood_spatial_math_test/test_spatial_types.py:124 (TestRotationMatrix.test_axis_angle_is_the_rotation_the_matrix_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:137 (TestRotationMatrix.test_axis_angle_of_more_than_half_a_turn_is_the_shorter_way_round)` (+12 more)

#### `RotationMatrix.angle`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L911-L915`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L911-L915) (5 LOC)

```python
@property
def angle(self) -> sm.Scalar
```

**Explanation:** Property returning the geodesic rotation angle in radians (`[0, pi]`) represented by this `RotationMatrix` as an `sm.Scalar`, computed via `self.axis_angle.angle`.

**Returns:** `sm.Scalar` — The angle of the rotation around its axis in radians, in [0, pi].

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 18)
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1097 (RotationMatrix.rotational_distance)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:73 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:71 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:218 (AxisAngleMapping.to_domain_object)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:84 (test_every_drawn_parameter_lies_within_its_bounds)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:283 (test_several_workers_keep_every_trial_of_their_share)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:287 (test_several_workers_keep_every_trial_of_their_share)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:374 (success_rates_by_angle)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:398 (test_each_parameters_is_tried_as_often_as_it_is_repeated)` (+13 more)

#### `RotationMatrix.generic_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L918-L922`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L918-L922) (5 LOC)

```python
@property
def generic_matrix(self) -> sm.Matrix
```

**Explanation:** Read-only property returning `sm.Matrix.from_casadi_sx(casadi_sx=copy(self.casadi_sx))`.

**Returns:** `sm.Matrix` — This rotation matrix as a matrix without spatial semantics.

**Implementation Details:**
- Key calls: `sm.Matrix.from_casadi_sx`, `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2201 (Quaternion.from_rotation_matrix)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2418 (AxisAngle.from_rotation_matrix)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:437 (TestRotationMatrix.test_orthogonality_properties)`, `test/krrood_spatial_math_test/test_spatial_types.py:489 (TestRotationMatrix.test_composition)`, `test/krrood_spatial_math_test/test_spatial_types.py:628 (TestRotationMatrix.test_compilation)`

#### `RotationMatrix.from_vectors`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L925-L963`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L925-L963) (39 LOC)

```python
@classmethod
def from_vectors(cls, x: Vector3 | None=None, y: Vector3 | None=None, z: Vector3 | None=None, reference_frame: CartesianFrame3D | None=None) -> RotationMatrix
```

**Explanation:** Classmethod building an orthonormal right-handed 4x4 `RotationMatrix` from two or three basis vectors `x`, `y`, `z`. Raises `InsufficientVectorsError` if all three are `None` (and requires at least two so the missing third is derived by right-handed cross product: `z = x x y`, `y = z x x`, or `x = y x z`), normalizes all three vectors in place via `scale(1)`, and places them as columns of the 4x4 matrix with `reference_frame`. Widely used across `coraplex`, `giskardpy`, and `semantic_digital_twin` (grasp frames, camera look-at, base heading).

**Contract (Docstring):** Create a rotation matrix from 2 or 3 orthogonal vectors.

If exactly two of x, y, z must be provided. The third will be computed using the cross product.

Valid combinations:
- x and y provided: z = x × y
- x and z provided: y = z × x
- y and z provided: x = y × z
- x, y, and z provided: all three used directly

**Parameters:**
- `x`: `Vector3 | None` = `None`
- `y`: `Vector3 | None` = `None`
- `z`: `Vector3 | None` = `None`
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `RotationMatrix`

**Implementation Details:**
- Key calls: `cls`, `z.scale`, `y.scale`, `x.scale`, `x.cross`, `z.cross`, `y.cross`, `InsufficientVectorsError`
- Raises: `InsufficientVectorsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 1, dynamic: 0, tests: 13)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:206 (MoveToReach.standing_pose)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:203 (BaseHeading.parent_R_goal)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1170 (MujocoCamera._look_at_rotation)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:76 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:86 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:205 (GarmiCamera.setup_default_configuration_in_world_below_robot_root)` (+7 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:996 (RotationMatrix.from_x_axis)`
- Test references: `test/coraplex_test/test_approach_sequence.py:93 (grasp_from_above)`, `test/coraplex_test/test_container_actions.py:141 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:436 (TestTemplates.test_hsr_cutting)`, `test/krrood_spatial_math_test/test_spatial_types.py:66 (TestRotationMatrix.test_expression_with_structural_zeros_is_written_the_same_after_a_round_trip)`, `test/krrood_spatial_math_test/test_spatial_types.py:205 (TestRotationMatrix.test_reference_frames)` (+8 more)

#### `RotationMatrix.from_x_axis`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L966-L996`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L966-L996) (31 LOC)

```python
@classmethod
def from_x_axis(cls, x_vector: Vector3, reference_frame: CartesianFrame3D | None=None) -> RotationMatrix
```

**Explanation:** Classmethod constructing a right-handed `RotationMatrix` whose x-axis points along `x_vector` with arbitrary orthogonal y- and z-axes. To avoid a degenerate zero cross product when `x_vector` is parallel to a coordinate axis, it computes cross products with both `Vector3.X()` and `Vector3.Y()`, selects the longer perpendicular vector element-wise using `sm.if_greater` on their norms, and delegates to `from_vectors(x=x_vector, y=y)`. Used by `giskardpy`'s `CartesianPositionStraight` task.

**Contract (Docstring):** Create a rotation matrix from the direction its x-axis points along.

The y- and z-axis only complete the frame and are otherwise arbitrary.

**Parameters:**
- `x_vector`: `Vector3` — the direction the x-axis should point along
- `reference_frame`: `CartesianFrame3D | None` = `None` — the frame the resulting rotation matrix is expressed in

**Returns:** `RotationMatrix` — a rotation matrix whose x-axis points along `x`

**Implementation Details:**
- Key calls: `cls.from_vectors`, `Vector3.from_iterable`, `sm.if_greater`, `frame_V_cross_x.norm`, `frame_V_cross_y.norm`, `range`, `x_vector.cross`, `Vector3.Y`, `Vector3.X`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:610 (CartesianPositionStraight.build_artifacts)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:292 (TestRotationMatrix.test_from_x_axis)`

#### `RotationMatrix.from_rpy`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L999-L1040`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L999-L1040) (42 LOC)

```python
@classmethod
def from_rpy(cls, roll: sm.ScalarData | None=None, pitch: sm.ScalarData | None=None, yaw: sm.ScalarData | None=None, reference_frame: CartesianFrame3D | None=None) -> RotationMatrix
```

**Explanation:** Classmethod converting fixed-frame roll, pitch, yaw angles (`R = R_z(yaw) R_y(pitch) R_x(roll)`, equivalent to intrinsic ZYX Euler angles) into a 4x4 `RotationMatrix`, treating `None` angles as `0`. Evaluates each sine and cosine once directly via `ca.SX.unary(ca.OP_SIN / ca.OP_COS, ...)` to bypass CasADi Python overload dispatch overhead, then fills the 3x3 block of `ca.SX.eye(4)`. Powers `HomogeneousTransformationMatrix.from_xyz_rpy` and direct orientation construction across CRAM.

**Contract (Docstring):** Conversion of roll, pitch, yaw to 4x4 rotation matrix according to:

https://github.com/orocos/orocos_kinematics_dynamics/blob/master/orocos_kdl/src/frames.cpp#L167

**Parameters:**
- `roll`: `sm.ScalarData | None` = `None`
- `pitch`: `sm.ScalarData | None` = `None`
- `yaw`: `sm.ScalarData | None` = `None`
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `RotationMatrix`

**Implementation Details:**
- Key calls: `cls`, `enumerate`, `ca.SX.eye`, `sm.Scalar.from_casadi_sx`, `ca.SX.unary`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 1, dynamic: 0, tests: 38)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:227 (Costmap._orientation_facing_origin)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:208 (MoveToReach.standing_pose)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:151 (PickUpAction.from_above)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:221 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:417 (URDFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:456 (IsGraspable.default_grasp_candidates)` (+1 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:441 (HomogeneousTransformationMatrix.from_xyz_rpy)`
- Test references: `test/coraplex_test/test_approach_sequence.py:216 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)`, `test/coraplex_test/test_transporting.py:376 (_turned_around)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:253 (TestHoldPose.test_a_link_held_in_its_orientation_still_moves_but_does_not_turn)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2671 (TestDebugExpressions.test_cartesian_orientation)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:100 (test_yaw_goal_writes_one_equality_constraint)` (+33 more)

#### `RotationMatrix.inverse`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1042-L1043`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1042-L1043) (2 LOC)

```python
def inverse(self) -> RotationMatrix
```

**Explanation:** Returns the exact SO(3) inverse of this rotation matrix by returning its transpose `self.T`, preserving `self.reference_frame`. Used in `rotational_distance` and kinematic frame inversions across `giskardpy` and `semantic_digital_twin`.

**Returns:** `RotationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 7, tests: 13)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:611 (CartesianPositionStraight.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:888 (EndEffector.tool_frame_goal)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1192 (MobileBase.pose_facing)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1096 (RotationMatrix.rotational_distance)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1313 (TestCartesianTasks.test_grasp_frame_orientation)`, `test/krrood_spatial_math_test/dataset/mounted_frames.py:42 (MountedFrame.express_in_own_frame)`, `test/krrood_spatial_math_test/test_spatial_types.py:210 (TestRotationMatrix.test_reference_frames)`, `test/krrood_spatial_math_test/test_spatial_types.py:465 (TestRotationMatrix.test_inverse)`, `test/krrood_spatial_math_test/test_spatial_types.py:675 (TestRotationMatrix.test_determinant_preservation)` (+8 more)

#### `RotationMatrix.rpy`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1046-L1063`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1046-L1063) (18 LOC)

```python
@property
def rpy(self) -> tuple[sm.Scalar, sm.Scalar, sm.Scalar]
```

**Explanation:** Property extracting fixed-frame `(roll, pitch, yaw)` Euler angles as a tuple of three `sm.Scalar` expressions following the ZYX / fixed-XYZ decomposition. Computes `cy = sqrt(R[0,0]^2 + R[1,0]^2)` and branches symbolically with `sm.if_greater_zero(cy - sm.EPS, ...)` to handle gimbal lock at `pitch = ±pi/2` cleanly (assigning `yaw = 0` and folding `roll - yaw` into `roll` via `atan2(-R[1,2], R[1,1])`).

**Returns:** `tuple[sm.Scalar, sm.Scalar, sm.Scalar]` — roll, pitch, yaw

**Implementation Details:**
- Key calls: `sm.if_greater_zero`, `sm.atan2`, `sm.Scalar`, `sm.sqrt`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 5, dynamic: 2, tests: 11)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:222 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:171 (DrivenBaseRotation.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:757 (WheeledDrive.origin)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2275 (Quaternion.rpy)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3201 (Pose.roll)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3205 (Pose.pitch)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3209 (Pose.yaw)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3402 (Pose2D.from_pose)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:187 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`, `test/krrood_spatial_math_test/test_pose2d.py:81 (TestPose2DToPose.test_to_pose_yaw_only)`, `test/krrood_spatial_math_test/test_pose2d.py:87 (TestPose2DToPose.test_to_pose_roll_pitch_zero)`, `test/krrood_spatial_math_test/test_spatial_types.py:361 (TestRotationMatrix.test_rpy_from_matrix)`, `test/krrood_spatial_math_test/test_spatial_types.py:362 (TestRotationMatrix.test_rpy_from_matrix)` (+6 more)

#### `RotationMatrix.quaternion`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1066-L1070`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1066-L1070) (5 LOC)

```python
@property
def quaternion(self) -> Quaternion
```

**Explanation:** Property converting this `RotationMatrix` into a `Quaternion` in `self.reference_frame` by delegating to `Quaternion.from_rotation_matrix(self)` (which uses the cached Shepperd-style branch selector `rotation_matrix_to_quaternion`). Heavily used in `giskardpy` orientation constraints, `coraplex` costmaps/actions, and ROS 2 converters.

**Returns:** `Quaternion` — The rotation this matrix describes.

**Implementation Details:**
- Key calls: `Quaternion.from_rotation_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (14 sites) (cross-pkg: 14, intra-pkg: 4, dynamic: 6, tests: 13)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:227 (Costmap._orientation_facing_origin)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:151 (PickUpAction.from_above)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:253 (GeometricConstraintBuilder._quaternion_error)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:254 (GeometricConstraintBuilder._quaternion_error)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:51 (HomogeneousTransformationMatrixToRos2Converter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:72 (PoseToRos2StampedConverter.convert)` (+8 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:626 (HomogeneousTransformationMatrix.quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:747 (RotationMatrix._constant_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:886 (RotationMatrix.dot)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3235 (Pose.quaternion)`
- Test references: `test/coraplex_test/test_approach_sequence.py:93 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:216 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)`, `test/coraplex_test/test_container_actions.py:141 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`, `test/coraplex_test/test_costmaps.py:655 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_transporting.py:375 (_turned_around)` (+8 more)

#### `RotationMatrix.normalize`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1072-L1079`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1072-L1079) (8 LOC)

```python
def normalize(self) -> None
```

**Explanation:** Scales each of the axes to the length of one.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self[:3, 2].scale`, `self[:3, 1].scale`, `self[:3, 0].scale`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RotationMatrix.T`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1082-L1083`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1082-L1083) (2 LOC)

```python
@property
def T(self) -> RotationMatrix
```

**Explanation:** Property returning the transposed 4x4 `RotationMatrix` (`RotationMatrix(self.casadi_sx.T, reference_frame=self.reference_frame)`). Because the translation column and bottom row are `[0, 0, 0, 1]`, transposing the 4x4 matrix transposes only the 3x3 rotation block.

**Returns:** `RotationMatrix`

**Implementation Details:**
- Key calls: `RotationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 24, tests: 24)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1043 (RotationMatrix.inverse)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2299 (test_an_arm_with_nothing_below_its_tool_frame_is_not_parked)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:789 (assert_kept_its_heading)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:408 (TipMotion.angles_per_tick)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:940 (test_keep_held_body_upright_holding_nothing_keeps_the_tool_frame_as_it_is)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:160 (ErrorTrace.record)` (+19 more)

#### `RotationMatrix.rotational_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1085-L1097`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1085-L1097) (13 LOC)

```python
def rotational_distance(self, other: RotationMatrix) -> sm.Scalar
```

**Explanation:** Computes the geodesic angular error in radians (`[0, pi]`) between `self` and `other` as a symbolic `sm.Scalar` by forming the relative rotation `self.dot(other.inverse())` and taking its `.angle`. Used in `giskardpy` Cartesian monitors (`PoseReached`, `OrientationReached`) to test orientation convergence.

**Contract (Docstring):** Calculate the rotational error between two rotation matrices.

This function computes the angular difference between two rotation matrices by
computing the dot product of the first matrix and the inverse of the second.
Subsequently, it generates the angle of the resulting rotation matrix.

**Parameters:**
- `other`: `RotationMatrix` — The second rotation matrix.

**Returns:** `sm.Scalar` — The angular error between the two rotation matrices as an expression.

**Implementation Details:**
- Key calls: `self.dot`, `other.inverse`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 2, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:85 (PoseReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:143 (OrientationReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:697 (CartesianOrientation.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:835 (HoldLink._hold_orientation)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:79 (TestRotationMatrix.test_rotation_distance)`, `test/krrood_spatial_math_test/test_spatial_types.py:104 (TestRotationMatrix.test_rotational_distance_is_the_shorter_way_round)`, `test/krrood_spatial_math_test/test_spatial_types.py:2399 (TestQuaternion.test_rotational_distance_matches_the_rotation_matrices)`

### Class `Point`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1100-L1130`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1100-L1130) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer`, `ABC` | **Class references:** 17 prod, 0 test

Shared x/y coordinate access for 2D and 3D points.

`Point2` and `Point3` both subclass this directly -- a `Point3`
is not a `Point2` -- so that code which only needs the coordinates every
point has (e.g. path plotting) can accept either without a `Union`. Only
`Point3` has a `z`: a 2D point has no height of its own, so `Point2`
does not carry the attribute at all.

> **Warning:**
    Reading `x` and `y` of a `Point3` through this interface
    ignores its height but is not a projection. Code that needs the 2D point a
    `Point3` corresponds to uses `OrthogonalProjection.project`.

#### `Point.x`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1117-L1118`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1117-L1118) (2 LOC)

```python
@property
def x(self) -> sm.Scalar
```

**Explanation:** Property on the abstract `Point` base class returning the x-coordinate (`self[0]`) as an `sm.Scalar`, shared by both `Point2` and `Point3` so planar code can inspect x/y coordinates uniformly without a union type.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (26 sites) (cross-pkg: 26, intra-pkg: 3, dynamic: 27, tests: 27)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:223 (Costmap._orientation_facing_origin)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:198 (PlacementRegionAttacher.attach)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:302 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:95 (MeshMeasurements.corrected_position)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:156 (PreprocessedObject.from_sage10k_object)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:461 (ShelfExtractor._is_within_shelf_footprint)` (+20 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1577 (OrthogonalProjection.project)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1595 (OrthogonalProjection.unproject)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3296 (Pose2D.__init__)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:299 (test_position_is_corrected_to_the_meshs_bounding_box_center)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:336 (test_position_correction_is_rotated_by_the_objects_own_yaw)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:353 (test_position_falls_back_to_the_recorded_one_without_a_cached_mesh)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:109 (test_a_point_projected_onto_another_frames_plane_is_expressed_in_that_frame)`, `test/krrood_spatial_math_test/test_point2.py:15 (TestPoint2Construction.test_defaults)` (+22 more)

#### `Point.x[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1121-L1122`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1121-L1122) (2 LOC)

```python
@x.setter
def x(self, value: sm.ScalarData)
```

**Explanation:** Property setter on `Point` mutating the x-coordinate (`self[0]`) in place to `value` for both `Point2` and `Point3` instances.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (26 sites) (cross-pkg: 26, intra-pkg: 3, dynamic: 27, tests: 27)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:223 (Costmap._orientation_facing_origin)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:198 (PlacementRegionAttacher.attach)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:302 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:95 (MeshMeasurements.corrected_position)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:156 (PreprocessedObject.from_sage10k_object)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:461 (ShelfExtractor._is_within_shelf_footprint)` (+20 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1577 (OrthogonalProjection.project)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1595 (OrthogonalProjection.unproject)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3296 (Pose2D.__init__)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:299 (test_position_is_corrected_to_the_meshs_bounding_box_center)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:336 (test_position_correction_is_rotated_by_the_objects_own_yaw)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:353 (test_position_falls_back_to_the_recorded_one_without_a_cached_mesh)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:109 (test_a_point_projected_onto_another_frames_plane_is_expressed_in_that_frame)`, `test/krrood_spatial_math_test/test_point2.py:15 (TestPoint2Construction.test_defaults)` (+22 more)

#### `Point.y`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1125-L1126`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1125-L1126) (2 LOC)

```python
@property
def y(self) -> sm.Scalar
```

**Explanation:** Property on the abstract `Point` base class returning the y-coordinate (`self[1]`) as an `sm.Scalar`, shared across `Point2` and `Point3`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (26 sites) (cross-pkg: 26, intra-pkg: 3, dynamic: 28, tests: 26)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:222 (Costmap._orientation_facing_origin)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:199 (PlacementRegionAttacher.attach)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:303 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:95 (MeshMeasurements.corrected_position)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:157 (PreprocessedObject.from_sage10k_object)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:461 (ShelfExtractor._is_within_shelf_footprint)` (+20 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1577 (OrthogonalProjection.project)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1595 (OrthogonalProjection.unproject)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3296 (Pose2D.__init__)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:300 (test_position_is_corrected_to_the_meshs_bounding_box_center)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:337 (test_position_correction_is_rotated_by_the_objects_own_yaw)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:354 (test_position_falls_back_to_the_recorded_one_without_a_cached_mesh)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:109 (test_a_point_projected_onto_another_frames_plane_is_expressed_in_that_frame)`, `test/krrood_spatial_math_test/test_point2.py:16 (TestPoint2Construction.test_defaults)` (+21 more)

#### `Point.y[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1129-L1130`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1129-L1130) (2 LOC)

```python
@y.setter
def y(self, value: sm.ScalarData)
```

**Explanation:** Property setter on `Point` mutating the y-coordinate (`self[1]`) in place to `value` for both `Point2` and `Point3` instances.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (26 sites) (cross-pkg: 26, intra-pkg: 3, dynamic: 28, tests: 26)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:222 (Costmap._orientation_facing_origin)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:199 (PlacementRegionAttacher.attach)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:303 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:95 (MeshMeasurements.corrected_position)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:157 (PreprocessedObject.from_sage10k_object)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:461 (ShelfExtractor._is_within_shelf_footprint)` (+20 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1577 (OrthogonalProjection.project)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1595 (OrthogonalProjection.unproject)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3296 (Pose2D.__init__)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:300 (test_position_is_corrected_to_the_meshs_bounding_box_center)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:337 (test_position_correction_is_rotated_by_the_objects_own_yaw)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:354 (test_position_falls_back_to_the_recorded_one_without_a_cached_mesh)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:109 (test_a_point_projected_onto_another_frames_plane_is_expressed_in_that_frame)`, `test/krrood_spatial_math_test/test_point2.py:16 (TestPoint2Construction.test_defaults)` (+21 more)

### Class `Point3`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1134-L1381`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1134-L1381) | **Bases:** `Point` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

Represents a 3D point with reference frame handling.

This class provides a representation of a point in 3D space, including support
for operations such as addition, subtraction, projection onto planes/lines, and
distance calculations. It incorporates a reference frame for kinematic computations
and facilitates mathematical operations essential for 3D geometry modeling.

> **Note:** this is represented as a 4d vector, where the last entry is always a 1.

#### `Point3.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1146-L1162`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1146-L1162) (17 LOC)

```python
def __init__(self, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None)
```

**Explanation:** Initializes a 3D point stored as a 4x1 homogeneous CasADi `SX` vector `[x, y, z, 1]` (defaulting to the origin `(0, 0, 0, 1)`) associated with an optional `reference_frame`. Calls `super().__post_init__()` to validate shape `(4, 1)` and enforce the homogeneous fourth coordinate `1` so affine `HomogeneousTransformationMatrix @ Point3` products apply translation.

**Parameters:**
- `x`: `sm.ScalarData` = `0` — X-coordinate of the point. Defaults to 0.
- `y`: `sm.ScalarData` = `0` — Y-coordinate of the point. Defaults to 0.
- `z`: `sm.ScalarData` = `0` — Z-coordinate of the point. Defaults to 0.
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:254 (WorldEntityWithID._from_json)`

#### `Point3._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1164-L1173`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1164-L1173) (10 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self._casadi_sx`
- Key calls: `ca.SX.zeros`, `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Point3.from_iterable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1176-L1203`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1176-L1203) (28 LOC)

```python
@classmethod
def from_iterable(cls, data: sm.VectorData, reference_frame: CartesianFrame3D | None=None) -> Point3
```

**Explanation:** Classmethod constructing a `Point3` from any 3- or 4-element `VectorData` iterable, array, or `SpatialType` (promoting 3x1 inputs to 4x1 with trailing `1` inside `_verify_type`). Copies the converted CasADi `SX` expression to avoid mutating the source, and automatically inherits `data.reference_frame` when `data` is a `SpatialType` and `reference_frame` is omitted. Widely used by `semantic_digital_twin` MJCF/camera adapters and bounding-box queries.

**Contract (Docstring):** Creates an instance of Point3 from provided iterable data.

This class method is used to construct a Point3 object by processing the given
data and optionally assigning a reference frame. The data can represent
different array-like objects compatible with the desired format for a Point3
instance. The provided iterable or array should follow a 1D structure to avoid
raised errors.

**Parameters:**
- `data`: `sm.VectorData` — The array-like data or object such as a list, tuple, or numpy array used to initialize the Point3 instance.
- `reference_frame`: `CartesianFrame3D | None` = `None` — A reference to a `CartesianFrame3D` object, representing the frame of reference for the Point3 instance. If the data has a `reference_frame` attribute, and this parameter is not specified, it will be taken from the data.

**Returns:** `Point3` — Returns an instance of Point3 initialized with the processed data and an optional reference frame.

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `copy`, `sm.to_sx`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 1, dynamic: 1, tests: 20)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:391 (MJCFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1188 (MujocoCamera.overview_pose)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1189 (MujocoCamera.overview_pose)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:185 (HasRootKinematicStructureEntity.min_max_points)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:186 (HasRootKinematicStructureEntity.min_max_points)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:524 (IsGraspable.grasp_axis)` (+5 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1210 (Point3._from_constant_json)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:649 (test_place_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:673 (test_look_at)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:677 (test_look_at)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:732 (test_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:816 (test_transport)` (+15 more)

#### `Point3._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1206-L1213`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1206-L1213) (8 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls.from_iterable`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `Point3.create_with_variables`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1216-L1239`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1216-L1239) (24 LOC)

```python
@classmethod
def create_with_variables(cls, name: str, resolver: Callable[[], list[float] | np.ndarray] | None=None) -> Self
```

**Explanation:** Classmethod factory building a symbolic `Point3` whose coordinates are three `sm.FloatVariable` instances named `{name}.x`, `{name}.y`, and `{name}.z` with `reference_frame=None`. When `resolver` is supplied, binds each variable's `resolve` callback to index `[0]`, `[1]`, `[2]` of `resolver()`. Used in `giskardpy` (`CartesianPositionTrajectory`) and `semantic_digital_twin` (`ExternalCollisionVariableManager`) to represent live collision points and trajectory targets.

**Contract (Docstring):** Creates a Vector3 object with float variables in all relevant entries.

**Parameters:**
- `name`: `str` — Name for the variables.
- `resolver`: `Callable[[], list[float] | np.ndarray] | None` = `None` — Callable that returns the actual vector when called.

**Returns:** `Self` — Vector3 object with float variables.

**Implementation Details:**
- Key calls: `resolver`, `cls`, `sm.FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:522 (CartesianPositionTrajectory._init_goal_reference_frame_P_current_target_point)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:398 (ExternalCollisionVariableManager.get_group_a_P_point_on_a_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:684 (SelfCollisionVariableManager.get_group_a_P_point_on_a_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:699 (SelfCollisionVariableManager.get_group_b_P_point_on_b_symbol)`

#### `Point3._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1241-L1244`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1241-L1244) (4 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.to_np().tolist`, `self.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `Point3.norm`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1246-L1247`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1246-L1247) (2 LOC)

```python
def norm(self) -> sm.Scalar
```

**Explanation:** Computes the Euclidean distance from the reference frame's origin to this `Point3` as `ca.norm_2(self[:3].casadi_sx)`, intentionally slicing `[:3]` so the homogeneous fourth coordinate `1` is excluded from the L2 norm.

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `sm.Scalar.from_casadi_sx`, `ca.norm_2`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 49, tests: 75)
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:623 (ROSCameraInterface.warn_if_world_disagrees_with_tf)`
- Test references: `test/coraplex_test/test_approach_sequence.py:433 (test_the_approach_travels_the_distance_it_was_given)`, `test/coraplex_test/test_costmaps.py:552 (_stand_off_distances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:535 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:803 (test_facing)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:826 (test_transport)` (+70 more)

#### `Point3.z`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1250-L1251`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1250-L1251) (2 LOC)

```python
@property
def z(self) -> sm.Scalar
```

**Explanation:** Property returning the z-coordinate (`self[2]`) of this 3D point as an `sm.Scalar`. Present only on `Point3` (not `Point` or `Point2`) so 2D points cannot carry a spurious height attribute.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 0, dynamic: 86, tests: 66)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:200 (PlacementRegionAttacher.attach)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:304 (PlacementRegionFidelityMeasurer.measure)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:149 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:148 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:911 (HasSupportingSurface.sample_points_from_surface)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:122 (translate_event_to)` (+2 more)
- Test references: `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:986 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1081 (place_robot_inside_an_obstacle_margin)` (+61 more)

#### `Point3.z[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1254-L1255`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1254-L1255) (2 LOC)

```python
@z.setter
def z(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the z-coordinate (`self[2]`) of this `Point3` in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 0, dynamic: 86, tests: 66)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:200 (PlacementRegionAttacher.attach)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:304 (PlacementRegionFidelityMeasurer.measure)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:149 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:148 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:911 (HasSupportingSurface.sample_points_from_surface)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:122 (translate_event_to)` (+2 more)
- Test references: `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:986 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1081 (place_robot_inside_an_obstacle_margin)` (+61 more)

#### `Point3.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1257-L1265`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1257-L1265) (9 LOC)

```python
def __add__(self, other: Vector3) -> Point3
```

**Explanation:** Translates this `Point3` by a `Vector3` displacement via `ca.SX.binary(ca.OP_ADD, self.casadi_sx, other.casadi_sx)`, yielding a new `Point3` in `self.reference_frame` (since homogeneous `1 + 0 = 1`). Returns `NotImplemented` for non-`Vector3` operands to enforce affine point-vector algebra.

**Parameters:**
- `other`: `Vector3`

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `isinstance`, `Point3.from_casadi_sx`, `ca.SX.binary`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Point3.__sub__[overload]`

- **Kind:** `overload` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1268-L1268`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1268-L1268) (1 LOC)

```python
@overload
def __sub__(self, other: Point3) -> Vector3
```

**Explanation:** Static typing overload specifying that subtracting a `Point3` from a `Point3` yields a displacement `Vector3`.

**Parameters:**
- `other`: `Point3`

**Returns:** `Vector3`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Point3.__sub__[overload]`

- **Kind:** `overload` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1271-L1271`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1271-L1271) (1 LOC)

```python
@overload
def __sub__(self, other: Vector3) -> Point3
```

**Explanation:** Static typing overload specifying that subtracting a `Vector3` from a `Point3` yields a translated `Point3`.

**Parameters:**
- `other`: `Vector3`

**Returns:** `Point3`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Point3.__sub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1273-L1285`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1273-L1285) (13 LOC)

```python
def __sub__(self, other)
```

**Explanation:** Implements affine subtraction on `Point3` using `ca.SX.binary(ca.OP_SUB, ...)`: subtracting another `Point3` yields a `Vector3` (homogeneous `1 - 1 = 0`), whereas subtracting a `Vector3` yields a translated `Point3` (homogeneous `1 - 0 = 1`), both inheriting `self.reference_frame`. Returns `NotImplemented` for other operand types.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `isinstance`, `Vector3.from_casadi_sx`, `ca.SX.binary`, `Point3.from_casadi_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Point3.__neg__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1287-L1290`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1287-L1290) (4 LOC)

```python
def __neg__(self) -> Point3
```

**Explanation:** Negates the coordinates of this `Point3` via `ca.SX.unary(ca.OP_NEG, self.casadi_sx)` and wraps the result in `Point3.from_casadi_sx` (whose `_verify_type` restores the homogeneous fourth entry to `1`), preserving `self.reference_frame`.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `Point3.from_casadi_sx`, `ca.SX.unary`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__neg__`
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2031 (Quaternion.__neg__)`

#### `Point3.project_to_plane`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1292-L1312`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1292-L1312) (21 LOC)

```python
def project_to_plane(self, frame_V_plane_vector1: Vector3, frame_V_plane_vector2: Vector3) -> tuple[Point3, sm.Scalar]
```

**Explanation:** Projects a point onto a plane defined by two vectors.

This function assumes that all parameters are defined with respect to the same
reference frame.

**Parameters:**
- `frame_V_plane_vector1`: `Vector3` — First vector defining the plane
- `frame_V_plane_vector2`: `Vector3` — Second vector defining the plane

**Returns:** `tuple[Point3, sm.Scalar]` — Tuple of (projected point on the plane, signed distance from point to plane)

**Implementation Details:**
- Key calls: `normal.scale`, `frame_V_plane_vector1.cross`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1061 (TestPoint3.test_project_to_plane)`

#### `Point3.project_to_line`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1314-L1330`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1314-L1330) (17 LOC)

```python
def project_to_line(self, line_point: Point3, line_direction: Vector3) -> tuple[Point3, sm.Scalar]
```

**Explanation:** Projects this `Point3` orthogonally onto an infinite 3D line specified by `line_point` and `line_direction` (assumed to be in the same reference frame). Computes `lp_vector = self - line_point`, shortest perpendicular distance `||lp_vector x line_direction|| / ||line_direction||`, and closest point `line_point + u * (lp_vector . u)` along the unit direction `u`, returning `(closest_point, distance)`.

**Parameters:**
- `line_point`: `Point3` — a point that the line intersects, must have the same reference frame as self
- `line_direction`: `Vector3` — the direction of the line, must have the same reference frame as self

**Returns:** `tuple[Point3, sm.Scalar]` — tuple of (closest point on the line, shortest distance between self and the line)

**Implementation Details:**
- Key calls: `line_direction.norm`, `cross_product.norm`, `lp_vector.cross`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:183 (PointingAt.build_artifacts)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1041 (TestPoint3.test_project_to_line)`, `test/krrood_spatial_math_test/test_spatial_types.py:1048 (TestPoint3.test_project_to_line)`, `test/krrood_spatial_math_test/test_spatial_types.py:1055 (TestPoint3.test_project_to_line)`

#### `Point3.distance_to_line_segment`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1332-L1355`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1332-L1355) (24 LOC)

```python
def distance_to_line_segment(self, line_start: Point3, line_end: Point3) -> tuple[sm.Scalar, Point3]
```

**Explanation:** Computes the shortest symbolic distance and closest `Point3` from `self` to the finite 3D line segment `[line_start, line_end]` in the same reference frame. Projects `self - line_start` onto the segment direction, clamps the normalized parameter `t` to `[0.0, 1.0]` via `sm.limit`, and returns `(dist, frame_P_nearest)`. Actively used in `giskardpy` by `DistanceToLine` monitor and `GraspBar` task.

**Contract (Docstring):** All parameters must have the same reference frame as self.

**Parameters:**
- `line_start`: `Point3` — start of the approached line
- `line_end`: `Point3` — end of the approached line

**Returns:** `tuple[sm.Scalar, Point3]` — distance to line, the nearest point on the line

**Implementation Details:**
- Key calls: `(frame_V_offset - pnt_vec).norm`, `sm.limit`, `frame_V_line_vec.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 1, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:271 (DistanceToLine.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py:98 (GraspBar.build_artifacts)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:732 (TestPoint3.test_distance_point_to_line_segment1)`, `test/krrood_spatial_math_test/test_spatial_types.py:733 (TestPoint3.test_distance_point_to_line_segment1)`, `test/krrood_spatial_math_test/test_spatial_types.py:741 (TestPoint3.test_distance_point_to_line_segment2)`, `test/krrood_spatial_math_test/test_spatial_types.py:742 (TestPoint3.test_distance_point_to_line_segment2)`, `test/krrood_spatial_math_test/test_spatial_types.py:750 (TestPoint3.test_distance_point_to_line_segment3)` (+1 more)

#### `Point3.midpoint`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1357-L1362`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1357-L1362) (6 LOC)

```python
def midpoint(self, other: Point3) -> Point3
```

**Explanation:** Returns the midpoint `Point3` halfway between `self` and `other` via affine arithmetic `self + (other - self) / 2`, preserving `self.reference_frame` and working symbolically as well as numerically.

**Parameters:**
- `other`: `Point3` — The point to meet halfway.

**Returns:** `Point3` — The point midway between this one and `other`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:205 (Fingertips.tool_P_grasp)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:705 (TestPoint3.test_the_midpoint_lies_halfway_between_both_points)`, `test/krrood_spatial_math_test/test_spatial_types.py:713 (TestPoint3.test_the_midpoint_is_the_same_whichever_point_it_is_asked_of)`, `test/krrood_spatial_math_test/test_spatial_types.py:719 (TestPoint3.test_a_point_meets_itself_where_it_already_is)`, `test/krrood_spatial_math_test/test_spatial_types.py:726 (TestPoint3.test_the_midpoint_stays_in_the_frame_the_points_were_given_in)`

#### `Point3.vector3`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1365-L1371`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1365-L1371) (7 LOC)

```python
@property
def vector3(self) -> Vector3
```

**Explanation:** Property converting this `Point3` into the position `Vector3` from the origin of `self.reference_frame` to this point. Copies `self.casadi_sx` into `Vector3.from_casadi_sx`, where `Vector3._verify_type` resets the homogeneous fourth coordinate from `1` to `0`.

**Returns:** `Vector3` — The vector from the origin of the reference frame to this point.

**Implementation Details:**
- Key calls: `Vector3.from_casadi_sx`, `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 2, tests: 3)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:203 (PieceGrip.grasp_height)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:474 (ViewDependentSpatialRelation._signed_distance_along_direction)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:475 (ViewDependentSpatialRelation._signed_distance_along_direction)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:301 (Fingertips._closing_axis_coordinate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:907 (EndEffector.tool_frame_goal_for_point)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1308 (Point3.project_to_plane)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:449 (test_the_finger_to_thumb_axis_points_from_the_finger_to_the_thumb)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:522 (test_is_body_in_gripper)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:523 (test_is_body_in_gripper)`

#### `Point3.generic_vector`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1374-L1378`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1374-L1378) (5 LOC)

```python
@property
def generic_vector(self) -> sm.Vector
```

**Explanation:** Read-only property returning `sm.Vector.from_casadi_sx(casadi_sx=copy(self.casadi_sx[:3]))`.

**Returns:** `sm.Vector` — The coordinates of this point as a vector without spatial semantics.

**Implementation Details:**
- Key calls: `sm.Vector.from_casadi_sx`, `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1381 (Point3.euclidean_distance)`

#### `Point3.euclidean_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1380-L1381`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1380-L1381) (2 LOC)

```python
def euclidean_distance(self, other: Self) -> sm.Scalar
```

**Explanation:** Computes the Euclidean distance between `self` and `other` as an `sm.Scalar` by delegating to `self.generic_vector.euclidean_distance(other=other.generic_vector)` over the 3D coordinate slice `[:3]`. Used in `giskardpy` tasks such as `HoldLink` and `WiggleInsert`.

**Parameters:**
- `other`: `Self`

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `self.generic_vector.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 17, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:864 (HoldLink._hold_position)`, `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:236 (WiggleInsert.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:151 (compute_euclidean_planar_distance)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:370 (test_query_measures_distance_along_the_graph_not_across_it)`

### Class `Point2`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1385-L1495`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1385-L1495) | **Bases:** `Point` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

Represents a 2D point with reference frame handling.

Stored as a bare 2×1 symbolic vector `[x, y]`, with no homogeneous augmentation --
the same convention `Pose2D` uses. The point lies on its reference frame's
own x-y plane and has no height; it relates to 3D space only through an
`OrthogonalProjection` onto that plane, which `from_point3`,
`from_pose` and `to_point3` apply.

#### `Point2.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1396-L1409`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1396-L1409) (14 LOC)

```python
def __init__(self, x: sm.ScalarData=0, y: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None)
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `x`: `sm.ScalarData` = `0` — X-coordinate of the point. Defaults to 0.
- `y`: `sm.ScalarData` = `0` — Y-coordinate of the point. Defaults to 0.
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Point2._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1411-L1415`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1411-L1415) (5 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Point2.from_point3`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1418-L1433`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1418-L1433) (16 LOC)

```python
@classmethod
def from_point3(cls, point: Point3, plane_frame: CartesianFrame3D | None=None) -> Point2
```

**Explanation:** The `OrthogonalProjection.project` of `point` onto the x-y plane of
`plane_frame`.

**Parameters:**
- `point`: `Point3` — The point to project.
- `plane_frame`: `CartesianFrame3D | None` = `None` — The frame whose x-y plane to project onto. Defaults to `point`'s reference frame.

**Returns:** `Point2` — The point on the plane directly below or above `point`.

**Implementation Details:**
- Key calls: `OrthogonalProjection(frame).project`, `OrthogonalProjection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1449 (Point2.from_pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1490 (Point2.transform)`
- Test references: `test/krrood_spatial_math_test/test_point2.py:76 (TestPoint2FromPoint3.test_defaults_to_the_plane_of_the_point_frame)`, `test/semantic_digital_twin_test/test_spatial_types/test_spatial_types_in_world.py:66 (TestPoint2FromPoint3InWorld.test_transforms_into_another_plane_frame)`

#### `Point2.from_pose`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1436-L1449`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1436-L1449) (14 LOC)

```python
@classmethod
def from_pose(cls, pose: Pose, plane_frame: CartesianFrame3D | None=None) -> Point2
```

**Explanation:** Classmethod orthogonally projecting the 3D position of `pose` onto the x-y plane of `plane_frame` (defaulting to `pose.reference_frame`) by delegating to `Point2.from_point3(pose.position, plane_frame)`. Used by `coraplex` (`PathPlanningNavigateAction._waypoints`) and `experiments` (`Sage10kOpenDoor`) to extract 2D navigation waypoints from 3D poses.

**Contract (Docstring):** The `from_point3` of `pose`'s position.

**Parameters:**
- `pose`: `Pose` — The pose whose position to project.
- `plane_frame`: `CartesianFrame3D | None` = `None` — The frame whose x-y plane to project onto. Defaults to `pose`'s reference frame.

**Returns:** `Point2` — The point on the plane directly below or above `pose`.

**Implementation Details:**
- Key calls: `cls.from_point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 3, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:284 (PathPlanningNavigateAction._waypoints)`, `experiments/src/experiments/sage_10k/sage10k_actions.py:64 (Sage10kOpenDoor.create_steps)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1074 (place_robot_inside_an_obstacle_margin)`, `test/krrood_spatial_math_test/test_point2.py:91 (TestPoint2FromPose.test_projects_the_pose_position)`, `test/semantic_digital_twin_test/test_spatial_types/test_spatial_types_in_world.py:81 (TestPoint2FromPoseInWorld.test_transforms_into_another_plane_frame)`

#### `Point2.to_point3`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1451-L1459`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1451-L1459) (9 LOC)

```python
def to_point3(self, height: sm.ScalarData=0) -> Point3
```

**Explanation:** The `OrthogonalProjection.unproject` of this point into its own reference
frame.

**Parameters:**
- `height`: `sm.ScalarData` = `0` — The z-coordinate the point is placed at.

**Returns:** `Point3` — The 3D point at `height` above this point.

**Implementation Details:**
- Key calls: `OrthogonalProjection(self.reference_frame).unproject`, `OrthogonalProjection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1490 (Point2.transform)`
- Test references: `test/krrood_spatial_math_test/test_point2.py:54 (TestPoint2ToPoint3.test_unprojects_at_the_given_height_in_its_own_frame)`, `test/krrood_spatial_math_test/test_point2.py:66 (TestPoint2ToPoint3.test_default_height_is_the_plane)`, `test/krrood_spatial_math_test/test_spatial_types.py:1624 (TestTransformationMatrix.test_transforming_a_point_2d_projects_onto_the_target_plane)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:746 (test_planar_free_space_lays_its_path_on_the_surface_top)`

#### `Point2._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1462-L1467`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1462-L1467) (6 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `Point2._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1469-L1472`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1469-L1472) (4 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.to_np().tolist`, `self.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `Point2.transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1474-L1490`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1474-L1490) (17 LOC)

```python
def transform(self, target_frame_T_reference_frame: HomogeneousTransformationMatrix) -> Point2
```

**Explanation:** Re-expresses this `Point2` in `target_frame_T_reference_frame`'s reference frame by lifting it to `z = 0` via `self.to_point3()`, transforming in 3D (`target_frame_T_reference_frame @ ...`), and orthogonally projecting the result back onto the target x-y plane with `Point2.from_point3`. Any height induced when transforming between non-parallel x-y planes is dropped. Used in `experiments/shelf_generation_experiments` for footprint checks and mesh alignment.

**Contract (Docstring):** This point re-expressed in `target_frame_T_reference_frame`'s reference frame.

> **Warning:**
    Between frames whose x-y planes are not parallel this is not a change of
    coordinates but a projection: the point is placed at height 0 through an
    `OrthogonalProjection`, moved, and projected onto the target plane.
    The height the rotation produced is lost.

**Parameters:**
- `target_frame_T_reference_frame`: `HomogeneousTransformationMatrix` — The transformation from this point's reference frame to the frame it should be expressed in.

**Returns:** `Point2` — The point in the transformation's reference frame.

**Implementation Details:**
- Key calls: `Point2.from_point3`, `self.to_point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 4, tests: 8)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType.transform`
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:92 (MeshMeasurements.corrected_position)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:465 (ShelfExtractor._is_within_shelf_footprint)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:513 (ShelfExtractor._object_in_content_frame)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:795 (test_facing)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:983 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1103 (test_gcs_navigation_leaves_from_the_free_point_nearest_a_robot_too_close_to_an_obstacle)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1134 (test_gcs_navigation_keeps_the_obstacle_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2478 (CupForEachArm.places)` (+3 more)

#### `Point2.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1492-L1495`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1492-L1495) (4 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** The hash of the casadi expression.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__hash__`, `super`, `self.is_constant`, `hash`, `self.to_np().tolist`, `self.to_np`
- Raises: `UnhashableExpressionError` (If the expression is not a scalar.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__`

### Class `Line3`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1499-L1512`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1499-L1512) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 2 test

An infinite straight line in 3D space.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `point` | `Point3` | *(required)* | A point the line passes through. |
| `direction` | `Vector3` | *(required)* | The direction the line runs in, in the same reference frame as `point`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LineSegment3`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1516-L1538`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1516-L1538) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 5 test

A straight line in 3D space between two points.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `start` | `Point3` | *(required)* | The point the segment runs from. |
| `end` | `Point3` | *(required)* | The point the segment runs to, in the same reference frame as `start`. |

#### `LineSegment3.direction`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1532-L1538`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1532-L1538) (7 LOC)

```python
@property
def direction(self) -> Vector3
```

**Explanation:** Property returning the unit `Vector3` pointing from `self.start` toward `self.end`. Computes `direction = self.end - self.start` and normalizes it in place with safe division via `direction.scale(1)`. Used by `semantic_digital_twin`'s `AxialGrasp.grasp_candidate`.

**Returns:** `Vector3` — The unit vector from `start` towards `end`.

**Implementation Details:**
- Key calls: `direction.scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 2, tests: 5)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:62 (AxialGrasp.grasp_candidate)`
- Test references: `test/krrood_spatial_math_test/test_line_segment.py:13 (test_a_segment_runs_from_its_start_to_its_end_as_a_unit_vector)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:169 (TestProjectionLine.test_is_the_vertical_line_through_the_unprojected_point)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:171 (TestProjectionLine.test_is_the_vertical_line_through_the_unprojected_point)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:179 (TestProjectionLine.test_every_point_of_the_line_projects_onto_the_point)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:924 (test_an_axial_grasp_follows_the_axis_its_object_states)`

### Class `OrthogonalProjection`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1542-L1608`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1542-L1608) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 27 test

The orthogonal projection of 3D space onto the x-y plane of one frame, together
with its right inverse.

`unproject` at any height is a right inverse of `project`: for every
`Point2` `p` on the plane, `project(unproject(p, h)) == p`. The reverse,
`unproject(project(q), h) == q`, holds only for a `Point3` `q` whose
z-coordinate in `plane_frame` is `h`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plane_frame` | `CartesianFrame3D \| None` | *(required)* | The frame whose x-y plane points are projected onto.  `None` is the plane of points that have no reference frame. Their coordinates are taken as they are, so such a projection only relates points without a reference frame to each other. |

#### `OrthogonalProjection.project`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1562-L1577`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1562-L1577) (16 LOC)

```python
def project(self, point: Point3) -> Point2
```

**Explanation:** Projects a 3D `Point3` orthogonally onto the x-y plane of `self.plane_frame`, returning a `Point2(point.x, point.y, reference_frame=self.plane_frame)`. If `point.reference_frame` differs from `self.plane_frame`, raises `ReferenceFrameMismatchError` when exactly one of them is `None`, or re-expresses `point` first via `self.plane_frame.express_in_own_frame(point)`.

**Parameters:**
- `point`: `Point3` — A point in `plane_frame` or in any frame of its world.

**Returns:** `Point2` — The point on the plane directly below or above `point`.

**Implementation Details:**
- Key calls: `Point2`, `ReferenceFrameMismatchError`, `self.plane_frame.express_in_own_frame`
- Raises: `ReferenceFrameMismatchError` (If exactly one of `point` and this projection has no reference frame.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 15)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1433 (Point2.from_point3)`
- Test references: `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:105 (test_a_point_projected_onto_another_frames_plane_is_expressed_in_that_frame)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:26 (TestProject.test_drops_height_in_the_plane_frame)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:38 (TestProject.test_pose_position_projects_like_a_point)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:79 (TestInverseLaws.test_project_after_unproject_restores_a_point_on_the_plane)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:96 (TestInverseLaws.test_unproject_after_project_restores_a_point_at_the_unprojection_height)` (+10 more)

#### `OrthogonalProjection.unproject`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1579-L1595`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1579-L1595) (17 LOC)

```python
def unproject(self, point: Point2, height: sm.ScalarData=0) -> Point3
```

**Explanation:** Right inverse of `project`: lifts a `Point2` lying on `self.plane_frame`'s x-y plane to a `Point3(point.x, point.y, height, reference_frame=self.plane_frame)`. Raises `ReferenceFrameMismatchError` if `point.reference_frame is not self.plane_frame`.

**Contract (Docstring):** The inverse of `project` at `height`: the 3D point at `height` above
`point`.

**Parameters:**
- `point`: `Point2` — A point on the x-y plane of `plane_frame`.
- `height`: `sm.ScalarData` = `0` — The z-coordinate the point is placed at.

**Returns:** `Point3` — The 3D point at `height` above `point`, in `plane_frame`.

**Implementation Details:**
- Key calls: `Point3`, `ReferenceFrameMismatchError`
- Raises: `ReferenceFrameMismatchError` (If `point` lies on another frame's plane.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 11)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1459 (Point2.to_point3)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1606 (OrthogonalProjection.projection_line)`
- Test references: `test/krrood_spatial_math_test/test_orthogonal_projection.py:51 (TestUnproject.test_default_height_is_the_plane)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:60 (TestUnproject.test_explicit_height)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:79 (TestInverseLaws.test_project_after_unproject_restores_a_point_on_the_plane)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:89 (TestInverseLaws.test_project_after_unproject_rejects_a_point_on_another_plane)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:96 (TestInverseLaws.test_unproject_after_project_restores_a_point_at_the_unprojection_height)` (+6 more)

#### `OrthogonalProjection.projection_line`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1597-L1608`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1597-L1608) (12 LOC)

```python
def projection_line(self, point: Point2) -> Line3
```

**Explanation:** The vertical line through `point` along which `project` maps every point
onto `point`.

**Parameters:**
- `point`: `Point2` — A point on the x-y plane of `plane_frame`.

**Returns:** `Line3` — The line of every 3D point that projects onto `point`.

**Implementation Details:**
- Key calls: `Line3`, `self.unproject`, `Vector3.Z`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_spatial_math_test/test_orthogonal_projection.py:162 (TestProjectionLine.test_is_the_vertical_line_through_the_unprojected_point)`, `test/krrood_spatial_math_test/test_orthogonal_projection.py:177 (TestProjectionLine.test_every_point_of_the_line_projects_onto_the_point)`

### Class `Vector3`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1612-L1985`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1612-L1985) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

Representation of a 3D vector with reference frame support for homogenous
transformations.

This class provides a structured representation of 3D vectors. It includes
support for operations such as addition, subtraction, scaling, dot product,
cross product, and more. It is compatible with symbolic computations and
provides methods to define standard basis vectors, normalize a vector, and
compute geometric properties such as the angle between vectors. The class
also includes support for working in different reference frames.

> **Note:** this is represented as a 4d vector, where the last entry is always a 0.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `visualisation_frame` | `CartesianFrame3D` | `field(default=None)` |  |

#### `Vector3.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1629-L1649`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1629-L1649) (21 LOC)

```python
def __init__(self, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None, visualisation_frame: CartesianFrame3D | None=None)
```

**Explanation:** It will be visualized at the origin of the vis_frame

**Parameters:**
- `x`: `sm.ScalarData` = `0` — X-coordinate of the point. Defaults to 0.
- `y`: `sm.ScalarData` = `0` — Y-coordinate of the point. Defaults to 0.
- `z`: `sm.ScalarData` = `0` — Z-coordinate of the point. Defaults to 0.
- `reference_frame`: `CartesianFrame3D | None` = `None`
- `visualisation_frame`: `CartesianFrame3D | None` = `None` — The reference frame associated with the vector, used for visualization purposes only. Optional.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`, `self.reference_frame`, `self.visualisation_frame`
- Key calls: `super().__post_init__`, `super`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector3._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1651-L1660`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1651-L1660) (10 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self._casadi_sx`
- Key calls: `ca.SX.zeros`, `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Vector3._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1663-L1670`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1663-L1670) (8 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls.from_iterable`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `Vector3._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1672-L1675`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1672-L1675) (4 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.to_np().tolist`, `self.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `Vector3.from_iterable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1678-L1710`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1678-L1710) (33 LOC)

```python
@classmethod
def from_iterable(cls, data: sm.VectorData, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod creating a `Vector3` from any 3- or 4-element `VectorData` iterable, array, or `SpatialType` (promoting 3x1 inputs to 4x1 with trailing `0` in `_verify_type`). Copies the converted CasADi `SX` expression and inherits `reference_frame` (and `visualisation_frame` when `data` is a `Vector3`) if `reference_frame` is not explicitly supplied. Heavily used internally and across `semantic_digital_twin` and `giskardpy`.

**Contract (Docstring):** Creates an instance of Vector3 from provided iterable data.

This class method is used to construct a Vector3 object by processing the given
data and optionally assigning a reference frame. The data can represent
different array-like objects compatible with the desired format for a Vector3
instance. The provided iterable or array should follow a 1D structure to avoid
raised errors.

**Parameters:**
- `data`: `sm.VectorData` — The array-like data or object such as a list, tuple, or numpy array used to initialize the Vector3 instance.
- `reference_frame`: `CartesianFrame3D | None` = `None` — A reference to a `CartesianFrame3D` object, representing the frame of reference for the Vector3 instance. If the data has a `reference_frame` attribute, and this parameter is not specified, it will be taken from the data.

**Returns:** `Vector3` — Returns an instance of Vector3 initialized with the processed data and an optional reference frame.

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `copy`, `sm.to_sx`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 4, dynamic: 1, tests: 40)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:286 (NudgeWhileClosing.nodes_to_insert)`, `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:81 (AlignPlanes.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:149 (FeatureFunctionGoal._vector_to_draw)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1194 (MujocoCamera.overview_pose)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1213 (HasCaseAsRootBody.hole_direction)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:230 (Handle.default_grasp_candidates)` (+2 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:516 (HomogeneousTransformationMatrix.from_xyz_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:985 (RotationMatrix.from_x_axis)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1667 (Vector3._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3178 (Pose.from_xyz_axis_angle)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:260 (TestRotationMatrix.test_from_vectors)`, `test/krrood_spatial_math_test/test_spatial_types.py:262 (TestRotationMatrix.test_from_vectors)`, `test/krrood_spatial_math_test/test_spatial_types.py:264 (TestRotationMatrix.test_from_vectors)`, `test/krrood_spatial_math_test/test_spatial_types.py:292 (TestRotationMatrix.test_from_x_axis)`, `test/krrood_spatial_math_test/test_spatial_types.py:319 (TestRotationMatrix.test_rotation3_axis_angle)` (+35 more)

#### `Vector3.X`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1713-L1714`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1713-L1714) (2 LOC)

```python
@classmethod
def X(cls, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod returning the positive x-axis unit basis vector `Vector3(1, 0, 0)` in optional `reference_frame`. One of the top cross-package calls in CRAM (35 production sites across `coraplex`, `giskardpy`, `semantic_digital_twin`, and `experiments`).

**Parameters:**
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (35 sites) (cross-pkg: 35, intra-pkg: 1, dynamic: 0, tests: 88)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:75 (KeepTheTorsoUprightWhileUsingATool.nodes_to_insert)`, `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:254 (KeepStretchInFrontOfTheContainerItCloses.apply)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:506 (KitchenPointingScenario.build_motion_statechart)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:108 (SoftEndEffector.approach_axis)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:141 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:248 (DAiSyLeftGripper.closing_axis)` (+29 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:983 (RotationMatrix.from_x_axis)`
- Test references: `test/coraplex_test/test_approach_sequence.py:94 (grasp_from_above)`, `test/coraplex_test/test_costmaps.py:655 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_costmaps.py:672 (test_a_candidate_faces_the_maps_origin_from_every_side)`, `test/cramph_test/conftest.py:106 (sliding_world)`, `test/dataset/robots_on_a_drive.py:38 (RootBodyBase.forward_axis)` (+83 more)

#### `Vector3.Y`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1717-L1718`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1717-L1718) (2 LOC)

```python
@classmethod
def Y(cls, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod returning the positive y-axis unit basis vector `Vector3(0, 1, 0)` in optional `reference_frame`. Used across `semantic_digital_twin` (camera/door builders) and `experiments` scenarios.

**Parameters:**
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 1, dynamic: 0, tests: 32)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:416 (CollisionAvoidanceScenario.build_motion_statechart)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1165 (MujocoCamera._look_at_rotation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:167 (ProcthorDoor._add_double_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:191 (ProcthorDoor._add_double_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:176 (ProcthorDoor._add_double_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:112 (SoftEndEffector.closing_axis)` (+13 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:984 (RotationMatrix.from_x_axis)`
- Test references: `test/conftest.py:792 (_elevator_world_setup)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:515 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1243 (test_elevator_navigation_needs_a_cabin_that_can_move)`, `test/coraplex_test/test_plan/test_node_json_round_trips.py:267 (_elevator_navigation)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_monitors.py:262 (test_distance_to_line)` (+27 more)

#### `Vector3.Z`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1721-L1722`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1721-L1722) (2 LOC)

```python
@classmethod
def Z(cls, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod returning the positive z-axis unit basis vector `Vector3(0, 0, 1)` in optional `reference_frame`. The third most cross-package-called callable in `krrood_spatial_math` (43 production sites across `coraplex`, `giskardpy`, `semantic_digital_twin`, and `experiments`), routinely used as the vertical world up-axis.

**Parameters:**
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (43 sites) (cross-pkg: 43, intra-pkg: 3, dynamic: 0, tests: 137)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:205 (MoveToReach.standing_pose)`, `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:76 (KeepTheTorsoUprightWhileUsingATool.nodes_to_insert)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:544 (KitchenPointingScenario.build_motion_statechart)`, `experiments/src/experiments/sage_10k/demos.py:100 (Sage10kAbstractDemoHSRB.preprocess_world)`, `experiments/src/experiments/sage_10k/demos.py:780 (Sage10kSouthwesternStoreDemo.preprocess_world)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:251 (GeometricConstraintBuilder._quaternion_error)` (+37 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1607 (OrthogonalProjection.projection_line)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2355 (AxisAngle.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2437 (AxisAngle.from_rotation_matrix)`
- Test references: `test/conftest.py:280 (mini_world)`, `test/conftest.py:448 (self_collision_bot_world)`, `test/conftest.py:434 (self_collision_bot_world)`, `test/conftest.py:411 (self_collision_bot_world)`, `test/conftest.py:398 (self_collision_bot_world)` (+132 more)

#### `Vector3.NEGATIVE_X`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1725-L1726`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1725-L1726) (2 LOC)

```python
@classmethod
def NEGATIVE_X(cls, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod returning the negative x-axis unit vector `Vector3(-1, 0, 0)` in optional `reference_frame`, used across `semantic_digital_twin`, `coraplex`, and `giskardpy` for backward/opposing axis specifications.

**Parameters:**
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:818 (KitchenEnvironment._drawer_slide_specification)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:349 (Armar7LeftGripper.closing_axis)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:402 (Armar7RightGripper.closing_axis)`, `semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:314 (JustinLeftHand.closing_axis)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:259 (Dishwasher._hole_direction_axis)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:272 (WashingMachine._hole_direction_axis)` (+3 more)

#### `Vector3.NEGATIVE_Y`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1729-L1730`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1729-L1730) (2 LOC)

```python
@classmethod
def NEGATIVE_Y(cls, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod returning the negative y-axis unit vector `Vector3(0, -1, 0)` in optional `reference_frame`, used for directional alignment and semantic annotation axes.

**Parameters:**
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:255 (KeepStretchInFrontOfTheContainerItCloses.apply)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:167 (ProcthorDoor._add_double_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:65 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1884 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1441 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:491 (GarmiRightGripper.closing_axis)` (+3 more)

#### `Vector3.NEGATIVE_Z`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1733-L1734`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1733-L1734) (2 LOC)

```python
@classmethod
def NEGATIVE_Z(cls, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod returning the negative z-axis unit vector `Vector3(0, 0, -1)` in optional `reference_frame`, commonly used for downward/gravity-aligned approach directions.

**Parameters:**
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:65 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:74 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2341 (Cutlery.default_grasp_candidates)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2429 (ShapeSortingPiece.default_grasp_candidates)`
- Test references: `test/coraplex_test/test_approach_sequence.py:94 (grasp_from_above)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:489 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1060 (test_the_width_is_the_objects_extent_along_the_closing_axis)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1079 (test_turning_the_grasp_changes_the_width_it_meets)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1100 (test_a_diagonal_grasp_meets_the_box_across_its_shadow)`

#### `Vector3.unit_vector`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1737-L1746`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1737-L1746) (10 LOC)

```python
@classmethod
def unit_vector(cls, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None) -> Vector3
```

**Explanation:** Classmethod constructing a `Vector3(x, y, z, reference_frame)` and normalizing it to unit length in place via `v.scale(1, unsafe=True)` (direct division by `norm()` without zero-guard). Currently exercised in tests where callers guarantee non-zero inputs.

**Parameters:**
- `x`: `sm.ScalarData` = `0`
- `y`: `sm.ScalarData` = `0`
- `z`: `sm.ScalarData` = `0`
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `v.scale`, `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (14 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 14)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:116 (TestRotationMatrix.test_axis_angle_is_the_rotation_the_matrix_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:115 (TestRotationMatrix.test_axis_angle_is_the_rotation_the_matrix_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:135 (TestRotationMatrix.test_axis_angle_of_more_than_half_a_turn_is_the_shorter_way_round)`, `test/krrood_spatial_math_test/test_spatial_types.py:148 (TestRotationMatrix.test_axis_angle_of_half_a_turn_describes_the_matrix)`, `test/krrood_spatial_math_test/test_spatial_types.py:173 (TestRotationMatrix.test_axis_angle_has_a_finite_derivative_where_its_angle_is_extreme)` (+9 more)

#### `Vector3.create_with_variables`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1749-L1772`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1749-L1772) (24 LOC)

```python
@classmethod
def create_with_variables(cls, name: str, resolver: Callable[[], list[float] | np.ndarray] | None=None) -> Self
```

**Explanation:** Classmethod factory creating a symbolic `Vector3` backed by three `sm.FloatVariable` instances named `{name}.x`, `{name}.y`, and `{name}.z` with `reference_frame=None`. When `resolver` is passed, binds each variable's `resolve` callback to `resolver()[0..2]`. Used in `giskardpy` (`WiggleInsert`) and `semantic_digital_twin` (`ExternalCollisionVariableManager.get_root_V_contact_normal_symbol`).

**Contract (Docstring):** Creates a Vector3 object with float variables in all relevant entries.

**Parameters:**
- `name`: `str` — Name for the variables.
- `resolver`: `Callable[[], list[float] | np.ndarray] | None` = `None` — Callable that returns the actual vector when called.

**Returns:** `Self` — Vector3 object with float variables.

**Implementation Details:**
- Key calls: `resolver`, `cls`, `sm.FloatVariable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:164 (WiggleInsert.set_up)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:413 (ExternalCollisionVariableManager.get_root_V_contact_normal_symbol)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_variable_managers.py:716 (SelfCollisionVariableManager.get_group_b_V_contact_normal_symbol)`

#### `Vector3.x`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1775-L1776`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1775-L1776) (2 LOC)

```python
@property
def x(self) -> sm.Scalar
```

**Explanation:** Property returning the x-component (`self[0]`) of this `Vector3` as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 98, tests: 89)
- Cross-package callers: `segmind/src/segmind/players/csv_player.py:91 (CSVEpisodePlayer.get_objects_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2356 (AxisAngle.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2530 (VectorPair.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2527 (VectorPair.__init__)`
- Test references: `test/conftest.py:728 (_apartment_world_setup)`, `test/conftest.py:787 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:132 (test_pre_grasp_pose_clears_the_body_it_grasps)`, `test/coraplex_test/test_approach_sequence.py:194 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:222 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)` (+84 more)

#### `Vector3.x[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1779-L1780`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1779-L1780) (2 LOC)

```python
@x.setter
def x(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the x-component (`self[0]`) of this `Vector3` in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 98, tests: 89)
- Cross-package callers: `segmind/src/segmind/players/csv_player.py:91 (CSVEpisodePlayer.get_objects_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2356 (AxisAngle.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2530 (VectorPair.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2527 (VectorPair.__init__)`
- Test references: `test/conftest.py:728 (_apartment_world_setup)`, `test/conftest.py:787 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:132 (test_pre_grasp_pose_clears_the_body_it_grasps)`, `test/coraplex_test/test_approach_sequence.py:194 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:222 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)` (+84 more)

#### `Vector3.y`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1783-L1784`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1783-L1784) (2 LOC)

```python
@property
def y(self) -> sm.Scalar
```

**Explanation:** Property returning the y-component (`self[1]`) of this `Vector3` as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 98, tests: 73)
- Cross-package callers: `segmind/src/segmind/players/csv_player.py:92 (CSVEpisodePlayer.get_objects_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2356 (AxisAngle.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2531 (VectorPair.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2528 (VectorPair.__init__)`
- Test references: `test/conftest.py:729 (_apartment_world_setup)`, `test/conftest.py:782 (_elevator_world_setup)`, `test/conftest.py:781 (_elevator_world_setup)`, `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_costmaps.py:251 (test_position_generation)` (+68 more)

#### `Vector3.y[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1787-L1788`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1787-L1788) (2 LOC)

```python
@y.setter
def y(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the y-component (`self[1]`) of this `Vector3` in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 98, tests: 73)
- Cross-package callers: `segmind/src/segmind/players/csv_player.py:92 (CSVEpisodePlayer.get_objects_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2356 (AxisAngle.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2531 (VectorPair.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2528 (VectorPair.__init__)`
- Test references: `test/conftest.py:729 (_apartment_world_setup)`, `test/conftest.py:782 (_elevator_world_setup)`, `test/conftest.py:781 (_elevator_world_setup)`, `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_costmaps.py:251 (test_position_generation)` (+68 more)

#### `Vector3.z`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1791-L1792`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1791-L1792) (2 LOC)

```python
@property
def z(self) -> sm.Scalar
```

**Explanation:** Property returning the z-component (`self[2]`) of this `Vector3` as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 79, tests: 64)
- Cross-package callers: `segmind/src/segmind/players/csv_player.py:93 (CSVEpisodePlayer.get_objects_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2356 (AxisAngle.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2532 (VectorPair.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2529 (VectorPair.__init__)`
- Test references: `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:92 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:158 (test_pre_grasp_pose_of_a_surface_grasp_only_adds_the_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)` (+59 more)

#### `Vector3.z[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1795-L1796`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1795-L1796) (2 LOC)

```python
@z.setter
def z(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the z-component (`self[2]`) of this `Vector3` in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 79, tests: 64)
- Cross-package callers: `segmind/src/segmind/players/csv_player.py:93 (CSVEpisodePlayer.get_objects_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2356 (AxisAngle.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2532 (VectorPair.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2529 (VectorPair.__init__)`
- Test references: `test/conftest.py:780 (_elevator_world_setup)`, `test/coraplex_test/test_approach_sequence.py:92 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:158 (test_pre_grasp_pose_of_a_surface_grasp_only_adds_the_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)` (+59 more)

#### `Vector3.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1798-L1806`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1798-L1806) (9 LOC)

```python
def __add__(self, other: Vector3) -> Vector3
```

**Explanation:** Adds two `Vector3` instances component-wise via `ca.SX.binary(ca.OP_ADD, self.casadi_sx, other.casadi_sx)` and returns a new `Vector3` inheriting `self.reference_frame` (homogeneous fourth entry remains `0 + 0 = 0`). Returns `NotImplemented` for non-`Vector3` operands.

**Parameters:**
- `other`: `Vector3`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `isinstance`, `Vector3.from_casadi_sx`, `ca.SX.binary`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector3.__sub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1808-L1816`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1808-L1816) (9 LOC)

```python
def __sub__(self, other: Vector3) -> Vector3
```

**Explanation:** Subtracts another `Vector3` component-wise via `ca.SX.binary(ca.OP_SUB, self.casadi_sx, other.casadi_sx)`, returning a new `Vector3` inheriting `self.reference_frame`. Returns `NotImplemented` for non-`Vector3` operands.

**Parameters:**
- `other`: `Vector3`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `isinstance`, `Vector3.from_casadi_sx`, `ca.SX.binary`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector3.__mul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1818-L1826`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1818-L1826) (9 LOC)

```python
def __mul__(self, other: sm.ScalarData) -> Vector3
```

**Explanation:** Scales this `Vector3` by a numeric or symbolic `ScalarData` operand via `ca.SX.binary(ca.OP_MUL, self.casadi_sx, sm.to_sx(other))`, returning a new `Vector3` in `self.reference_frame` (preserving the fourth coordinate `0 * s = 0`). Returns `NotImplemented` for non-scalar operands.

**Parameters:**
- `other`: `sm.ScalarData`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `isinstance`, `Vector3.from_casadi_sx`, `ca.SX.binary`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector3.__rmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1828-L1836`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1828-L1836) (9 LOC)

```python
def __rmul__(self, other: float) -> Vector3
```

**Explanation:** Supports left scalar multiplication `scalar * vector` for Python `int` and `float` scalars via `ca.SX.binary(ca.OP_MUL, self.casadi_sx, sm.to_sx(other))`, returning a scaled `Vector3` in `self.reference_frame`. Returns `NotImplemented` for other types.

**Parameters:**
- `other`: `float`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `isinstance`, `Vector3.from_casadi_sx`, `ca.SX.binary`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector3.__truediv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1838-L1846`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1838-L1846) (9 LOC)

```python
def __truediv__(self, other: sm.ScalarData) -> Vector3
```

**Explanation:** Divides this `Vector3` component-wise by a `ScalarData` operand using `ca.SX.binary(ca.OP_DIV, self.casadi_sx, sm.to_sx(other))`, returning a new `Vector3` in `self.reference_frame`. Does not guard against division by zero (use `safe_division` for symbolic expressions that may evaluate at zero).

**Parameters:**
- `other`: `sm.ScalarData`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `isinstance`, `Vector3.from_casadi_sx`, `ca.SX.binary`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector3.safe_division`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1848-L1869`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1848-L1869) (22 LOC)

```python
def safe_division(self, *, other: sm.ScalarData, if_nan: Vector3 | None=None) -> sm.GenericSymbolicType
```

**Explanation:** Divides `self` by `other` without letting a zero denominator produce NaN anywhere inside a CasADi expression graph. Substitutes `1` for zero in the denominator (`save_denominator = sm.if_eq_zero(other, 1, other)`) before computing `self / save_denominator`, then selects `if_nan` (defaulting to `Vector3()`) when `other == 0`.

**Contract (Docstring):** A version of division where no sub-expression is ever NaN.

The expression would evaluate to 'if_nan', but you should probably never work
with the 'if_nan' result. However, if one sub-expressions is NaN, the whole
expression evaluates to NaN, even if it is only in a branch of an if-else, that
is not returned. This method is a workaround for such cases.

**Parameters:**
- `other`: `sm.ScalarData`
- `if_nan`: `Vector3 | None` = `None`

**Returns:** `sm.GenericSymbolicType`

**Implementation Details:**
- Key calls: `sm.if_eq_zero`, `sm.Scalar`, `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 3, tests: 1)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.safe_division`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1901 (Vector3.scale)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2919 (ScrewAxis.unit_direction)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2918 (ScrewAxis.unit_direction)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3001 (ScrewAxis.axis_point_closest_to_origin)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1196 (TestVector3.test_save_division)`

#### `Vector3.__neg__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1871-L1876`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1871-L1876) (6 LOC)

```python
def __neg__(self) -> Vector3
```

**Explanation:** Returns the negated `Vector3` via `ca.SX.unary(ca.OP_NEG, self.casadi_sx)` while preserving `self.reference_frame` and keeping the homogeneous fourth entry at `0`.

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `Vector3.from_casadi_sx`, `ca.SX.unary`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__neg__`
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2031 (Quaternion.__neg__)`

#### `Vector3.dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1878-L1883`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1878-L1883) (6 LOC)

```python
def dot(self, other: Vector3) -> sm.Scalar
```

**Explanation:** Computes the 3D Euclidean inner product `self[:3]^T @ other[:3]` as an `sm.Scalar` via `ca.mtimes(self.casadi_sx[:3].T, other.casadi_sx[:3])` when `other` is a `Vector3`, ignoring the trailing homogeneous zero. Raises `UnsupportedOperationError` for non-`Vector3` operands. Heavily used for projection, angle calculation, and Lie-group left Jacobian computations.

**Parameters:**
- `other`: `Vector3`

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `UnsupportedOperationError`, `isinstance`, `sm.Scalar.from_casadi_sx`, `ca.mtimes`
- Raises: `UnsupportedOperationError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 5, dynamic: 0, tests: 2)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:203 (PieceGrip.grasp_height)`, `coraplex/src/coraplex/perception.py:226 (Detection._frame_with_z_up_and_x_towards)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:142 (GeometricConstraintBuilder.add_vector_goal_constraints)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:77 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:474 (ViewDependentSpatialRelation._signed_distance_along_direction)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:475 (ViewDependentSpatialRelation._signed_distance_along_direction)` (+2 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1886 (Vector3.__matmul__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2727 (RigidMotionRate._apply_left_jacobian)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2980 (ScrewAxis.translation_per_radian)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2983 (ScrewAxis.translation_per_radian)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3002 (ScrewAxis.axis_point_closest_to_origin)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1439 (TestVector3.test_compilation_and_execution)`, `test/krrood_spatial_math_test/test_spatial_types.py:1440 (TestVector3.test_compilation_and_execution)`

#### `Vector3.__matmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1885-L1886`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1885-L1886) (2 LOC)

```python
def __matmul__(self, other: Vector3) -> sm.Scalar
```

**Explanation:** Python `@` operator hook delegating directly to `self.dot(other)` so 3D inner products can be written naturally as `v1 @ v2` throughout geometric tasks and kinematics.

**Parameters:**
- `other`: `Vector3`

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `self.dot`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector3.cross`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1888-L1892`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1888-L1892) (5 LOC)

```python
def cross(self, other: Vector3) -> Vector3
```

**Explanation:** Computes the right-handed 3D cross product `self x other` on the `[:3]` coordinate slices via `ca.cross`, wraps the result via `self.__class__.from_iterable` (restoring the homogeneous 4x1 shape with trailing `0`), and preserves `self.reference_frame`. Used extensively in orthonormal frame construction (`RotationMatrix.from_vectors`), line/plane projections, and `RigidMotionRate._apply_left_jacobian`.

**Parameters:**
- `other`: `Vector3`

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `self.__class__.from_iterable`, `ca.cross`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 9, dynamic: 6, tests: 14)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1168 (MujocoCamera._look_at_rotation)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:71 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:77 (AxialGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:238 (Handle.default_grasp_candidates)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:361 (ScrewAxisConnection.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:360 (ScrewAxisConnection.add_to_world)` (+2 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:950 (RotationMatrix.from_vectors)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:948 (RotationMatrix.from_vectors)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:946 (RotationMatrix.from_vectors)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:983 (RotationMatrix.from_x_axis)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:984 (RotationMatrix.from_x_axis)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1306 (Point3.project_to_plane)` (+3 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_grasp_bar.py:64 (test_grasp_bar)`, `test/krrood_spatial_math_test/test_screw_axis.py:46 (_off_the_origin)`, `test/krrood_spatial_math_test/test_screw_axis.py:418 (test_the_axis_point_closest_to_the_origin_is_where_the_hinge_sits)`, `test/krrood_spatial_math_test/test_screw_axis.py:508 (test_a_hinge_off_the_origin_swings_the_body_on_a_circle)`, `test/krrood_spatial_math_test/test_spatial_types.py:1139 (TestVector3.test_cross)` (+9 more)

#### `Vector3.norm`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1894-L1895`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1894-L1895) (2 LOC)

```python
def norm(self) -> sm.Scalar
```

**Explanation:** Computes the Euclidean L2 norm `||v||_2` of the 3D vector slice `self.casadi_sx[:3]` via `ca.norm_2` and returns it as an `sm.Scalar`. Used across unit-vector scaling, normalization checks, and distance/alignment constraints.

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `sm.Scalar.from_casadi_sx`, `ca.norm_2`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 11, dynamic: 49, tests: 79)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:108 (_CollisionAvoidanceTask._weight_while_close)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:989 (RotationMatrix.from_x_axis)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:988 (RotationMatrix.from_x_axis)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1324 (Point3.project_to_line)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1326 (Point3.project_to_line)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1901 (Vector3.scale)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1899 (Vector3.scale)` (+5 more)
- Test references: `test/coraplex_test/test_approach_sequence.py:433 (test_the_approach_travels_the_distance_it_was_given)`, `test/coraplex_test/test_costmaps.py:552 (_stand_off_distances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:535 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:803 (test_facing)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:826 (test_transport)` (+74 more)

#### `Vector3.scale`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1897-L1901`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1897-L1901) (5 LOC)

```python
def scale(self, a: sm.ScalarData, unsafe: bool=False)
```

**Explanation:** Rescales this `Vector3` in place to target length `a` by normalizing `self` and multiplying by `a`. By default (`unsafe=False`), uses `self.safe_division(other=self.norm())` so zero vectors yield zero without introducing NaN sub-expressions into CasADi graphs; when `unsafe=True`, divides directly by `self.norm()`. Mutates `self.casadi_sx` in place and is called by `RotationMatrix.from_vectors`, `LineSegment3.direction`, and `giskardpy` tasks.

**Parameters:**
- `a`: `sm.ScalarData`
- `unsafe`: `bool` = `False`

**Implementation Details:**
- Mutates state: `self.casadi_sx`
- Key calls: `self.norm`, `self.safe_division`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 4, dynamic: 22, tests: 15)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:62 (AlignPlanes.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:830 (GazeboParser.parse_axis)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1169 (MujocoCamera._look_at_rotation)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1195 (MujocoCamera.overview_pose)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:951 (RotationMatrix.from_vectors)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:952 (RotationMatrix.from_vectors)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:953 (RotationMatrix.from_vectors)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1307 (Point3.project_to_plane)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:589 (TestFeatureFunctions.test_distance_height_angle_perpendicular_combined)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:593 (TestFeatureFunctions.test_distance_height_angle_perpendicular_combined)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:794 (test_pointing_cone)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:804 (test_pointing_cone)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:855 (test_align_planes)` (+10 more)

#### `Vector3.project_to_cone`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1903-L1951`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1903-L1951) (49 LOC)

```python
def project_to_cone(self, frame_V_cone_axis: Vector3, cone_theta: sm.ScalarData) -> Vector3
```

**Explanation:** Projects this `Vector3` onto a cone defined by axis `frame_V_cone_axis` and half-angle `cone_theta` (radians) using fully symbolic CasADi branching. Normalizes a copy of the cone axis, decomposes `self` into axial component `beta` and perpendicular component `v_perp`, computes the cone-boundary projection `(a_hat cos(theta) + v_perp_hat sin(theta)) * (beta cos(theta) + ||v_perp|| sin(theta))` with a collinearity guard (`||v_perp|| < 1e-8`), and returns `self` unchanged via `sm.if_greater_eq(beta, ||v|| * cos(theta), ...)` when already inside the cone. Currently exercised in tests.

**Contract (Docstring):** Projects a given vector onto the boundary of a cone defined by its axis and
angle.

This function computes the projection of a vector onto the boundary of a cone
specified by its axis and half-angle. It handles special cases where the input
vector is collinear with the cone's axis. The projection ensures the resulting
vector lies within the cone's boundary.

**Parameters:**
- `frame_V_cone_axis`: `Vector3` — The axis of the cone.
- `cone_theta`: `sm.ScalarData` — The half-angle of the cone in radians. Can be a symbolic value or a float.

**Returns:** `Vector3` — The projection of the input vector onto the cone's boundary.

**Implementation Details:**
- Key calls: `sm.if_greater_eq`, `np.cos`, `sm.if_less`, `sm.cos`, `sm.sin`, `v_perp.scale`, `v_perp.norm`, `frame_V_current.norm`, `frame_V_cone_axis_normed.scale`, `copy`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1452 (TestVector3.test_project_to_cone)`

#### `Vector3.angle_between`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1953-L1960`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1953-L1960) (8 LOC)

```python
def angle_between(self, other: Vector3) -> sm.Scalar
```

**Explanation:** Computes the unsigned angle in radians (`[0, pi]`) between `self` and `other` as `sm.acos(sm.limit((self @ other) / (self.norm() * other.norm()), -1, 1))`, clamping the cosine to `[-1, 1]` to prevent NaNs from floating-point rounding outside the domain of `acos`.

**Parameters:**
- `other`: `Vector3`

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `sm.acos`, `sm.limit`, `self.norm`, `other.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 4)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:222 (VectorsAligned.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:179 (AngleMonitor.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:97 (AlignPlanes.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:370 (AngleGoal.build_artifacts)`
- Test references: `test/coraplex_test/test_costmaps.py:657 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_costmaps.py:676 (test_a_candidate_faces_the_maps_origin_from_every_side)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:575 (test_constraint_collection)`, `test/krrood_spatial_math_test/test_spatial_types.py:1282 (TestVector3.test_angle_between)`

#### `Vector3.slerp`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1962-L1976`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1962-L1976) (15 LOC)

```python
def slerp(self, other: Vector3, t: sm.ScalarData) -> Vector3
```

**Explanation:** Performs symbolic spherical linear interpolation between unit-length `self` and `other` at interpolation fraction `t` in `[0, 1]`. Computes `angle = sm.safe_acos(self @ other)` and guards the `angle == 0` singularity by substituting `1` into the denominator and selecting `self` via `sm.if_eq`, returning `self * sin((1 - t) * angle) / sin(angle) + other * sin(t * angle) / sin(angle)` otherwise. Used in `giskardpy`'s `GeometricConstraintBuilder.add_vector_goal_constraints` to generate smooth pointing/alignment trajectories.

**Contract (Docstring):** spherical linear interpolation

**Parameters:**
- `other`: `Vector3` — vector of same length as self
- `t`: `sm.ScalarData` — value between 0 and 1. 0 is v1 and 1 is v2

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `sm.if_eq`, `sm.sin`, `sm.Scalar`, `sm.safe_acos`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:147 (GeometricConstraintBuilder.add_vector_goal_constraints)`

#### `Vector3.point3`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1979-L1985`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1979-L1985) (7 LOC)

```python
@property
def point3(self) -> Point3
```

**Explanation:** Property converting this `Vector3` into a `Point3` at the same `(x, y, z)` offset from the origin of `self.reference_frame`. Copies `self.casadi_sx` into `Point3.from_casadi_sx`, where `Point3._verify_type` changes the homogeneous fourth entry from `0` to `1`.

**Returns:** `Point3` — The point this vector reaches from the origin of the reference frame.

**Implementation Details:**
- Key calls: `Point3.from_casadi_sx`, `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3001 (ScrewAxis.axis_point_closest_to_origin)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:371 (ScrewAxisConnection.add_to_world)`
- Test references: `test/coraplex_test/test_approach_sequence.py:92 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:194 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`

### Class `Quaternion`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L1989-L2334`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L1989-L2334) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

Represents a quaternion, which is a mathematical entity used to encode rotations in
three-dimensional space.

The Quaternion class provides methods for creating quaternion objects from various
representations, such as axis-angle, roll-pitch-yaw, and rotation matrices. It
supports operations to define and manipulate rotations in 3D space efficiently.
Quaternions are used extensively in physics, computer graphics, robotics, and
aerospace engineering to represent orientations and rotations.

#### `Quaternion.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2001-L2022`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2001-L2022) (22 LOC)

```python
def __init__(self, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, w: sm.ScalarData=1, reference_frame: CartesianFrame3D | None=None)
```

**Explanation:** It will be visualized at the origin of the vis_frame

**Parameters:**
- `x`: `sm.ScalarData` = `0` — X-coordinate of the point. Defaults to 0.
- `y`: `sm.ScalarData` = `0` — Y-coordinate of the point. Defaults to 0.
- `z`: `sm.ScalarData` = `0` — Z-coordinate of the point. Defaults to 0.
- `w`: `sm.ScalarData` = `1` — Z-coordinate of the point. Defaults to 1.
- `reference_frame`: `CartesianFrame3D | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`, `self.reference_frame`
- Key calls: `self.is_constant`, `self.normalize`, `super().__post_init__`, `super`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Quaternion._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2024-L2028`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2024-L2028) (5 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Quaternion.__neg__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2030-L2031`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2030-L2031) (2 LOC)

```python
def __neg__(self) -> Quaternion
```

**Explanation:** Returns the negated quaternion `-q = (-x, -y, -z, -w)` via `Quaternion.from_iterable(self.casadi_sx.__neg__())`. Used by `Quaternion.slerp` to ensure shortest-path interpolation across the quaternion double cover (`q` and `-q` represent the same SO(3) rotation); note that `reference_frame` is not forwarded here.

**Returns:** `Quaternion`

**Implementation Details:**
- Key calls: `Quaternion.from_iterable`, `self.casadi_sx.__neg__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType.__neg__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__neg__`

#### `Quaternion._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2034-L2041`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2034-L2041) (8 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls.from_iterable`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `Quaternion._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2043-L2046`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2043-L2046) (4 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.to_np().tolist`, `self.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `Quaternion.from_iterable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2049-L2080`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2049-L2080) (32 LOC)

```python
@classmethod
def from_iterable(cls, data: sm.VectorData, reference_frame: CartesianFrame3D | None=None) -> Quaternion
```

**Explanation:** Classmethod constructing a `Quaternion` from a 1D iterable or column vector `(x, y, z, w)` with optional `reference_frame`. Raises `ValueError` if `data` has more than one dimension with `shape[1] != 1`, then forwards components `data[0..3]` to `cls(x=..., y=..., z=..., w=..., reference_frame=...)` (which normalizes constant inputs). Used throughout `Quaternion` conversions and JSON deserialization.

**Contract (Docstring):** Creates an instance of Quaternion from provided iterable data.

This class method is used to construct a Quaternion object by processing the
given data and optionally assigning a reference frame. The data can represent
different array-like objects compatible with the desired format for a Quaternion
instance. The provided iterable or array should follow a 1D structure to avoid
raised errors.

**Parameters:**
- `data`: `sm.VectorData` — The array-like data or object such as a list, tuple, or numpy array used to initialize the Quaternion instance.
- `reference_frame`: `CartesianFrame3D | None` = `None` — A reference to a `CartesianFrame3D` object, representing the frame of reference for the Quaternion instance. If the data has a `reference_frame` attribute, and this parameter is not specified, it will be taken from the data.

**Returns:** `Quaternion` — Returns an instance of Quaternion initialized with the processed data and an optional reference frame.

**Implementation Details:**
- Key calls: `cls`, `hasattr`, `len`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 19)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:740 (RotationMatrix._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2031 (Quaternion.__neg__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2038 (Quaternion._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2202 (Quaternion.from_rotation_matrix)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2325 (Quaternion.slerp)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2328 (Quaternion.slerp)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:733 (test_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:817 (test_transport)`, `test/krrood_spatial_math_test/test_spatial_types.py:302 (TestRotationMatrix.test_from_quaternion)`, `test/krrood_spatial_math_test/test_spatial_types.py:2269 (TestQuaternion.test_from_iterable_copies_a_symbolic_math_type_input)`, `test/krrood_spatial_math_test/test_spatial_types.py:2278 (TestQuaternion.test_from_iterable_copies_a_raw_casadi_sx_input)` (+14 more)

#### `Quaternion.x`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2083-L2084`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2083-L2084) (2 LOC)

```python
@property
def x(self) -> sm.Scalar
```

**Explanation:** Property returning the imaginary `i`-component (`self[0]`) of this `(x, y, z, w)` quaternion as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 6, dynamic: 43, tests: 45)
- Cross-package callers: `coraplex/src/coraplex/testing.py:231 (_make_sine_scan_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2244 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2400 (AxisAngle.from_quaternion)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:925 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:956 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1289 (test_elevator_navigation)`, `test/krrood_spatial_math_test/test_pose2d.py:200 (TestPose2DSymbolic.test_deepcopy)`, `test/krrood_spatial_math_test/test_pose2d.py:212 (TestPose2DJSON.test_to_json_roundtrip)` (+40 more)

#### `Quaternion.x[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2087-L2088`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2087-L2088) (2 LOC)

```python
@x.setter
def x(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the `x` component (`self[0]`) of the quaternion in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 6, dynamic: 43, tests: 45)
- Cross-package callers: `coraplex/src/coraplex/testing.py:231 (_make_sine_scan_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2244 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2400 (AxisAngle.from_quaternion)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:925 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:956 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1289 (test_elevator_navigation)`, `test/krrood_spatial_math_test/test_pose2d.py:200 (TestPose2DSymbolic.test_deepcopy)`, `test/krrood_spatial_math_test/test_pose2d.py:212 (TestPose2DJSON.test_to_json_roundtrip)` (+40 more)

#### `Quaternion.y`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2091-L2092`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2091-L2092) (2 LOC)

```python
@property
def y(self) -> sm.Scalar
```

**Explanation:** Property returning the imaginary `j`-component (`self[1]`) of this `(x, y, z, w)` quaternion as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 6, dynamic: 43, tests: 39)
- Cross-package callers: `coraplex/src/coraplex/testing.py:232 (_make_sine_scan_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2245 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2401 (AxisAngle.from_quaternion)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:925 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:957 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/krrood_spatial_math_test/test_pose2d.py:201 (TestPose2DSymbolic.test_deepcopy)`, `test/krrood_spatial_math_test/test_pose2d.py:213 (TestPose2DJSON.test_to_json_roundtrip)`, `test/krrood_spatial_math_test/test_spatial_types.py:823 (TestPoint3.test_arithmetic_operations)` (+34 more)

#### `Quaternion.y[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2095-L2096`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2095-L2096) (2 LOC)

```python
@y.setter
def y(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the `y` component (`self[1]`) of the quaternion in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 6, dynamic: 43, tests: 39)
- Cross-package callers: `coraplex/src/coraplex/testing.py:232 (_make_sine_scan_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2245 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2401 (AxisAngle.from_quaternion)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:925 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:957 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/krrood_spatial_math_test/test_pose2d.py:201 (TestPose2DSymbolic.test_deepcopy)`, `test/krrood_spatial_math_test/test_pose2d.py:213 (TestPose2DJSON.test_to_json_roundtrip)`, `test/krrood_spatial_math_test/test_spatial_types.py:823 (TestPoint3.test_arithmetic_operations)` (+34 more)

#### `Quaternion.z`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2099-L2100`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2099-L2100) (2 LOC)

```python
@property
def z(self) -> sm.Scalar
```

**Explanation:** Property returning the imaginary `k`-component (`self[2]`) of this `(x, y, z, w)` quaternion as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 6, dynamic: 31, tests: 42)
- Cross-package callers: `coraplex/src/coraplex/testing.py:233 (_make_sine_scan_poses)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:235 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:229 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:228 (GeometricConstraintBuilder.add_yaw_goal_constraint)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2246 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2402 (AxisAngle.from_quaternion)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:986 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1081 (place_robot_inside_an_obstacle_margin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1264 (test_elevator_navigation)` (+37 more)

#### `Quaternion.z[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2103-L2104`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2103-L2104) (2 LOC)

```python
@z.setter
def z(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the `z` component (`self[2]`) of the quaternion in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 6, dynamic: 31, tests: 42)
- Cross-package callers: `coraplex/src/coraplex/testing.py:233 (_make_sine_scan_poses)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:235 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:229 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:228 (GeometricConstraintBuilder.add_yaw_goal_constraint)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2246 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2402 (AxisAngle.from_quaternion)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:986 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1081 (place_robot_inside_an_obstacle_margin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1264 (test_elevator_navigation)` (+37 more)

#### `Quaternion.w`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2107-L2108`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2107-L2108) (2 LOC)

```python
@property
def w(self) -> sm.Scalar
```

**Explanation:** Property returning the real scalar component (`self[3]`) of this `(x, y, z, w)` quaternion as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 7, dynamic: 14, tests: 20)
- Cross-package callers: `coraplex/src/coraplex/testing.py:234 (_make_sine_scan_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2247 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2393 (AxisAngle.from_quaternion)` (+1 more)
- Test references: `test/coraplex_test/test_perception.py:564 (RecordedQueryServer.execute_callback)`, `test/robokudo_test/test_camera_interface_observation.py:505 (tf_sample)`, `test/robokudo_test/test_utils_annotation_conversion.py:244 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:285 (TestUtilsAnnotationConversion.test_pose_2_od_converter_convert_in_camera)`, `test/robokudo_test/test_utils_annotation_conversion.py:327 (TestUtilsAnnotationConversion.test_pose_2_od_converter_convert_in_world)` (+15 more)

#### `Quaternion.w[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2111-L2112`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2111-L2112) (2 LOC)

```python
@w.setter
def w(self, value: sm.ScalarData)
```

**Explanation:** Property setter mutating the `w` component (`self[3]`) of the quaternion in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 7, dynamic: 14, tests: 20)
- Cross-package callers: `coraplex/src/coraplex/testing.py:234 (_make_sine_scan_poses)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2218 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2217 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2216 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2215 (Quaternion.multiply)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2247 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2393 (AxisAngle.from_quaternion)` (+1 more)
- Test references: `test/coraplex_test/test_perception.py:564 (RecordedQueryServer.execute_callback)`, `test/robokudo_test/test_camera_interface_observation.py:505 (tf_sample)`, `test/robokudo_test/test_utils_annotation_conversion.py:244 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:285 (TestUtilsAnnotationConversion.test_pose_2_od_converter_convert_in_camera)`, `test/robokudo_test/test_utils_annotation_conversion.py:327 (TestUtilsAnnotationConversion.test_pose_2_od_converter_convert_in_world)` (+15 more)

#### `Quaternion.from_axis_angle`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2115-L2131`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2115-L2131) (17 LOC)

```python
@classmethod
def from_axis_angle(cls, axis_angle: AxisAngle) -> Quaternion
```

**Explanation:** Creates a quaternion from an axis-angle representation.

**Parameters:**
- `axis_angle`: `AxisAngle` — The rotation to convert.

**Returns:** `Quaternion` — A quaternion representing the rotation defined by the given axis and angle, expressed in the frame of the axis angle.

**Implementation Details:**
- Key calls: `cls`, `sm.sin`, `sm.cos`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2489 (AxisAngle.quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3179 (Pose.from_xyz_axis_angle)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:40 (test_axis_angle_of_a_rotation_is_the_one_it_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:2296 (TestQuaternion.test_quaternion_from_axis_angle1)`

#### `Quaternion.from_rpy`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2134-L2180`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2134-L2180) (47 LOC)

```python
@classmethod
def from_rpy(cls, roll: sm.ScalarData, pitch: sm.ScalarData, yaw: sm.ScalarData, reference_frame: CartesianFrame3D | None=None) -> Quaternion
```

**Explanation:** Classmethod converting fixed-frame `(roll, pitch, yaw)` angles (intrinsic ZYX) directly into a unit `Quaternion` using CasADi half-angle trigonometry (`cos(a/2)`, `sin(a/2)`). Factors shared products `cc`, `cs`, `sc`, `ss` of roll and yaw before combining with pitch half-angles to construct `(x, y, z, w)` in `reference_frame`. Called by `Pose.from_xyz_rpy` and orientation builders.

**Contract (Docstring):** Creates a Quaternion instance from specified roll, pitch, and yaw angles.

The method computes the quaternion representation of the given roll, pitch, and
yaw angles using trigonometric transformations based on their half-angle values
for efficient calculations.

**Parameters:**
- `roll`: `sm.ScalarData` — The roll angle in radians.
- `pitch`: `sm.ScalarData` — The pitch angle in radians.
- `yaw`: `sm.ScalarData` — The yaw angle in radians.
- `reference_frame`: `CartesianFrame3D | None` = `None` — Optional reference frame entity associated with the quaternion.

**Returns:** `Quaternion` — A Quaternion instance representing the rotation defined by the specified roll, pitch, and yaw angles.

**Implementation Details:**
- Key calls: `cls`, `ca.sin`, `ca.cos`, `sm.to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3113 (Pose.from_xyz_rpy)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1586 (TestTransformationMatrix.test_transforming_a_quaternion_composes_the_rotations)`, `test/krrood_spatial_math_test/test_spatial_types.py:1603 (TestTransformationMatrix.test_a_quaternion_transforms_the_way_the_operator_multiplies)`, `test/krrood_spatial_math_test/test_spatial_types.py:2367 (TestQuaternion.test_quaternion_from_rpy)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:559 (symbolic_quaternion)`

#### `Quaternion.from_rotation_matrix`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2183-L2202`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2183-L2202) (20 LOC)

```python
@classmethod
def from_rotation_matrix(cls, r: RotationMatrix | HomogeneousTransformationMatrix) -> Quaternion
```

**Explanation:** Creates a Quaternion object initialized from a given rotation matrix.

This method constructs a quaternion representation of the provided rotation
matrix. It is designed to handle different cases of rotation matrix
configurations to ensure numerical stability during computation. The resultant
quaternion adheres to the expected mathematical relationship with the given
rotation matrix.

**Parameters:**
- `r`: `RotationMatrix | HomogeneousTransformationMatrix` — The input matrix representing a rotation. It can be either a `RotationMatrix` or `TransformationMatrix`. This matrix is expected to have a valid mathematical structure typical for rotation matrices.

**Returns:** `Quaternion` — A new instance of `Quaternion` corresponding to the given rotation matrix `r`.

**Implementation Details:**
- Key calls: `cls.from_iterable`, `rotation_matrix_to_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1070 (RotationMatrix.quaternion)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:435 (TestTemplates.test_hsr_cutting)`, `test/krrood_spatial_math_test/test_spatial_types.py:2378 (TestQuaternion.test_quaternion_from_matrix)`

#### `Quaternion.conjugate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2204-L2211`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2204-L2211) (8 LOC)

```python
def conjugate(self) -> Quaternion
```

**Explanation:** Returns the quaternion conjugate `(-x, -y, -z, w)` preserving `self.reference_frame`. For a unit quaternion, the conjugate equals its multiplicative inverse and represents the inverse SO(3) rotation.

**Returns:** `Quaternion`

**Implementation Details:**
- Key calls: `Quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2226 (Quaternion.diff)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2319 (TestQuaternion.test_quaternion_conjugate)`

#### `Quaternion.multiply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2213-L2220`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2213-L2220) (8 LOC)

```python
def multiply(self, q: Quaternion) -> Quaternion
```

**Explanation:** Computes the Hamilton quaternion product `self * q` explicitly in `(x, y, z, w)` coordinates and returns a new `Quaternion` in `self.reference_frame`. Used to compose rotations inside `HomogeneousTransformationMatrix.dot`, `RotationMatrix.dot`, and `Quaternion.diff`.

**Parameters:**
- `q`: `Quaternion`

**Returns:** `Quaternion`

**Implementation Details:**
- Key calls: `Quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:568 (HomogeneousTransformationMatrix.dot)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:886 (RotationMatrix.dot)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2226 (Quaternion.diff)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1593 (TestTransformationMatrix.test_transforming_a_quaternion_composes_the_rotations)`, `test/krrood_spatial_math_test/test_spatial_types.py:2310 (TestQuaternion.test_quaternion_multiply)`

#### `Quaternion.diff`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2222-L2226`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2222-L2226) (5 LOC)

```python
def diff(self, q: Quaternion) -> Quaternion
```

**Explanation:** Computes the relative quaternion `p = self.conjugate().multiply(q)` satisfying `self * p = q`, expressing the incremental rotation from `self` to `q`. Actively used by `giskardpy`'s `GeometricConstraintBuilder._quaternion_error` to compute orientation tracking errors.

**Parameters:**
- `q`: `Quaternion`

**Returns:** `Quaternion` — quaternion p, such that self*p=q

**Implementation Details:**
- Key calls: `self.conjugate().multiply`, `self.conjugate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:261 (GeometricConstraintBuilder._quaternion_error)`
- Test references: `test/coraplex_test/test_tool_paths.py:175 (test_slice_anchors_cut_count_priority_shrinks_thickness)`, `test/coraplex_test/test_tool_paths.py:254 (test_tool_path_sample_stitches_segments_without_duplicates)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:218 (_peak_yaw_per_tick_towards)`, `test/krrood_spatial_math_test/test_spatial_types.py:2332 (TestQuaternion.test_quaternion_diff)`

#### `Quaternion._normalize_numerically`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2228-L2237`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2228-L2237) (10 LOC)

```python
def _normalize_numerically(self) -> None
```

**Explanation:** Normalize this quaternion in-place using numpy arithmetic.

Called by `normalize` when the quaternion is constant.  Using numpy avoids
constructing symbolic CasADi expressions, which is substantially faster for
values loaded from a database.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._casadi_sx`
- Key calls: `ca.SX`, `ca.DM`, `np.linalg.norm`, `self.to_np().ravel`, `self.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2241 (Quaternion.normalize)`

#### `Quaternion.normalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2239-L2247`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2239-L2247) (9 LOC)

```python
def normalize(self) -> None
```

**Explanation:** Normalizes this `Quaternion` to unit length in place. When `self._casadi_sx.is_constant()`, delegates to `_normalize_numerically()` using fast NumPy `np.linalg.norm` to avoid building symbolic expressions for constant data; otherwise divides `x`, `y`, `z`, and `w` by `self.generic_vector.norm()`. Called automatically by `Quaternion.__init__` on constant inputs and by `AxisAngle.from_quaternion`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.w`, `self.x`, `self.y`, `self.z`
- Key calls: `self.generic_vector.norm`, `self._casadi_sx.is_constant`, `self._normalize_numerically`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2022 (Quaternion.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2392 (AxisAngle.from_quaternion)`

#### `Quaternion.axis_angle`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2250-L2254`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2250-L2254) (5 LOC)

```python
@property
def axis_angle(self) -> AxisAngle
```

**Explanation:** Read-only property returning `AxisAngle.from_quaternion(self)`.

**Returns:** `AxisAngle` — The rotation this quaternion describes.

**Implementation Details:**
- Key calls: `AxisAngle.from_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 5)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3242 (Pose.axis_angle)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:51 (test_axis_angle_of_a_rotation_is_the_one_it_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:2342 (TestQuaternion.test_axis_angle_from_quaternion)`, `test/krrood_spatial_math_test/test_spatial_types.py:2343 (TestQuaternion.test_axis_angle_from_quaternion)`, `test/krrood_spatial_math_test/test_spatial_types.py:2354 (TestQuaternion.test_axis_angle_from_quaternion2)`, `test/krrood_spatial_math_test/test_spatial_types.py:2355 (TestQuaternion.test_axis_angle_from_quaternion2)`

#### `Quaternion.generic_vector`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2257-L2261`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2257-L2261) (5 LOC)

```python
@property
def generic_vector(self) -> sm.Vector
```

**Explanation:** Read-only property returning `sm.Vector.from_casadi_sx(casadi_sx=copy(self.casadi_sx))`.

**Returns:** `sm.Vector` — This quaternion as a vector without spatial semantics.

**Implementation Details:**
- Key calls: `sm.Vector.from_casadi_sx`, `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2243 (Quaternion.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2326 (Quaternion.slerp)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2329 (Quaternion.slerp)`

#### `Quaternion.rotation_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2264-L2268`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2264-L2268) (5 LOC)

```python
@property
def rotation_matrix(self) -> RotationMatrix
```

**Explanation:** Property converting this `Quaternion` into a 4x4 `RotationMatrix` via `RotationMatrix.from_quaternion(self)`, preserving `self.reference_frame`.

**Returns:** `RotationMatrix` — The rotation this quaternion describes.

**Implementation Details:**
- Key calls: `RotationMatrix.from_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:565 (Connection6DoF.add_to_world)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:740 (RotationMatrix._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2275 (Quaternion.rpy)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3055 (Pose.__init__)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:386 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:927 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`

#### `Quaternion.rpy`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2271-L2275`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2271-L2275) (5 LOC)

```python
@property
def rpy(self) -> tuple[sm.Scalar, sm.Scalar, sm.Scalar]
```

**Explanation:** Property returning the `(roll, pitch, yaw)` Euler angle tuple of this `Quaternion` by delegating to `self.rotation_matrix.rpy`.

**Returns:** `tuple[sm.Scalar, sm.Scalar, sm.Scalar]` — roll, pitch, yaw

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:406 (URDFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:441 (URDFParser.parse_geometry)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:187 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`

#### `Quaternion.dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2277-L2280`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2277-L2280) (4 LOC)

```python
def dot(self, other: Quaternion) -> sm.Scalar
```

**Explanation:** Computes the 4D Euclidean inner product `self^T @ other` of two quaternions as an `sm.Scalar` via `ca.mtimes(self.casadi_sx.T, other.casadi_sx)`, returning `NotImplemented` for non-`Quaternion` operands. Used in `rotational_distance` and `slerp` to determine the half-angle cosine between orientations.

**Parameters:**
- `other`: `Quaternion`

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `isinstance`, `sm.Scalar`, `ca.mtimes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:256 (GeometricConstraintBuilder._quaternion_error)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2293 (Quaternion.rotational_distance)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2305 (Quaternion.slerp)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2384 (TestQuaternion.test_dot)`

#### `Quaternion.rotational_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2282-L2293`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2282-L2293) (12 LOC)

```python
def rotational_distance(self, other: Quaternion) -> sm.Scalar
```

**Explanation:** Computes the geodesic angular distance in radians (`[0, pi]`) between `self` and `other` as `2 * sm.safe_acos(abs(self.dot(other)))`. Taking the absolute value of the inner product accounts for quaternion double cover so `q` and `-q` have zero rotational distance.

**Contract (Docstring):** Calculate the rotational error between two orientations.

The dot product is taken as an absolute value, so the two quaternions that
describe every rotation count as the same orientation.

**Parameters:**
- `other`: `Quaternion` — The second orientation.

**Returns:** `sm.Scalar` — The angle between the two orientations, 0 when they describe the same rotation.

**Implementation Details:**
- Key calls: `sm.safe_acos`, `abs`, `self.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:379 (NavigateActionServerTask.build_artifacts)`, `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:189 (MotionDetector._is_rotating)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2396 (TestQuaternion.test_rotational_distance_matches_the_rotation_matrices)`, `test/krrood_spatial_math_test/test_spatial_types.py:2413 (TestQuaternion.test_rotational_distance_of_the_two_quaternions_of_one_rotation)`, `test/krrood_spatial_math_test/test_spatial_types.py:2414 (TestQuaternion.test_rotational_distance_of_the_two_quaternions_of_one_rotation)`

#### `Quaternion.slerp`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2295-L2334`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2295-L2334) (40 LOC)

```python
def slerp(self, other: Quaternion, t: sm.ScalarData) -> Quaternion
```

**Explanation:** Performs symbolic spherical linear interpolation between `self` and `other` at parameter `t` in `[0, 1]`, handling the quaternion double cover by flipping `other` whenever `self.dot(other) < 0`. Clamps `cos_half_theta` to `[-1, 1]`, uses `safe_division` by `sin_half_theta`, and handles near-identical (`|cos| >= 1`) and near-antipodal (`|sin| < 0.001`) cases with symbolic `sm.if_greater_eq_zero` / `sm.if_greater_zero` branches (returning `self` or the midpoint respectively). Currently exercised in tests.

**Contract (Docstring):** Spherical linear interpolation that takes into account that q == -q t=0 will
return self and t=1 will return other.

**Parameters:**
- `other`: `Quaternion` — the other quaternion
- `t`: `sm.ScalarData` — float, 0-1

**Returns:** `Quaternion` — 4x1 Matrix; Return spherical linear interpolation between two quaternions.

**Implementation Details:**
- Key calls: `sm.if_greater_eq_zero`, `sm.if_greater_zero`, `Quaternion.from_iterable`, `sm.sin(t * half_theta).safe_division`, `sm.sin`, `sm.sin((1.0 - t) * half_theta).safe_division`, `abs`, `sm.sqrt`, `sm.acos`, `max` (+3 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2289 (TestQuaternion.test_slerp)`

### Class `AxisAngle`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2338-L2496`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2338-L2496) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 25 prod, 48 test

A rotation by an angle around a unit axis.

#### `AxisAngle.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2343-L2358`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2343-L2358) (16 LOC)

```python
def __init__(self, axis: Vector3 | None=None, angle: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None)
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `axis`: `Vector3 | None` = `None` — The unit axis to rotate around. Defaults to the z-axis.
- `angle`: `sm.ScalarData` = `0` — The angle to rotate by, in radians.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The frame the axis is expressed in.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `sm.to_sx`, `Vector3.Z`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AxisAngle._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2360-L2364`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2360-L2364) (5 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `AxisAngle._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2367-L2375`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2367-L2375) (9 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls`, `Vector3`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `AxisAngle._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2377-L2381`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2377-L2381) (5 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.axis.to_np()[:3].tolist`, `self.axis.to_np`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `AxisAngle.from_quaternion`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2384-L2407`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2384-L2407) (24 LOC)

```python
@classmethod
def from_quaternion(cls, quaternion: Quaternion) -> AxisAngle
```

**Explanation:** The identity rotation has no axis of its own and is read as a rotation by zero
around the z-axis.

**Parameters:**
- `quaternion`: `Quaternion` — The rotation to describe, normalized in place.

**Returns:** `AxisAngle` — The rotation the quaternion describes, with an angle in [0, 2 pi].

**Implementation Details:**
- Key calls: `cls`, `Vector3`, `sm.if_eq_zero`, `sm.Scalar`, `sm.acos`, `sm.limit`, `sm.sqrt`, `quaternion.normalize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2254 (Quaternion.axis_angle)`

#### `AxisAngle.from_rotation_matrix`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2410-L2466`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2410-L2466) (57 LOC)

```python
@classmethod
def from_rotation_matrix(cls, rotation_matrix: RotationMatrix) -> AxisAngle
```

**Explanation:** Classmethod converting a `RotationMatrix` into an `AxisAngle` with angle in `[0, pi]` using a singularity-free symbolic branch formulation. Computes `cosine = (trace(R) - 1) / 2` with derivative-safe guards at `cosine >= 1` (angle `0`) and `cosine <= -1` (angle `pi`); for turns within 90 degrees (`cosine > 0`), extracts the axis from the skew-symmetric part `(R[2,1]-R[1,2], R[0,2]-R[2,0], R[1,0]-R[0,1])` (defaulting to `Vector3.Z()` at zero turn), and for turns beyond 90 degrees (including the `pi` half-turn singularity where the skew part vanishes), extracts the largest-diagonal column of `(R + R^T)/2 - cosine * I` and aligns its sign with the skew axis. Preserves `rotation_matrix.reference_frame`.

**Contract (Docstring):** The identity rotation has no axis of its own and is read as a rotation by zero
around the z-axis.

**Parameters:**
- `rotation_matrix`: `RotationMatrix` — The rotation to describe.

**Returns:** `AxisAngle` — The rotation the matrix describes, with an angle in [0, pi].

**Implementation Details:**
- Key calls: `cls`, `sm.if_greater_zero`, `sm.if_less`, `largest_column.norm`, `sm.if_greater`, `sm.max`, `Vector3`, `range`, `sm.Matrix.eye`, `sm.if_eq_zero` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:908 (RotationMatrix.axis_angle)`

#### `AxisAngle.axis`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2469-L2475`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2469-L2475) (7 LOC)

```python
@property
def axis(self) -> Vector3
```

**Explanation:** Property extracting the unit rotation axis (`self[0..2]`) as a `Vector3` expressed in `self.reference_frame`.

**Returns:** `Vector3` — The unit axis this rotation turns around.

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 6, tests: 15)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:211 (AxisAngleMapping.from_domain_object)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2123 (Quaternion.from_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2379 (AxisAngle._constant_to_json)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:29 (axis_and_angle_of)`, `test/krrood_spatial_math_test/test_axis_angle.py:67 (test_axis_angle_keeps_the_reference_frame_of_the_rotation)`, `test/krrood_spatial_math_test/test_spatial_types.py:127 (TestRotationMatrix.test_axis_angle_is_the_rotation_the_matrix_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:140 (TestRotationMatrix.test_axis_angle_of_more_than_half_a_turn_is_the_shorter_way_round)`, `test/krrood_spatial_math_test/test_spatial_types.py:163 (TestRotationMatrix.test_axis_angle_of_the_identity_turns_by_zero_around_z)` (+10 more)

#### `AxisAngle.angle`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2478-L2482`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2478-L2482) (5 LOC)

```python
@property
def angle(self) -> sm.Scalar
```

**Explanation:** Property returning the rotation angle (`self[3]`) in radians as an `sm.Scalar`.

**Returns:** `sm.Scalar` — The angle this rotation turns by, in radians.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 4, tests: 31)
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:624 (ROSCameraInterface.warn_if_world_disagrees_with_tf)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:212 (AxisAngleMapping.from_domain_object)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:915 (RotationMatrix.angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2124 (Quaternion.from_axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2380 (AxisAngle._constant_to_json)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:29 (axis_and_angle_of)`, `test/krrood_spatial_math_test/test_axis_angle.py:58 (test_axis_angle_of_the_identity_rotation_has_angle_zero)`, `test/krrood_spatial_math_test/test_spatial_types.py:126 (TestRotationMatrix.test_axis_angle_is_the_rotation_the_matrix_was_built_from)`, `test/krrood_spatial_math_test/test_spatial_types.py:139 (TestRotationMatrix.test_axis_angle_of_more_than_half_a_turn_is_the_shorter_way_round)`, `test/krrood_spatial_math_test/test_spatial_types.py:153 (TestRotationMatrix.test_axis_angle_of_half_a_turn_describes_the_matrix)` (+26 more)

#### `AxisAngle.quaternion`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2485-L2489`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2485-L2489) (5 LOC)

```python
@property
def quaternion(self) -> Quaternion
```

**Explanation:** Property converting this `AxisAngle` into a unit `Quaternion` in `self.reference_frame` via `Quaternion.from_axis_angle(self)`.

**Returns:** `Quaternion` — The rotation this axis angle describes.

**Implementation Details:**
- Key calls: `Quaternion.from_axis_angle`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:410 (PoseMapping.to_domain_object)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:82 (test_axis_angle_converts_into_the_rotation_it_describes)`, `test/krrood_spatial_math_test/test_spatial_types.py:1593 (TestTransformationMatrix.test_transforming_a_quaternion_composes_the_rotations)`

#### `AxisAngle.rotation_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2492-L2496`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2492-L2496) (5 LOC)

```python
@property
def rotation_matrix(self) -> RotationMatrix
```

**Explanation:** Property converting this `AxisAngle` into a 4x4 `RotationMatrix` in `self.reference_frame` via `RotationMatrix.from_axis_angle(self)`.

**Returns:** `RotationMatrix` — The rotation this axis angle describes.

**Implementation Details:**
- Key calls: `RotationMatrix.from_axis_angle`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:354 (RotationMatrixMapping.to_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:385 (HomogeneousTransformationMatrixMapping.to_domain_object)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:78 (test_axis_angle_converts_into_the_rotation_it_describes)`, `test/krrood_spatial_math_test/test_axis_angle.py:88 (test_axis_angle_without_arguments_is_the_identity_rotation)`, `test/krrood_spatial_math_test/test_spatial_types.py:154 (TestRotationMatrix.test_axis_angle_of_half_a_turn_describes_the_matrix)`

### Class `VectorPair`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2500-L2599`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2500-L2599) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass(eq=False, init=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 3 test

Six numbers made of two vectors given along the axes of the same reference frame:
a rotational part in the upper three entries and a translational part in the lower
three, such as the angular and the linear velocity of a `Twist`.

#### `VectorPair.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2507-L2536`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2507-L2536) (30 LOC)

```python
def __init__(self, *, rotational_part: Vector3 | None, translational_part: Vector3 | None, reference_frame: CartesianFrame3D | None) -> None
```

**Explanation:** Initializes the abstract 6x1 symbolic spatial pair (`Displacement`, `Twist`, `ScrewAxis`) storing `rotational_part` in entries `0..2` and `translational_part` in entries `3..5` along `reference_frame`'s axes. Defaults `None` components to zero `Vector3()`, converts the 6 components to a CasADi `SX` vector via `sm.to_sx`, assigns `reference_frame`, and validates shape `(6, 1)` via `super().__post_init__()`.

**Parameters:**
- `rotational_part`: `Vector3 | None` — How the body turns, in the upper three entries; zero if None.
- `translational_part`: `Vector3 | None` — How a point of the body moves, in the lower three entries; zero if None.
- `reference_frame`: `CartesianFrame3D | None` — The frame along whose axes both vectors are given.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `sm.to_sx`, `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.Displacement.__init__`, `krrood_spatial_math.spatial_types.Twist.__init__`, `krrood_spatial_math.spatial_types.ScrewAxis.__init__`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2625 (Displacement.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2813 (Twist.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2875 (ScrewAxis.__init__)`

#### `VectorPair._rotational_part_name`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2540-L2544`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2540-L2544) (5 LOC)

```python
@classproperty
@abstractmethod
def _rotational_part_name(cls) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The name of the rotational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.Displacement._rotational_part_name`, `krrood_spatial_math.spatial_types.Twist._rotational_part_name`, `krrood_spatial_math.spatial_types.ScrewAxis._rotational_part_name`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2567 (VectorPair._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2577 (VectorPair._constant_to_json)`

#### `VectorPair._translational_part_name`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2548-L2552`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2548-L2552) (5 LOC)

```python
@classproperty
@abstractmethod
def _translational_part_name(cls) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The name of the translational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.Displacement._translational_part_name`, `krrood_spatial_math.spatial_types.Twist._translational_part_name`, `krrood_spatial_math.spatial_types.ScrewAxis._translational_part_name`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2569 (VectorPair._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2568 (VectorPair._from_constant_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2578 (VectorPair._constant_to_json)`

#### `VectorPair._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2554-L2558`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2554-L2558) (5 LOC)

```python
def _verify_type(self) -> None
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `VectorPair._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2561-L2573`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2561-L2573) (13 LOC)

```python
@classmethod
def _from_constant_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs`: `Any` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls`, `Vector3`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `VectorPair._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2575-L2581`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2575-L2581) (7 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self._rotational_part.to_np()[:3].tolist`, `self._rotational_part.to_np`, `self._translational_part.to_np()[:3].tolist`, `self._translational_part.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `VectorPair._rotational_part`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2584-L2590`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2584-L2590) (7 LOC)

```python
@property
def _rotational_part(self) -> Vector3
```

**Explanation:** Read-only property returning `Vector3(x=self[0], y=self[1], z=self[2], reference_frame=self.reference_frame)`.

**Returns:** `Vector3` — How the body turns, in the upper three entries.

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2577 (VectorPair._constant_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2645 (Displacement.rotation_vector)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2691 (RigidMotionRate._integrate)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2711 (RigidMotionRate.turns_body)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2833 (Twist.angular_velocity)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2895 (ScrewAxis.rotation_per_unit_position)`

#### `VectorPair._translational_part`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2593-L2599`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2593-L2599) (7 LOC)

```python
@property
def _translational_part(self) -> Vector3
```

**Explanation:** Read-only property returning `Vector3(x=self[3], y=self[4], z=self[5], reference_frame=self.reference_frame)`.

**Returns:** `Vector3` — How a point of the body moves, in the lower three entries.

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2578 (VectorPair._constant_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2653 (Displacement.translation)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2692 (RigidMotionRate._integrate)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2841 (Twist.linear_velocity)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2903 (ScrewAxis.translation_per_unit_position)`

### Class `Displacement`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2603-L2653`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2603-L2653) | **Bases:** `VectorPair` | **Decorators:** `@dataclass(eq=False, init=False, repr=False, kw_only=True)` | **Class references:** 14 prod, 18 test

A rigid-body displacement: the transformation that rotates a body by
`rotation_vector` about its origin and moves that origin by
`translation`, both along the axes of the reference frame. Unlike a
`Twist`, it is not a velocity.

#### `Displacement.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2611-L2629`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2611-L2629) (19 LOC)

```python
def __init__(self, *, rotation_vector: Vector3 | None=None, translation: Vector3 | None=None, reference_frame: CartesianFrame3D | None=None) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `rotation_vector`: `Vector3 | None` = `None` — The axis the body turned around, scaled by the angle it turned by in radians. Defaults to no rotation.
- `translation`: `Vector3 | None` = `None` — Where the body's origin ended up, relative to where it started, in meters. Defaults to no translation.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The frame along whose axes the body moved.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair.__init__`

#### `Displacement._rotational_part_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2632-L2633`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2632-L2633) (2 LOC)

```python
@classproperty
def _rotational_part_name(cls) -> str
```

**Explanation:** Class-level property returning `'rotation_vector'`.

**Returns:** `str` — The name of the rotational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair._rotational_part_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair._rotational_part_name`
- Test references: `test/krrood_spatial_math_test/test_vector_pair.py:32 (test_a_vector_pair_stores_its_vectors_under_their_names)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:145 (test_a_vector_pair_survives_being_stored)`

#### `Displacement._translational_part_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2636-L2637`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2636-L2637) (2 LOC)

```python
@classproperty
def _translational_part_name(cls) -> str
```

**Explanation:** Class-level property returning `'translation'`.

**Returns:** `str` — The name of the translational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair._translational_part_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair._translational_part_name`
- Test references: `test/krrood_spatial_math_test/test_vector_pair.py:33 (test_a_vector_pair_stores_its_vectors_under_their_names)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:146 (test_a_vector_pair_survives_being_stored)`

#### `Displacement.rotation_vector`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2640-L2645`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2640-L2645) (6 LOC)

```python
@property
def rotation_vector(self) -> Vector3
```

**Explanation:** Property returning the upper three entries of this 6x1 `Displacement` as a `Vector3` representing the rotation axis scaled by the turned angle in radians, expressed in `self.reference_frame`. Read by `semantic_digital_twin` ORM mappings (`DisplacementMapping.from_domain_object`).

**Returns:** `Vector3` — The axis the body turned around, scaled by the angle it turned by in radians.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 8)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:236 (DisplacementMapping.from_domain_object)`
- Test references: `test/krrood_spatial_math_test/test_displacement.py:37 (test_a_displacement_without_parts_neither_moves_nor_turns)`, `test/krrood_spatial_math_test/test_displacement.py:51 (test_a_displacement_returns_the_parts_it_was_given)`, `test/krrood_spatial_math_test/test_displacement.py:90 (test_the_parts_of_a_displacement_are_expressed_in_its_frame)`, `test/krrood_spatial_math_test/test_screw_axis.py:475 (test_a_screw_axis_through_the_origin_turns_the_body_in_place)`, `test/krrood_spatial_math_test/test_screw_axis.py:489 (test_a_screw_axis_that_does_not_turn_slides_the_body)` (+3 more)

#### `Displacement.translation`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2648-L2653`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2648-L2653) (6 LOC)

```python
@property
def translation(self) -> Vector3
```

**Explanation:** Property returning the lower three entries of this 6x1 `Displacement` as a `Vector3` giving the net translation of the body's origin in metres along `self.reference_frame`'s axes. Read by `semantic_digital_twin` ORM mappings and motion integration tests.

**Returns:** `Vector3` — Where the body's origin ended up, relative to where it started, in meters.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 15, tests: 76)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:235 (DisplacementMapping.from_domain_object)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:66 (PoseOffset.goal_pose)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:330 (plot_runs)`, `test/krrood_spatial_math_test/test_displacement.py:35 (test_a_displacement_without_parts_neither_moves_nor_turns)`, `test/krrood_spatial_math_test/test_displacement.py:49 (test_a_displacement_returns_the_parts_it_was_given)`, `test/krrood_spatial_math_test/test_displacement.py:89 (test_the_parts_of_a_displacement_are_expressed_in_its_frame)` (+71 more)

### Class `RigidMotionRate`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2657-L2786`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2657-L2786) | **Bases:** `VectorPair`, `ABC` | **Decorators:** `@dataclass(eq=False, init=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 2 test

How a rigid body moves per unit of a parameter: how it turns, in the rotational
part, and how the point of the body at the origin of the reference frame moves, in
the translational part, both along that frame's axes.

#### `RigidMotionRate._series_rotation_angle`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2665-L2678`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2665-L2678) (14 LOC)

```python
@classproperty
def _series_rotation_angle(cls) -> float
```

**Explanation:** The rotation angle below which the left Jacobian's coefficients take three terms
of their series: omitting the fourth costs what the closed forms' round-off does
:cite:p:`todesco2023highly` (section 8):

.. math::

    \frac{2 \varphi^6}{8!} = \frac{2 \varepsilon}{\varphi^2}
    \quad\Rightarrow\quad
    \varphi = (8!\,\varepsilon)^{1/8} \approx 0.042\ \text{rad},
    \qquad \varepsilon\text{: machine epsilon}

**Returns:** `float` — Returns `(math.factorial(8) * sys.float_info.epsilon) ** (1 / 8)`.

**Implementation Details:**
- Key calls: `math.factorial`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2759 (RigidMotionRate._first_order_coefficient)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2785 (RigidMotionRate._second_order_coefficient)`

#### `RigidMotionRate._integrate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2680-L2699`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2680-L2699) (20 LOC)

```python
def _integrate(self, *, parameter_change: sm.ScalarData) -> Displacement
```

**Explanation:** Computes the SE(3) exponential map of this constant `RigidMotionRate` over `parameter_change`: multiplies `_rotational_part` and `_translational_part` by `parameter_change`, transforms translation through `_apply_left_jacobian`, and returns a `Displacement` in `self.reference_frame` whose values and symbolic derivatives remain finite at zero rotation.

**Contract (Docstring):** The exponential of this rate times `parameter_change`
:cite:p:`sola2018micro` (equation (172)): the body turns by the
rotational part times the change, and its origin moves by
`_apply_left_jacobian` of the translational part times the change.

**Parameters:**
- `parameter_change`: `sm.ScalarData` — How much the parameter of the rate changed.

**Returns:** `Displacement` — The displacement of the body over that change, at this constant rate, finite, also in its derivatives, where the body does not turn.

**Implementation Details:**
- Key calls: `Displacement`, `self._apply_left_jacobian`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2849 (Twist.to_displacement)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3026 (ScrewAxis.to_displacement)`

#### `RigidMotionRate.turns_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2701-L2711`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2701-L2711) (11 LOC)

```python
def turns_body(self, *, tolerance: float=0.0) -> bool
```

**Explanation:** Tests whether this constant motion rate (`Twist` or `ScrewAxis`) has a non-zero rotational component exceeding `tolerance` (`np.linalg.norm(self._rotational_part[:3]) > tolerance`). Raises `HasFreeVariablesError` if the rate contains symbolic free variables. Used by `semantic_digital_twin`'s `ScrewAxisConnection._rotates_child` to classify prismatic versus revolute/helical joints.

**Parameters:**
- `tolerance`: `float` = `0.0` — The length of the rotational part up to which the body counts as not turning, to absorb rounding errors.

**Returns:** `bool` — Whether the body turns: whether the rotational part is longer than `tolerance`.

**Implementation Details:**
- Key calls: `bool`, `np.linalg.norm`, `self.is_constant`, `HasFreeVariablesError`, `self.free_variables`
- Raises: `HasFreeVariablesError` (if the rate has free variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:497 (ScrewAxisConnection._rotates_child)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:341 (test_a_screw_axis_and_its_twist_turn_the_body_if_the_rotation_exceeds_the_tolerance)`, `test/krrood_spatial_math_test/test_screw_axis.py:355 (test_checking_whether_a_symbolic_screw_axis_turns_the_body_raises)`

#### `RigidMotionRate._apply_left_jacobian`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2714-L2734`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2714-L2734) (21 LOC)

```python
@classmethod
def _apply_left_jacobian(cls, *, rotation: Vector3, translation: Vector3) -> Vector3
```

**Explanation:** Applies the SO(3) left Jacobian `J(r) t = t + A(||r||)(r x t) + B(||r||)(r x (r x t))` to unrotated translation `t` given rotation vector `r`, using `_first_order_coefficient` (`A`) and `_second_order_coefficient` (`B`) so combined translation-and-rotation arcs are exact both numerically and symbolically.

**Parameters:**
- `rotation`: `Vector3` — The rotation vector :math:`r` the body turns by.
- `translation`: `Vector3` — The vector :math:`t` the origin of the body would move by without turning.

**Returns:** `Vector3` — Where the origin of the body ends up when it turns while it moves: :math:`t + a\,(r \times t) + b\,(r \times (r \times t))`, with :math:`a` from `_first_order_coefficient` and :math:`b` from `_second_order_coefficient`. This is the left Jacobian of :math:`r` applied to :math:`t` :cite:p:`eade2017lie` (section 3.2, equation (83)).

**Implementation Details:**
- Key calls: `cls._first_order_coefficient`, `cls._second_order_coefficient`, `rotation.cross`, `rotation.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2695 (RigidMotionRate._integrate)`

#### `RigidMotionRate._first_order_coefficient`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2737-L2760`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2737-L2760) (24 LOC)

```python
@classmethod
def _first_order_coefficient(cls, *, angle_squared: sm.Scalar) -> sm.Scalar
```

**Explanation:** Computes the left-Jacobian coefficient `A(phi) = (1 - cos(phi)) / phi^2` symbolically from `angle_squared = phi^2`, switching via `sm.if_less` below `_series_rotation_angle**2` (`phi ≈ 0.042 rad`) to the 3-term Taylor series `1/2! - phi^2/4! + phi^4/6!` to prevent `0/0` singularities and catastrophic cancellation.

**Contract (Docstring):** The coefficient :math:`a` of :math:`r \times t` in the left Jacobian: above
`_series_rotation_angle` the closed form, below it the first three terms
of its series :cite:p:`eade2017lie` (section 3.2, equations (76) and (75)):

.. math::

    a = \frac{1 - \cos\varphi}{\varphi^2}
    \approx \frac{1}{2!} - \frac{\varphi^2}{4!} + \frac{\varphi^4}{6!}

**Parameters:**
- `angle_squared`: `sm.Scalar` — :math:`\varphi^2`, the square of the angle the body turns by.

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `sm.if_less`, `sm.cos`, `math.factorial`, `sm.sqrt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2732 (RigidMotionRate._apply_left_jacobian)`

#### `RigidMotionRate._second_order_coefficient`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2763-L2786`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2763-L2786) (24 LOC)

```python
@classmethod
def _second_order_coefficient(cls, *, angle_squared: sm.Scalar) -> sm.Scalar
```

**Explanation:** Computes the left-Jacobian coefficient `B(phi) = (phi - sin(phi)) / phi^3` symbolically from `angle_squared = phi^2`, switching via `sm.if_less` below `_series_rotation_angle**2` (`phi ≈ 0.042 rad`) to the 3-term Taylor series `1/3! - phi^2/5! + phi^4/7!` so both value and CasADi derivatives remain accurate near zero rotation.

**Contract (Docstring):** The coefficient :math:`b` of :math:`r \times (r \times t)` in the left Jacobian:
above `_series_rotation_angle` the closed form, below it the first three
terms of its series :cite:p:`eade2017lie` (section 3.2, equations (76) and (75)):

.. math::

    b = \frac{\varphi - \sin\varphi}{\varphi^3}
    \approx \frac{1}{3!} - \frac{\varphi^2}{5!} + \frac{\varphi^4}{7!}

**Parameters:**
- `angle_squared`: `sm.Scalar` — :math:`\varphi^2`, the square of the angle the body turns by.

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `sm.if_less`, `sm.sin`, `math.factorial`, `sm.sqrt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2733 (RigidMotionRate._apply_left_jacobian)`

### Class `Twist`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2790-L2849`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2790-L2849) | **Bases:** `RigidMotionRate` | **Decorators:** `@dataclass(eq=False, init=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 15 test

A twist `(ω, v)`: how fast a rigid body turns, and how fast the point of the body
at the origin of the reference frame moves, both along that frame's axes and per
unit of the parameter they are taken with respect to, usually time. Unlike a
`Displacement`, it is a velocity :cite:p:`lynch2017modern` (section 3.3.2).

#### `Twist.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2798-L2817`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2798-L2817) (20 LOC)

```python
def __init__(self, *, angular_velocity: Vector3 | None=None, linear_velocity: Vector3 | None=None, reference_frame: CartesianFrame3D | None=None) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `angular_velocity`: `Vector3 | None` = `None` — The axis the body turns around, scaled by how fast it turns, in radians per unit of the parameter. Defaults to no turning.
- `linear_velocity`: `Vector3 | None` = `None` — How fast the point of the body at the origin of the reference frame moves, in meters per unit of the parameter. Defaults to standing still.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The frame along whose axes both velocities are given.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair.__init__`

#### `Twist._rotational_part_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2820-L2821`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2820-L2821) (2 LOC)

```python
@classproperty
def _rotational_part_name(cls) -> str
```

**Explanation:** Class-level property returning `'angular_velocity'`.

**Returns:** `str` — The name of the rotational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair._rotational_part_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair._rotational_part_name`
- Test references: `test/krrood_spatial_math_test/test_vector_pair.py:32 (test_a_vector_pair_stores_its_vectors_under_their_names)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:145 (test_a_vector_pair_survives_being_stored)`

#### `Twist._translational_part_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2824-L2825`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2824-L2825) (2 LOC)

```python
@classproperty
def _translational_part_name(cls) -> str
```

**Explanation:** Class-level property returning `'linear_velocity'`.

**Returns:** `str` — The name of the translational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair._translational_part_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair._translational_part_name`
- Test references: `test/krrood_spatial_math_test/test_vector_pair.py:33 (test_a_vector_pair_stores_its_vectors_under_their_names)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:146 (test_a_vector_pair_survives_being_stored)`

#### `Twist.angular_velocity`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2828-L2833`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2828-L2833) (6 LOC)

```python
@property
def angular_velocity(self) -> Vector3
```

**Explanation:** Property returning the rotational part (`omega`) of this `Twist` as a `Vector3` in radians per unit time (or parameter) expressed in `self.reference_frame`. Used by `semantic_digital_twin`'s `TwistMapping.from_domain_object`.

**Returns:** `Vector3` — The axis the body turns around, scaled by how fast it turns, in radians per unit of the parameter.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 5)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:276 (TwistMapping.from_domain_object)`
- Test references: `test/krrood_spatial_math_test/test_twist.py:38 (test_a_twist_without_parts_stands_still)`, `test/krrood_spatial_math_test/test_twist.py:50 (test_a_twist_returns_the_velocities_it_was_given)`, `test/krrood_spatial_math_test/test_twist.py:74 (test_the_velocities_of_a_twist_are_expressed_in_its_frame)`, `test/krrood_spatial_math_test/test_twist.py:122 (test_the_displacement_of_a_twist_agrees_with_the_matrix_exponential)`, `test/krrood_spatial_math_test/test_twist.py:135 (test_the_displacement_of_a_twist_agrees_with_the_matrix_exponential)`

#### `Twist.linear_velocity`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2836-L2841`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2836-L2841) (6 LOC)

```python
@property
def linear_velocity(self) -> Vector3
```

**Explanation:** Property returning the translational part (`v`) of this `Twist`—the velocity of the body point momentarily at `self.reference_frame`'s origin—as a `Vector3` in metres per unit time. Used by `semantic_digital_twin`'s `TwistMapping.from_domain_object`.

**Returns:** `Vector3` — How fast the point of the body at the origin of the reference frame moves, in meters per unit of the parameter.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 4)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:277 (TwistMapping.from_domain_object)`
- Test references: `test/krrood_spatial_math_test/test_twist.py:39 (test_a_twist_without_parts_stands_still)`, `test/krrood_spatial_math_test/test_twist.py:51 (test_a_twist_returns_the_velocities_it_was_given)`, `test/krrood_spatial_math_test/test_twist.py:75 (test_the_velocities_of_a_twist_are_expressed_in_its_frame)`, `test/krrood_spatial_math_test/test_twist.py:123 (test_the_displacement_of_a_twist_agrees_with_the_matrix_exponential)`

#### `Twist.to_displacement`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2843-L2849`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2843-L2849) (7 LOC)

```python
def to_displacement(self, *, duration: sm.ScalarData) -> Displacement
```

**Explanation:** Integrates this constant `Twist` over `duration` by delegating to `self._integrate(parameter_change=duration)`, yielding the resulting `Displacement` via the symbolic SE(3) exponential map.

**Parameters:**
- `duration`: `sm.ScalarData` — How long the body moved at this constant twist, in units of the parameter the twist is taken with respect to.

**Returns:** `Displacement` — The displacement of the body after moving that long at this twist.

**Implementation Details:**
- Key calls: `self._integrate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_spatial_math_test/test_twist.py:128 (test_the_displacement_of_a_twist_agrees_with_the_matrix_exponential)`

### Class `ScrewAxis`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2853-L3026`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2853-L3026) | **Bases:** `RigidMotionRate` | **Decorators:** `@dataclass(eq=False, init=False, repr=False, kw_only=True)` | **Class references:** 25 prod, 46 test

How a rigid body's pose changes per unit of a position that moves it along a screw
axis: the axis's line, the pitch along it and the unit of the position. Unlike a
`Twist`, it is not a velocity: it holds whatever the speed of the position.

#### `ScrewAxis.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2860-L2879`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2860-L2879) (20 LOC)

```python
def __init__(self, *, rotation_per_unit_position: Vector3 | None=None, translation_per_unit_position: Vector3 | None=None, reference_frame: CartesianFrame3D | None=None) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `rotation_per_unit_position`: `Vector3 | None` = `None` — The axis the body turns around, scaled by the angle it turns by per unit of position, in radians. Defaults to no turning.
- `translation_per_unit_position`: `Vector3 | None` = `None` — How far the point of the body at the origin of the reference frame moves per unit of position, in meters. Defaults to no moving.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The frame along whose axes both parts are given.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair.__init__`

#### `ScrewAxis._rotational_part_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2882-L2883`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2882-L2883) (2 LOC)

```python
@classproperty
def _rotational_part_name(cls) -> str
```

**Explanation:** Class-level property returning `'rotation_per_unit_position'`.

**Returns:** `str` — The name of the rotational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair._rotational_part_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair._rotational_part_name`
- Test references: `test/krrood_spatial_math_test/test_vector_pair.py:32 (test_a_vector_pair_stores_its_vectors_under_their_names)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:145 (test_a_vector_pair_survives_being_stored)`

#### `ScrewAxis._translational_part_name`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2886-L2887`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2886-L2887) (2 LOC)

```python
@classproperty
def _translational_part_name(cls) -> str
```

**Explanation:** Class-level property returning `'translation_per_unit_position'`.

**Returns:** `str` — The name of the translational part, which is both its keyword in the constructor and its key in the json.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.VectorPair._translational_part_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood_spatial_math.spatial_types.VectorPair._translational_part_name`
- Test references: `test/krrood_spatial_math_test/test_vector_pair.py:33 (test_a_vector_pair_stores_its_vectors_under_their_names)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:146 (test_a_vector_pair_survives_being_stored)`

#### `ScrewAxis.rotation_per_unit_position`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2890-L2895`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2890-L2895) (6 LOC)

```python
@property
def rotation_per_unit_position(self) -> Vector3
```

**Explanation:** Property returning the rotational component `omega` of this `ScrewAxis` as a `Vector3` (radians turned per unit joint position) in `self.reference_frame`. Used by `semantic_digital_twin`'s `ScrewAxisConnection` and `ScrewAxisMapping`.

**Returns:** `Vector3` — The axis the body turns around, scaled by the angle it turns by per unit of position, in radians.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 6, dynamic: 1, tests: 8)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:323 (ScrewAxisMapping.from_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:354 (ScrewAxisConnection.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:423 (ScrewAxisConnection.move_connection_frame_onto_axis)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2913 (ScrewAxis.unit_direction)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2945 (ScrewAxis.is_normalized)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2966 (ScrewAxis.passes_through_origin)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2979 (ScrewAxis.translation_per_radian)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2999 (ScrewAxis.axis_point_closest_to_origin)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3015 (ScrewAxis.to_twist)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:67 (test_a_screw_axis_without_parts_neither_turns_nor_moves)`, `test/krrood_spatial_math_test/test_screw_axis.py:84 (test_a_screw_axis_returns_the_parts_it_was_given)`, `test/krrood_spatial_math_test/test_screw_axis.py:111 (test_the_parts_of_a_screw_axis_are_expressed_in_its_frame)`, `test/krrood_spatial_math_test/test_screw_axis.py:530 (test_the_displacement_agrees_with_the_matrix_exponential)`, `test/krrood_spatial_math_test/test_screw_axis.py:543 (test_the_displacement_agrees_with_the_matrix_exponential)` (+3 more)

#### `ScrewAxis.translation_per_unit_position`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2898-L2903`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2898-L2903) (6 LOC)

```python
@property
def translation_per_unit_position(self) -> Vector3
```

**Explanation:** Property returning the translational component `v` of this `ScrewAxis` as a `Vector3` (metres moved by the body point at the reference origin per unit joint position) in `self.reference_frame`. Used by `semantic_digital_twin`'s `ScrewAxisConnection` and `ScrewAxisMapping`.

**Returns:** `Vector3` — How far the point of the body at the origin of the reference frame moves per unit of position, in meters.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 6, dynamic: 1, tests: 7)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:324 (ScrewAxisMapping.from_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:355 (ScrewAxisConnection.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:389 (ScrewAxisConnection.position_for_translation)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2914 (ScrewAxis.unit_direction)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2949 (ScrewAxis.is_normalized)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2967 (ScrewAxis.passes_through_origin)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2983 (ScrewAxis.translation_per_radian)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3001 (ScrewAxis.axis_point_closest_to_origin)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3016 (ScrewAxis.to_twist)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:70 (test_a_screw_axis_without_parts_neither_turns_nor_moves)`, `test/krrood_spatial_math_test/test_screw_axis.py:87 (test_a_screw_axis_returns_the_parts_it_was_given)`, `test/krrood_spatial_math_test/test_screw_axis.py:112 (test_the_parts_of_a_screw_axis_are_expressed_in_its_frame)`, `test/krrood_spatial_math_test/test_screw_axis.py:531 (test_the_displacement_agrees_with_the_matrix_exponential)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:396 (test_screw_connection_json_serialization_with_world)` (+2 more)

#### `ScrewAxis.unit_direction`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2906-L2922`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2906-L2922) (17 LOC)

```python
@property
def unit_direction(self) -> Vector3
```

**Explanation:** Property computing the symbolic unit `Vector3` along the screw axis in `self.reference_frame`: normalizes `rotation_per_unit_position` via `safe_division` when `||omega|| > 0`, and falls back to normalizing `translation_per_unit_position` for pure prismatic axes (yielding the zero vector for a zero screw axis). Used in `semantic_digital_twin` (`ConnectionScrewAxisConverter._convert`, `HasMovableJoint.mount_on_movable_joint`).

**Returns:** `Vector3` — The unit vector along the axis: that of the rotation, or of the translation for an axis that does not turn the body :cite:p:`lynch2017modern` (section 3.3.2.2). The zero vector for a zero screw axis.

**Implementation Details:**
- Key calls: `sm.if_greater_zero`, `rotation.safe_division`, `translation.safe_division`, `translation.norm`, `rotation.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:800 (ConnectionScrewAxisConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:680 (HasMovableJoint.mount_on_movable_joint)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:390 (ScrewAxisConnection.position_for_translation)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:113 (test_the_parts_of_a_screw_axis_are_expressed_in_its_frame)`, `test/krrood_spatial_math_test/test_screw_axis.py:150 (test_the_direction_of_a_turning_screw_axis_is_that_of_its_rotation)`, `test/krrood_spatial_math_test/test_screw_axis.py:159 (test_the_direction_of_a_sliding_screw_axis_is_that_of_its_translation)`, `test/krrood_spatial_math_test/test_screw_axis.py:166 (test_the_direction_of_a_zero_screw_axis_is_the_zero_vector)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:1145 (test_position_for_translation_advances_the_child_by_that_distance)` (+1 more)

#### `ScrewAxis.normalization_tolerance`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2925-L2931`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2925-L2931) (7 LOC)

```python
@classproperty
def normalization_tolerance(cls) -> float
```

**Explanation:** Classproperty returning the numeric tolerance `1e-9` used to verify whether a `ScrewAxis` is unit-normalized (`||omega|| ≈ 1` or `||omega|| ≈ 0` with `||v|| ≈ 1`) and to distinguish negligible rotation from pure translation. Referenced by `is_normalized` and `semantic_digital_twin`'s `ScrewAxisConnection.smallest_rotation_per_unit_position`.

**Contract (Docstring):** How far the length of the rotation, or of the translation of an axis that does
not turn the body, may lie from its normalized value, to absorb rounding errors.
The same tolerance tells a unit rotation and no rotation apart.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:455 (ScrewAxisConnection.smallest_rotation_per_unit_position)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2944 (ScrewAxis.is_normalized)`

#### `ScrewAxis.is_normalized`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2934-L2954`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2934-L2954) (21 LOC)

```python
@property
def is_normalized(self) -> bool
```

**Explanation:** Property checking whether a constant `ScrewAxis` satisfies Lynch & Park's normalized screw-axis condition within `normalization_tolerance` (`1e-9`): either `| ||omega|| - 1 | <= tol` (revolute/helical) or `||omega|| <= tol` and `| ||v|| - 1 | <= tol` (prismatic). Raises `HasFreeVariablesError` if symbolic variables are present. Validated in `semantic_digital_twin`'s `ScrewAxisConnection.__post_init__`.

**Returns:** `bool` — Whether the screw axis is normalized as :cite:t:`lynch2017modern` define it (definition 3.24): the body turns by one radian per unit of position, or, if it does not turn, moves by one meter, each up to `normalization_tolerance`.

**Implementation Details:**
- Key calls: `bool`, `abs`, `np.linalg.norm`, `self.is_constant`, `HasFreeVariablesError`, `self.free_variables`
- Raises: `HasFreeVariablesError` (if the screw axis has free variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:254 (ScrewAxisConnection.__post_init__)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:205 (test_a_screw_axis_with_a_unit_rotation_or_only_a_unit_translation_is_normalized)`, `test/krrood_spatial_math_test/test_screw_axis.py:241 (test_a_screw_axis_without_a_unit_rotation_or_only_a_unit_translation_is_not_normalized)`, `test/krrood_spatial_math_test/test_screw_axis.py:303 (test_checking_whether_a_symbolic_screw_axis_is_normalized_raises)`

#### `ScrewAxis.passes_through_origin`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2957-L2968`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2957-L2968) (12 LOC)

```python
@property
def passes_through_origin(self) -> bool
```

**Explanation:** Property testing whether a constant `ScrewAxis` line passes through the origin of `self.reference_frame` by checking `np.allclose(np.cross(omega, v), 0)` (which holds iff `v` is parallel to `omega`, or `omega = 0` for a pure translation). Raises `HasFreeVariablesError` on symbolic inputs. Used in `semantic_digital_twin`'s `ScrewAxisConnection.move_connection_frame_onto_axis`.

**Returns:** `bool` — Whether the axis passes through the origin of the reference frame, so that the translation is parallel to the rotation. A screw axis that does not turn the body has no line and passes through every point.

**Implementation Details:**
- Key calls: `bool`, `np.allclose`, `np.cross`, `self.is_constant`, `HasFreeVariablesError`, `self.free_variables`
- Raises: `HasFreeVariablesError` (if the screw axis has free variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:419 (ScrewAxisConnection.move_connection_frame_onto_axis)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:275 (test_a_screw_axis_passes_through_the_origin_if_its_translation_is_parallel_to_its_rotation)`, `test/krrood_spatial_math_test/test_screw_axis.py:289 (test_checking_whether_a_symbolic_screw_axis_passes_through_the_origin_raises)`

#### `ScrewAxis.translation_per_radian`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2971-L2986`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2971-L2986) (16 LOC)

```python
@property
def translation_per_radian(self) -> sm.Scalar
```

**Explanation:** Property computing the symbolic helical pitch `h = (omega . v) / ||omega||^2` (metres advanced along the axis per radian of rotation, per Murray-Li-Sastry eq. 2.42). Returns `sm.Scalar(np.inf)` via `sm.if_greater_zero(||omega||^2, ...)` when the body does not turn (`||omega|| == 0`). Used in `semantic_digital_twin`'s `ScrewAxisConnection`.

**Returns:** `sm.Scalar` — How far the body advances along the axis per radian it turns, in meters: the pitch :math:`h = \omega^\top v / \lVert\omega\rVert^2`, with :math:`\omega` the rotation and :math:`v` the translation per unit of position :cite:p:`murray1994mathematical` (equation (2.42)). Infinite, as there, if the body does not turn.

**Implementation Details:**
- Key calls: `sm.if_greater_zero`, `rotation.dot`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:434 (ScrewAxisConnection.move_connection_frame_onto_axis)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:514 (ScrewAxisConnection._advances_child)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:394 (test_the_translation_per_radian_is_the_part_of_the_translation_along_the_rotation)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:1048 (test_moving_the_connection_frame_onto_the_axis_keeps_the_motion)`

#### `ScrewAxis.axis_point_closest_to_origin`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L2989-L3006`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L2989-L3006) (18 LOC)

```python
@property
def axis_point_closest_to_origin(self) -> Point3
```

**Explanation:** Property computing the point `q = (omega x v) / ||omega||^2` on the screw axis closest to `self.reference_frame`'s origin (orthogonal to `omega`, per Murray-Li-Sastry eq. 2.43) as a `Point3` in `self.reference_frame`. Uses `safe_division` so pure-translation axes (`||omega||^2 == 0`) cleanly yield the origin `(0, 0, 0)`. Used by `semantic_digital_twin`'s `ScrewAxisConnection.connection_T_frame_on_axis`.

**Returns:** `Point3` — The point :math:`q = \omega \times v / \lVert\omega\rVert^2` of the axis, with :math:`\omega` the rotation and :math:`v` the translation per unit of position :cite:p:`murray1994mathematical` (equation (2.43)). It is orthogonal to :math:`\omega` and so the axis's point closest to the origin. If the body does not turn, the division by :math:`\lVert\omega\rVert^2 = 0` gives zero, the origin, through which the axis then runs, as there.

**Implementation Details:**
- Key calls: `rotation.cross(self.translation_per_unit_position).safe_division`, `rotation.cross`, `rotation.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:403 (ScrewAxisConnection.connection_T_frame_on_axis)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:423 (test_the_axis_point_closest_to_the_origin_is_where_the_hinge_sits)`, `test/krrood_spatial_math_test/test_screw_axis.py:435 (test_the_axis_point_of_a_screw_axis_that_does_not_turn_is_the_origin)`

#### `ScrewAxis.to_twist`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3008-L3018`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3008-L3018) (11 LOC)

```python
def to_twist(self, *, position_velocity: sm.ScalarData) -> Twist
```

**Explanation:** Scales this `ScrewAxis` by `position_velocity` (`theta_dot`) to construct the instantaneous `Twist(angular_velocity=omega * theta_dot, linear_velocity=v * theta_dot, reference_frame=self.reference_frame)`.

**Parameters:**
- `position_velocity`: `sm.ScalarData` — How fast the position changes, per unit of the parameter the twist is taken with respect to, usually time.

**Returns:** `Twist` — The twist of the body while its position changes that fast.

**Implementation Details:**
- Key calls: `Twist`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:338 (test_a_screw_axis_and_its_twist_turn_the_body_if_the_rotation_exceeds_the_tolerance)`, `test/krrood_spatial_math_test/test_screw_axis.py:454 (test_the_twist_of_a_screw_axis_scales_both_parts_by_the_position_velocity)`

#### `ScrewAxis.to_displacement`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3020-L3026`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3020-L3026) (7 LOC)

```python
def to_displacement(self, *, position: sm.ScalarData) -> Displacement
```

**Explanation:** Integrates this `ScrewAxis` over joint displacement `position` (`theta`) by delegating to `self._integrate(parameter_change=position)`, returning the helical `Displacement` from zero position.

**Parameters:**
- `position`: `sm.ScalarData` — How far the body moved along the screw axis, from zero.

**Returns:** `Displacement` — The displacement of the body after moving that far along this screw axis.

**Implementation Details:**
- Key calls: `self._integrate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:471 (test_a_screw_axis_through_the_origin_turns_the_body_in_place)`, `test/krrood_spatial_math_test/test_screw_axis.py:485 (test_a_screw_axis_that_does_not_turn_slides_the_body)`, `test/krrood_spatial_math_test/test_screw_axis.py:511 (test_a_hinge_off_the_origin_swings_the_body_on_a_circle)`, `test/krrood_spatial_math_test/test_screw_axis.py:536 (test_the_displacement_agrees_with_the_matrix_exponential)`, `test/krrood_spatial_math_test/test_screw_axis.py:565 (test_a_scaled_screw_axis_moves_the_body_as_the_axis_does_over_the_scaled_position)` (+2 more)

### Class `Pose`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3030-L3269`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3030-L3269) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

#### `Pose.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3031-L3060`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3031-L3060) (30 LOC)

```python
def __init__(self, position: Point3 | None=None, orientation: Quaternion | None=None, reference_frame: CartesianFrame3D | None=None)
```

**Explanation:** Initializes a 3D `Pose` backed internally by a 4x4 homogeneous CasADi `SX` matrix built from optional `position: Point3` (default origin) and `orientation: Quaternion` (default identity) via `HomogeneousTransformationMatrix.from_point_rotation_matrix`. Assigns `self.reference_frame` and calls `super().__post_init__()` to verify shape `(4, 4)` and bottom row `[0, 0, 0, 1]`. Widely instantiated across `coraplex`, `semantic_digital_twin`, `giskardpy`, and `robokudo`.

**Contract (Docstring):** Initialize a 3D point with orientation and a reference frame in a kinematic
structure.

**Parameters:**
- `position`: `Point3 | None` = `None` — The 3D position of the point, represented as a Point3 object. If None, a default position is assumed.
- `orientation`: `Quaternion | None` = `None` — The orientation of the point in 3D space represented as a Quaternion. If None, default orientation is assumed.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The reference frame (kinematic structure entity) relative to which this point is defined. This may be None if the point is not tied to any specific reference frame.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._casadi_sx`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Quaternion`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:254 (WorldEntityWithID._from_json)`

#### `Pose._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3062-L3067`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3062-L3067) (6 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Pose._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3070-L3078`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3070-L3078) (9 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls.from_xyz_quaternion`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `Pose._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3080-L3084`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3080-L3084) (5 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.position.to_np().tolist`, `self.position.to_np`, `self.quaternion.to_np().tolist`, `self.quaternion.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `Pose.from_xyz_rpy`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3087-L3114`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3087-L3114) (28 LOC)

```python
@classmethod
def from_xyz_rpy(cls, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, roll: sm.ScalarData=0, pitch: sm.ScalarData=0, yaw: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None) -> Self
```

**Explanation:** The second most cross-package-called callable in `krrood_spatial_math` (45 production sites across `coraplex` demos/actions, `semantic_digital_twin`, `experiments`, and `giskardpy`). Constructs a `Point3(x, y, z)` and a `Quaternion.from_rpy(roll, pitch, yaw)` (fixed-XYZ / intrinsic ZYX) and initializes a `Pose` in `reference_frame`.

**Contract (Docstring):** Creates a Pose object from position (x, y, z) and Euler angles (roll, pitch,
yaw) values. The function also accepts optional reference and child frame
parameters.

**Parameters:**
- `x`: `sm.ScalarData` = `0` — The x-coordinate of the position
- `y`: `sm.ScalarData` = `0` — The y-coordinate of the position
- `z`: `sm.ScalarData` = `0` — The z-coordinate of the position
- `roll`: `sm.ScalarData` = `0` — The rotation around the x-axis
- `pitch`: `sm.ScalarData` = `0` — The rotation around the y-axis
- `yaw`: `sm.ScalarData` = `0` — The rotation around the z-axis
- `reference_frame`: `CartesianFrame3D | None` = `None` — The reference frame for the transformation

**Returns:** `Self` — A Pose object created using the provided position and orientation values

**Implementation Details:**
- Key calls: `cls`, `Quaternion.from_rpy`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (45 sites) (cross-pkg: 45, intra-pkg: 1, dynamic: 0, tests: 209)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:209 (PlaceSettingObject.target_location)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:194 (ScenePlacement.pose)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:263 (MilkTransportDemonstration._milk_pose_on)`, `coraplex/demos/coraplex_real_tracy/demo.py:215 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:206 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:197 (<module>)` (+39 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3341 (Pose2D.pose)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:718 (test_a_place_lets_the_gripper_holding_its_object_touch)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:835 (test_a_place_reattaches_and_retracts_as_its_own_steps)`, `test/coraplex_test/test_bowl_and_cup.py:103 (KitchenWithFilledDrawer.world_T_bowl_goal)`, `test/coraplex_test/test_bowl_and_cup.py:113 (KitchenWithFilledDrawer.world_T_cup_goal)`, `test/coraplex_test/test_bowl_grasping.py:161 (test_transporting_a_bowl_grasps_it_at_its_rim)` (+204 more)

#### `Pose.from_xyz_quaternion`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3117-L3147`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3117-L3147) (31 LOC)

```python
@classmethod
def from_xyz_quaternion(cls, pos_x: sm.ScalarData=0, pos_y: sm.ScalarData=0, pos_z: sm.ScalarData=0, quat_x: sm.ScalarData=0, quat_y: sm.ScalarData=0, quat_z: sm.ScalarData=0, quat_w: sm.ScalarData=1, reference_frame: CartesianFrame3D | None=None) -> Self
```

**Explanation:** Classmethod constructing a `Pose` from position coordinates `(pos_x, pos_y, pos_z)` and quaternion `(quat_x, quat_y, quat_z, quat_w)` (defaulting to identity `(0, 0, 0, 1)`) in optional `reference_frame`. Used by `coraplex` perception/actions (`RoboKudoPerception._to_detection`, `PouringAction`), demos, and `_from_constant_json`.

**Contract (Docstring):** Creates a `Pose` instance from the provided position coordinates and quaternion
values representing rotation. This method constructs a 3D point for the position
and a rotation matrix derived from the quaternion, and initializes the
transformation matrix with these along with optional reference and child frame
entities.

**Parameters:**
- `pos_x`: `sm.ScalarData` = `0` — X coordinate of the position in space.
- `pos_y`: `sm.ScalarData` = `0` — Y coordinate of the position in space.
- `pos_z`: `sm.ScalarData` = `0` — Z coordinate of the position in space.
- `quat_x`: `sm.ScalarData` = `0` — X component of the quaternion representing rotation.
- `quat_y`: `sm.ScalarData` = `0` — Y component of the quaternion representing rotation.
- `quat_z`: `sm.ScalarData` = `0` — Z component of the quaternion representing rotation.
- `quat_w`: `sm.ScalarData` = `1` — W component of the quaternion representing rotation.
- `reference_frame`: `CartesianFrame3D | None` = `None` — Optional reference frame for the transformation matrix.

**Returns:** `Self` — A `Pose` object constructed from the given parameters.

**Implementation Details:**
- Key calls: `cls`, `Quaternion`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 1, dynamic: 0, tests: 39)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:362 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:368 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/src/coraplex/perception.py:427 (RoboKudoPerception._to_detection)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:594 (PouringAction._pose_from_rotation)`, `coraplex/src/coraplex/testing.py:227 (_make_sine_scan_poses)`, `robokudo/src/robokudo/annotators/foundation_pose.py:686 (TrackingPoseUpdateMode.annotation_tracking_request)` (+4 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3074 (Pose._from_constant_json)`
- Test references: `test/coraplex_test/test_costmaps.py:63 (test_attachment_exclusion)`, `test/coraplex_test/test_costmaps.py:79 (test_merge_costmap)`, `test/coraplex_test/test_costmaps.py:88 (test_merge_costmap)`, `test/coraplex_test/test_costmaps.py:107 (test_a_merged_map_samples_on_the_terms_of_the_map_it_was_merged_into)`, `test/coraplex_test/test_costmaps.py:146 (test_occupancy_robot_exclusion)` (+34 more)

#### `Pose.from_xyz_axis_angle`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3150-L3185`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3150-L3185) (36 LOC)

```python
@classmethod
def from_xyz_axis_angle(cls, x: sm.ScalarData=0, y: sm.ScalarData=0, z: sm.ScalarData=0, axis: Vector3 | sm.NumericalVector=None, angle: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None) -> Self
```

**Explanation:** Classmethod building a `Pose` from `(x, y, z)` position and an axis-angle orientation (`axis`, `angle`), defaulting `axis` to `Vector3(0, 0, 1)` when `None` or converting array-likes via `Vector3.from_iterable`, then converting via `Quaternion.from_axis_angle(AxisAngle(axis, angle))` and passing both to `cls` with `reference_frame`.

**Contract (Docstring):** Creates an instance of the class from x, y, z coordinates, axis and angle.

This class method generates an object using provided spatial coordinates and a
rotation defined by an axis and angle. The resulting object is defined with a
specified reference frame and child frame.

**Parameters:**
- `x`: `sm.ScalarData` = `0` — Initial x-coordinate.
- `y`: `sm.ScalarData` = `0` — Initial y-coordinate.
- `z`: `sm.ScalarData` = `0` — Initial z-coordinate.
- `axis`: `Vector3 | sm.NumericalVector` = `None` — Vector defining the axis of rotation. Defaults to Vector3(0, 0, 1) if not specified.
- `angle`: `sm.ScalarData` = `0` — Angle of rotation around the specified axis, in radians.
- `reference_frame`: `CartesianFrame3D | None` = `None` — Reference frame entity to be associated with the object.

**Returns:** `Self` — An instance of the class with the specified transformations applied.

**Implementation Details:**
- Key calls: `cls`, `Point3`, `Quaternion.from_axis_angle`, `AxisAngle`, `Vector3`, `isinstance`, `Vector3.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 12)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:412 (CollisionAvoidanceScenario.build_motion_statechart)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:673 (tracy_turning_its_tool)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1262 (TestCartesianTasks.test_daisy_finger_tip_reaches_its_goal)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:755 (test_avoid_collision_go_around_corner)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2420 (test_hsr_self_collision_avoidance)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:67 (PoseOffset.goal_pose)` (+7 more)

#### `Pose.x`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3188-L3189`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3188-L3189) (2 LOC)

```python
@property
def x(self) -> sm.Scalar
```

**Explanation:** Property returning the x-position (`self[0, 3]`) of this 3D `Pose` as an `sm.Scalar`, heavily used in `coraplex` costmaps, demos, and action planners.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 1, dynamic: 52, tests: 75)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:143 (standing_pose_in_front_of)`, `coraplex/src/coraplex/locations/costmaps.py:126 (Costmap.merge)`, `coraplex/src/coraplex/locations/costmaps.py:223 (Costmap._orientation_facing_origin)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:131 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:507 (PouringAction._approach_direction)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:552 (PouringAction._pour_poses)` (+4 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3403 (Pose2D.from_pose)`
- Test references: `test/coraplex_test/test_approach_sequence.py:132 (test_pre_grasp_pose_clears_the_body_it_grasps)`, `test/coraplex_test/test_approach_sequence.py:194 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:222 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)`, `test/coraplex_test/test_costmaps.py:227 (test_a_reachability_map_rates_only_the_side_the_robot_can_reach_from)`, `test/coraplex_test/test_costmaps.py:250 (test_position_generation)` (+70 more)

#### `Pose.x[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3192-L3193`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3192-L3193) (2 LOC)

```python
@x.setter
def x(self, value: sm.ScalarData)
```

**Explanation:** Property setter updating the x-position (`self[0, 3]`) of the underlying 4x4 homogeneous pose matrix in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 1, dynamic: 52, tests: 75)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:143 (standing_pose_in_front_of)`, `coraplex/src/coraplex/locations/costmaps.py:126 (Costmap.merge)`, `coraplex/src/coraplex/locations/costmaps.py:223 (Costmap._orientation_facing_origin)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:131 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:507 (PouringAction._approach_direction)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:552 (PouringAction._pour_poses)` (+4 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3403 (Pose2D.from_pose)`
- Test references: `test/coraplex_test/test_approach_sequence.py:132 (test_pre_grasp_pose_clears_the_body_it_grasps)`, `test/coraplex_test/test_approach_sequence.py:194 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:222 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)`, `test/coraplex_test/test_costmaps.py:227 (test_a_reachability_map_rates_only_the_side_the_robot_can_reach_from)`, `test/coraplex_test/test_costmaps.py:250 (test_position_generation)` (+70 more)

#### `Pose.y`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3196-L3197`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3196-L3197) (2 LOC)

```python
@property
def y(self) -> sm.Scalar
```

**Explanation:** Property returning the y-position (`self[1, 3]`) of this 3D `Pose` as an `sm.Scalar`, heavily used in `coraplex` costmaps, demos, and action planners.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 1, dynamic: 54, tests: 61)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:144 (standing_pose_in_front_of)`, `coraplex/src/coraplex/locations/costmaps.py:127 (Costmap.merge)`, `coraplex/src/coraplex/locations/costmaps.py:222 (Costmap._orientation_facing_origin)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:132 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:508 (PouringAction._approach_direction)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:557 (PouringAction._pour_poses)` (+4 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3403 (Pose2D.from_pose)`
- Test references: `test/coraplex_test/test_costmaps.py:251 (test_position_generation)`, `test/coraplex_test/test_costmaps.py:296 (test_sample_x_axis)`, `test/coraplex_test/test_costmaps.py:317 (test_sample_x_axis_offset)`, `test/coraplex_test/test_costmaps.py:339 (test_sample_x_axis_offset_non_id)`, `test/coraplex_test/test_costmaps.py:372 (test_sample_to_pose_gau)` (+56 more)

#### `Pose.roll`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3200-L3201`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3200-L3201) (2 LOC)

```python
@property
def roll(self) -> sm.Scalar
```

**Explanation:** Property returning the fixed-frame roll angle (radians about x) of this `Pose`'s orientation as an `sm.Scalar` via `self.rotation_matrix.rpy[0]`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 7)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:83 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:81 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:815 (OmniDrive.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:917 (OmniDrive.passive_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:970 (DifferentialDrive.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:1059 (DifferentialDrive.passive_dofs)`
- Test references: `test/krrood_spatial_math_test/test_pose2d.py:41 (TestPose2DConstruction.test_has_no_height_or_tilt)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:130 (test_drawn_grasps_lie_where_the_annotation_states)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:172 (test_drawn_grasps_lie_where_the_statement_allows)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:171 (test_drawn_grasps_lie_where_the_statement_allows)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:242 (test_a_grasp_from_any_side_lies_within_the_bounds_asked)` (+2 more)

#### `Pose.pitch`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3204-L3205`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3204-L3205) (2 LOC)

```python
@property
def pitch(self) -> sm.Scalar
```

**Explanation:** Property returning the fixed-frame pitch angle (radians about y) of this `Pose`'s orientation as an `sm.Scalar` via `self.rotation_matrix.rpy[1]`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 7)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:186 (ScenePlacement.transform)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:198 (ScenePlacement.pose)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:76 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:75 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:816 (OmniDrive.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:917 (OmniDrive.passive_dofs)` (+2 more)
- Test references: `test/krrood_spatial_math_test/test_pose2d.py:43 (TestPose2DConstruction.test_has_no_height_or_tilt)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:129 (test_drawn_grasps_lie_where_the_annotation_states)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:170 (test_drawn_grasps_lie_where_the_statement_allows)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:169 (test_drawn_grasps_lie_where_the_statement_allows)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:240 (test_a_grasp_from_any_side_lies_within_the_bounds_asked)` (+2 more)

#### `Pose.yaw`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3208-L3209`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3208-L3209) (2 LOC)

```python
@property
def yaw(self) -> sm.Scalar
```

**Explanation:** Property returning the fixed-frame yaw angle (radians about z) of this `Pose`'s orientation as an `sm.Scalar` via `self.rotation_matrix.rpy[2]`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 4, tests: 8)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:141 (standing_pose_in_front_of)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:463 (ShelfExtractor._is_within_shelf_footprint)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:505 (ShelfExtractor._object_in_content_frame)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:515 (ShelfExtractor._object_in_content_frame)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:634 (test_content_orientation_is_stored_relative_to_the_shelfs_content_frame)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:185 (test_a_holonomic_base_goal_reaches_the_pose_on_the_floor_below_its_target)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:184 (test_a_holonomic_base_goal_reaches_the_pose_on_the_floor_below_its_target)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:214 (_peak_yaw_per_tick_towards)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:217 (_peak_yaw_per_tick_towards)` (+3 more)

#### `Pose.y[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3212-L3213`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3212-L3213) (2 LOC)

```python
@y.setter
def y(self, value: sm.ScalarData)
```

**Explanation:** Property setter updating the y-position (`self[1, 3]`) of the underlying 4x4 homogeneous pose matrix in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 1, dynamic: 54, tests: 61)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:144 (standing_pose_in_front_of)`, `coraplex/src/coraplex/locations/costmaps.py:127 (Costmap.merge)`, `coraplex/src/coraplex/locations/costmaps.py:222 (Costmap._orientation_facing_origin)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:132 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:508 (PouringAction._approach_direction)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:557 (PouringAction._pour_poses)` (+4 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3403 (Pose2D.from_pose)`
- Test references: `test/coraplex_test/test_costmaps.py:251 (test_position_generation)`, `test/coraplex_test/test_costmaps.py:296 (test_sample_x_axis)`, `test/coraplex_test/test_costmaps.py:317 (test_sample_x_axis_offset)`, `test/coraplex_test/test_costmaps.py:339 (test_sample_x_axis_offset_non_id)`, `test/coraplex_test/test_costmaps.py:372 (test_sample_to_pose_gau)` (+56 more)

#### `Pose.z`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3216-L3217`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3216-L3217) (2 LOC)

```python
@property
def z(self) -> sm.Scalar
```

**Explanation:** Property returning the z-position (`self[2, 3]`) of this 3D `Pose` as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 0, dynamic: 51, tests: 50)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:683 (VisibilityCostmap._generate_map)`, `coraplex/src/coraplex/locations/costmaps.py:686 (VisibilityCostmap._generate_map)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:133 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:561 (PouringAction._pour_poses)`, `coraplex/src/coraplex/testing.py:199 (_make_sine_scan_poses)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:542 (ShelfExtractor._object_bottom)` (+4 more)
- Test references: `test/coraplex_test/test_approach_sequence.py:92 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:158 (test_pre_grasp_pose_of_a_surface_grasp_only_adds_the_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:986 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)` (+45 more)

#### `Pose.z[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3220-L3221`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3220-L3221) (2 LOC)

```python
@z.setter
def z(self, value: sm.ScalarData)
```

**Explanation:** Property setter updating the z-position (`self[2, 3]`) of the underlying 4x4 homogeneous pose matrix in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 0, dynamic: 51, tests: 50)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:683 (VisibilityCostmap._generate_map)`, `coraplex/src/coraplex/locations/costmaps.py:686 (VisibilityCostmap._generate_map)`, `coraplex/src/coraplex/robot_plans/actions/composite/searching.py:133 (SearchAction.looking_around)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:561 (PouringAction._pour_poses)`, `coraplex/src/coraplex/testing.py:199 (_make_sine_scan_poses)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:542 (ShelfExtractor._object_bottom)` (+4 more)
- Test references: `test/coraplex_test/test_approach_sequence.py:92 (grasp_from_above)`, `test/coraplex_test/test_approach_sequence.py:158 (test_pre_grasp_pose_of_a_surface_grasp_only_adds_the_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:959 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:987 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:986 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)` (+45 more)

#### `Pose.position`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3224-L3227`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3224-L3227) (4 LOC)

```python
@property
def position(self) -> Point3
```

**Explanation:** Property extracting the translation column `self.casadi_sx[:4, 3]` as a `Point3` inheriting `self.reference_frame`. One of the highest-traffic accessors in `coraplex` (costmaps, sampling, demos) and `semantic_digital_twin`.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `Point3.from_casadi_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (27 sites) (cross-pkg: 27, intra-pkg: 3, dynamic: 54, tests: 195)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:191 (build_statechart)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:265 (<module>)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:266 (<module>)`, `coraplex/src/coraplex/locations/costmaps.py:313 (Costmap._sample)`, `coraplex/src/coraplex/locations/costmaps.py:391 (OccupancyCostmap.create_ray_mask_around_origin)`, `coraplex/src/coraplex/locations/locations.py:146 (ReachabilityLocation.candidates)` (+21 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1449 (Point2.from_pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3082 (Pose._constant_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3264 (Pose.__hash__)`
- Test references: `test/coraplex_test/test_approach_sequence.py:409 (test_reaching_the_grasp_goal_leaves_the_fingers_on_the_grasp)`, `test/coraplex_test/test_bowl_and_cup.py:292 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:291 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:363 (test_the_drawer_stays_open_while_its_contents_are_carried_away)`, `test/coraplex_test/test_bowl_and_cup.py:362 (test_the_drawer_stays_open_while_its_contents_are_carried_away)` (+190 more)

#### `Pose.orientation`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3230-L3231`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3230-L3231) (2 LOC)

```python
@property
def orientation(self) -> Quaternion
```

**Explanation:** Property returning the orientation of this `Pose` as a `Quaternion` in `self.reference_frame` by delegating to `self.quaternion`.

**Returns:** `Quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 37, tests: 43)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1054 (FoundationPoseAnnotator.annotate_pose)`
- Test references: `test/coraplex_test/test_perception.py:564 (RecordedQueryServer.execute_callback)`, `test/coraplex_test/test_placing.py:145 (test_a_place_leaves_the_object_standing_on_the_target)`, `test/robokudo_test/test_utils_annotation_conversion.py:241 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:242 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:243 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)` (+38 more)

#### `Pose.quaternion`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3234-L3235`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3234-L3235) (2 LOC)

```python
@property
def quaternion(self) -> Quaternion
```

**Explanation:** Property converting this `Pose`'s 3x3 rotation block into a `Quaternion` in `self.reference_frame` via `self.rotation_matrix.quaternion`.

**Returns:** `Quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 5, dynamic: 10, tests: 22)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:192 (build_statechart)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:516 (PouringAction._approach_direction)`, `coraplex/src/coraplex/robot_plans/mixins.py:546 (HasGraspApproach._retreat_pose)`, `coraplex/src/coraplex/testing.py:200 (_make_sine_scan_poses)`, `robokudo/src/robokudo/utils/region.py:113 (region_pose_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:908 (EndEffector.tool_frame_goal_for_point)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3083 (Pose._constant_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3231 (Pose.orientation)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3242 (Pose.axis_angle)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3265 (Pose.__hash__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3366 (Pose2D.quaternion)`
- Test references: `test/coraplex_test/test_costmaps.py:655 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:475 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:477 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:233 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:235 (test_reach_action_multi)` (+17 more)

#### `Pose.axis_angle`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3238-L3242`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3238-L3242) (5 LOC)

```python
@property
def axis_angle(self) -> AxisAngle
```

**Explanation:** Property returning the orientation of this `Pose` as an `AxisAngle` in `self.reference_frame` via `self.quaternion.axis_angle`.

**Returns:** `AxisAngle` — The orientation of this pose.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 3, tests: 5)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:403 (PoseMapping.from_domain_object)`
- Test references: `test/krrood_spatial_math_test/test_axis_angle.py:51 (test_axis_angle_of_a_rotation_is_the_one_it_was_built_from)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:121 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_query_access_paths.py:79 (<module>)`, `test/semantic_digital_twin_test/test_orm/test_query_access_paths.py:78 (<module>)`, `test/semantic_digital_twin_test/test_spatial_types/test_feature_extraction_of_spatial_types.py:48 (test_features_of_a_pose_are_read_from_the_pose_itself)`

#### `Pose.rotation_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3245-L3249`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3245-L3249) (5 LOC)

```python
@property
def rotation_matrix(self) -> RotationMatrix
```

**Explanation:** Property extracting this `Pose`'s orientation as a 4x4 `RotationMatrix` (zeroing the translation column) while preserving `self.reference_frame`.

**Returns:** `RotationMatrix` — The orientation of this pose.

**Implementation Details:**
- Key calls: `RotationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 6, dynamic: 4, tests: 20)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:129 (Costmap.merge)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:754 (CartesianPose.create_tasks)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:1033 (CartesianPoseStraight.create_tasks)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:186 (BaseOrientation.parent_R_goal)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:72 (PoseToRos2StampedConverter.convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:91 (PoseToRos2Converter.convert)` (+3 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3201 (Pose.roll)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3205 (Pose.pitch)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3209 (Pose.yaw)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3235 (Pose.quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3373 (Pose2D.rotation_matrix)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3402 (Pose2D.from_pose)`
- Test references: `test/coraplex_test/test_approach_sequence.py:297 (test_retreat_pose_keeps_the_grasp_orientation)`, `test/coraplex_test/test_approach_sequence.py:296 (test_retreat_pose_keeps_the_grasp_orientation)`, `test/coraplex_test/test_approach_sequence.py:341 (_assert_the_gripper_approaches_along_the_grasp)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:386 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:927 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)` (+15 more)

#### `Pose.homogeneous_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3252-L3258`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3252-L3258) (7 LOC)

```python
@property
def homogeneous_matrix(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Property converting this `Pose` into a `HomogeneousTransformationMatrix` (with `child_frame=None`) sharing `self.reference_frame` and copying the underlying 4x4 CasADi matrix. Heavily used in `coraplex` demos and tool-based actions to build kinematic frames from goal poses.

**Returns:** `HomogeneousTransformationMatrix` — The transformation that moves the reference frame to this pose.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (27 sites) (cross-pkg: 27, intra-pkg: 1, dynamic: 5, tests: 12)
- Cross-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:185 (MilkTransportDemonstration.populate_scene)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:278 (MilkTransportDemonstration._standing_pose_facing)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:110 (build_world)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:102 (build_world)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:233 (MixingAction._path_frame)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:286 (CuttingAction._path_frame)` (+21 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3380 (Pose2D.homogeneous_matrix)`
- Test references: `test/coraplex_test/test_approach_sequence.py:111 (_fingers_at)`, `test/coraplex_test/test_approach_sequence.py:269 (test_retreat_pose_rises_along_the_world_z_axis)`, `test/coraplex_test/test_approach_sequence.py:272 (test_retreat_pose_rises_along_the_world_z_axis)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:240 (stand_facing)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:387 (test_move_tcp_follows_sine_waypoints)` (+7 more)

#### `Pose.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3260-L3269`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3260-L3269) (10 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** The hash of the casadi expression.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__hash__`, `super`, `self.is_constant`, `hash`, `self.position.to_np().tolist`, `self.position.to_np`, `self.quaternion.to_np().tolist`, `self.quaternion.to_np`
- Raises: `UnhashableExpressionError` (If the expression is not a scalar.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__`

### Class `Pose2D`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3273-L3459`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3273-L3459) | **Bases:** `sm.SymbolicMathType`, `SpatialType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

Represents a 2D pose consisting of an x coordinate, a y coordinate, and a yaw angle.

Internally stored as a 3×1 symbolic vector `[x, y, yaw]`. It lies on its reference
frame's x-y plane and has no height or tilt of its own, so it carries no `z`,
`roll` or `pitch`. Whenever 3D calculations are required, use `pose` to
obtain the equivalent 3D `Pose`.

#### `Pose2D.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3283-L3300`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3283-L3300) (18 LOC)

```python
def __init__(self, position: Point2 | None=None, yaw: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None) -> None
```

**Explanation:** Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `position`: `Point2 | None` = `None` — Where the pose is. Defaults to the origin.
- `yaw`: `sm.ScalarData` = `0` — Which way the pose faces. Defaults to 0.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The reference frame. Defaults to *position*'s.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`, `self.reference_frame`
- Key calls: `super().__post_init__`, `super`, `sm.to_sx`, `Point2`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Pose2D._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3302-L3306`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3302-L3306) (5 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `WrongDimensionsError`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Pose2D.x`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3311-L3312`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3311-L3312) (2 LOC)

```python
@property
def x(self) -> sm.Scalar
```

**Explanation:** Property returning the planar x-coordinate (`self[0]`) of this 3x1 `Pose2D` vector `[x, y, yaw]` as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 2, dynamic: 27, tests: 56)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:202 (MoveToReach.standing_pose)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:212 (MoveToReach.standing_pose)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:176 (RelationalCircuitExperimentObject2D.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:244 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:539 (RelationalCircuitExperimentShelf._seat_object_on_layer)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3342 (Pose2D.pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3358 (Pose2D.position)`
- Test references: `test/coraplex_test/test_costmaps.py:227 (test_a_reachability_map_rates_only_the_side_the_robot_can_reach_from)`, `test/coraplex_test/test_costmaps.py:250 (test_position_generation)`, `test/coraplex_test/test_costmaps.py:318 (test_sample_x_axis_offset)`, `test/coraplex_test/test_costmaps.py:340 (test_sample_x_axis_offset_non_id)`, `test/coraplex_test/test_costmaps.py:373 (test_sample_to_pose_gau)` (+51 more)

#### `Pose2D.x[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3315-L3316`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3315-L3316) (2 LOC)

```python
@x.setter
def x(self, value: sm.ScalarData)
```

**Explanation:** Property setter updating the planar x-coordinate (`self[0]`) of this `Pose2D` in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 2, dynamic: 27, tests: 56)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:202 (MoveToReach.standing_pose)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:212 (MoveToReach.standing_pose)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:176 (RelationalCircuitExperimentObject2D.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:244 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:539 (RelationalCircuitExperimentShelf._seat_object_on_layer)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3342 (Pose2D.pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3358 (Pose2D.position)`
- Test references: `test/coraplex_test/test_costmaps.py:227 (test_a_reachability_map_rates_only_the_side_the_robot_can_reach_from)`, `test/coraplex_test/test_costmaps.py:250 (test_position_generation)`, `test/coraplex_test/test_costmaps.py:318 (test_sample_x_axis_offset)`, `test/coraplex_test/test_costmaps.py:340 (test_sample_x_axis_offset_non_id)`, `test/coraplex_test/test_costmaps.py:373 (test_sample_to_pose_gau)` (+51 more)

#### `Pose2D.y`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3319-L3320`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3319-L3320) (2 LOC)

```python
@property
def y(self) -> sm.Scalar
```

**Explanation:** Property returning the planar y-coordinate (`self[1]`) of this 3x1 `Pose2D` vector `[x, y, yaw]` as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 2, dynamic: 25, tests: 52)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:202 (MoveToReach.standing_pose)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:213 (MoveToReach.standing_pose)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:177 (RelationalCircuitExperimentObject2D.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:245 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:540 (RelationalCircuitExperimentShelf._seat_object_on_layer)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3343 (Pose2D.pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3358 (Pose2D.position)`
- Test references: `test/coraplex_test/test_costmaps.py:251 (test_position_generation)`, `test/coraplex_test/test_costmaps.py:296 (test_sample_x_axis)`, `test/coraplex_test/test_costmaps.py:317 (test_sample_x_axis_offset)`, `test/coraplex_test/test_costmaps.py:339 (test_sample_x_axis_offset_non_id)`, `test/coraplex_test/test_costmaps.py:372 (test_sample_to_pose_gau)` (+47 more)

#### `Pose2D.y[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3323-L3324`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3323-L3324) (2 LOC)

```python
@y.setter
def y(self, value: sm.ScalarData)
```

**Explanation:** Property setter updating the planar y-coordinate (`self[1]`) of this `Pose2D` in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 2, dynamic: 25, tests: 52)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:202 (MoveToReach.standing_pose)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:213 (MoveToReach.standing_pose)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:177 (RelationalCircuitExperimentObject2D.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:245 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:540 (RelationalCircuitExperimentShelf._seat_object_on_layer)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3343 (Pose2D.pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3358 (Pose2D.position)`
- Test references: `test/coraplex_test/test_costmaps.py:251 (test_position_generation)`, `test/coraplex_test/test_costmaps.py:296 (test_sample_x_axis)`, `test/coraplex_test/test_costmaps.py:317 (test_sample_x_axis_offset)`, `test/coraplex_test/test_costmaps.py:339 (test_sample_x_axis_offset_non_id)`, `test/coraplex_test/test_costmaps.py:372 (test_sample_to_pose_gau)` (+47 more)

#### `Pose2D.yaw`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3327-L3328`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3327-L3328) (2 LOC)

```python
@property
def yaw(self) -> sm.Scalar
```

**Explanation:** Property returning the planar bearing angle around the z-axis (`self[2]`, in radians) of this `Pose2D` as an `sm.Scalar`.

**Returns:** `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 1, dynamic: 5, tests: 13)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:455 (FailureHandlingDemonstration.build_statechart)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:179 (RelationalCircuitExperimentObject2D.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:239 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:240 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:542 (RelationalCircuitExperimentShelf._seat_object_on_layer)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:483 (Pose2DMapping.from_domain_object)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3347 (Pose2D.pose)`
- Test references: `test/coraplex_test/test_plan/test_world_access.py:63 (planar_pose_of_the_base)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:634 (test_content_orientation_is_stored_relative_to_the_shelfs_content_frame)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:991 (_object_snapshot)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:128 (test_a_pose_flattened_onto_another_frames_plane_is_expressed_in_that_frame)`, `test/krrood_spatial_math_test/test_pose2d.py:24 (TestPose2DConstruction.test_defaults)` (+8 more)

#### `Pose2D.yaw[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3331-L3332`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3331-L3332) (2 LOC)

```python
@yaw.setter
def yaw(self, value: sm.ScalarData)
```

**Explanation:** Property setter updating the planar yaw angle (`self[2]`, in radians) of this `Pose2D` in place to `value`.

**Parameters:**
- `value`: `sm.ScalarData`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 1, dynamic: 5, tests: 13)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:455 (FailureHandlingDemonstration.build_statechart)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:179 (RelationalCircuitExperimentObject2D.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:239 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:240 (RelationalCircuitExperimentObject2D.local_bounding_box)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:542 (RelationalCircuitExperimentShelf._seat_object_on_layer)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:483 (Pose2DMapping.from_domain_object)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3347 (Pose2D.pose)`
- Test references: `test/coraplex_test/test_plan/test_world_access.py:63 (planar_pose_of_the_base)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:634 (test_content_orientation_is_stored_relative_to_the_shelfs_content_frame)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:991 (_object_snapshot)`, `test/krrood_spatial_math_test/test_frames_of_spatial_types.py:128 (test_a_pose_flattened_onto_another_frames_plane_is_expressed_in_that_frame)`, `test/krrood_spatial_math_test/test_pose2d.py:24 (TestPose2DConstruction.test_defaults)` (+8 more)

#### `Pose2D.pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3337-L3349`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3337-L3349) (13 LOC)

```python
@property
def pose(self) -> Pose
```

**Explanation:** Property lifting this planar `Pose2D` into a full 3D `Pose` on its reference frame's x-y plane via `Pose.from_xyz_rpy(x=self.x, y=self.y, z=0, roll=0, pitch=0, yaw=self.yaw, reference_frame=self.reference_frame)`. Backing conversion for all 3D pose-like properties and `Pose2D.transform`.

**Contract (Docstring):** Convert to a 3D `Pose` with z=0, roll=0, pitch=0.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 94, tests: 127)
- Cross-package callers: `coraplex/src/coraplex/querying/grasp_closeness.py:103 (GraspsByCloseness.__call__)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3366 (Pose2D.quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3373 (Pose2D.rotation_matrix)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3380 (Pose2D.homogeneous_matrix)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3421 (Pose2D.transform)`
- Test references: `test/coraplex_test/test_costmaps.py:656 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:512 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:519 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:394 (test_move_tcp_follows_sine_waypoints)`, `test/coraplex_test/test_locations.py:56 (RecordsHowItWasSampled.candidates)` (+122 more)

#### `Pose2D.position`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3354-L3358`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3354-L3358) (5 LOC)

```python
@property
def position(self) -> Point2
```

**Explanation:** Property extracting the planar `(x, y)` coordinates of this `Pose2D` as a `Point2` in `self.reference_frame`, dropping the yaw bearing.

**Returns:** `Point2` — The position this pose is composed of, dropping the bearing.

**Implementation Details:**
- Key calls: `Point2`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 25, tests: 162)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:454 (FailureHandlingDemonstration.build_statechart)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:286 (PathPlanningNavigateAction._waypoints)`, `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:483 (Pose2DMapping.from_domain_object)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:292 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:291 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:363 (test_the_drawer_stays_open_while_its_contents_are_carried_away)`, `test/coraplex_test/test_bowl_and_cup.py:362 (test_the_drawer_stays_open_while_its_contents_are_carried_away)`, `test/coraplex_test/test_costmaps.py:227 (test_a_reachability_map_rates_only_the_side_the_robot_can_reach_from)` (+157 more)

#### `Pose2D.orientation`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3361-L3362`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3361-L3362) (2 LOC)

```python
@property
def orientation(self) -> Quaternion
```

**Explanation:** Property returning the 3D orientation of this planar pose (pure z-rotation by `yaw`) as a `Quaternion` via `self.quaternion`.

**Returns:** `Quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (37 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 37, tests: 44)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/perception.py:434 (RoboKudoPerception._to_detection)`, `coraplex/src/coraplex/perception.py:433 (RoboKudoPerception._to_detection)`, `coraplex/src/coraplex/perception.py:432 (RoboKudoPerception._to_detection)`, `coraplex/src/coraplex/perception.py:431 (RoboKudoPerception._to_detection)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:267 (InteractiveMarkerNode.process_feedback)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/interactive_marker.py:266 (InteractiveMarkerNode.process_feedback)` (+31 more)
- Test references: `test/coraplex_test/test_perception.py:564 (RecordedQueryServer.execute_callback)`, `test/coraplex_test/test_placing.py:145 (test_a_place_leaves_the_object_standing_on_the_target)`, `test/krrood_spatial_math_test/test_pose2d.py:144 (TestPose2DToPose.test_orientation_property)`, `test/robokudo_test/test_utils_annotation_conversion.py:241 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:242 (TestUtilsAnnotationConversion.test_stamped_pose_2_od_converter_convert)` (+39 more)

#### `Pose2D.quaternion`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3365-L3366`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3365-L3366) (2 LOC)

```python
@property
def quaternion(self) -> Quaternion
```

**Explanation:** Property returning the `Quaternion` corresponding to a z-axis rotation by `self.yaw` in `self.reference_frame` by delegating to `self.pose.quaternion`.

**Returns:** `Quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 8)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3362 (Pose2D.orientation)`
- Test references: `test/coraplex_test/test_costmaps.py:655 (test_a_sampled_candidate_faces_the_maps_origin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:475 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:477 (test_reach_action_multi)`, `test/coraplex_test/test_tool_based_actions.py:230 (test_pouring_action_poses_tilt_and_mirror)`, `test/coraplex_test/test_tool_based_actions.py:233 (test_pouring_action_poses_tilt_and_mirror)` (+3 more)

#### `Pose2D.rotation_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3369-L3373`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3369-L3373) (5 LOC)

```python
@property
def rotation_matrix(self) -> RotationMatrix
```

**Explanation:** Property returning the 4x4 `RotationMatrix` representing a z-axis rotation by `self.yaw` in `self.reference_frame` via `self.pose.rotation_matrix`.

**Returns:** `RotationMatrix` — The rotation around the z-axis by the yaw of this pose.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:955 (EndEffector.body_T_grasp)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:386 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:927 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:187 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`, `test/krrood_spatial_math_test/test_pose2d.py:114 (TestPose2DToPose.test_to_rotation_matrix)`, `test/semantic_digital_twin_test/test_robots/test_pose_facing.py:209 (test_forward_axis_points_along_the_heading)` (+1 more)

#### `Pose2D.homogeneous_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3376-L3380`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3376-L3380) (5 LOC)

```python
@property
def homogeneous_matrix(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Property returning the 4x4 `HomogeneousTransformationMatrix` with translation `(x, y, 0)` and yaw rotation `self.yaw` in `self.reference_frame` via `self.pose.homogeneous_matrix`.

**Returns:** `HomogeneousTransformationMatrix` — The transformation that moves the reference frame to this pose.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 10)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:616 (GarmiCleanUpDemonstration._lay_the_milk_into_the_drawer)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:299 (MilkTransportDemonstration._grasp_from)`, `coraplex/src/coraplex/locations/costmaps.py:554 (VisibilityCostmap._create_images)`, `coraplex/src/coraplex/perception.py:187 (Detection.apply_to)`, `segmind/src/segmind/players/data_player.py:135 (DataPlayer.process_objects_data)`
- Test references: `test/coraplex_test/test_approach_sequence.py:111 (_fingers_at)`, `test/coraplex_test/test_approach_sequence.py:269 (test_retreat_pose_rises_along_the_world_z_axis)`, `test/coraplex_test/test_approach_sequence.py:272 (test_retreat_pose_rises_along_the_world_z_axis)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:240 (stand_facing)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:764 (stretch_reaching_milk_from)` (+5 more)

#### `Pose2D.from_pose`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3385-L3403`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3385-L3403) (19 LOC)

```python
@classmethod
def from_pose(cls, pose: Pose, plane_frame: CartesianFrame3D | None=None) -> Pose2D
```

**Explanation:** Classmethod projecting a 3D `Pose` onto the x-y plane of `plane_frame` (defaulting to `pose.reference_frame`). When `plane_frame` differs from `pose.reference_frame`, it first re-expresses the pose via `frame.express_in_own_frame(pose)`, then extracts `yaw` from `pose.rotation_matrix.rpy` and drops `z`, `roll`, and `pitch` via `from_xy_yaw`. Used in navigation and planar reasoning across `coraplex` and `semantic_digital_twin`.

**Contract (Docstring):** Extract a Pose2D from a 3D Pose by dropping z, roll, pitch.

**Parameters:**
- `pose`: `Pose` — The pose to extract from.
- `plane_frame`: `CartesianFrame3D | None` = `None` — The frame whose x-y plane to express the result on. Defaults to `pose`'s reference frame; any other frame must belong to the same world as `pose`'s.

**Returns:** `Pose2D` — The Pose2D on the x-y plane of `plane_frame`.

**Implementation Details:**
- Key calls: `cls.from_xy_yaw`, `frame.express_in_own_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 3, tests: 15)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:469 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:385 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:276 (MilkTransportDemonstration._standing_pose_facing)`, `coraplex/src/coraplex/locations/costmaps.py:315 (Costmap._sample)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:220 (MoveToReach.standing_pose)`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3421 (Pose2D.transform)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:730 (test_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:769 (test_close)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1435 (test_a_search_tries_the_looks_it_is_given_in_turn)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1055 (test_a_trial_tries_an_action_that_already_belongs_to_a_plan)`, `test/coraplex_test/test_plan/test_node_json_round_trips.py:192 (_navigate)` (+10 more)

#### `Pose2D.transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3405-L3421`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3405-L3421) (17 LOC)

```python
def transform(self, target_frame_T_reference_frame: HomogeneousTransformationMatrix) -> Pose2D
```

**Explanation:** Re-expresses this `Pose2D` in `target_frame_T_reference_frame`'s reference frame by lifting it to a flat 3D `Pose` (`self.pose`), multiplying on the left by `target_frame_T_reference_frame`, and projecting the result back to `Pose2D` via `Pose2D.from_pose`. Transforming into a tilted frame drops the induced height, roll, and pitch.

**Contract (Docstring):** This pose re-expressed in `target_frame_T_reference_frame`'s reference frame.

> **Warning:**
    A Pose2D carries no z, roll or pitch, so it is transformed as the pose flat
    on its own plane and the result is projected back onto the target frame's
    x-y plane. Transforming into a frame tilted against this one therefore loses
    the height and tilt the rotation produced.

**Parameters:**
- `target_frame_T_reference_frame`: `HomogeneousTransformationMatrix` — The transformation from this pose's reference frame to the frame it should be expressed in.

**Returns:** `Pose2D` — The pose in the transformation's reference frame.

**Implementation Details:**
- Key calls: `Pose2D.from_pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 22)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType.transform`
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:299 (MilkTransportDemonstration._grasp_from)`, `coraplex/src/coraplex/querying/grasp_closeness.py:102 (GraspsByCloseness.__call__)`, `coraplex/src/coraplex/robot_plans/mixins.py:538 (HasGraspApproach._retreat_pose)`, `coraplex/src/coraplex/robot_plans/mixins.py:545 (HasGraspApproach._retreat_pose)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:102 (KitchenWithFilledDrawer.world_T_bowl_goal)`, `test/coraplex_test/test_bowl_and_cup.py:112 (KitchenWithFilledDrawer.world_T_cup_goal)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:795 (test_facing)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:983 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1103 (test_gcs_navigation_leaves_from_the_free_point_nearest_a_robot_too_close_to_an_obstacle)` (+17 more)

#### `Pose2D.from_xy_yaw`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3424-L3440`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3424-L3440) (17 LOC)

```python
@classmethod
def from_xy_yaw(cls, x: sm.ScalarData=0, y: sm.ScalarData=0, yaw: sm.ScalarData=0, reference_frame: CartesianFrame3D | None=None) -> Pose2D
```

**Explanation:** Classmethod constructing a `Pose2D` directly from coordinates `(x, y)`, bearing `yaw` (radians around z), and optional `reference_frame` by wrapping `(x, y)` in `Point2(x=x, y=y)`. Heavily used for mobile-base navigation goals across `coraplex` demos (`coraplex_unitree_g1_warehouse_demo`, `coraplex_failure_handling_demo`), `ElevatorNavigation`, and `experiments`.

**Contract (Docstring):** Create a Pose2D from its coordinates and bearing.

**Parameters:**
- `x`: `sm.ScalarData` = `0` — The x-coordinate of the position.
- `y`: `sm.ScalarData` = `0` — The y-coordinate of the position.
- `yaw`: `sm.ScalarData` = `0` — The rotation around the z-axis.
- `reference_frame`: `CartesianFrame3D | None` = `None` — The reference frame.

**Returns:** `Pose2D` — The Pose2D instance.

**Implementation Details:**
- Key calls: `cls`, `Point2`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (16 sites) (cross-pkg: 16, intra-pkg: 2, dynamic: 28, tests: 79)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:376 (FailureHandlingDemonstration)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:142 (standing_pose_in_front_of)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:180 (build_statechart)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:368 (ElevatorNavigation._pose_infront_of_elevator)`, `experiments/src/experiments/ormatic_experiments/reliability.py:94 (_random_navigate_action)`, `experiments/src/experiments/real_stretch_apartment_demo/demo.py:261 (StretchApartmentDemonstration.build_statechart)` (+10 more)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3403 (Pose2D.from_pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3449 (Pose2D._from_constant_json)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:223 (transport_plan)`, `test/coraplex_test/test_bowl_and_cup.py:226 (transport_plan)`, `test/coraplex_test/test_bowl_and_cup.py:229 (transport_plan)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:377 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:840 (test_move_to_reach)` (+74 more)

#### `Pose2D._from_constant_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3445-L3449`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3445-L3449) (5 LOC)

```python
@classmethod
def _from_constant_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `dict[str, Any]` — The json of a constant value, as `_constant_to_json` wrote it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `Self` — The constant value.

**Implementation Details:**
- Key calls: `cls.from_xy_yaw`, `cls._parse_optional_frame_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._from_constant_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._from_constant_json`

#### `Pose2D._constant_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3451-L3454`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3451-L3454) (4 LOC)

```python
def _constant_to_json(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The json entries holding the numbers of this constant value.

**Implementation Details:**
- Key calls: `self.to_np().tolist`, `self.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.spatial_types.SpatialType._constant_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.spatial_types.SpatialType._constant_to_json`

#### `Pose2D.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:L3456-L3459`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py#L3456-L3459) (4 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** The hash of the casadi expression.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__hash__`, `super`, `self.is_constant`, `hash`, `self.to_np().tolist`, `self.to_np`
- Raises: `UnhashableExpressionError` (If the expression is not a scalar.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__`
