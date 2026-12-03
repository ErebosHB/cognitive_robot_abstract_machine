[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.open_vocabulary_object_detection_annotator`

- **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py) (355 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 1 top-level functions, 8 total functions/methods (7 active, 0 test-only, 1 unreferenced)

## Overview

Implements `OpenVocabularyObjectDetectionAnnotator`, combining HuggingFace OWLv2 open-vocabulary grounded object detection with optional Segment Anything (`mobile_sam.pt`) instance mask prediction and mask-driven bounding-box refinement. It outputs classified `ObjectHypothesis` entries with optional cropped binary masks and multi-color mask overlays.

> **Module docstring:** Open-vocabulary object detection with optional Segment Anything masks.

## Contents

- **Top-Level Functions:** [`get_box_text`](#get_box_text)
- **Classes:** [`DetectionResultField`](#class-detectionresultfield) (0 methods), [`SegmentPromptLabel`](#class-segmentpromptlabel) (0 methods), [`OpenVocabularyObjectDetectionAnnotator`](#class-openvocabularyobjectdetectionannotator) (6 methods), [`OpenVocabularyObjectDetectionAnnotator.Descriptor`](#class-openvocabularyobjectdetectionannotatordescriptor) (0 methods), [`OpenVocabularyObjectDetectionAnnotator.Descriptor.Parameters`](#class-openvocabularyobjectdetectionannotatordescriptorparameters) (1 methods)

## Top-Level Functions

### `get_box_text`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L75-L94`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L75-L94) (20 LOC)

```python
def get_box_text(object_hypothesis: ObjectHypothesis) -> str
```

**Explanation:** Label a hypothesis with its most confident classification or ROI identifier.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis` — Hypothesis whose classifications determine the label.

**Returns:** `str` — Identifier, class name, and confidence, or an identifier-only label.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:332 (OpenVocabularyObjectDetectionAnnotator.visualize_objects)`

## Classes

### Class `DetectionResultField`

**Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L40-L58`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L40-L58) | **Bases:** `StrEnum` | **Class references:** 3 prod, 17 test

Fields returned by the object detection postprocessor.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SegmentPromptLabel`

**Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L61-L69`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L61-L69) | **Bases:** `IntEnum` | **Class references:** 1 prod, 0 test

Labels for segmentation prompts.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OpenVocabularyObjectDetectionAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L101-L355`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L101-L355) | **Bases:** `robokudo.annotators.core.ThreadedAnnotator` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 26 test

Detect configured text classes and optionally segment their image regions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `__qualname__` | Name of the behaviour-tree node. |
| `descriptor` | `Descriptor` | `field(default_factory=Descriptor)` | Detection and segmentation configuration. |
| `classes` | `list[str]` | `field(init=False)` | Text labels supplied to the detection processor. |
| `model` | `Owlv2ForObjectDetection` | `field(init=False, repr=False)` | Loaded OWLv2 object detection model. |
| `processor` | `Owlv2Processor` | `field(init=False, repr=False)` | Processor for text and image inputs. |
| `segment_anything_model` | `SegmentAnythingModel \| None` | `field(init=False, default=None, repr=False)` | Segmentation model when precision mode is enabled. |

#### `OpenVocabularyObjectDetectionAnnotator.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L181-L196`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L181-L196) (16 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initialize the threaded behaviour and load the configured models.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.classes`, `self.model`, `self.processor`, `self.segment_anything_model`
- Key calls: `SegmentAnythingModel`, `Owlv2Processor.from_pretrained`, `Owlv2ForObjectDetection.from_pretrained`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OpenVocabularyObjectDetectionAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L199-L214`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L199-L214) (16 LOC)

```python
@catch_and_raise_to_blackboard
def compute(self) -> py_trees.common.Status
```

**Explanation:** Main method: Detect objects based on configured classes and update the visualization.

**Returns:** `py_trees.common.Status` — `py_trees.common.Status.SUCCESS` after processing the color image.

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `self.get_cas().annotations.extend`, `self.get_cas`, `self.visualize_objects`, `self.detect_objects`, `self.get_cas().get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:71 (test_detector_receives_rgb_numpy_image)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:86 (test_target_sizes_use_numpy_image_height_and_width)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:113 (test_mask_predictor_receives_original_bgr_numpy_image)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:170 (test_precision_mask_preserves_color_coordinates)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:191 (test_precision_mask_does_not_require_color_to_depth_ratio)` (+1 more)

#### `OpenVocabularyObjectDetectionAnnotator.detect_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L216-L277`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L216-L277) (62 LOC)

```python
def detect_objects(self, *, image: numpy_typing.NDArray[numpy.uint8]) -> list[ObjectHypothesis]
```

**Explanation:** Converts the BGR `image` to RGB, runs OWLv2 preprocessing and `torch.no_grad()` forward inference against `self.classes`, and post-processes grounded detections above `detection_threshold`. For each detection, constructs an `ObjectHypothesis` with its integer bounding box and `Classification`; when `precision_mode` is enabled, predicts a SAM mask (`predict_mask`), optionally tightens the bounding box (`refine_bounding_box`), and crops the mask to the ROI (`crop_image_roi`).

**Contract (Docstring):** Detect configured classes with optional masks cropped to their regions.

**Parameters:**
- `image`: `numpy_typing.NDArray[numpy.uint8]` — Color image in BGR channel order.

**Returns:** `list[ObjectHypothesis]` — Classified hypotheses with bounding boxes and optional masks.

**Implementation Details:**
- Key calls: `zip`, `round`, `box.tolist`, `score.item`, `logger.info`, `ObjectHypothesis`, `int`, `self.predict_mask`, `self.refine_bounding_box`, `robokudo.utils.cv_helper.crop_image_roi` (+10 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:207 (OpenVocabularyObjectDetectionAnnotator.compute)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:243 (test_detect_objects_creates_classified_hypotheses_without_publishing)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:310 (test_visualize_objects_draws_roi_mask_without_mutating_source)`

