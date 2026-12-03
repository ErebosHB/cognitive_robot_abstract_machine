[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.foundation_pose`

- **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py) (1090 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 20 classes, 0 top-level functions, 32 total functions/methods (31 active, 0 test-only, 1 unreferenced)

## Overview

Implements `FoundationPoseAnnotator` together with its pose-update strategies (`EstimateAndTrack`, etc.), inter-frame tracking cache (`PreviousFramePoses`), and 2D/3D pose visualization (`PoseVisualization`). It matches classified `ObjectHypothesis` masks to registered `ObjectClassMesh` models, runs GPU-accelerated 6D pose estimation or temporal tracking via `FoundationPoseEstimator`, verifies track plausibility against mask bounds, and attaches camera-frame `PoseAnnotation` records.

> **Module docstring:** 6D pose estimation and tracking of classified object hypotheses whose meshes are known.

## Contents

- **Classes:** [`ObjectClassMesh`](#class-objectclassmesh) (1 methods), [`ObjectClassMeshes`](#class-objectclassmeshes) (2 methods), [`PosedObject`](#class-posedobject) (0 methods), [`PreviousFramePoses`](#class-previousframeposes) (1 methods), [`VisualizationFrame`](#class-visualizationframe) (0 methods), [`DrawableGeometryKey`](#class-drawablegeometrykey) (0 methods), [`NamedGeometry`](#class-namedgeometry) (1 methods), [`PoseVisualization`](#class-posevisualization) (8 methods), [`PoseRequest`](#class-poserequest) (0 methods), [`EstimatedPose`](#class-estimatedpose) (1 methods), [`PoseCandidate`](#class-posecandidate) (1 methods), [`PoseUpdateMode`](#class-poseupdatemode) (1 methods), [`EstimateUnposedObjects`](#class-estimateunposedobjects) (1 methods), [`EstimateAllObjects`](#class-estimateallobjects) (1 methods), [`TrackingPoseUpdateMode`](#class-trackingposeupdatemode) (2 methods), [`EstimateAndTrack`](#class-estimateandtrack) (1 methods), [`TrackPosedObjects`](#class-trackposedobjects) (1 methods), [`FoundationPoseAnnotator`](#class-foundationposeannotator) (9 methods), [`FoundationPoseAnnotator.Descriptor`](#class-foundationposeannotatordescriptor) (0 methods), [`FoundationPoseAnnotator.Descriptor.Parameters`](#class-foundationposeannotatordescriptorparameters) (1 methods)

## Classes

### Class `ObjectClassMesh`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L53-L81`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L53-L81) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 3 test

The mesh showing the objects of one class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_name` | `str` | *(required)* | Class name of the `robokudo.types.annotation.Classification` the objects are detected with. |
| `shape` | `Mesh` | *(required)* | The mesh, whose `Mesh.scale` brings file coordinates without a declared unit to meters. |

#### `ObjectClassMesh.estimator_mesh_file`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L71-L81`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L71-L81) (11 LOC)

```python
@cached_property
def estimator_mesh_file(self) -> Path
```

**Explanation:** File holding exactly the mesh of `shape`, as one mesh in meters.

**Returns:** `Path`

**Implementation Details:**
- Key calls: `Mesh.from_trimesh`, `len`, `numpy.allclose`, `trimesh.load_scene`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1000 (FoundationPoseAnnotator.object_pose)`
- Test references: `test/robokudo_test/test_foundation_pose.py:366 (test_unscaled_single_mesh_is_estimated_from_its_own_file)`, `test/robokudo_test/test_foundation_pose.py:380 (test_scaled_mesh_is_rewritten_in_meters)`, `test/robokudo_test/test_foundation_pose.py:382 (test_scaled_mesh_is_rewritten_in_meters)`, `test/robokudo_test/test_foundation_pose.py:405 (test_mesh_file_declaring_its_unit_is_rewritten_in_meters)`, `test/robokudo_test/test_foundation_pose.py:425 (test_multi_part_mesh_is_rewritten_as_one_mesh)` (+1 more)

### Class `ObjectClassMeshes`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L85-L117`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L85-L117) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The meshes of the object classes to pose, at most one per class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `meshes_by_class_name` | `dict[str, ObjectClassMesh]` | `field(default_factory=dict)` | Meshes by the name of their class. |

#### `ObjectClassMeshes.from_class_meshes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L96-L107`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L96-L107) (12 LOC)

```python
@classmethod
def from_class_meshes(cls, *, class_meshes: list[ObjectClassMesh]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_meshes`: `list[ObjectClassMesh]` — The meshes.

**Returns:** `Self` — The meshes by the name of their class.

**Implementation Details:**
- Key calls: `cls`, `DuplicateObjectClassMesh`
- Raises: `DuplicateObjectClassMesh` (If a class has more than one mesh.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:836 (FoundationPoseAnnotator.__post_init__)`

#### `ObjectClassMeshes.estimator_mesh_files`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L110-L117`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L110-L117) (8 LOC)

