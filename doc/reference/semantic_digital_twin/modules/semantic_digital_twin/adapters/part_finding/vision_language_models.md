[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.part_finding.vision_language_models`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py) (319 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 7 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `QwenBoxDetector` and pretrained weight/quantization/device enums (`QwenModel`, `SegmentationModel`, `Quantization`, `Device`) backing `VisionLanguagePartLocator` with optional 4-bit NF4 quantization.

> **Module docstring:** The models behind
`semantic_digital_twin.part_finding.vision_language.VisionLanguagePartLocator`:
Qwen3-VL puts boxes around a part, SAM 2 masks it inside them.

Needs the `vision` extra of this package. The weights are downloaded from Hugging Face
on first use, at the revisions pinned here.

## Contents

- **Classes:** [`PretrainedWeights`](#class-pretrainedweights) (0 methods), [`QwenModel`](#class-qwenmodel) (0 methods), [`SegmentationModel`](#class-segmentationmodel) (0 methods), [`Quantization`](#class-quantization) (0 methods), [`Device`](#class-device) (1 methods), [`QwenBoxDetector`](#class-qwenboxdetector) (5 methods), [`Sam2BoxSegmenter`](#class-sam2boxsegmenter) (4 methods)

## Classes

### Class `PretrainedWeights`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L45-L58`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L45-L58) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 0 test

A model's weights on Hugging Face, at a fixed revision.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository` | `str` | *(required)* | The Hugging Face repository holding the weights. |
| `revision` | `str` | *(required)* | The commit of the repository the weights are taken from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QwenModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L61-L77`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L61-L77) | **Bases:** `PretrainedWeights`, `Enum` | **Class references:** 5 prod, 0 test

The sizes of Qwen3-VL the handle finder benchmark measured.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SegmentationModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L80-L88`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L80-L88) | **Bases:** `PretrainedWeights`, `Enum` | **Class references:** 1 prod, 0 test

The SAM 2 models a box can be segmented with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Quantization`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L91-L104`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L91-L104) | **Bases:** `StrEnum` | **Class references:** 6 prod, 0 test

How a model's weights are stored on the device.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Device`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L107-L121`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L107-L121) | **Bases:** `StrEnum` | **Class references:** 6 prod, 0 test

Where a model runs.

#### `Device.number_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L116-L121`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L116-L121) (6 LOC)

```python
@property
def number_type(self) -> torch.dtype
```

**Explanation:** Read-only property returning `torch.bfloat16 if self is Device.CUDA else torch.float32`.

**Returns:** `torch.dtype` — The floating point type models compute in on this device; bfloat16 is much slower than float32 on a CPU.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:189 (QwenBoxDetector.network)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:196 (QwenBoxDetector.network)`

### Class `QwenBoxDetector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L128-L253`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L128-L253) | **Bases:** `PartBoxDetector` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Asks Qwen3-VL for boxes around a part, about all views in one batch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `QwenModel` | `QwenModel.QWEN3_VL_8B` | The size of Qwen3-VL to ask. |
| `quantization` | `Quantization` | `Quantization.NONE` | How the model's weights are stored. |
| `device` | `Device` | `Device.CUDA` | Where the model runs. |
| `prompt` | `PartBoxPrompt` | `field(default_factory=PartBoxPrompt)` | The question asked about each view. |
| `maximum_answer_tokens` | `int` | `120` | How long an answer may get. |
| `coordinate_range` | `float` | `1000.0` | The width and height of an image in the coordinates Qwen3-VL answers in. |

#### `QwenBoxDetector.processor`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L164-L173`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L164-L173) (10 LOC)

```python
@cached_property
def processor(self) -> ProcessorMixin
```

**Explanation:** Cached property returning `processor`.

**Returns:** `ProcessorMixin` — Turns views and the question into the model's input, and its output into text.