#### `OpenVocabularyObjectDetectionAnnotator.predict_mask`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L279-L293`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L279-L293) (15 LOC)

```python
def predict_mask(self, *, image: numpy_typing.NDArray[numpy.uint8], box: list[float]) -> numpy_typing.NDArray[numpy.uint8]
```

**Explanation:** Predict a mask at the original color-image resolution.

**Parameters:**
- `image`: `numpy_typing.NDArray[numpy.uint8]` — Color image in BGR channel order.
- `box`: `list[float]` — Bounding box as `[left, top, right, bottom]` in image pixels.

**Returns:** `numpy_typing.NDArray[numpy.uint8]` — Mask with foreground pixels set to 255 and background pixels to 0.

**Implementation Details:**
- Key calls: `numpy.iinfo`, `result.masks.data.cpu().numpy()[0].astype`, `result.masks.data.cpu().numpy`, `result.masks.data.cpu`, `self.segment_anything_model.predict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:263 (OpenVocabularyObjectDetectionAnnotator.detect_objects)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:278 (test_predict_mask_returns_full_color_resolution_byte_mask)`

#### `OpenVocabularyObjectDetectionAnnotator.refine_bounding_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L295-L314`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L295-L314) (20 LOC)

```python
def refine_bounding_box(self, *, object_hypothesis: ObjectHypothesis) -> None
```

**Explanation:** Adjust a hypothesis's bounding box to the first contour of its mask.

Empty masks leave the bounding box unchanged.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis` — Object Hypothesis with a full-image mask; updated in place.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `int`, `cv2.boundingRect`, `cv2.findContours`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:265 (OpenVocabularyObjectDetectionAnnotator.detect_objects)`

#### `OpenVocabularyObjectDetectionAnnotator.visualize_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L316-L355`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L316-L355) (40 LOC)

```python
def visualize_objects(self, *, image: numpy_typing.NDArray[numpy.uint8], object_hypotheses: list[ObjectHypothesis]) -> numpy_typing.NDArray[numpy.uint8]
```

**Explanation:** Copies `image`, draws labeled detection bounding boxes via `draw_bounding_boxes_from_object_hypotheses`, and returns early unless `precision_mode` is enabled. When masks are active, cycles through a 5-color BGR palette (`BLUE`, `GREEN`, `RED`, `MAGENTA`, `CYAN`) and paints every foreground pixel (`mask == 255`) inside each cropped ROI region.

**Contract (Docstring):** Draw detection labels, bounding boxes, and optional colored masks.

**Parameters:**
- `image`: `numpy_typing.NDArray[numpy.uint8]` — Color image in BGR channel order.
- `object_hypotheses`: `list[ObjectHypothesis]` — Hypotheses with optional masks cropped to their regions.

**Returns:** `numpy_typing.NDArray[numpy.uint8]` — Annotated copy of the color image.

**Implementation Details:**
- Key calls: `enumerate`, `robokudo.utils.cv_helper.crop_image_roi`, `numpy.iinfo`, `len`, `numpy.rint(numpy.array([color.to_rgb()[::-1] for color in palette]) * numpy.iinfo(numpy.uint8).max).astype`, `numpy.rint`, `numpy.array`, `color.to_rgb`, `Color.BLUE`, `Color.GREEN` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:208 (OpenVocabularyObjectDetectionAnnotator.compute)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:313 (test_visualize_objects_draws_roi_mask_without_mutating_source)`

### Class `OpenVocabularyObjectDetectionAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L108-L147`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L108-L147) | **Bases:** `robokudo.annotators.core.BaseAnnotator.Descriptor` | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OpenVocabularyObjectDetectionAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L109-L142`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L109-L142) | **Class references:** 1 prod, 0 test

#### `OpenVocabularyObjectDetectionAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:L110-L142`](../../../../../../robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py#L110-L142) (33 LOC)

```python
def __init__(self)
```

**Explanation:** Initializes default parameters for `OpenVocabularyObjectDetectionAnnotator`: `classes = ["Cat", "Dog"]`, `detection_model` and `detection_processor = "google/owlv2-base-patch16-ensemble"`, `detection_threshold = 0.2`, `segment_anything_model_path = "mobile_sam.pt"`, `precision_mode = False`, and `refine_bounding_boxes = False`.

**Contract (Docstring):** Set default detection and segmentation settings.

**Implementation Details:**
- Mutates state: `self.classes`, `self.detection_model`, `self.detection_processor`, `self.detection_threshold`, `self.precision_mode`, `self.refine_bounding_boxes`, `self.segment_anything_model_path`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
