[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.human_and_pose`

- **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py) (527 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 0 top-level functions, 14 total functions/methods (13 active, 0 test-only, 1 unreferenced)

## Overview

Implements `HumanAndPoseAnnotator`, a threaded Ultralytics YOLO-pose detector that produces `HumanHypothesis` annotations with person `Classification` labels and 2D `KeypointAnnotation` skeletons. When depth processing (`global_with_depth`) is enabled, it extracts truncated RGB-D box point clouds, optional shrunk core clouds, and per-keypoint disc point clouds.

> **Module docstring:** Human detection with body keypoint estimation.

Detects humans with a YOLO pose model and annotates each one as a human hypothesis that
carries a person classification and its 2D body keypoints. With depth, each hypothesis
also gets the point cloud of its bounding box and, optionally, one point cloud per
clearly visible keypoint.

> **Note:**
   The model needs the packages of RoboKudo's optional `dev` extra.

## Contents

- **Classes:** [`PoseKeypoint`](#class-posekeypoint) (0 methods), [`DepthFrame`](#class-depthframe) (4 methods), [`HumanAndPoseAnnotator`](#class-humanandposeannotator) (9 methods), [`HumanAndPoseAnnotator.Descriptor`](#class-humanandposeannotatordescriptor) (0 methods), [`HumanAndPoseAnnotator.Descriptor.Parameters`](#class-humanandposeannotatordescriptorparameters) (1 methods)

## Classes

### Class `PoseKeypoint`

**Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L58-L79`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L58-L79) | **Bases:** `IntEnum` | **Class references:** 0 prod, 7 test

Index of each body keypoint in the keypoints a YOLO pose model reports.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DepthFrame`

**Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L86-L177`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L86-L177) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The depth measurements point clouds are built from, with matching color.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth_image` | `npt.NDArray[np.uint16]` | *(required)* | The depth image. |
| `rgb_image` | `npt.NDArray[np.uint8]` | *(required)* | The color image in RGB order, scaled to the depth image resolution. |
| `color_to_depth_ratio` | `ColorToDepthRatio` | *(required)* | Size of the depth image relative to the color image. |
| `camera_model` | `PinholeCameraModel` | *(required)* | Projection model at the depth image resolution. |

#### `DepthFrame.mask_foreground`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L112-L116`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L112-L116) (5 LOC)

```python
@classproperty
def mask_foreground(cls) -> int
```

**Explanation:** Value of the pixels a point cloud is built from in a depth mask.

**Returns:** `int` — Returns `255`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:133 (DepthFrame.box_cloud)`, `robokudo/src/robokudo/annotators/human_and_pose.py:153 (DepthFrame.disc_cloud)`, `robokudo/src/robokudo/annotators/human_and_pose.py:175 (DepthFrame._masked_cloud)`

#### `DepthFrame.box_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L118-L134`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L118-L134) (17 LOC)

```python
def box_cloud(self, *, box: Rect, depth_truncate: float) -> open3d.geometry.PointCloud
```

**Explanation:** Build the point cloud of the depth measurements inside a box.

**Parameters:**
- `box`: `Rect` — The box in color image pixels.
- `depth_truncate`: `float` — Distance in meters beyond which measurements are left out.

**Returns:** `open3d.geometry.PointCloud` — The colored point cloud of the depth measurements inside the box.

**Implementation Details:**
- Key calls: `self._masked_cloud`, `np.zeros_like`, `self.color_to_depth_ratio.depth_region(region=box).get_corner_points`, `self.color_to_depth_ratio.depth_region`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:436 (HumanAndPoseAnnotator._hypothesis)`, `robokudo/src/robokudo/annotators/human_and_pose.py:443 (HumanAndPoseAnnotator._hypothesis)`

#### `DepthFrame.disc_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L136-L156`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L136-L156) (21 LOC)

```python
def disc_cloud(self, *, x: float, y: float, radius: int) -> open3d.geometry.PointCloud
```

**Explanation:** Build the point cloud of the depth measurements inside a disc.