**Implementation Details:**
- Key calls: `AutoProcessor.from_pretrained`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:221 (QwenBoxDetector.detect)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:232 (QwenBoxDetector.detect)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:72 (test_detector_receives_rgb_numpy_image)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:87 (test_target_sizes_use_numpy_image_height_and_width)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:106 (test_mask_predictor_receives_original_bgr_numpy_image)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:138 (precision_mask_annotator)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:241 (test_detect_objects_creates_classified_hypotheses_without_publishing)` (+2 more)

#### `QwenBoxDetector.network`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L176-L200`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L176-L200) (25 LOC)

```python
@cached_property
def network(self) -> PreTrainedModel
```

**Explanation:** Lazily loads and caches the `Qwen3VLForConditionalGeneration` vision-language model onto `self.device` in evaluation mode. When `self.quantization` is `Quantization.FOUR_BIT`, it loads with 4-bit NF4 `BitsAndBytesConfig`; otherwise it loads with `self.device.number_type` and moves weights to `self.device.value`.

**Returns:** `PreTrainedModel` — The model, loaded onto `device`.

**Implementation Details:**
- Key calls: `Qwen3VLForConditionalGeneration.from_pretrained(weights.repository, revision=weights.revision, dtype=self.device.number_`, `Qwen3VLForConditionalGeneration.from_pretrained(weights.repository, revision=weights.revision, dtype=self.device.number_`, `Qwen3VLForConditionalGeneration.from_pretrained`, `Qwen3VLForConditionalGeneration.from_pretrained(weights.repository, revision=weights.revision, device_map=self.device.va`, `BitsAndBytesConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:227 (QwenBoxDetector.detect)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:229 (QwenBoxDetector.detect)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:243 (QwenBoxDetector.load)`

#### `QwenBoxDetector.detect`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L202-L240`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L202-L240) (39 LOC)

```python
def detect(self, views: RenderedViews, part_name: str, whole_name: str) -> list[NDArray[np.float64]]
```

**Explanation:** Detects 2D bounding boxes for `part_name` on `whole_name` across all rendered views in `views`. It formats a multimodal chat conversation per RGB image, tokenizes with `self.processor.apply_chat_template`, runs greedy `self.network.generate` under `torch.no_grad()`, decodes only newly generated tokens, parses box coordinates via `_boxes_in`, and rescales from `self.coordinate_range` to pixel coordinates.

**Parameters:**
- `views`: `RenderedViews` — The views of the whole.
- `part_name`: `str` — What the part is called, such as `"handle"`.
- `whole_name`: `str` — What the whole is called, such as `"mug"`.

**Returns:** `list[NDArray[np.float64]]` — For each view, the boxes around the part in it, as rows of the smallest and largest column and the smallest and largest row, in pixels; no rows where the view does not show the part.

**Implementation Details:**
- Key calls: `self._boxes_in`, `np.array`, `self.processor.batch_decode`, `torch.no_grad`, `self.network.generate`, `self.processor.apply_chat_template(conversations, tokenize=True, add_generation_prompt=True, return_dict=True, return_te`, `self.processor.apply_chat_template`, `Image.fromarray(image).convert`, `Image.fromarray`, `self.prompt.question`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.vision_language.PartBoxDetector.detect) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.part_finding.vision_language.PartBoxDetector.detect`
- Test references: `test/coraplex_test/test_perception.py:410 (test_ambiguity_is_reported_with_the_number_of_candidates)`, `test/coraplex_test/test_perception.py:435 (test_accepting_the_first_candidate_answers_with_one_detection)`

#### `QwenBoxDetector.load`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L242-L243`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L242-L243) (2 LOC)

```python
def load(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.part_finding.vision_language.VisionModel.load`):** Load the model's weights, so that the first use does not wait for them; a model
without weights has nothing to load.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.vision_language.VisionModel.load) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.part_finding.vision_language.VisionModel.load`

#### `QwenBoxDetector._boxes_in`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L246-L253`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L246-L253) (8 LOC)

