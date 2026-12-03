[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.yolo_annotator`

- **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py) (572 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 0 top-level functions, 19 total functions/methods (18 active, 0 test-only, 1 unreferenced)

## Overview

Implements `YoloAnnotator`, a threaded Ultralytics YOLO object detector with optional Segment Anything (`mobile_sam.pt`) precision mask segmentation, mask erosion, RGB-D cluster point-cloud generation, and IoU-based classification of pre-existing `ObjectHypothesis` instances (`classify_existing_hypotheses`). Emits `HumanHypothesis` for person detections and `ObjectHypothesis` for other classes.

> **Module docstring:** Object detection with YOLO models.

Every detection becomes an object hypothesis, or a human hypothesis for the `person`
class, that carries the detected class as a classification. Optionally:

* *Precision mode* refines each hypothesis mask with the Segment Anything Model (SAM)
  instead of filling the whole bounding box.
* Existing object hypotheses that overlap a detection are classified instead of being
  duplicated by a new hypothesis.

> **Note:**
   The models need the packages of RoboKudo's optional `dev` extra.

## Contents

- **Classes:** [`YoloDetection`](#class-yolodetection) (0 methods), [`AnnotatedDetection`](#class-annotateddetection) (0 methods), [`YoloAnnotator`](#class-yoloannotator) (16 methods), [`YoloAnnotator.Descriptor`](#class-yoloannotatordescriptor) (0 methods), [`YoloAnnotator.Descriptor.Parameters`](#class-yoloannotatordescriptorparameters) (3 methods)

## Classes

### Class `YoloDetection`

**Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L58-L71`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L58-L71) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

An object the YOLO model detected in the detection image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `classification` | `Classification` | *(required)* | The detected class and the confidence of the detection. |
| `bounding_box` | `Rect` | *(required)* | The bounding box of the detected object, in detection image pixels. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AnnotatedDetection`

**Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L75-L93`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L75-L93) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A detection together with the object hypothesis it annotates.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `detection` | `YoloDetection` | *(required)* | The detection whose classification was added to the hypothesis. |
| `hypothesis` | `ObjectHypothesis` | *(required)* | The object hypothesis the detection annotates. |
| `is_new` | `bool` | *(required)* | Whether this annotator created the hypothesis, rather than an earlier one. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `YoloAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L99-L572`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L99-L572) | **Bases:** `ThreadedAnnotator` | **Class references:** 3 prod, 27 test

Detects objects with a YOLO model and annotates them as classified hypotheses.

#### `YoloAnnotator.mask_foreground`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L223-L227`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L223-L227) (5 LOC)

```python
@classproperty
def mask_foreground(cls) -> int
```

**Explanation:** Value of the object pixels in the masks this annotator computes.