**Parameters:**
- `x`: `float` — Horizontal disc center in color image pixels.
- `y`: `float` — Vertical disc center in color image pixels.
- `radius`: `int` — Disc radius in depth image pixels.

**Returns:** `open3d.geometry.PointCloud` — The colored point cloud of the depth measurements inside the disc.

**Implementation Details:**
- Key calls: `self._masked_cloud`, `cv2.circle`, `np.zeros_like`, `self.color_to_depth_ratio.depth_pixel`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:497 (HumanAndPoseAnnotator._keypoint_clouds)`

#### `DepthFrame._masked_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L158-L177`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L158-L177) (20 LOC)

```python
def _masked_cloud(self, *, mask: npt.NDArray[np.uint8], **cloud_settings: float) -> open3d.geometry.PointCloud
```

**Explanation:** Build the point cloud of the depth measurements a mask marks.

**Parameters:**
- `mask`: `npt.NDArray[np.uint8]` — Mask on the depth image whose pixels with value `mask_foreground` the cloud is built from.
- `**cloud_settings`: `float` — Further settings of `robokudo.utils.o3d_helper.get_cloud_from_rgb_depth_and_mask`.

**Returns:** `open3d.geometry.PointCloud` — The colored point cloud of the depth measurements inside the mask.

**Implementation Details:**
- Key calls: `get_cloud_from_rgb_depth_and_mask`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:134 (DepthFrame.box_cloud)`, `robokudo/src/robokudo/annotators/human_and_pose.py:156 (DepthFrame.disc_cloud)`

### Class `HumanAndPoseAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L183-L527`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L183-L527) | **Bases:** `ThreadedAnnotator` | **Class references:** 0 prod, 16 test

Detects humans with a YOLO pose model and annotates them with their keypoints.

#### `HumanAndPoseAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L285-L294`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L285-L294) (10 LOC)

```python
def __init__(self, name: str='HumanAndPoseAnnotator', descriptor: HumanAndPoseAnnotator.Descriptor | None=None) -> None
```

**Explanation (Inherited from `robokudo.annotators.core.ThreadedAnnotator.__init__`):** Initialize the ThreadedAnnotator.

Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` = `'HumanAndPoseAnnotator'` — Name of the annotator instance
- `descriptor`: `HumanAndPoseAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.model`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `HumanAndPoseAnnotator.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L296-L311`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L296-L311) (16 LOC)

```python
def setup(self, **kwargs: Any) -> bool
```

**Explanation:** Extends `ThreadedAnnotator.setup` by loading the pose model from
`Descriptor.Parameters.models_directory`, creating that directory if it
does not exist, and, if configured, warming the model up.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `bool` — Returns `super().setup(**kwargs)`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.model`
- Key calls: `super().setup`, `super`, `self._predict`, `np.zeros`, `YOLO`, `str`, `parameters.models_directory.mkdir`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.setup, Behaviour.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.annotators.core.BaseAnnotator.setup`, `Behaviour.setup`
- Test references: `test/robokudo_test/test_yolo/test_human_and_pose.py:257 (test_pretrained_model_is_loaded_from_models_directory)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:267 (test_setup_creates_models_directory)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:278 (test_setup_warms_model_up_on_blank_image)`

#### `HumanAndPoseAnnotator._predict`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L313-L331`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L313-L331) (19 LOC)

```python
def _predict(self, *, image: npt.NDArray[np.uint8]) -> Results
```

**Explanation:** Run the pose model on an image with the configured confidence threshold and non-
maximum suppression overlap.

**Parameters:**
- `image`: `npt.NDArray[np.uint8]` — The color image to detect humans in.

**Returns:** `Results` — The humans the model detects in the image, with their bounding boxes, confidences and keypoints.

**Implementation Details:**
- Key calls: `self.model.predict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:310 (HumanAndPoseAnnotator.setup)`, `robokudo/src/robokudo/annotators/human_and_pose.py:347 (HumanAndPoseAnnotator.compute)`

