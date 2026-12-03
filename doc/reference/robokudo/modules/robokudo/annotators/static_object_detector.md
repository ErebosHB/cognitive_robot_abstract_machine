[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.static_object_detector`

- **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py) (573 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 4 classes, 0 top-level functions, 11 total functions/methods (10 active, 0 test-only, 1 unreferenced)

## Overview

Implements `StaticObjectDetectorAnnotator`, which creates `ObjectHypothesis` annotations either from a fixed 2D bounding-box configuration (`StaticObjectMode.BOUNDING_BOX`) or by projecting `PredefinedObject` bodies from the shared `semantic_digital_twin` world (`StaticObjectMode.WORLD_DESCRIPTOR`) into the camera frame, with optional pose, 3D bounding-box, and mask generation.

> **Module docstring:** Robokudo Static Object Detector Module

This module provides functionality for detecting objects at predefined locations
using either manually configured bounding boxes or a world descriptor.
The detector can create object hypotheses with poses, masks, and class labels.

> **Note:**
   All poses are defined relative to the camera frame by default unless pose_in_world_coordinates is True.

## Contents

- **Classes:** [`StaticObjectMode`](#class-staticobjectmode) (0 methods), [`StaticObjectDetectorAnnotator`](#class-staticobjectdetectorannotator) (10 methods), [`StaticObjectDetectorAnnotator.Descriptor`](#class-staticobjectdetectorannotatordescriptor) (0 methods), [`StaticObjectDetectorAnnotator.Descriptor.Parameters`](#class-staticobjectdetectorannotatordescriptorparameters) (1 methods)

## Classes

### Class `StaticObjectMode`

**Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L70-L72`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L70-L72) | **Bases:** `Enum` | **Class references:** 6 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StaticObjectDetectorAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L75-L573`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L75-L573) | **Bases:** `BaseAnnotator` | **Class references:** 9 prod, 12 test

Find a cluster based on a preconfigured Bounding Box, Pose and Class name.

This annotator can:

* Create object hypotheses at fixed locations using manual bounding box coordinates
* Read predefined objects from the shared world to automatically infer bounding boxes
* Generate pose annotations in either camera or world coordinates
* Create masks for the detected regions

> **Note:**
   The detector supports both Euler angles and quaternions for rotation specification.
   Parameters can be dynamically reconfigured through ROS dynamic reconfigure.

#### `StaticObjectDetectorAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L156-L174`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L156-L174) (19 LOC)

```python
def __init__(self, name: str='StaticObjectDetector', descriptor: StaticObjectDetectorAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Default construction. Minimal one-time init!

**Parameters:**
- `name`: `str` = `'StaticObjectDetector'` — Name of the annotator instance
- `descriptor`: `StaticObjectDetectorAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.camera_model`, `self.cloud`, `self.color`, `self.depth`, `self.object_bodies_by_name`, `self.object_body`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `StaticObjectDetectorAnnotator.detect_from_bb_descriptor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L176-L206`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L176-L206) (31 LOC)

```python
def detect_from_bb_descriptor(self, *, color_rgb: npt.NDArray) -> ObjectHypothesis
```

**Explanation:** Constructs a single `ObjectHypothesis` (`id = "0"`) from the descriptor's hardcoded 2D bounding box coordinates, extracts its 3D point cloud via `get_cloud_from_2d_bb_roi(color_rgb=color_rgb)`, optionally populates an all-255 ROI mask when `create_mask` is enabled, and attaches a `Classification` annotation for `descriptor.parameters.class_name`.

**Contract (Docstring):** Detect objects using the configured bounding box.

**Parameters:**
- `color_rgb`: `npt.NDArray` — Image in RGB order

**Returns:** `ObjectHypothesis`

**Implementation Details:**
- Key calls: `self.add_classification_annotation`, `np.ones`, `self.get_cloud_from_2d_bb_roi`, `self.get_class_name`, `str`, `ObjectHypothesis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:440 (StaticObjectDetectorAnnotator.update)`
- Test references: `test/robokudo_test/test_static_object_detector.py:234 (test_renamed_bounding_box_detection_names_detector_class)`

#### `StaticObjectDetectorAnnotator._body_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L209-L213`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L209-L213) (5 LOC)

```python
@staticmethod
def _body_name(*, body: Body) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body`

**Returns:** `str` — The name of *body* without its prefix.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:257 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/annotators/static_object_detector.py:285 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/annotators/static_object_detector.py:328 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/annotators/static_object_detector.py:394 (StaticObjectDetectorAnnotator.update)`

#### `StaticObjectDetectorAnnotator._select_body_shape_collection`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L216-L226`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L216-L226) (11 LOC)

```python
@staticmethod
def _select_body_shape_collection(*, body: Body) -> ShapeCollection | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body`

