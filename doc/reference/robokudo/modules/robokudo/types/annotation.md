[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.annotation`

- **Source:** [`robokudo/src/robokudo/types/annotation.py`](../../../../../../robokudo/src/robokudo/types/annotation.py) (379 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 21 classes, 0 top-level functions, 7 total functions/methods (6 active, 0 test-only, 1 unreferenced)

## Overview

Defines RoboKudo's core perception annotation data classes inheriting from `Annotation`: `Classification`, `SemanticColor`, `LocationAnnotation`, `Plane`, `Shape`/`Cuboid`/`Sphere`/`Cylinder` (wrapping `semantic_digital_twin` geometries), `ColorHistogram`, `PoseAnnotation`, `PositionAnnotation`, stamped pose/transform annotations, `Encoding`, `BoundingBox3DAnnotation`, `CloudAnnotation`, `SpatiallyNearestAnnotation`, `TextAnnotation`, `SIFTAnnotation`, and `TSDFAnnotation`.

> **Module docstring:** Annotation types for robokudo.

This module provides various annotation types used for object classification,
semantic information, location data, geometric shapes, and pose information.
All annotation types inherit from the base Annotation class.

## Contents

- **Classes:** [`Classification`](#class-classification) (0 methods), [`SemanticColor`](#class-semanticcolor) (0 methods), [`LocationAnnotation`](#class-locationannotation) (0 methods), [`Plane`](#class-plane) (0 methods), [`Shape`](#class-shape) (1 methods), [`Cuboid`](#class-cuboid) (0 methods), [`Sphere`](#class-sphere) (0 methods), [`Cylinder`](#class-cylinder) (0 methods), [`ColorHistogram`](#class-colorhistogram) (0 methods), [`PoseAnnotation`](#class-poseannotation) (0 methods), [`PositionAnnotation`](#class-positionannotation) (0 methods), [`StampedPoseAnnotation`](#class-stampedposeannotation) (0 methods), [`StampedPositionAnnotation`](#class-stampedpositionannotation) (0 methods), [`StampedTransformAnnotation`](#class-stampedtransformannotation) (0 methods), [`Encoding`](#class-encoding) (0 methods), [`BoundingBox3DAnnotation`](#class-boundingbox3dannotation) (0 methods), [`CloudAnnotation`](#class-cloudannotation) (0 methods), [`SpatiallyNearestAnnotation`](#class-spatiallynearestannotation) (0 methods), [`TextAnnotation`](#class-textannotation) (0 methods), [`SIFTAnnotation`](#class-siftannotation) (2 methods), [`TSDFAnnotation`](#class-tsdfannotation) (4 methods)

## Classes

### Class `Classification`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L45-L70`](../../../../../../robokudo/src/robokudo/types/annotation.py#L45-L70) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 39 prod, 50 test

Classification annotation for objects.

This class represents a classification result, including the type of classification
(instance, class, or shape), the class name, confidence score, and class ID.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `classification_type` | `str` | `''` | Type of classification (INSTANCE, CLASS, or SHAPE) |
| `classname` | `str` | `''` | Name of the classified class |
| `confidence` | `float` | `0.0` | Confidence score of the classification |
| `class_id` | `int` | `0` | Numeric identifier for the class |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SemanticColor`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L74-L89`](../../../../../../robokudo/src/robokudo/types/annotation.py#L74-L89) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 14 test

Semantic color annotation.

This class represents semantic color information, including the color name
and its ratio/proportion in the annotated object or region.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color` | `str` | `''` | Name of the color |
| `ratio` | `float` | `0.0` | Proportion/ratio of this color in the object/region |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LocationAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L93-L107`](../../../../../../robokudo/src/robokudo/types/annotation.py#L93-L107) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 4 test

Location annotation for objects.

This class represents a semantic location in the environment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `region` | `Region \| None` | `None` | Referenced semantic region |
| `name` | `str` | `''` | Legacy fallback location name |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Plane`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L111-L126`](../../../../../../robokudo/src/robokudo/types/annotation.py#L111-L126) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 5 test

Plane annotation for surface detection.

This class represents a detected plane in 3D space, including its model
parameters and inlier points.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `list[float]` | `field(default_factory=list)` | 4-dimensional plane equation parameters [a, b, c, d] for ax + by + cz + d = 0 |
| `inliers` | `list[int]` | `field(default_factory=list)` | List of pointcloud indices that belong to this plane |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Shape`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L130-L149`](../../../../../../robokudo/src/robokudo/types/annotation.py#L130-L149) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 17 prod, 8 test

Base class for shape annotations.

This class stores a SemDT geometry shape and inlier point indices.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `inliers` | `list[int]` | `field(default_factory=list)` | List of pointcloud indices that belong to this shape |
| `geometry` | `SemDTShape` | `field(default_factory=SemDTBox)` | SemDT geometry shape represented by this annotation |

#### `Shape.shape_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/annotation.py:L147-L149`](../../../../../../robokudo/src/robokudo/types/annotation.py#L147-L149) (3 LOC)

```python
@property
def shape_name(self) -> str
```

**Explanation:** Return the semantic name of the stored shape.

**Returns:** `str` — Returns `self.geometry.__class__.__name__`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/utils/annotation_conversion.py:512 (Shape2ODConverter.convert)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:459 (TestUtilsAnnotationConversion.test_shape_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:477 (TestUtilsAnnotationConversion.test_cuboid_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:500 (TestUtilsAnnotationConversion.test_cylinder_2_od_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:513 (TestUtilsAnnotationConversion.test_sphere_2_od_converter_convert)`

### Class `Cuboid`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L153-L162`](../../../../../../robokudo/src/robokudo/types/annotation.py#L153-L162) | **Bases:** `Shape` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 3 test

Cuboid shape annotation.

This class represents a cuboid shape as a SemDT box geometry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `geometry` | `SemDTBox` | `field(default_factory=SemDTBox)` | SemDT box geometry represented by this annotation |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Sphere`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L166-L175`](../../../../../../robokudo/src/robokudo/types/annotation.py#L166-L175) | **Bases:** `Shape` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 6 test

Sphere shape annotation.

This class represents a sphere shape as a SemDT sphere geometry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `geometry` | `SemDTSphere` | `field(default_factory=SemDTSphere)` | SemDT sphere geometry represented by this annotation |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cylinder`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L179-L188`](../../../../../../robokudo/src/robokudo/types/annotation.py#L179-L188) | **Bases:** `Shape` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 9 test

Cylinder shape annotation.

This class represents a cylinder shape as a SemDT cylinder geometry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `geometry` | `SemDTCylinder` | `field(default_factory=SemDTCylinder)` | SemDT cylinder geometry represented by this annotation |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ColorHistogram`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L192-L207`](../../../../../../robokudo/src/robokudo/types/annotation.py#L192-L207) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Color histogram annotation.

This class usually represents a 2D color histogram, typically containing hue and
saturation information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hist` | `npt.NDArray \| None` | `None` | 2D histogram array |
| `normalized` | `bool` | `False` | Whether the histogram is normalized |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PoseAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L211-L218`](../../../../../../robokudo/src/robokudo/types/annotation.py#L211-L218) | **Bases:** `Pose`, `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 45 prod, 34 test

Pose annotation combining transform and annotation functionality.

This class inherits from both Pose and Annotation to provide pose information
as an annotation type.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PositionAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L222-L229`](../../../../../../robokudo/src/robokudo/types/annotation.py#L222-L229) | **Bases:** `Position`, `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 19 prod, 24 test

Position annotation combining position and annotation functionality.

This class inherits from both Position and Annotation to provide position
information as an annotation type.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StampedPoseAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L233-L239`](../../../../../../robokudo/src/robokudo/types/annotation.py#L233-L239) | **Bases:** `StampedPose`, `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 8 test

Timestamped pose annotation.

This class combines timestamped pose information with annotation functionality.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StampedPositionAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L243-L249`](../../../../../../robokudo/src/robokudo/types/annotation.py#L243-L249) | **Bases:** `StampedPosition`, `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 2 test

Timestamped position annotation.

This class combines timestamped position information with annotation functionality.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StampedTransformAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L253-L259`](../../../../../../robokudo/src/robokudo/types/annotation.py#L253-L259) | **Bases:** `StampedTransform`, `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Timestamped transform annotation.

This class combines timestamped transform information with annotation functionality.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Encoding`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L263-L273`](../../../../../../robokudo/src/robokudo/types/annotation.py#L263-L273) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

An abstract Encoding Type.

This class represents various types of encodings such as feature vectors,
latent space representations, or other variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `encoding` | `Any` | `None` | The encoded representation |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BoundingBox3DAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L277-L283`](../../../../../../robokudo/src/robokudo/types/annotation.py#L277-L283) | **Bases:** `BoundingBox3D`, `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 17 prod, 15 test

3D bounding box annotation.

This class combines 3D bounding box functionality with annotation capabilities.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CloudAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L287-L293`](../../../../../../robokudo/src/robokudo/types/annotation.py#L287-L293) | **Bases:** `Points3D`, `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 12 test

Point cloud annotation.

This class combines 3D point cloud functionality with annotation capabilities.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SpatiallyNearestAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L297-L303`](../../../../../../robokudo/src/robokudo/types/annotation.py#L297-L303) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Annotation to describe the spatially nearest object to the camera.
Supposed to be unique for an amount of objects or humans.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TextAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L307-L313`](../../../../../../robokudo/src/robokudo/types/annotation.py#L307-L313) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Text annotation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `text` | `str` | `''` | Text content of the annotation |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SIFTAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L317-L344`](../../../../../../robokudo/src/robokudo/types/annotation.py#L317-L344) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

SIFT feature annotation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `keypoints` | `list[KeyPoint]` | `field(default_factory=list)` | The SIFT keypoints. |
| `descriptors` | `Sequence[npt.NDArray[np.float32]]` | `field(default_factory=list)` | The SIFT descriptors. |

#### `SIFTAnnotation.from_cv2`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/annotation.py:L327-L341`](../../../../../../robokudo/src/robokudo/types/annotation.py#L327-L341) (15 LOC)

```python
@classmethod
def from_cv2(cls, *, keypoints: Sequence[cv2.KeyPoint], descriptors: Sequence[npt.NDArray[np.float32]]) -> SIFTAnnotation
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `keypoints`: `Sequence[cv2.KeyPoint]` — Keypoints OpenCV's SIFT detector found.
- `descriptors`: `Sequence[npt.NDArray[np.float32]]` — The SIFT descriptor of each keypoint, in the same order.

**Returns:** `SIFTAnnotation` — The annotation holding both.

**Implementation Details:**
- Key calls: `cls`, `KeyPoint.from_cv`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/sift_annotator.py:97 (SIFTAnnotator.compute)`

#### `SIFTAnnotation.cv2_keypoints`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/types/annotation.py:L343-L344`](../../../../../../robokudo/src/robokudo/types/annotation.py#L343-L344) (2 LOC)

```python
def cv2_keypoints(self) -> list[cv2.KeyPoint]
```

**Explanation:** Converts the stored RoboKudo `KeyPoint` objects in `self.keypoints` back into OpenCV `cv2.KeyPoint` instances via `[KeyPoint.to_cv(k) for k in self.keypoints]`. Currently unreferenced in production code, serving as a convenience bridge for OpenCV visualization or matching utilities.

**Returns:** `list[cv2.KeyPoint]`

**Implementation Details:**
- Key calls: `KeyPoint.to_cv`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `TSDFAnnotation`

**Source:** [`robokudo/src/robokudo/types/annotation.py:L348-L379`](../../../../../../robokudo/src/robokudo/types/annotation.py#L348-L379) | **Bases:** `Annotation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

A TSDF Volume annotation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `volume` | `o3d.pipelines.integration.ScalableTSDFVolume \| None` | `None` | The Open3D TSDF Volume object. |
| `transform` | `npt.NDArray[np.float64] \| None` | `None` | The transform from the reference frame to the object frame. |

#### `TSDFAnnotation.get_coordinate_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/annotation.py:L357-L361`](../../../../../../robokudo/src/robokudo/types/annotation.py#L357-L361) (5 LOC)

```python
def get_coordinate_frame(self) -> o3d.geometry.TriangleMesh
```

**Explanation:** Get the coordinate frame of the TSDF volume.

**Returns:** `o3d.geometry.TriangleMesh` — Returns `frame`.

**Implementation Details:**
- Key calls: `frame.transform`, `o3d.geometry.TriangleMesh.create_coordinate_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/tsdf_annotator.py:372 (TSDFAnnotator.get_visualization_geometries)`, `robokudo/src/robokudo/annotators/tsdf_annotator.py:370 (TSDFAnnotator.get_visualization_geometries)`, `robokudo/src/robokudo/annotators/tsdf_annotator.py:368 (TSDFAnnotator.get_visualization_geometries)`

#### `TSDFAnnotation.get_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/annotation.py:L363-L367`](../../../../../../robokudo/src/robokudo/types/annotation.py#L363-L367) (5 LOC)

```python
def get_mesh(self) -> o3d.geometry.TriangleMesh
```

**Explanation:** Get the mesh representation of the TSDF volume.

**Returns:** `o3d.geometry.TriangleMesh` — Returns `mesh`.

**Implementation Details:**
- Key calls: `mesh.transform`, `self.volume.extract_triangle_mesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/tsdf_annotator.py:372 (TSDFAnnotator.get_visualization_geometries)`

#### `TSDFAnnotation.get_point_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/annotation.py:L369-L373`](../../../../../../robokudo/src/robokudo/types/annotation.py#L369-L373) (5 LOC)

```python
def get_point_cloud(self) -> o3d.geometry.PointCloud
```

**Explanation:** Get the point cloud representation of the TSDF volume.

**Returns:** `o3d.geometry.PointCloud` — Returns `pcd`.

**Implementation Details:**
- Key calls: `pcd.transform`, `self.volume.extract_point_cloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/tsdf_annotator.py:368 (TSDFAnnotator.get_visualization_geometries)`

#### `TSDFAnnotation.get_voxel_point_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/annotation.py:L375-L379`](../../../../../../robokudo/src/robokudo/types/annotation.py#L375-L379) (5 LOC)

```python
def get_voxel_point_cloud(self) -> o3d.geometry.PointCloud
```

**Explanation:** Get the voxel point cloud representation of the TSDF volume.

**Returns:** `o3d.geometry.PointCloud` — Returns `pcd`.

**Implementation Details:**
- Key calls: `pcd.transform`, `self.volume.extract_voxel_point_cloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/tsdf_annotator.py:370 (TSDFAnnotator.get_visualization_geometries)`