#### `HumanAndPoseAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L334-L357`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L334-L357) (24 LOC)

```python
@record_time
def compute(self) -> Status
```

**Explanation:** Detect humans in the color image of the CAS and add one human hypothesis with
its keypoints per detection to the CAS.

**Returns:** `Status` — `Status.SUCCESS` once the hypotheses are added.

**Implementation Details:**
- Key calls: `self._visualize`, `self.get_cas().annotations.extend`, `self.get_cas`, `self._hypothesis`, `range`, `len`, `self._predict`, `self.get_cas().get`, `self._depth_frame`
- Raises: `NotAPoseModelException` (If the model reports no keypoints for a detection.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 19)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_yolo/test_human_and_pose.py:300 (test_person_becomes_human_hypothesis_classified_as_person)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:324 (test_renamed_annotator_hypothesis_and_annotations_name_its_class)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:343 (test_hypothesis_region_is_person_bounding_box)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:360 (test_each_person_is_identified_by_its_detection_index)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:377 (test_hypothesis_carries_two_dimensional_keypoints_in_pixels)` (+14 more)

#### `HumanAndPoseAnnotator._depth_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L359-L379`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L359-L379) (21 LOC)

```python
def _depth_frame(self) -> DepthFrame
```

**Explanation:** Collect the depth measurements of the CAS and scale the color image and the
camera model to the depth image resolution.

**Returns:** `DepthFrame` — The depth measurements of the CAS with the matching color image.

**Implementation Details:**
- Key calls: `DepthFrame`, `cas.get`, `cv2.cvtColor`, `cas.require_camera_observation().effective_camera_model.scaled`, `cas.require_camera_observation`, `get_scaled_color_image_for_depth_image`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:346 (HumanAndPoseAnnotator.compute)`

#### `HumanAndPoseAnnotator._hypothesis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L381-L458`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L381-L458) (78 LOC)

```python
def _hypothesis(self, *, result: Results, index: int, depth_frame: DepthFrame | None) -> HumanHypothesis
```

**Explanation:** Converts a single Ultralytics YOLO detection at `index` into a `HumanHypothesis`, raising `NotAPoseModelException` if `result.keypoints` is `None`. Extracts the bounding box (applying optional shrinking via `_shrink_box`), appends person `Classification` and 2D `KeypointAnnotation` (`KeypointKind.IMAGE_POSITION`), and when `depth_frame` is supplied builds the hypothesis box point cloud (`depth_frame.box_cloud`), optional shrunk `CloudAnnotation`, and optional per-keypoint 3D `KeypointAnnotation` (`KeypointKind.POINT_CLOUD`).

**Contract (Docstring):** Turn one detection into a human hypothesis classified as a person and annotated
with its 2D keypoints, and, with depth, with its point clouds.

**Parameters:**
- `result`: `Results` — The detections of the pose model on the color image.
- `index`: `int` — Index of the detection in the result, which becomes the id of the hypothesis.
- `depth_frame`: `DepthFrame | None` — The depth measurements to build point clouds from, or None to build none.

**Returns:** `HumanHypothesis` — The human hypothesis of the detection.