**Returns:** `ShapeCollection | None` — The collision shapes of *body*, or its visual shapes if it has no collision shapes, or `None` if it has neither.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:253 (StaticObjectDetectorAnnotator.detect_from_body)`

#### `StaticObjectDetectorAnnotator.detect_from_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L228-L331`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L228-L331) (104 LOC)

```python
def detect_from_body(self, *, body: Body, object_id: int=0, camera_T_world: HomogeneousTransformationMatrix | None=None) -> ObjectHypothesis | None
```

**Explanation:** Projects a `semantic_digital_twin` `Body` into camera coordinates using `camera_T_world @ body.global_transform` and its collision/visual shape bounds (`_select_body_shape_collection`), returning `None` if the body has no shapes or its 2D projected bounding rectangle lies completely outside the image. Clamps the 2D ROI to image bounds, optionally creates `PoseAnnotation` and `BoundingBox3DAnnotation` records in camera coordinates, attaches a `Classification` named after the body, and links `object_knowledge = body`.

**Contract (Docstring):** Create a camera-relative hypothesis from the body's collision or visual bounds.

**Parameters:**
- `body`: `Body` — Body whose geometry supplies the bounding box.
- `object_id`: `int` = `0` — Identifier assigned to the hypothesis.
- `camera_T_world`: `HomogeneousTransformationMatrix | None` = `None` — Sampled transform from world into optical coordinates.

**Returns:** `ObjectHypothesis | None` — Hypothesis, or `None` when geometry is absent or outside the image.

**Implementation Details:**
- Key calls: `self.add_classification_annotation`, `self._body_name`, `BoundingBox3DAnnotation`, `self.get_class_name`, `Pose`, `object_hypothesis.annotations.append`, `PoseAnnotation`, `camera_T_bounding_box.quaternion.to_np().tolist`, `camera_T_bounding_box.quaternion.to_np`, `camera_T_bounding_box.position.to_np()[:3].tolist` (+15 more)
- Raises: `CameraObservationMissing` (If no transform or camera observation is available.); `CameraPoseMissing` (If the observation has no sampled camera pose.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:347 (StaticObjectDetectorAnnotator.detect_from_body_base)`
- Test references: `test/robokudo_test/test_static_object_detector.py:193 (test_body_detection_transforms_offset_bounding_box_into_camera_frame)`, `test/robokudo_test/test_static_object_detector.py:191 (test_body_detection_transforms_offset_bounding_box_into_camera_frame)`, `test/robokudo_test/test_static_object_detector.py:249 (test_renamed_body_detection_names_detector_class)`

#### `StaticObjectDetectorAnnotator.detect_from_body_base`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L333-L353`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L333-L353) (21 LOC)

```python
def detect_from_body_base(self, *, camera_T_world: HomogeneousTransformationMatrix | None=None) -> list[ObjectHypothesis]
```

**Explanation:** Detect configured bodies using their world-descriptor geometry.

**Parameters:**
- `camera_T_world`: `HomogeneousTransformationMatrix | None` = `None` — Sampled transform from world into optical coordinates.

**Returns:** `list[ObjectHypothesis]` — Hypotheses for visible configured bodies.

**Implementation Details:**
- Key calls: `self.object_bodies_by_name.get`, `self.detect_from_body`, `object_hypotheses.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:445 (StaticObjectDetectorAnnotator.update)`

#### `StaticObjectDetectorAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L356-L502`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L356-L502) (147 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Loads `CASViews.COLOR_IMAGE`, `CASViews.DEPTH_IMAGE`, and `CASViews.CLOUD`, and dispatches according to `descriptor.parameters.mode` (`BOUNDING_BOX` via `detect_from_bb_descriptor`, `WORLD_DESCRIPTOR` by indexing `PredefinedObject` bodies in `self.world`, verifying all `class_names` exist and resolving `camera_T_world` before calling `detect_from_body_base`, or raising `UnknownMode`). Appends generated hypotheses to `CAS.annotations`, draws red ROI rectangles with point-count labels on a color image copy, and updates visualizer outputs.

**Contract (Docstring):** Process current scene to detect configured static objects.

Steps:

* Gets current color image, depth image and point cloud
* If using a world descriptor, validates object class exists
* Scales color image to match depth image
* Creates object hypothesis with:

  * Bounding box from configuration or world descriptor
  * Pose annotation if enabled
  * Point cloud from ROI
  * Mask if enabled

**Returns:** `Status` — SUCCESS if detection completed, FAILURE if required transforms not found

**Implementation Details:**
- Mutates state: `self.camera_model`, `self.cloud`, `self.color`, `self.depth`, `self.feedback_message`, `self.object_bodies_by_name`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `cv2.putText`, `len`, `cv2.rectangle`, `self.get_annotator_output_struct().set_geometries`, `copy.deepcopy`, `self.get_cas().annotations.extend`, `self.get_cas` (+15 more)
- Raises: `ColorToDepthRatioMissing` (If color-to-depth ratio is not set); `UnknownMode` (If the configured static object mode is unsupported)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