```python
@property
def estimator_mesh_files(self) -> list[Path]
```

**Explanation:** The file of every mesh, to hand to a pose estimator.

**Returns:** `list[Path]` — Returns `[class_mesh.estimator_mesh_file for class_mesh in self.meshes_by_class_name.values()]`.

**Implementation Details:**
- Key calls: `self.meshes_by_class_name.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:840 (FoundationPoseAnnotator.__post_init__)`
- Test references: `test/robokudo_test/test_foundation_pose.py:466 (test_estimator_loads_every_class_mesh)`

### Class `PosedObject`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L124-L144`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L124-L144) | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 5 test

An object whose pose was determined in a frame.

Posed objects are equal only to themselves.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_name` | `str` | *(required)* | Class name of the object's mesh. |
| `pose` | `Pose` | *(required)* | Pose of the mesh in the camera frame. |
| `mask_region` | `Rect` | *(required)* | The smallest rectangle containing the object's mask, in depth image pixels. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PreviousFramePoses`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L148-L191`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L148-L191) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 4 test

Objects posed in the previous frame that are not yet matched to an object of the
current frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unmatched_objects` | `list[PosedObject]` | `field(default_factory=list)` | Posed objects still available for matching. |

#### `PreviousFramePoses.take_match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L159-L191`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L159-L191) (33 LOC)

```python
def take_match(self, *, class_name: str, mask_region: Rect, minimum_overlap: float) -> Pose | None
```

**Explanation:** Associates a current-frame object detection with an unmatched pose from the previous frame by filtering `self.unmatched_objects` to the same `class_name` and scoring bounding-box IoU via `RoiComparator`. If the highest overlap meets `minimum_overlap`, pops that `PosedObject` from `self.unmatched_objects` so it cannot be reused and returns its `Pose`; otherwise returns `None`.

**Contract (Docstring):** Remove and return the pose of the unmatched object of a class whose mask region
overlaps most with a mask region of the current frame.

**Parameters:**
- `class_name`: `str` — Class name of the object of the current frame.
- `mask_region`: `Rect` — Mask region of the object of the current frame.
- `minimum_overlap`: `float` — Intersection over union below which mask regions do not match.

**Returns:** `Pose | None` — The pose of the matching object, or `None` if none overlaps enough.

**Implementation Details:**
- Key calls: `self.unmatched_objects.remove`, `overlaps.index`, `max`, `region_comparator.compute_similarity`, `RoiComparator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:704 (TrackingPoseUpdateMode.previous_frame_tracking_request)`
- Test references: `test/robokudo_test/test_foundation_pose.py:506 (test_match_takes_the_most_overlapping_object_of_the_class)`, `test/robokudo_test/test_foundation_pose.py:528 (test_match_ignores_objects_of_other_classes)`, `test/robokudo_test/test_foundation_pose.py:549 (test_match_requires_the_minimum_overlap)`

### Class `VisualizationFrame`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L197-L210`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L197-L210) | **Bases:** `Enum` | **Class references:** 4 prod, 6 test

Frame the axes and the bounding box of a posed mesh are drawn in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DrawableGeometryKey`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L213-L227`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L213-L227) | **Bases:** `StrEnum` | **Class references:** 3 prod, 2 test

Keys of a named geometry in the 3D view, as `open3d.visualization.draw` reads
them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NamedGeometry`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L231-L255`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L231-L255) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

A geometry of the 3D view with its unique name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `geometry_name` | `str` | *(required)* | Unique name of the geometry. |
| `geometry` | `open3d.geometry.Geometry3D` | *(required)* | The geometry, in the camera frame at depth image resolution. |

#### `NamedGeometry.to_drawable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L246-L255`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L246-L255) (10 LOC)

```python
def to_drawable(self) -> dict[DrawableGeometryKey, str | open3d.geometry.Geometry3D]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[DrawableGeometryKey, str | open3d.geometry.Geometry3D]` — The geometry in the form `open3d.visualization.draw` reads.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:1089 (FoundationPoseAnnotator.visualize)`

### Class `PoseVisualization`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L259-L496`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L259-L496) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 4 test

