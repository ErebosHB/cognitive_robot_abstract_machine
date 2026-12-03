[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.part_finding.vision_language`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py) (339 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 8 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements `VisionLanguagePartLocator` and `ViewVote` to locate semantic object parts by rendering multi-view images of a mesh, running a vision-language detector and mask segmenter, back-projecting 2D masks to 3D triangle faces via majority voting with KD-tree nearest-face interpolation for occluded faces, and clustering connected face components.

> **Module docstring:** Locating parts by asking a vision-language model where they are in views of a mesh.

The mesh is rendered from a ring of cameras, a detector puts boxes around the part in
each view, a segmenter masks the part inside the boxes, and the faces of the mesh vote
on whether they belong to the part by how often the views that show them mask them.

The detector and the segmenter are abstract, so this module runs without any model; the
models themselves are in
`semantic_digital_twin.adapters.part_finding.vision_language_models`.

## Contents

- **Classes:** [`PartBoxPrompt`](#class-partboxprompt) (1 methods), [`VisionModel`](#class-visionmodel) (1 methods), [`PartBoxDetector`](#class-partboxdetector) (1 methods), [`BoxSegmenter`](#class-boxsegmenter) (1 methods), [`KnownPartBoxDetector`](#class-knownpartboxdetector) (2 methods), [`FilledBoxSegmenter`](#class-filledboxsegmenter) (1 methods), [`ViewVote`](#class-viewvote) (2 methods), [`VisionLanguagePartLocator`](#class-visionlanguagepartlocator) (3 methods)

## Classes

### Class `PartBoxPrompt`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L39-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L39-L63) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

The question a vision-language model is asked about each view of a whole.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `template` | `str` | `field(default_factory=lambda: (Path(__file__).parent / 'prompts' / 'part_boxes.jinja').read_text().strip())` | A Jinja2 template, with `part` and `whole` standing for the names of the part and the whole. |

#### `PartBoxPrompt.question`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L54-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L54-L63) (10 LOC)

```python
def question(self, part_name: str, whole_name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `part_name`: `str` — What the part is called, such as `"handle"`.
- `whole_name`: `str` — What the whole is called, such as `"mug"`.

**Returns:** `str` — The question about the part of the whole.

**Implementation Details:**
- Key calls: `environment.from_string(self.template).render`, `environment.from_string`, `jinja2.Environment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/vision_language_models.py:205 (QwenBoxDetector.detect)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:366 (test_the_question_names_the_part_and_the_whole)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:377 (test_a_question_with_an_unknown_placeholder_fails)`

### Class `VisionModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L66-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L66-L75) | **Bases:** `ABC` | **Class references:** 2 prod, 0 test

A model that looks at views of a mesh.

#### `VisionModel.load`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L71-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L71-L75) (5 LOC)

```python
def load(self) -> None
```

**Explanation:** Load the model's weights, so that the first use does not wait for them; a model
without weights has nothing to load.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.part_finding.vision_language_models.QwenBoxDetector.load`, `semantic_digital_twin.adapters.part_finding.vision_language_models.Sam2BoxSegmenter.load`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:315 (VisionLanguagePartLocator.load)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:316 (VisionLanguagePartLocator.load)`

### Class `PartBoxDetector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L78-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L78-L94) | **Bases:** `VisionModel` | **Class references:** 4 prod, 0 test

Puts boxes around a part of a whole in views of it.

#### `PartBoxDetector.detect`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L84-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L84-L94) (11 LOC)

```python
@abstractmethod
def detect(self, views: RenderedViews, part_name: str, whole_name: str) -> list[NDArray[np.float64]]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `views`: `RenderedViews` — The views of the whole.
- `part_name`: `str` — What the part is called, such as `"handle"`.
- `whole_name`: `str` — What the whole is called, such as `"mug"`.

**Returns:** `list[NDArray[np.float64]]` — For each view, the boxes around the part in it, as rows of the smallest and largest column and the smallest and largest row, in pixels; no rows where the view does not show the part.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `semantic_digital_twin.adapters.part_finding.vision_language_models.QwenBoxDetector.detect`, `semantic_digital_twin.part_finding.vision_language.KnownPartBoxDetector.detect`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:289 (VisionLanguagePartLocator.locate)`
- Test references: `test/coraplex_test/test_perception.py:410 (test_ambiguity_is_reported_with_the_number_of_candidates)`, `test/coraplex_test/test_perception.py:435 (test_accepting_the_first_candidate_answers_with_one_detection)`

### Class `BoxSegmenter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L97-L113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L97-L113) | **Bases:** `VisionModel` | **Class references:** 4 prod, 0 test

Cuts out what each box of a `PartBoxDetector` was drawn around: a box is
rough and also holds pixels of the rest of the whole, the mask marks only the pixels
that show the part itself.

#### `BoxSegmenter.segment`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L105-L113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L105-L113) (9 LOC)

```python
@abstractmethod
def segment(self, views: RenderedViews, boxes: list[NDArray[np.float64]]) -> NDArray[np.bool_]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `views`: `RenderedViews` — The views of the whole.
- `boxes`: `list[NDArray[np.float64]]` — For each view, the boxes around the part, as `PartBoxDetector.detect` returns them.

**Returns:** `NDArray[np.bool_]` — For each pixel of each view, whether it shows the part.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.part_finding.vision_language_models.Sam2BoxSegmenter.segment`, `semantic_digital_twin.part_finding.vision_language.FilledBoxSegmenter.segment`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:292 (VisionLanguagePartLocator.locate)`

### Class `KnownPartBoxDetector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L117-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L117-L155) | **Bases:** `PartBoxDetector` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

Boxes the faces it is told belong to each part, wherever a view shows them: a stand-
in for a model wherever the parts are known beforehand, such as in tests.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `part_faces` | `dict[str, list[NDArray[np.int64]]]` | `field(default_factory=dict)` | For each part name, the indices of the faces of each part of that name. |

#### `KnownPartBoxDetector.detect`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L128-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L128-L141) (14 LOC)

```python
def detect(self, views: RenderedViews, part_name: str, whole_name: str) -> list[NDArray[np.float64]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `views`: `RenderedViews` — The views of the whole.
- `part_name`: `str` — What the part is called, such as `"handle"`.
- `whole_name`: `str` — What the whole is called, such as `"mug"`.

**Returns:** `list[NDArray[np.float64]]` — For each view, the boxes around the part in it, as rows of the smallest and largest column and the smallest and largest row, in pixels; no rows where the view does not show the part.

**Implementation Details:**
- Key calls: `np.array([box for faces in self.part_faces.get(part_name, []) if (box := self._box_around(view_faces, faces)) is not Non`, `np.array`, `self.part_faces.get`, `self._box_around`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.vision_language.PartBoxDetector.detect) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.part_finding.vision_language.PartBoxDetector.detect`
- Test references: `test/coraplex_test/test_perception.py:410 (test_ambiguity_is_reported_with_the_number_of_candidates)`, `test/coraplex_test/test_perception.py:435 (test_accepting_the_first_candidate_answers_with_one_detection)`

#### `KnownPartBoxDetector._box_around`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L144-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L144-L155) (12 LOC)

```python
@staticmethod
def _box_around(view_faces: NDArray[np.int64], faces: NDArray[np.int64]) -> list[int] | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `view_faces`: `NDArray[np.int64]` — For each pixel of a view, the face it shows.
- `faces`: `NDArray[np.int64]` — The faces of a part.

**Returns:** `list[int] | None` — The box around the pixels that show the part; `None` if none does.

**Implementation Details:**
- Key calls: `columns.min`, `rows.min`, `columns.max`, `rows.max`, `len`, `np.nonzero`, `np.isin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:136 (KnownPartBoxDetector.detect)`

### Class `FilledBoxSegmenter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L159-L172`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L159-L172) | **Bases:** `BoxSegmenter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

Masks all of the whole inside each box: a stand-in for a model wherever the boxes
fit the part tightly, such as in tests.

#### `FilledBoxSegmenter.segment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L165-L172`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L165-L172) (8 LOC)

```python
def segment(self, views: RenderedViews, boxes: list[NDArray[np.float64]]) -> NDArray[np.bool_]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `views`: `RenderedViews` — The views of the whole.
- `boxes`: `list[NDArray[np.float64]]` — For each view, the boxes around the part, as `PartBoxDetector.detect` returns them.

**Returns:** `NDArray[np.bool_]` — For each pixel of each view, whether it shows the part.

**Implementation Details:**
- Key calls: `zip`, `view_boxes.astype`, `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.vision_language.BoxSegmenter.segment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.part_finding.vision_language.BoxSegmenter.segment`

### Class `ViewVote`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L179-L247`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L179-L247) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Decides which faces of a mesh belong to a part from the masks of the part in views
of the mesh.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `0.5` | The share of the views showing a face that have to mask it for the face to belong to the part. |
| `minimum_visible_pixels` | `int` | `20` | How many pixels of the part a view has to show to have a say in how sure the vote is. |

#### `ViewVote.belongs_to_part_mask`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L197-L222`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L197-L222) (26 LOC)

```python
def belongs_to_part_mask(self, mesh: trimesh.Trimesh, views: RenderedViews, masks: NDArray[np.bool_]) -> NDArray[np.bool_]
```

**Explanation:** Tallies per-face visibility counts (`shown`) and masked pixel counts (`masked`) across all rendered `views.silhouettes` using `np.bincount`, computes each visible face's mask share, and fills occluded faces via nearest-neighbor lookup (`scipy.spatial.cKDTree`) over triangle centers. Returns a boolean mask of faces whose vote share exceeds `self.threshold`.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh the views show.
- `views`: `RenderedViews` — The views.
- `masks`: `NDArray[np.bool_]` — For each pixel of each view, whether it shows the part.

**Returns:** `NDArray[np.bool_]` — For each face, whether it belongs to the part. A face no view shows takes the vote of the closest face a view shows.

**Implementation Details:**
- Key calls: `cKDTree(centers[is_shown]).query`, `cKDTree`, `np.zeros`, `shown.any`, `np.bincount`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:293 (VisionLanguagePartLocator.locate)`

#### `ViewVote.confidence`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L224-L247`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L224-L247) (24 LOC)

```python
def confidence(self, belongs_to_part_mask: NDArray[np.bool_], views: RenderedViews, masks: NDArray[np.bool_]) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `belongs_to_part_mask`: `NDArray[np.bool_]` — For each face, whether it belongs to the part.
- `views`: `RenderedViews` — The views the part was found in.
- `masks`: `NDArray[np.bool_]` — For each pixel of each view, whether it shows the part.

**Returns:** `float` — The share of the views showing at least `minimum_visible_pixels` pixels of the part that mask most of them; 0 if no view shows that much of it.

**Implementation Details:**
- Key calls: `zip`, `np.maximum`, `shows_part.sum`, `mask[shows_part].mean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:300 (VisionLanguagePartLocator.locate)`

### Class `VisionLanguagePartLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L254-L339`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L254-L339) | **Bases:** `PartLocator` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 5 test

Locates parts by rendering the mesh, finding each part in the views with a detector
and a segmenter, and letting the faces vote.

The faces found fall apart into connected pieces. A relationship that holds any
number of parts gets each piece as a part of its own; one that holds a single part
gets the piece the locator is most sure of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `detector` | `PartBoxDetector` | *(required)* | Puts boxes around a part in each view. |
| `segmenter` | `BoxSegmenter` | *(required)* | Masks the part inside the boxes. |
| `cameras` | `CameraRing` | `field(default_factory=CameraRing)` | Renders the views. |
| `vote` | `ViewVote` | `field(default_factory=ViewVote)` | Decides from the masks which faces belong to a part. |

#### `VisionLanguagePartLocator.locate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L284-L309`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L284-L309) (26 LOC)

```python
def locate(self, query: PartQuery) -> list[LocatedPart]
```

**Explanation:** Renders multi-view images of `query.mesh` via `self.cameras.render`, then for each relationship in `query.relationships` runs `self.detector.detect`, `self.segmenter.segment`, and `self.vote.belongs_to_part_mask`. Splits positive faces into connected mesh components (`_connected_pieces`), wraps each in a scored `LocatedPart`, keeps only the highest-confidence/largest component when `not relationship.holds_many`, and returns all located parts.

**Parameters:**
- `query`: `PartQuery` — The mesh and the parts wanted.

**Returns:** `list[LocatedPart]` — The parts found: for a relationship that holds a single part at most one, for one that holds any number each separate piece. A part that is not found is left out.

**Implementation Details:**
- Key calls: `self.detector.detect`, `self.segmenter.segment`, `self.vote.belongs_to_part_mask`, `belongs_to_part_mask.any`, `LocatedPart`, `np.flatnonzero`, `self.vote.confidence`, `self._connected_pieces`, `max`, `len` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Overrides: `semantic_digital_twin.part_finding.locating.PartLocator.locate`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:234 (PartFindingServer.answer)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:70 (test_a_remote_query_is_answered_like_a_local_one)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:194 (test_the_faces_of_a_handle_are_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:205 (test_a_part_no_view_shows_is_not_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:212 (test_of_two_handles_found_for_one_the_most_likely_is_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:221 (test_each_handle_of_a_pot_is_located_on_its_own)` (+1 more)

#### `VisionLanguagePartLocator.load`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L311-L316`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L311-L316) (6 LOC)

```python
def load(self) -> None
```

**Explanation:** Load the models, so that the first query does not wait for them.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.segmenter.load`, `self.detector.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:189 (PartFindingServer.serve_forever)`

#### `VisionLanguagePartLocator._connected_pieces`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:L319-L339`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py#L319-L339) (21 LOC)

```python
@staticmethod
def _connected_pieces(mesh: trimesh.Trimesh, belongs_to_part_mask: NDArray[np.bool_]) -> list[NDArray[np.bool_]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — A mesh.
- `belongs_to_part_mask`: `NDArray[np.bool_]` — For each face, whether it belongs to the parts.

**Returns:** `list[NDArray[np.bool_]]` — For each piece of the faces that is connected over shared vertices, which faces belong to it.

**Implementation Details:**
- Key calls: `trimesh.graph.connected_components`, `belongs_to_part_mask[adjacency].all`, `np.flatnonzero`, `np.zeros`, `len`, `pieces.append`, `connected.merge_vertices`, `mesh.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:302 (VisionLanguagePartLocator.locate)`