#### `StaticObjectDetectorAnnotator.add_classification_annotation`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L505-L518`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L505-L518) (14 LOC)

```python
@classmethod
def add_classification_annotation(cls, *, object_hypothesis: ObjectHypothesis, class_name: str) -> None
```

**Explanation:** Add a classification annotation to the given object hypothesis.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis` — The object hypothesis to annotate.
- `class_name`: `str` — The name of the annotation class.

**Returns:** `None`

**Implementation Details:**
- Key calls: `object_hypothesis.annotations.append`, `cls.get_class_name`, `Classification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:202 (StaticObjectDetectorAnnotator.detect_from_bb_descriptor)`, `robokudo/src/robokudo/annotators/static_object_detector.py:327 (StaticObjectDetectorAnnotator.detect_from_body)`
- Test references: `test/robokudo_test/test_annotation_source.py:129 (test_static_object_detector_classification_names_detector_class)`

#### `StaticObjectDetectorAnnotator.get_rotation_list_based_on_parameters`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L520-L545`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L520-L545) (26 LOC)

```python
def get_rotation_list_based_on_parameters(self, *, rotation_x: float, rotation_y: float, rotation_z: float, rotation_w: float) -> list[float]
```

**Explanation:** Unreferenced legacy helper that interprets `(rotation_x, rotation_y, rotation_z, rotation_w)` either as Euler angles (converting via `get_rotation_matrix_from_euler_angles` and `get_quaternion_from_rotation_matrix` when `pose_use_euler_angles` is true) or directly as a 4-element `[x, y, z, w]` quaternion list.

**Contract (Docstring):** Return a quaternion based on the parametrization of the Annotator.

**Parameters:**
- `rotation_x`: `float` — rotation about x-axis
- `rotation_y`: `float` — rotation about y-axis
- `rotation_z`: `float` — rotation about z-axis
- `rotation_w`: `float` — rotation about w-axis

**Returns:** `list[float]` — 4-dim list with Quaternion

**Implementation Details:**
- Key calls: `get_rotation_matrix_from_euler_angles`, `list`, `get_quaternion_from_rotation_matrix`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StaticObjectDetectorAnnotator.get_cloud_from_2d_bb_roi`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L547-L573`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L547-L573) (27 LOC)

```python
def get_cloud_from_2d_bb_roi(self, *, color_rgb: npt.NDArray) -> open3d.geometry.PointCloud
```

**Explanation:** Maps the descriptor's color-space 2D bounding box into depth pixel coordinates via `CAS.color_to_depth_ratio.depth_region`, builds a binary uint8 mask filled with 255 inside `[top:bottom, left:right]`, and back-projects the masked RGB-D region into an Open3D `PointCloud` via `get_cloud_from_rgb_depth_and_mask`.

**Contract (Docstring):** Build the point cloud of the depth measurements inside the configured bounding
box.

**Parameters:**
- `color_rgb`: `npt.NDArray` — The color image in RGB order, scaled to the depth image resolution.

**Returns:** `open3d.geometry.PointCloud` — The colored point cloud of the depth measurements inside the box.

**Implementation Details:**
- Key calls: `get_cloud_from_rgb_depth_and_mask`, `np.zeros_like`, `self.get_cas().color_to_depth_ratio.depth_region(region=box).get_corner_points`, `self.get_cas().color_to_depth_ratio.depth_region`, `self.get_cas`, `Rect`, `Point2D`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:186 (StaticObjectDetectorAnnotator.detect_from_bb_descriptor)`
- Test references: `test/robokudo_test/test_static_object_detector.py:83 (test_bounding_box_cloud_covers_box_on_depth_resolution)`

### Class `StaticObjectDetectorAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L91-L154`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L91-L154) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for the StaticObjectDetectorAnnotator.

Defines all configurable parameters including:

* Bounding box dimensions and position
* Object knowledge database settings
* Pose generation options
* Coordinate frame settings

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StaticObjectDetectorAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L103-L151`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L103-L151) | **Class references:** 1 prod, 0 test

Parameters controlling the static object detection behavior.

#### `StaticObjectDetectorAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/static_object_detector.py:L108-L151`](../../../../../../robokudo/src/robokudo/annotators/static_object_detector.py#L108-L151) (44 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Configures parameters for `StaticObjectDetectorAnnotator`: fixed 2D box coordinates (`bounding_box_x/y = 1`, `width/height = 10`), detection `mode = StaticObjectMode.BOUNDING_BOX`, single `class_name = "unknown"` for box mode, `class_names = []` for `WORLD_DESCRIPTOR` mode, optional `create_pose_annotation` and `create_bounding_box_annotation` toggles, and `create_mask = True`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.bounding_box_height`, `self.bounding_box_width`, `self.bounding_box_x`, `self.bounding_box_y`, `self.class_name`, `self.class_names`, `self.create_bounding_box_annotation`, `self.create_mask`, `self.create_pose_annotation`, `self.mode`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