**Returns:** `int` — Returns `255`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:505 (YoloAnnotator._detection_mask)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:514 (YoloAnnotator._detection_mask)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:538 (YoloAnnotator._point_cloud)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:555 (YoloAnnotator._visualize)`
- Test references: `test/robokudo_test/test_yolo/test_yolo_annotator.py:366 (test_mask_fills_bounding_box_without_precision_mode)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:385 (_segmented_cup_mask)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:406 (test_precision_mode_erosion_shrinks_segmentation)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:408 (test_precision_mode_erosion_shrinks_segmentation)`

#### `YoloAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L229-L271`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L229-L271) (43 LOC)

```python
def __init__(self, name: str='YoloAnnotator', descriptor: YoloAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Calls `ThreadedAnnotator.__init__`, eagerly resolves `self.model_location` from the descriptor (raising `DetectionModelNotConfigured` if neither pretrained model nor custom ROS package weights are configured), and initializes deferred model slots (`model`, `class_names`, `segmentation_model`, `camera_model`) plus a unit-weighted `RoiComparator`.

**Contract (Docstring):** Resolve where the detection model is loaded from; `setup` loads the
models.

**Parameters:**
- `name`: `str` = `'YoloAnnotator'` — Name of the annotator.
- `descriptor`: `YoloAnnotator.Descriptor | None` = `None` — Descriptor configuring the annotator; the default one if omitted.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.camera_model`, `self.class_names`, `self.model`, `self.model_location`, `self.roi_comparator`, `self.segmentation_model`
- Key calls: `RoiComparator`, `self.descriptor.parameters.model_location`, `super().__init__`, `super`
- Raises: `DetectionModelNotConfigured` (If the descriptor configures no model.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `YoloAnnotator.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L273-L285`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L273-L285) (13 LOC)

```python
def setup(self, **kwargs: Any) -> bool
```

**Explanation:** Load the models, so that building a pipeline does not download them.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `bool` — Returns `super().setup(**kwargs)`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.class_names`, `self.model`, `self.segmentation_model`
- Key calls: `super().setup`, `super`, `SAM`, `str`, `self._load_class_names`, `YOLO`, `parameters.models_directory.mkdir`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.setup, Behaviour.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `robokudo.annotators.core.BaseAnnotator.setup`, `Behaviour.setup`
- Test references: `test/robokudo_test/test_yolo/test_yolo_annotator.py:197 (test_pretrained_model_is_loaded_from_models_directory)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:208 (test_segmentation_model_is_loaded_from_models_directory)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:216 (test_setup_creates_missing_models_directory)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:251 (test_custom_weights_and_class_names_are_read_from_ros_package)`

#### `YoloAnnotator._load_class_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L287-L298`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L287-L298) (12 LOC)

```python
def _load_class_names(self) -> dict[int, str]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[int, str]` — Name of each class the model detects, by class id.

**Implementation Details:**
- Key calls: `open`, `int`, `json.load(file).items`, `json.load`, `parameters.file_in_ros_package`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:280 (YoloAnnotator.setup)`

#### `YoloAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L301-L341`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L301-L341) (41 LOC)

```python
@timer_decorator
def compute(self) -> Status
```

**Explanation:** Executes YOLO inference inside the worker thread: scales the effective camera model to depth resolution when `global_with_depth` is enabled, fetches the detection image and optionally existing `ObjectHypothesis` annotations, runs `_detect`, discards classes in `_ignored_class_names()`, and maps each detection via `_classify` to either an overlapped existing hypothesis or a new hypothesis. Extends `CAS.annotations` with newly created hypotheses and calls `_visualize` when `global_with_visualization` is enabled.

**Contract (Docstring):** Detect objects and annotate them as classified object hypotheses.

**Returns:** `Status`

**Implementation Details:**
- Mutates state: `self.camera_model`
- Key calls: `self._visualize`, `self.get_cas().annotations.extend`, `self.get_cas`, `self._classify`, `self._detect`, `detection.classification.classname.strip`, `self._ignored_class_names`, `self.get_cas().filter_annotations_by_type`, `self._detection_image`, `cas.require_camera_observation().effective_camera_model.scaled` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 17)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_yolo/test_yolo_annotator.py:265 (test_detection_becomes_hypothesis_classified_as_detected_class)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:289 (test_renamed_annotator_detection_names_its_class)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:299 (test_hypothesis_region_is_detection_bounding_box)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:316 (test_person_detection_becomes_human_hypothesis)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:328 (test_detection_of_configured_person_class_becomes_human_hypothesis)` (+12 more)

#### `YoloAnnotator._detection_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L343-L351`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L343-L351) (9 LOC)

```python
def _detection_image(self) -> npt.NDArray[np.uint8]
```

**Explanation:** Implementation defined in source.

**Returns:** `npt.NDArray[np.uint8]` — The color image, scaled to the depth image resolution when depth is used.

**Implementation Details:**
- Key calls: `get_scaled_color_image_for_depth_image`, `self.get_cas`, `self.get_cas().get_copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:316 (YoloAnnotator.compute)`

#### `YoloAnnotator._detect`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L353-L380`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L353-L380) (28 LOC)

```python
def _detect(self, *, detection_image: npt.NDArray[np.uint8]) -> list[YoloDetection]
```

**Explanation:** Runs `self.model.predict(detection_image, conf=threshold, show=False)` inside `torch.no_grad()` and converts every detected box (`xyxy`, confidence, class ID) into a `YoloDetection` pairing a `Classification` annotation with a `Rect` bounding box.

**Parameters:**
- `detection_image`: `npt.NDArray[np.uint8]`

**Returns:** `list[YoloDetection]` — The objects the model detects in the image with sufficient confidence.

**Implementation Details:**
- Key calls: `result.boxes.cpu().numpy`, `result.boxes.cpu`, `zip`, `detections.append`, `YoloDetection`, `Classification`, `self.get_class_name`, `self._classname`, `int`, `float` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:329 (YoloAnnotator.compute)`

#### `YoloAnnotator._classname`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L382-L386`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L382-L386) (5 LOC)

