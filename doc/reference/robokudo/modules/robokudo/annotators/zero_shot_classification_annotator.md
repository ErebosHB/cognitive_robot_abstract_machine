[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.zero_shot_classification_annotator`

- **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py) (227 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (6 active, 0 test-only, 1 unreferenced)

## Overview

Implements the base `ZeroShotClassificationAnnotator` abstraction for vocabulary-driven classification over either the full `CASViews.COLOR_IMAGE` scene (`_analyze_scene`) or individual `ObjectHypothesis` crops (`_analyze_object_hypotheses`) with optional hypothesis filtering and top-K annotation attachment.

> **Module docstring:** The base of annotators that classify perceived objects with a zero-shot model.

## Contents

- **Classes:** [`ZeroShotClassificationAnnotator`](#class-zeroshotclassificationannotator) (6 methods), [`ZeroShotClassificationAnnotator.Descriptor`](#class-zeroshotclassificationannotatordescriptor) (0 methods), [`ZeroShotClassificationAnnotator.Descriptor.Parameters`](#class-zeroshotclassificationannotatordescriptorparameters) (1 methods)

## Classes

### Class `ZeroShotClassificationAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L29-L227`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L29-L227) | **Bases:** `ThreadedAnnotator`, `ABC` | **Class references:** 4 prod, 7 test

Classifies the whole image or each object hypothesis against a freely chosen
vocabulary of class names, without training on those classes.

#### `ZeroShotClassificationAnnotator.visualization_font`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L77-L81`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L77-L81) (5 LOC)

```python
@classproperty
def visualization_font(cls) -> int
```

**Explanation:** The OpenCV font the classifications are written onto the output image with.

**Returns:** `int` — Returns `cv2.FONT_HERSHEY_COMPLEX`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:123 (ZeroShotClassificationAnnotator._analyze_scene)`, `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:187 (ZeroShotClassificationAnnotator._analyze_object_hypotheses)`

#### `ZeroShotClassificationAnnotator.classify`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L84-L91`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L84-L91) (8 LOC)

```python
@abstractmethod
def classify(self, *, images: list[Image.Image]) -> list[list[Classification]]
```

**Explanation:** Classify each image against the vocabulary.

**Parameters:**
- `images`: `list[Image.Image]` — The images to classify, in RGB channel order.

**Returns:** `list[list[Classification]]` — For each image, at most `save_top_k` classifications, the most confident first.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Overridden by: `robokudo.annotators.clip_annotator.CLIPAnnotator.classify`
- Intra-package callers: `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:108 (ZeroShotClassificationAnnotator._analyze_scene)`, `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:168 (ZeroShotClassificationAnnotator._analyze_object_hypotheses)`
- Test references: `test/robokudo_test/test_zero_shot_classification/test_zero_shot_classification_annotator.py:125 (test_scene_scope_adds_the_image_classifications_to_the_cas)`

#### `ZeroShotClassificationAnnotator._rgb_image`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L94-L99`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L94-L99) (6 LOC)

```python
@staticmethod
def _rgb_image(*, color_image: npt.NDArray[np.uint8]) -> Image.Image
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `color_image`: `npt.NDArray[np.uint8]` — A color image in the BGR channel order of the CAS.

**Returns:** `Image.Image` — The color image in the RGB channel order `classify` expects.

**Implementation Details:**
- Key calls: `Image.fromarray`, `cv2.cvtColor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:109 (ZeroShotClassificationAnnotator._analyze_scene)`, `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:162 (ZeroShotClassificationAnnotator._analyze_object_hypotheses)`

#### `ZeroShotClassificationAnnotator._analyze_scene`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L101-L136`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L101-L136) (36 LOC)

```python
def _analyze_scene(self, *, color_image: npt.NDArray[np.uint8]) -> Status
```

**Explanation:** Classifies the entire `color_image` (converted to RGB) via `self.classify`, extends `CAS.annotations` with the top-K `Classification` results, renders `<confidence> /<classname>` lines at the top-left of a copy of the image, logs predictions, publishes the visualization image, and returns `Status.SUCCESS`.