The color image and the 3D geometries showing posed meshes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_image` | `numpy_typing.NDArray[numpy.uint8]` | *(required)* | Color image in BGR channel order, drawn into. |
| `color_to_depth_ratio` | `ColorToDepthRatio` | *(required)* | Size of the depth image relative to `color_image`. |
| `camera_model` | `PinholeCameraModel` | *(required)* | Calibration of the camera at depth image resolution. |
| `frame` | `VisualizationFrame` | `VisualizationFrame.MESH` | Frame the axes and the bounding box are drawn in. |
| `center_axes_on_bounding_box` | `bool` | `False` | Whether the axes start at the center of the smallest oriented bounding box instead of the origin of the mesh, when drawn in `VisualizationFrame.MESH`. |
| `show_object_mesh` | `bool` | `False` | Whether the posed mesh is added to the 3D view. |
| `object_mesh_color` | `Color` | `field(default_factory=lambda: Color.from_rgba(red=0.6, green=0.1, blue=0.9))` | Color of the posed mesh in the 3D view. |
| `axis_length` | `float` | `0.1` | Length of the drawn axes, in meters. |
| `line_thickness` | `int` | `2` | Thickness of the lines drawn into `color_image`, in pixels. |
| `label_font_scale` | `float` | `0.6` | Scale of the label font relative to its base size. |
| `geometries` | `list[NamedGeometry]` | `field(default_factory=list)` | Named geometries of the 3D view. |

#### `PoseVisualization.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L322-L351`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L322-L351) (30 LOC)

```python
def draw(self, *, shape: Mesh, pose: Pose, label: str) -> None
```

**Explanation:** Computes the oriented bounding box and axes pose for a posed `Mesh` in camera coordinates, draws the 3D bounding-box wireframe with its text label and RGB coordinate axes onto `self.color_image`, and appends Open3D geometries (`NamedGeometry`) for the bounding box, coordinate frame, and—when `show_object_mesh` is enabled—the transformed mesh itself.

**Contract (Docstring):** Draw a posed mesh into the color image and add it to the 3D view.

**Parameters:**
- `shape`: `Mesh` — The mesh.
- `pose`: `Pose` — Pose of the mesh in the camera frame.
- `label`: `str` — Unique text identifying the object.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.geometries.append`, `NamedGeometry`, `self.posed_mesh`, `axes.transform`, `axes_pose.to_np`, `open3d.geometry.TriangleMesh.create_coordinate_frame`, `self.draw_axes`, `self.draw_bounding_box`, `self.axes_pose`, `self.bounding_box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1077 (FoundationPoseAnnotator.visualize)`
- Test references: `test/robokudo_test/test_foundation_pose.py:962 (test_nothing_is_drawn_for_an_object_behind_the_camera)`

#### `PoseVisualization.bounding_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L353-L374`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L353-L374) (22 LOC)

```python
def bounding_box(self, *, shape: Mesh, pose: Pose) -> open3d.geometry.OrientedBoundingBox
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `shape`: `Mesh` — The mesh.
- `pose`: `Pose` — Pose of the mesh in the camera frame.

**Returns:** `open3d.geometry.OrientedBoundingBox` — The bounding box of the posed mesh in `frame`.

**Implementation Details:**
- Key calls: `create_oriented_bounding_box`, `mesh_box.scale.to_np`, `box_pose.to_np`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:330 (PoseVisualization.draw)`
- Test references: `test/robokudo_test/test_foundation_pose.py:925 (test_mesh_frame_bounding_box_spans_the_mesh)`, `test/robokudo_test/test_foundation_pose.py:944 (test_smallest_bounding_box_frame_uses_the_oriented_box)`

#### `PoseVisualization.axes_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L376-L389`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L376-L389) (14 LOC)

```python
def axes_pose(self, *, shape: Mesh, pose: Pose) -> HomogeneousTransformationMatrix
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `shape`: `Mesh` — The mesh.
- `pose`: `Pose` — Pose of the mesh in the camera frame.

**Returns:** `HomogeneousTransformationMatrix` — Pose of the drawn axes in the camera frame.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:331 (PoseVisualization.draw)`

#### `PoseVisualization.draw_bounding_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L391-L419`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L391-L419) (29 LOC)

```python
def draw_bounding_box(self, *, bounding_box: open3d.geometry.OrientedBoundingBox, label: str) -> None
```

**Explanation:** Converts an Open3D `OrientedBoundingBox` into a `LineSet`, draws every edge in front of the camera in green via `draw_line`, and projects all positive-Z corners into color pixel space via `project_to_color_pixels`. Places the white `label` text at the top-left projected corner using `cv2.putText` (returning early if no corners lie in front of the camera).

**Contract (Docstring):** Draw the edges of a bounding box in front of the camera into the color image,
labeled above its top left corner.

**Parameters:**
- `bounding_box`: `open3d.geometry.OrientedBoundingBox` — Bounding box in the camera frame.
- `label`: `str` — Text drawn above the bounding box.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cv2.putText`, `int`, `self.blue_green_red_bytes`, `Color.WHITE`, `project_to_color_pixels(corners_in_front, self.camera_model, self.color_to_depth_ratio).min`, `project_to_color_pixels`, `len`, `numpy.asarray`, `self.draw_line`, `Color.GREEN` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:332 (PoseVisualization.draw)`

#### `PoseVisualization.draw_axes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L421-L446`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L421-L446) (26 LOC)

```python
def draw_axes(self, *, axes_pose: HomogeneousTransformationMatrix) -> None
```

