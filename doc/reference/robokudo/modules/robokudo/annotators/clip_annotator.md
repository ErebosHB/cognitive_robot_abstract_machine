[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.clip_annotator`

- **Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py) (202 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (5 active, 0 test-only, 1 unreferenced)

## Overview

Implements `CLIPAnnotator`, a zero-shot visual classification annotator using HuggingFace `CLIPModel` and `CLIPProcessor` together with a `faiss.IndexFlatIP` inner-product index over L2-normalized templated vocabulary text embeddings. It extracts visual features on PyTorch GPU/CPU and matches them against the indexed vocabulary with optional CLIP logit-scaled softmax scoring.

> **Module docstring:** Zero-shot classification of object hypotheses with CLIP.

## Contents

- **Classes:** [`CLIPAnnotator`](#class-clipannotator) (5 methods), [`CLIPAnnotator.Descriptor`](#class-clipannotatordescriptor) (0 methods), [`CLIPAnnotator.Descriptor.Parameters`](#class-clipannotatordescriptorparameters) (1 methods)

## Classes

### Class `CLIPAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L26-L202`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L26-L202) | **Bases:** `ZeroShotClassificationAnnotator` | **Class references:** 2 prod, 16 test

Zero-shot classification by the similarity of CLIP's image embedding to the CLIP
text embedding of each vocabulary entry.

#### `CLIPAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L64-L117`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L64-L117) (54 LOC)

```python
def __init__(self, name: str='CLIPAnnotator', descriptor: CLIPAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Loads the pretrained `CLIPModel` onto the configured torch device along with its `CLIPProcessor` and tokenizer, then allocates a `faiss.IndexFlatIP` sized to `clip_model.config.projection_dim`. Under `torch.no_grad()`, formats each vocabulary entry with `vocabulary_template`, computes L2-normalized CLIP text embeddings (`pooler_output`), and inserts them into `self.vocabulary_index` for fast cosine-similarity lookup at runtime.

**Contract (Docstring):** Load the CLIP model named in the descriptor and index the text embeddings of its
vocabulary.

**Parameters:**
- `name`: `str` = `'CLIPAnnotator'` — Name of the annotator instance
- `descriptor`: `CLIPAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.clip_model`, `self.clip_preprocess`, `self.clip_tokenizer`, `self.vocabulary_index`
- Key calls: `logger.debug`, `self.vocabulary_index.add`, `torch.no_grad`, `self.descriptor.parameters.vocabulary_template.format`, `self.clip_tokenizer(templated_texts, padding=True, return_tensors='pt').to`, `self.clip_tokenizer`, `self.clip_model.get_text_features`, `torch.norm`, `text_features.cpu().numpy`, `text_features.cpu` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/clip_annotator.py:43 (Parameters.__init__)`
- Test references: `test/robokudo_test/test_zero_shot_classification/test_clip_annotator.py:63 (DeviceRecordingEncoding.__init__)`

#### `CLIPAnnotator._get_image_features`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L119-L135`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L119-L135) (17 LOC)

```python
def _get_image_features(self, *, images: list[Image.Image]) -> npt.NDArray[np.float32]
```

**Explanation:** Get normalized image features for the given images.

**Parameters:**
- `images`: `list[Image.Image]` — The images to get features from.

**Returns:** `npt.NDArray[np.float32]` — The features of each image.

**Implementation Details:**
- Key calls: `torch.inference_mode`, `self.clip_preprocess(images=images, return_tensors='pt').to`, `self.clip_preprocess`, `self.clip_model.get_image_features`, `torch.norm`, `crop_features.cpu().numpy`, `crop_features.cpu`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/clip_annotator.py:185 (CLIPAnnotator.classify)`

#### `CLIPAnnotator._candidate_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L137-L147`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L137-L147) (11 LOC)

```python
def _candidate_count(self) -> int
```

**Explanation:** Number of vocabulary entries to retrieve from the index per analyzed image.

With softmax, every entry is needed to normalize the confidences; without it,
only the kept ones, but never more than the vocabulary holds.

**Returns:** `int`

**Implementation Details:**
- Key calls: `min`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/clip_annotator.py:186 (CLIPAnnotator.classify)`

#### `CLIPAnnotator._search_index`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L149-L181`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L149-L181) (33 LOC)

```python
def _search_index(self, *, features: npt.NDArray[np.float32], k: int, use_softmax: bool, save_top_k: int) -> tuple[npt.NDArray[np.float32], npt.NDArray[np.int64]]
```

**Explanation:** Queries `self.vocabulary_index` with `features` for the top `k` inner-product matches, returning `(class_similarities, class_indices)`. When `use_softmax` is enabled, multiplies cosine similarities by `self.clip_model.logit_scale.exp()`, applies row-wise `torch.softmax`, and slices to `save_top_k`; otherwise linearly rescales cosine scores from `[-1.0, 1.0]` into `[0.0, 1.0]`.

**Contract (Docstring):** Search the faiss index using the given features.

**Parameters:**
- `features`: `npt.NDArray[np.float32]` — The features to search the index with.
- `k`: `int` — The number of candidates to retrieve from the index for each feature.
- `use_softmax`: `bool` — Whether to apply a softmax to the results of each feature.
- `save_top_k`: `int` — How many results to keep after applying softmax.

**Returns:** `tuple[npt.NDArray[np.float32], npt.NDArray[np.int64]]` — A tuple of (similarities, class indices)

**Implementation Details:**
- Key calls: `self.clip_model.logit_scale.exp().item`, `self.clip_model.logit_scale.exp`, `torch.softmax(torch.tensor(logits), dim=1).numpy`, `torch.softmax`, `torch.tensor`, `self.vocabulary_index.search`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/clip_annotator.py:184 (CLIPAnnotator.classify)`

#### `CLIPAnnotator.classify`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L183-L202`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L183-L202) (20 LOC)