**Contract (Docstring):** Analyze the entire color image.

**Parameters:**
- `color_image`: `npt.NDArray[np.uint8]` — The color image to analyze.

**Returns:** `Status` — The py_trees status.

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `enumerate`, `cv2.putText`, `logger.info`, `color_image.copy`, `self.get_cas().annotations.extend`, `self.get_cas`, `self.classify`, `self._rgb_image`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:217 (ZeroShotClassificationAnnotator.compute)`

#### `ZeroShotClassificationAnnotator._analyze_object_hypotheses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L138-L202`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L138-L202) (65 LOC)

```python
def _analyze_object_hypotheses(self, *, color_image: npt.NDArray[np.uint8]) -> Status
```

**Explanation:** Filters `ObjectHypothesis` annotations from the CAS (optionally passing them through `descriptor.parameters.filter_fn`), crops each hypothesis's ROI from the RGB image, and runs batched `self.classify(images=cropped_images)`. Appends each hypothesis's top-K `Classification` list, draws white bounding boxes with red top-1 confidence/class labels onto a copy of `color_image`, publishes the visualization, and returns `Status.SUCCESS`.

**Contract (Docstring):** Analyze the object hypothesis using the given color image.

**Parameters:**
- `color_image`: `npt.NDArray[np.uint8]` — The color image to use for analyzation.

**Returns:** `Status` — The py_trees status.

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `zip`, `self.classify`, `logger.info`, `object_hypothesis.roi.roi.get_corner_points`, `cv2.rectangle`, `cv2.putText`, `object_hypothesis.annotations.extend`, `enumerate` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:219 (ZeroShotClassificationAnnotator.compute)`

#### `ZeroShotClassificationAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L204-L227`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L204-L227) (24 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Classify the color image or its object hypotheses depending on the analysis
scope.

**Returns:** `Status` — Whether the computation was successfull or not.

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `time.perf_counter`, `self._analyze_scene`, `self._analyze_object_hypotheses`, `self.get_cas().get(view_name=CASViews.COLOR_IMAGE).copy`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_zero_shot_classification/test_zero_shot_classification_annotator.py:121 (test_scene_scope_adds_the_image_classifications_to_the_cas)`, `test/robokudo_test/test_zero_shot_classification/test_zero_shot_classification_annotator.py:137 (test_images_are_classified_in_rgb_channel_order)`, `test/robokudo_test/test_zero_shot_classification/test_zero_shot_classification_annotator.py:153 (test_object_hypothesis_scope_classifies_each_hypothesis_by_its_region)`, `test/robokudo_test/test_zero_shot_classification/test_zero_shot_classification_annotator.py:173 (test_object_hypothesis_scope_skips_hypotheses_rejected_by_filter)`, `test/robokudo_test/test_zero_shot_classification/test_zero_shot_classification_annotator.py:186 (test_object_hypothesis_scope_without_hypotheses_adds_nothing)` (+1 more)

### Class `ZeroShotClassificationAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L35-L74`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L35-L74) | **Bases:** `ThreadedAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Descriptor for the ZeroShotClassificationAnnotator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ZeroShotClassificationAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L40-L74`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L40-L74) | **Class references:** 0 prod, 0 test

Parameters for the Descriptor.

#### `ZeroShotClassificationAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py:L45-L74`](../../../../../../robokudo/src/robokudo/annotators/zero_shot_classification_annotator.py#L45-L74) (30 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes default zero-shot classification settings: a 6-item kitchen `vocabulary`, `analysis_scope = CASViews.COLOR_IMAGE` (alternatively `ObjectHypothesis`), optional `filter_fn = None`, and `save_top_k = min(5, len(vocabulary))`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.analysis_scope`, `self.filter_fn`, `self.save_top_k`, `self.vocabulary`
- Key calls: `min`, `len`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `robokudo.annotators.clip_annotator.CLIPAnnotator.Descriptor.Parameters.__init__`