**Explanation:** Projects and renders RGB X/Y/Z coordinate axes of `axes_pose` onto `self.color_image` using `cv2.drawFrameAxes` after verifying that the origin and all three axis endpoints have positive depth in front of the camera. Scales the pinhole `camera_model` by the inverse of `color_to_depth_ratio` so axes align accurately with the color image resolution.

**Contract (Docstring):** Draw the x, y and z axes of a pose in red, green and blue into the color image,
unless the end of an axis is not in front of the camera.

**Parameters:**
- `axes_pose`: `HomogeneousTransformationMatrix` — Pose of the axes in the camera frame.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cv2.drawFrameAxes`, `cv2.Rodrigues`, `self.camera_model.scaled`, `(axis_end_depths <= 0).any`, `axes_pose.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:333 (PoseVisualization.draw)`
- Test references: `test/robokudo_test/test_foundation_pose.py:989 (test_axes_are_drawn_in_color_image_pixels_from_the_depth_image_calibration)`, `test/robokudo_test/test_foundation_pose.py:1015 (test_axes_reaching_behind_the_camera_are_not_drawn)`

#### `PoseVisualization.draw_line`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L448-L475`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L448-L475) (28 LOC)

```python
def draw_line(self, *, start: numpy_typing.NDArray[numpy.float64], end: numpy_typing.NDArray[numpy.float64], color: Color) -> None
```

**Explanation:** Draws an anti-aliased line segment in `self.color_image` between two 3D camera-frame endpoints `start` and `end` in the specified `Color`. Skips rendering if either endpoint lies at or behind the camera plane (`z <= 0`), otherwise projects both points into color image coordinates via `project_to_color_pixels` and invokes `cv2.line`.

**Contract (Docstring):** Draw a line into the color image, unless an end of it is not in front of the
camera.

**Parameters:**
- `start`: `numpy_typing.NDArray[numpy.float64]` — Point the line starts at, in the camera frame.
- `end`: `numpy_typing.NDArray[numpy.float64]` — Point the line ends at, in the camera frame.
- `color`: `Color` — Color of the line.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cv2.line`, `int`, `self.blue_green_red_bytes`, `project_to_color_pixels`, `numpy.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:404 (PoseVisualization.draw_bounding_box)`

#### `PoseVisualization.posed_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L477-L486`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L477-L486) (10 LOC)

```python
def posed_mesh(self, *, shape: Mesh, pose: Pose) -> open3d.geometry.TriangleMesh
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `shape`: `Mesh` — The mesh.
- `pose`: `Pose` — Pose of the mesh in the camera frame.

**Returns:** `open3d.geometry.TriangleMesh` — The mesh in the camera frame, painted in `object_mesh_color`.

**Implementation Details:**
- Key calls: `posed_mesh.transform`, `pose.to_np`, `posed_mesh.paint_uniform_color`, `self.object_mesh_color.to_rgb`, `trimesh_to_o3d_mesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:349 (PoseVisualization.draw)`

#### `PoseVisualization.blue_green_red_bytes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L489-L496`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L489-L496) (8 LOC)

```python
@staticmethod
def blue_green_red_bytes(*, color: Color) -> tuple[int, int, int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `color`: `Color` — A color.

**Returns:** `tuple[int, int, int]` — The color as OpenCV byte channels in blue, green, red order.

**Implementation Details:**
- Key calls: `round`, `color.to_rgb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:417 (PoseVisualization.draw_bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:472 (PoseVisualization.draw_line)`

### Class `PoseRequest`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L503-L533`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L503-L533) | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 13 prod, 0 test

An object hypothesis whose pose is determined in the current frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_hypothesis` | `ObjectHypothesis` | *(required)* | The object hypothesis to pose. |
| `class_mesh` | `ObjectClassMesh` | *(required)* | Mesh of the class of `object_hypothesis`. |
| `object_observation` | `ObjectObservation` | *(required)* | The object hypothesis in the current frame. |
| `previous_pose` | `Pose \| None` | `None` | Known pose of the mesh in the camera frame to track from, or `None` to estimate the pose. |
| `pose_annotation` | `PoseAnnotation \| None` | `None` | Annotation of `object_hypothesis` that receives the new pose, or `None` to add a new annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EstimatedPose`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L537-L559`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L537-L559) | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 0 test

The pose determined for a `PoseRequest`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `request` | `PoseRequest` | *(required)* | The request the pose was determined for. |
| `pose` | `Pose` | *(required)* | Pose of the mesh in the camera frame. |

#### `EstimatedPose.label`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L553-L559`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L553-L559) (7 LOC)

```python
@property
def label(self) -> str
```

**Explanation:** Text identifying the posed object in visualizations.

**Returns:** `str` — Returns `f'{self.request.object_hypothesis.id}: {self.request.class_mesh.class_name}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:1080 (FoundationPoseAnnotator.visualize)`
- Test references: `test/robokudo_test/test_storage.py:339 (TestStorage.test_extra_views_krrood_fallback_for_dataclass)`