```python
def _classname(self, *, class_id: int) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `class_id`: `int`

**Returns:** `str` — The name of the class with the given id.

**Implementation Details:**
- Key calls: `self.class_names.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:371 (YoloAnnotator._detect)`

#### `YoloAnnotator._ignored_class_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L388-L395`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L388-L395) (8 LOC)

```python
def _ignored_class_names(self) -> set[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `set[str]` — The configured ignored class names, without surrounding whitespace.

**Implementation Details:**
- Key calls: `str(class_name).strip`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:331 (YoloAnnotator.compute)`

#### `YoloAnnotator._classify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L397-L422`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L397-L422) (26 LOC)

```python
def _classify(self, *, detection: YoloDetection, detection_image: npt.NDArray[np.uint8], existing_hypotheses: list[ObjectHypothesis]) -> AnnotatedDetection
```

**Explanation:** Maps a `YoloDetection` into color-image coordinates (`_color_image_region`) and searches `existing_hypotheses` for the highest-IoU match exceeding `minimum_hypothesis_overlap` (`_most_overlapped_hypothesis`). Reuses that hypothesis if found or builds a new one via `_create_hypothesis`, appends `detection.classification`, and returns an `AnnotatedDetection` recording `is_new`.

**Contract (Docstring):** Classify the existing hypothesis the detection overlaps, or else a new one.

**Parameters:**
- `detection`: `YoloDetection`
- `detection_image`: `npt.NDArray[np.uint8]`
- `existing_hypotheses`: `list[ObjectHypothesis]`

**Returns:** `AnnotatedDetection`

**Implementation Details:**
- Key calls: `AnnotatedDetection`, `hypothesis.annotations.append`, `self._create_hypothesis`, `self._most_overlapped_hypothesis`, `self._color_image_region`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:324 (YoloAnnotator.compute)`

#### `YoloAnnotator._color_image_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L424-L437`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L424-L437) (14 LOC)

```python
def _color_image_region(self, *, detection: YoloDetection) -> Rect
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `detection`: `YoloDetection`

**Returns:** `Rect` — The bounding box of the detection, in color image pixels.

**Implementation Details:**
- Key calls: `Rect.from_corner_points`, `detection.bounding_box.get_corner_points`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:407 (YoloAnnotator._classify)`

#### `YoloAnnotator._most_overlapped_hypothesis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L439-L459`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L439-L459) (21 LOC)

```python
def _most_overlapped_hypothesis(self, *, region: Rect, hypotheses: list[ObjectHypothesis]) -> ObjectHypothesis | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `region`: `Rect`
- `hypotheses`: `list[ObjectHypothesis]`

**Returns:** `ObjectHypothesis | None` — The hypothesis overlapping the region the most, if it overlaps by more than the configured minimum.

**Implementation Details:**
- Key calls: `self.roi_comparator.compute_similarity`, `max`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:408 (YoloAnnotator._classify)`

#### `YoloAnnotator._create_hypothesis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L461-L493`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L461-L493) (33 LOC)

```python
def _create_hypothesis(self, *, detection: YoloDetection, detection_image: npt.NDArray[np.uint8], region: Rect) -> ObjectHypothesis
```

**Explanation:** Instantiates a `HumanHypothesis` when `detection.classification.classname == person_class_name` or an `ObjectHypothesis` otherwise, sets its `source` and color-image `roi`, computes a binary `detection_mask` via `_detection_mask`, optionally builds a 3D cluster point cloud via `_point_cloud` when `global_with_depth` is set, and crops the resized mask into `hypothesis.roi.mask`.

**Parameters:**
- `detection`: `YoloDetection`
- `detection_image`: `npt.NDArray[np.uint8]`
- `region`: `Rect`

**Returns:** `ObjectHypothesis` — A hypothesis for the detected object covering the given color image region.

**Implementation Details:**
- Key calls: `crop_image`, `resize_mask`, `self._point_cloud`, `self._detection_mask`, `self.get_class_name`, `HumanHypothesis`, `ObjectHypothesis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:413 (YoloAnnotator._classify)`

#### `YoloAnnotator._detection_mask`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L495-L521`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L495-L521) (27 LOC)

```python
def _detection_mask(self, *, detection: YoloDetection, detection_image: npt.NDArray[np.uint8]) -> npt.NDArray[np.uint8]
```

**Explanation:** Produces a foreground mask on `detection_image` for a `YoloDetection`: fills the rectangular bounding box when `precision_mode` is `False`, or runs `self.segmentation_model.predict` (SAM) prompted by the detection box when `precision_mode` is `True`, clearing CUDA cache and optionally eroding the SAM mask with a square kernel of size `precision_mode_erosion_kernel_size`.

**Parameters:**
- `detection`: `YoloDetection`
- `detection_image`: `npt.NDArray[np.uint8]`

**Returns:** `npt.NDArray[np.uint8]` — The mask of the detected object on the detection image.

**Implementation Details:**
- Key calls: `cv2.erode`, `np.ones`, `torch.cuda.empty_cache`, `segmentation.masks.data.cpu().numpy()[0].astype`, `segmentation.masks.data.cpu().numpy`, `segmentation.masks.data.cpu`, `self.segmentation_model.predict`, `list`, `detection.bounding_box.get_corner_points`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:481 (YoloAnnotator._create_hypothesis)`

#### `YoloAnnotator._point_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L523-L539`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L523-L539) (17 LOC)

```python
def _point_cloud(self, *, detection_mask: npt.NDArray[np.uint8], detection_image: npt.NDArray[np.uint8]) -> open3d.geometry.PointCloud
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `detection_mask`: `npt.NDArray[np.uint8]`
- `detection_image`: `npt.NDArray[np.uint8]`

**Returns:** `open3d.geometry.PointCloud` — The point cloud of the depth measurements inside the detection mask.

**Implementation Details:**
- Key calls: `get_cloud_from_rgb_depth_and_mask`, `cv2.cvtColor`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:485 (YoloAnnotator._create_hypothesis)`

#### `YoloAnnotator._visualize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L541-L572`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L541-L572) (32 LOC)

```python
def _visualize(self, *, annotated_detections: list[AnnotatedDetection]) -> None
```

**Explanation:** Draws each `AnnotatedDetection` onto a copy of `CASViews.COLOR_IMAGE`: in `precision_mode`, tints foreground mask pixels of newly created hypotheses using Ultralytics' `colors(index, bgr=True)` palette, and draws labeled `<classname>, <confidence>` bounding boxes via `draw_bounding_boxes_from_object_hypotheses`. Publishes the annotated image and, when depth is enabled, the point clouds of new hypotheses.

**Contract (Docstring):** Draw the annotated hypotheses into the color image, together with their masks in
precision mode, and output the point clouds of the new hypotheses.

**Parameters:**
- `annotated_detections`: `list[AnnotatedDetection]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_image`, `enumerate`, `annotated.hypothesis.roi.roi.get_corner_points`, `colors`, `draw_bounding_boxes_from_object_hypotheses`, `self.get_cas().get_copy`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:340 (YoloAnnotator.compute)`

### Class `YoloAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L104-L220`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L104-L220) | **Bases:** `ThreadedAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Descriptor for the YoloAnnotator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `YoloAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L109-L220`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L109-L220) | **Class references:** 0 prod, 0 test

Parameters for the YoloAnnotator.

#### `YoloAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L114-L196`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L114-L196) (83 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes model-loading, filtering, SAM segmentation, depth-projection, and existing-hypothesis-matching parameters for `YoloAnnotator`, defaulting to `models_directory = <robokudo>/models`, `pretrained_model = None`, `threshold = 0.9`, `person_class_name = "person"`, `precision_mode = False`, `segmentation_model = "mobile_sam.pt"`, `depth_truncate = 3.5` m, `classify_existing_hypotheses = False`, and `minimum_hypothesis_overlap = 0.65`.

**Contract (Docstring):** Default parameters: no model is configured; set either
`pretrained_model` or the custom weights in a ROS package.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.class_names_path`, `self.classify_existing_hypotheses`, `self.depth_truncate`, `self.ignored_class_names`, `self.minimum_hypothesis_overlap`, `self.models_directory`, `self.person_class_name`, `self.precision_mode`, `self.precision_mode_apply_erosion`, `self.precision_mode_erosion_kernel_size` ...
- Key calls: `ModuleLoader.get_module_path`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `YoloAnnotator.Descriptor.Parameters.model_location`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L198-L210`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L198-L210) (13 LOC)

```python
def model_location(self, *, annotator_name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotator_name`: `str` — Name of the annotator loading the model, for the error.

**Returns:** `str` — The path of the pretrained model inside `models_directory`, or else the path of the custom weights.

**Implementation Details:**
- Key calls: `str`, `self.file_in_ros_package`, `DetectionModelNotConfigured`
- Raises: `DetectionModelNotConfigured` (If neither is configured.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/yolo_annotator.py:245 (YoloAnnotator.__init__)`

#### `YoloAnnotator.Descriptor.Parameters.file_in_ros_package`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/yolo_annotator.py:L212-L220`](../../../../../../robokudo/src/robokudo/annotators/yolo_annotator.py#L212-L220) (9 LOC)

```python
def file_in_ros_package(self, *, relative_path: str) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relative_path`: `str` — Path of a file, relative to the configured ROS package.

**Returns:** `Path` — The absolute path of the file.

**Implementation Details:**
- Key calls: `FileLoader.get_path_to_file_in_ros_package`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/yolo_annotator.py:210 (Parameters.model_location)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:294 (YoloAnnotator._load_class_names)`