**Implementation Details:**
- Key calls: `hypothesis.annotations.append`, `KeypointAnnotation`, `self.get_class_name`, `self._keypoint_clouds`, `CloudAnnotation`, `depth_frame.box_cloud`, `BodyKeypoint`, `result.keypoints.data[index].cpu().numpy().tolist`, `result.keypoints.data[index].cpu().numpy`, `result.keypoints.data[index].cpu` (+8 more)
- Raises: `NotAPoseModelException` (If the model reports no keypoints.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:350 (HumanAndPoseAnnotator.compute)`

#### `HumanAndPoseAnnotator._shrink_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L460-L476`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L460-L476) (17 LOC)

```python
def _shrink_box(self, *, box: Rect) -> Rect
```

**Explanation:** Shrink a box around its center by
`Descriptor.Parameters.shrink_bounding_box` of its width and height.

**Parameters:**
- `box`: `Rect` — The box in color image pixels.

**Returns:** `Rect` — The shrunk box in color image pixels.

**Implementation Details:**
- Key calls: `Rect.from_corner_points`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:406 (HumanAndPoseAnnotator._hypothesis)`

#### `HumanAndPoseAnnotator._keypoint_clouds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L478-L508`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L478-L508) (31 LOC)

```python
def _keypoint_clouds(self, *, keypoints: list[BodyKeypoint], depth_frame: DepthFrame) -> list[BodyKeypointCloud]
```

**Explanation:** Builds a list of `BodyKeypointCloud` entries for a detected human by extracting a circular depth-image disc point cloud (`depth_frame.disc_cloud`) of radius `keypoint_masking_radius` around each keypoint whose confidence meets `keypoint_confidence_threshold_for_clouds`, and substituting an empty Open3D `PointCloud` for lower-confidence keypoints.

**Contract (Docstring):** Build a point cloud from the disc of
`Descriptor.Parameters.keypoint_masking_radius` around each keypoint.

**Parameters:**
- `keypoints`: `list[BodyKeypoint]` — The body keypoints of one human.
- `depth_frame`: `DepthFrame` — The depth measurements to build the clouds from.

**Returns:** `list[BodyKeypointCloud]` — The cloud around each keypoint, empty for keypoints below `Descriptor.Parameters.keypoint_confidence_threshold_for_clouds`.

**Implementation Details:**
- Key calls: `BodyKeypointCloud`, `depth_frame.disc_cloud`, `open3d.geometry.PointCloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:452 (HumanAndPoseAnnotator._hypothesis)`

#### `HumanAndPoseAnnotator._visualize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L510-L527`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L510-L527) (18 LOC)

```python
def _visualize(self, *, result: Results, hypotheses: list[HumanHypothesis]) -> None
```

**Explanation:** Output the color image with the detections drawn by the model and, if any
hypothesis has one, the point clouds of the hypotheses merged into one.

**Parameters:**
- `result`: `Results` — The detections of the pose model on the color image.
- `hypotheses`: `list[HumanHypothesis]` — The human hypotheses made from the detections.

**Returns:** `None`

**Implementation Details:**
- Key calls: `len`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `concatenate_clouds`, `self.get_annotator_output_struct().set_image`, `result.plot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:356 (HumanAndPoseAnnotator.compute)`

### Class `HumanAndPoseAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L188-L283`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L188-L283) | **Bases:** `ThreadedAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Descriptor for the HumanAndPoseAnnotator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HumanAndPoseAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L193-L283`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L193-L283) | **Class references:** 0 prod, 0 test

Parameters for the HumanAndPoseAnnotator.

#### `HumanAndPoseAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/human_and_pose.py:L198-L283`](../../../../../../robokudo/src/robokudo/annotators/human_and_pose.py#L198-L283) (86 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes all detection, depth-projection, keypoint-cloud, and model-warmup parameters for `HumanAndPoseAnnotator`, defaulting to `yolov8n-pose.pt` inside the package's `models` directory, `person_class_name = "person"`, `confidence_threshold = 0.7`, `non_maximum_suppression_overlap = 0.5`, `global_with_depth = False`, optional box shrinking (`shrink_bounding_box`, `shrink_as_annotation`), keypoint disc cloud controls (`keypoint_confidence_threshold_for_clouds = 0.6`, `keypoint_masking_radius = 6`), `warmup_annotator = True`, and `depth_truncate = 3.5` m.

**Contract (Docstring):** Default parameters: a pretrained ultralytics pose model inside
`models_directory`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.confidence_threshold`, `self.depth_truncate`, `self.generate_clouds_for_keypoints`, `self.global_with_depth`, `self.keypoint_confidence_threshold_for_clouds`, `self.keypoint_masking_radius`, `self.models_directory`, `self.non_maximum_suppression_overlap`, `self.person_class_name`, `self.pretrained_model` ...
- Key calls: `ModuleLoader.get_module_path`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