### Class `PoseCandidate`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L563-L610`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L563-L610) | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 8 prod, 0 test

An object hypothesis that can be posed, before deciding whether and how.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_hypothesis` | `ObjectHypothesis` | *(required)* | The object hypothesis. |
| `class_mesh` | `ObjectClassMesh` | *(required)* | Mesh of the class of `object_hypothesis`. |
| `object_observation` | `ObjectObservation` | *(required)* | The object hypothesis in the current frame. |
| `pose_annotation` | `PoseAnnotation \| None` | *(required)* | The latest pose annotation the object hypothesis holds, in the camera frame. |
| `previous_frame_poses` | `PreviousFramePoses` | *(required)* | Objects of the previous frame not yet matched. |

#### `PoseCandidate.to_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L593-L610`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L593-L610) (18 LOC)

```python
def to_request(self, *, previous_pose: Pose | None=None, pose_annotation: PoseAnnotation | None=None) -> PoseRequest
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `previous_pose`: `Pose | None` = `None` — Pose to track from, or `None` to estimate the pose.
- `pose_annotation`: `PoseAnnotation | None` = `None` — Annotation receiving the new pose, or `None` to add one.

**Returns:** `PoseRequest` — The request to pose the object hypothesis.

**Implementation Details:**
- Key calls: `PoseRequest`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:641 (EstimateUnposedObjects.pose_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:651 (EstimateAllObjects.pose_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:685 (TrackingPoseUpdateMode.annotation_tracking_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:711 (TrackingPoseUpdateMode.previous_frame_tracking_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:725 (EstimateAndTrack.pose_request)`

### Class `PoseUpdateMode`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L617-L629`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L617-L629) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Decides which objects get a new pose, and whether known poses are tracked or
estimated anew.

#### `PoseUpdateMode.pose_request`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L624-L629`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L624-L629) (6 LOC)

```python
@abstractmethod
def pose_request(self, *, candidate: PoseCandidate) -> PoseRequest | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `candidate`: `PoseCandidate` — The object hypothesis to decide on; a track from the previous frame removes the matching object from it.

**Returns:** `PoseRequest | None` — The request to pose it, or `None` if it gets no pose.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `robokudo.annotators.foundation_pose.EstimateUnposedObjects.pose_request`, `robokudo.annotators.foundation_pose.EstimateAllObjects.pose_request`, `robokudo.annotators.foundation_pose.EstimateAndTrack.pose_request`, `robokudo.annotators.foundation_pose.TrackPosedObjects.pose_request`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:949 (FoundationPoseAnnotator.pose_request)`

### Class `EstimateUnposedObjects`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L633-L641`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L633-L641) | **Bases:** `PoseUpdateMode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

Only objects without a `PoseAnnotation` are estimated.

#### `EstimateUnposedObjects.pose_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L638-L641`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L638-L641) (4 LOC)

```python
def pose_request(self, *, candidate: PoseCandidate) -> PoseRequest | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `PoseCandidate` — The object hypothesis to decide on; a track from the previous frame removes the matching object from it.

**Returns:** `PoseRequest | None` — The request to pose it, or `None` if it gets no pose.

**Implementation Details:**
- Key calls: `candidate.to_request`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.foundation_pose.PoseUpdateMode.pose_request`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:949 (FoundationPoseAnnotator.pose_request)`

### Class `EstimateAllObjects`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L645-L651`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L645-L651) | **Bases:** `PoseUpdateMode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

Every object is estimated, ignoring the poses it already has.

#### `EstimateAllObjects.pose_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L650-L651`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L650-L651) (2 LOC)

```python
def pose_request(self, *, candidate: PoseCandidate) -> PoseRequest | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `PoseCandidate` — The object hypothesis to decide on; a track from the previous frame removes the matching object from it.

**Returns:** `PoseRequest | None` — The request to pose it, or `None` if it gets no pose.

**Implementation Details:**
- Key calls: `candidate.to_request`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.foundation_pose.PoseUpdateMode.pose_request`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:949 (FoundationPoseAnnotator.pose_request)`

### Class `TrackingPoseUpdateMode`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L655-L711`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L655-L711) | **Bases:** `PoseUpdateMode`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A mode that tracks objects with a known pose: one from their `PoseAnnotation`
or the pose of the matching object of the previous frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `update_existing_pose_annotations` | `bool` | `False` | Whether a tracked pose overwrites the `PoseAnnotation` it was tracked from instead of being added as a new one. |
| `track_across_frames` | `bool` | `True` | Whether objects without a `PoseAnnotation` are tracked from the matching object posed in the previous frame. |
| `minimum_track_overlap` | `float` | `0.1` | Intersection over union of the mask regions below which an object does not match an object of the previous frame. |

#### `TrackingPoseUpdateMode.annotation_tracking_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L679-L692`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L679-L692) (14 LOC)

```python
def annotation_tracking_request(self, *, candidate: PoseCandidate) -> PoseRequest
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `PoseCandidate` — An object hypothesis holding a pose annotation.

**Returns:** `PoseRequest` — The request to track it from that annotation.

**Implementation Details:**
- Key calls: `candidate.to_request`, `Pose.from_xyz_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:722 (EstimateAndTrack.pose_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:737 (TrackPosedObjects.pose_request)`

#### `TrackingPoseUpdateMode.previous_frame_tracking_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L694-L711`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L694-L711) (18 LOC)

```python
def previous_frame_tracking_request(self, *, candidate: PoseCandidate) -> PoseRequest | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `PoseCandidate` — An object hypothesis without a pose annotation.

**Returns:** `PoseRequest | None` — The request to track it from the matching object of the previous frame, or `None` if there is none to track from.

**Implementation Details:**
- Key calls: `candidate.to_request`, `candidate.previous_frame_poses.take_match`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:724 (EstimateAndTrack.pose_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:738 (TrackPosedObjects.pose_request)`

### Class `EstimateAndTrack`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L715-L726`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L715-L726) | **Bases:** `TrackingPoseUpdateMode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 5 test

Objects with a known pose are tracked, the others are estimated.

#### `EstimateAndTrack.pose_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L720-L726`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L720-L726) (7 LOC)

```python
def pose_request(self, *, candidate: PoseCandidate) -> PoseRequest | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `PoseCandidate` — The object hypothesis to decide on; a track from the previous frame removes the matching object from it.

**Returns:** `PoseRequest | None` — The request to pose it, or `None` if it gets no pose.

**Implementation Details:**
- Key calls: `self.previous_frame_tracking_request`, `candidate.to_request`, `self.annotation_tracking_request`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.foundation_pose.PoseUpdateMode.pose_request`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:949 (FoundationPoseAnnotator.pose_request)`

### Class `TrackPosedObjects`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L730-L738`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L730-L738) | **Bases:** `TrackingPoseUpdateMode` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

Only objects with a known pose are tracked.

#### `TrackPosedObjects.pose_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L735-L738`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L735-L738) (4 LOC)

```python
def pose_request(self, *, candidate: PoseCandidate) -> PoseRequest | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `PoseCandidate` — The object hypothesis to decide on; a track from the previous frame removes the matching object from it.

**Returns:** `PoseRequest | None` — The request to pose it, or `None` if it gets no pose.

**Implementation Details:**
- Key calls: `self.previous_frame_tracking_request`, `self.annotation_tracking_request`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.foundation_pose.PoseUpdateMode.pose_request`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:949 (FoundationPoseAnnotator.pose_request)`

### Class `FoundationPoseAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L745-L1090`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L745-L1090) | **Bases:** `ThreadedAnnotator` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 32 test

Estimate and track the 6D pose of classified object hypotheses with masks, using the
mesh of their class.

Each posed object hypothesis gets a `PoseAnnotation` of its mesh, in the camera
frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pose_estimator` | `MeshBasedPoseEstimator` | `field(kw_only=True)` | The model estimating and tracking the poses. |
| `name` | `str` | `__qualname__` | Name of the behaviour-tree node. |
| `descriptor` | `Descriptor` | `field(default_factory=Descriptor)` | Pose estimation and visualization configuration. |
| `class_meshes` | `ObjectClassMeshes` | `field(init=False, repr=False)` | Meshes of the object classes to pose. |
| `previous_frame_objects` | `list[PosedObject]` | `field(init=False, default_factory=list, repr=False)` | Objects posed in the previous frame. |

#### `FoundationPoseAnnotator.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L829-L841`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L829-L841) (13 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initialize the threaded behaviour and hand the meshes to the pose estimator.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.class_meshes`
- Key calls: `self.pose_estimator.load_meshes`, `ObjectClassMeshes.from_class_meshes`, `super().__init__`, `super`
- Raises: `DuplicateObjectClassMesh` (If a class has more than one mesh.)

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FoundationPoseAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L845-L891`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L845-L891) (47 LOC)

```python
@catch_and_raise_to_blackboard
@record_time
def compute(self) -> Status
```

**Explanation:** Executes one full FoundationPose inference cycle inside the worker thread: builds a `ColorAndDepthFrame` from the CAS, prepares `PreviousFramePoses` from `self.previous_frame_objects`, filters all `ObjectHypothesis` annotations into `PoseRequest` items via `pose_request`, solves each pose via `object_pose`, attaches `PoseAnnotation` results via `annotate_pose`, updates `previous_frame_objects` for the next frame, and optionally invokes `visualize` before returning `Status.SUCCESS`.

**Contract (Docstring):** Pose the classified object hypotheses of the CAS and visualize the poses.

**Returns:** `Status` — `Status.SUCCESS` after processing the frame.

**Implementation Details:**
- Mutates state: `self.feedback_message`, `self.previous_frame_objects`
- Key calls: `len`, `default_timer`, `self.visualize`, `PosedObject`, `self.annotate_pose`, `EstimatedPose`, `self.object_pose`, `self.get_cas().filter_annotations_by_type`, `self.get_cas`, `self.pose_request` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 17)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_foundation_pose.py:586 (test_mode_leaves_object_without_pose)`, `test/robokudo_test/test_foundation_pose.py:613 (test_mode_estimates_object_without_pose)`, `test/robokudo_test/test_foundation_pose.py:637 (test_mode_tracks_object_from_its_pose_annotation)`, `test/robokudo_test/test_foundation_pose.py:659 (test_estimate_all_objects_ignores_existing_pose)`, `test/robokudo_test/test_foundation_pose.py:669 (test_compute_records_its_duration)` (+12 more)

#### `FoundationPoseAnnotator.color_and_depth_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L893-L914`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L893-L914) (22 LOC)

```python
def color_and_depth_frame(self) -> ColorAndDepthFrame
```

**Explanation:** Implementation defined in source.

**Returns:** `ColorAndDepthFrame` — The color and depth image of the CAS at depth image resolution.

**Implementation Details:**
- Key calls: `ColorAndDepthFrame`, `cv2.cvtColor`, `cas.require_camera_observation().effective_camera_model.scaled`, `cas.require_camera_observation`, `get_scaled_color_image_for_depth_image`, `cas.get`, `cas.get(view_name=CASViews.DEPTH_IMAGE).astype`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:852 (FoundationPoseAnnotator.compute)`
- Test references: `test/robokudo_test/test_foundation_pose.py:476 (test_frame_rejects_images_of_different_resolutions)`, `test/robokudo_test/test_foundation_pose.py:911 (visualization_of)`, `test/robokudo_test/test_foundation_pose.py:977 (test_axes_are_drawn_in_color_image_pixels_from_the_depth_image_calibration)`

#### `FoundationPoseAnnotator.pose_request`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L916-L962`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L916-L962) (47 LOC)

```python
def pose_request(self, *, object_hypothesis: ObjectHypothesis, frame: ColorAndDepthFrame, previous_frame_poses: PreviousFramePoses) -> PoseRequest | None
```

**Explanation:** Determines whether an `ObjectHypothesis` qualifies for FoundationPose estimation by requiring a non-None ROI mask, at least one `Classification` annotation (picking the highest-confidence class), and a matching mesh entry in `self.class_meshes.meshes_by_class_name`. Constructs a `PoseCandidate` with a full-frame depth-space boolean mask (`depth_image_mask`), the latest existing `PoseAnnotation` (if any), and `previous_frame_poses`, delegating final tracking-vs-estimation request selection to `pose_update_mode.pose_request`.

**Contract (Docstring):** Decide whether and how an object hypothesis gets a pose in this frame.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis` — The object hypothesis.
- `frame`: `ColorAndDepthFrame` — The current frame.
- `previous_frame_poses`: `PreviousFramePoses` — Objects of the previous frame not yet matched; a matching object is removed.

**Returns:** `PoseRequest | None` — The request to pose the object hypothesis, or `None` if it gets no pose.

**Implementation Details:**
- Key calls: `self.descriptor.parameters.pose_update_mode.pose_request`, `PoseCandidate`, `ObjectObservation`, `self.depth_image_mask`, `cas.filter_by_type`, `self.class_meshes.meshes_by_class_name.get`, `max`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:862 (FoundationPoseAnnotator.compute)`

#### `FoundationPoseAnnotator.depth_image_mask`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L964-L989`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L964-L989) (26 LOC)

```python
def depth_image_mask(self, *, object_hypothesis: ObjectHypothesis, frame: ColorAndDepthFrame) -> numpy_typing.NDArray[numpy.bool_]
```

**Explanation:** Maps an `ObjectHypothesis` ROI and its cropped color-space binary mask into depth-image pixel coordinates using `CAS.color_to_depth_ratio.depth_region`. Resizes the cropped mask with nearest-neighbor interpolation (`cv2.INTER_NEAREST`) and embeds it into a full-resolution boolean array matching `frame.depth_image.shape[:2]`, clamping slices to image bounds.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis` — Object hypothesis whose mask covers its region of interest in the color image.
- `frame`: `ColorAndDepthFrame` — The current frame.

**Returns:** `numpy_typing.NDArray[numpy.bool_]` — The mask of the object hypothesis over the whole depth image.

**Implementation Details:**
- Key calls: `numpy.zeros`, `cv2.resize(object_hypothesis.roi.mask.astype(numpy.uint8), (region.width, region.height), interpolation=cv2.INTER_NEARES`, `cv2.resize`, `object_hypothesis.roi.mask.astype`, `self.get_cas().color_to_depth_ratio.depth_region`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:955 (FoundationPoseAnnotator.pose_request)`

#### `FoundationPoseAnnotator.object_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L991-L1015`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L991-L1015) (25 LOC)

```python
def object_pose(self, *, request: PoseRequest) -> Pose | None
```

**Explanation:** Selects the target mesh file on `self.pose_estimator` and, when `request.previous_pose` is available, attempts fast temporal refinement via `pose_estimator.track_pose`. Validates the tracked result with `is_plausible_track`; if tracking succeeds and stays within the mask tolerance returns `tracked_pose`, otherwise falls back to full 6D pose registration via `pose_estimator.estimate_pose`.

**Contract (Docstring):** Track the pose of a request from its previous pose if the tracked pose is
plausible, and estimate it otherwise.

**Parameters:**
- `request`: `PoseRequest` — The object hypothesis to pose.

**Returns:** `Pose | None` — Pose of the mesh in the camera frame, or `None` if none was found.

**Implementation Details:**
- Key calls: `self.pose_estimator.estimate_pose`, `self.pose_estimator.track_pose`, `self.is_plausible_track`, `logger.debug`, `self.pose_estimator.select_mesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:873 (FoundationPoseAnnotator.compute)`

#### `FoundationPoseAnnotator.is_plausible_track`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L1017-L1038`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L1017-L1038) (22 LOC)

```python
def is_plausible_track(self, *, request: PoseRequest, tracked_pose: Pose) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `request`: `PoseRequest` — The tracked object hypothesis.
- `tracked_pose`: `Pose` — Tracked pose of the mesh in the camera frame.

**Returns:** `bool` — Whether the center of the tracked mesh lies in front of the camera and projects into the mask region, enlarged by the maximum track center offset.

**Implementation Details:**
- Key calls: `region.get_corner_points`, `(tracked_pose.homogeneous_matrix @ mesh_center).to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1007 (FoundationPoseAnnotator.object_pose)`

#### `FoundationPoseAnnotator.annotate_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L1040-L1054`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L1040-L1054) (15 LOC)

```python
def annotate_pose(self, *, estimated_pose: EstimatedPose) -> None
```

**Explanation:** Write an estimated pose into the pose annotation of its request, adding one if the
request has none.

**Parameters:**
- `estimated_pose`: `EstimatedPose` — The estimated pose.

**Returns:** `None`

**Implementation Details:**
- Key calls: `estimated_pose.pose.orientation.to_np().tolist`, `estimated_pose.pose.orientation.to_np`, `estimated_pose.pose.position.to_np()[:3].tolist`, `estimated_pose.pose.position.to_np`, `self.get_class_name`, `PoseAnnotation`, `request.object_hypothesis.annotations.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:876 (FoundationPoseAnnotator.compute)`

#### `FoundationPoseAnnotator.visualize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L1056-L1090`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L1056-L1090) (35 LOC)

```python
def visualize(self, *, frame: ColorAndDepthFrame, estimated_poses: list[EstimatedPose]) -> None
```

**Explanation:** Constructs a `PoseVisualization` over a copy of `CASViews.COLOR_IMAGE`, renders bounding boxes, coordinate frames, and optional object meshes for every `EstimatedPose`, appends `CASViews.CLOUD` if present, and publishes both the annotated image and drawable Open3D geometry dictionaries to the annotator output struct.

**Contract (Docstring):** Show the posed meshes in the color image and, with the point cloud of the CAS, in
the 3D view.

**Parameters:**
- `frame`: `ColorAndDepthFrame` — The current frame.
- `estimated_poses`: `list[EstimatedPose]` — The poses of this frame.

**Returns:** `None`

**Implementation Details:**
- Key calls: `output.set_geometries`, `geometry.to_drawable`, `output.set_image`, `self.get_annotator_output_struct`, `visualization.geometries.append`, `NamedGeometry`, `visualization.draw`, `PoseVisualization`, `cas.get_copy`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:886 (FoundationPoseAnnotator.compute)`

### Class `FoundationPoseAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L754-L800`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L754-L800) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FoundationPoseAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L755-L795`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L755-L795) | **Class references:** 1 prod, 0 test

#### `FoundationPoseAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose.py:L756-L795`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose.py#L756-L795) (40 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes default pose-estimation and visualization parameters for `FoundationPoseAnnotator`, including an empty `class_meshes` list, `EstimateAndTrack()` as `pose_update_mode`, `maximum_track_center_offset = 0.25`, `depth_units_per_meter = 1000.0`, `VisualizationFrame.MESH`, `center_axes_on_bounding_box = False`, and `visualize_object_mesh = False`.

**Contract (Docstring):** Set the default pose estimation and visualization settings.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.center_axes_on_bounding_box`, `self.class_meshes`, `self.depth_units_per_meter`, `self.maximum_track_center_offset`, `self.pose_update_mode`, `self.visualization_frame`, `self.visualize_object_mesh`
- Key calls: `EstimateAndTrack`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