```python
def classify(self, *, images: list[Image.Image]) -> list[list[Classification]]
```

**Explanation (Inherited from `robokudo.annotators.zero_shot_classification_annotator.ZeroShotClassificationAnnotator.classify`):** Classify each image against the vocabulary.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `images`: `list[Image.Image]` — The images to classify, in RGB channel order.

**Returns:** `list[list[Classification]]` — For each image, at most `save_top_k` classifications, the most confident first.

**Implementation Details:**
- Key calls: `Classification`, `self.get_class_name`, `zip`, `self._search_index`, `self._get_image_features`, `self._candidate_count`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.zero_shot_classification_annotator.ZeroShotClassificationAnnotator.classify) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `robokudo.annotators.zero_shot_classification_annotator.ZeroShotClassificationAnnotator.classify`
- Test references: `test/robokudo_test/test_zero_shot_classification/test_clip_annotator.py:236 (_classify_solid_image)`, `test/robokudo_test/test_zero_shot_classification/test_clip_annotator.py:298 (test_each_image_of_a_batch_is_classified_by_its_own_color)`

### Class `CLIPAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L32-L62`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L32-L62) | **Bases:** `ZeroShotClassificationAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Descriptor for the CLIPAnnotator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CLIPAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L37-L62`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L37-L62) | **Bases:** `ZeroShotClassificationAnnotator.Descriptor.Parameters` | **Class references:** 0 prod, 0 test

Parameters for the Descriptor.

#### `CLIPAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/clip_annotator.py:L42-L62`](../../../../../../robokudo/src/robokudo/annotators/clip_annotator.py#L42-L62) (21 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes default CLIP inference settings on top of its parent parameter class, selecting `cuda:0` when `torch.cuda.is_available()` else `cpu`, setting `model_name` to `"openai/clip-vit-large-patch14"`, `vocabulary_template` to `"A photo of a {}"`, and enabling softmax normalization (`use_softmax = True`). These defaults govern both startup vocabulary indexing and per-frame similarity scoring.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.device`, `self.model_name`, `self.use_softmax`, `self.vocabulary_template`
- Key calls: `torch.device`, `torch.cuda.is_available`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.zero_shot_classification_annotator.ZeroShotClassificationAnnotator.Descriptor.Parameters.__init__`