```python
@staticmethod
def _boxes_in(answer: str) -> NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `answer`: `str` — What the model answered.

**Returns:** `NDArray[np.float64]` — Every group of four numbers in brackets in the answer, as rows.

**Implementation Details:**
- Key calls: `np.array(groups, dtype=np.float64).reshape`, `np.array`, `re.findall`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:238 (QwenBoxDetector.detect)`

### Class `Sam2BoxSegmenter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L260-L319`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L260-L319) | **Bases:** `BoxSegmenter` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Masks the part inside each box with SAM 2, one view at a time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `SegmentationModel` | `SegmentationModel.SAM2_1_HIERA_LARGE` | The SAM 2 model to segment with. |
| `device` | `Device` | `Device.CUDA` | Where the model runs. |

#### `Sam2BoxSegmenter.processor`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L276-L283`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L276-L283) (8 LOC)

```python
@cached_property
def processor(self) -> Sam2Processor
```

**Explanation:** Cached property returning `Sam2Processor.from_pretrained(self.model.repository, revision=self.model.revision)`.

**Returns:** `Sam2Processor` — Turns a view and its boxes into the model's input, and its output into masks.

**Implementation Details:**
- Key calls: `Sam2Processor.from_pretrained`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:312 (Sam2BoxSegmenter.segment)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:305 (Sam2BoxSegmenter.segment)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:72 (test_detector_receives_rgb_numpy_image)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:87 (test_target_sizes_use_numpy_image_height_and_width)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:106 (test_mask_predictor_receives_original_bgr_numpy_image)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:138 (precision_mask_annotator)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:241 (test_detect_objects_creates_classified_hypotheses_without_publishing)` (+2 more)

#### `Sam2BoxSegmenter.network`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L286-L296`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L286-L296) (11 LOC)

```python
@cached_property
def network(self) -> Sam2Model
```

**Explanation:** Cached property returning `Sam2Model.from_pretrained(self.model.repository, revision=self.model.revision).to(self.device.value).eval()`.

**Returns:** `Sam2Model` — The model, loaded onto `device`.

**Implementation Details:**
- Key calls: `Sam2Model.from_pretrained(self.model.repository, revision=self.model.revision).to(self.device.value).eval`, `Sam2Model.from_pretrained(self.model.repository, revision=self.model.revision).to`, `Sam2Model.from_pretrained`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:311 (Sam2BoxSegmenter.segment)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:319 (Sam2BoxSegmenter.load)`

#### `Sam2BoxSegmenter.segment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L298-L316`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L298-L316) (19 LOC)

```python
def segment(self, views: RenderedViews, boxes: list[NDArray[np.float64]]) -> NDArray[np.bool_]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `views`: `RenderedViews` — The views of the whole.
- `boxes`: `list[NDArray[np.float64]]` — For each view, the boxes around the part, as `PartBoxDetector.detect` returns them.

**Returns:** `NDArray[np.bool_]` — For each pixel of each view, whether it shows the part.

**Implementation Details:**
- Key calls: `zip`, `len`, `self.processor(images=Image.fromarray(image).convert('RGB'), input_boxes=[view_boxes.tolist()], return_tensors='pt').to`, `self.processor`, `Image.fromarray(image).convert`, `Image.fromarray`, `view_boxes.tolist`, `torch.no_grad`, `self.network`, `self.processor.post_process_masks` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.vision_language.BoxSegmenter.segment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.part_finding.vision_language.BoxSegmenter.segment`

#### `Sam2BoxSegmenter.load`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:L318-L319`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py#L318-L319) (2 LOC)

```python
def load(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.part_finding.vision_language.VisionModel.load`):** Load the model's weights, so that the first use does not wait for them; a model
without weights has nothing to load.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.vision_language.VisionModel.load) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.part_finding.vision_language.VisionModel.load`
