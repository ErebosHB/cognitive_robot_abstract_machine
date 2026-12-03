[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.part_finding.locating`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py) (186 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines `PartQuery`, `LocatedPart`, the `PartLocator` interface, `KnownPartLocator`, and `LocatedFacesFinder` for mapping part-whole queries to mesh face subsets.

> **Module docstring:** Locating the parts an annotation's part-whole relationships call for in the mesh of its
root body, as faces of that mesh.

A `PartLocator` answers a `PartQuery` -- a mesh and the type of annotation
it belongs to -- with the faces of each part it finds. It may run on this machine or on
a server, which is why both the query and the answer are plain data.

## Contents

- **Classes:** [`PartQuery`](#class-partquery) (4 methods), [`LocatedPart`](#class-locatedpart) (0 methods), [`PartLocator`](#class-partlocator) (1 methods), [`KnownPartLocator`](#class-knownpartlocator) (1 methods), [`LocatedFacesFinder`](#class-locatedfacesfinder) (1 methods)

## Classes

### Class `PartQuery`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L32-L101`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L32-L101) | **Decorators:** `@dataclass` | **Class references:** 15 prod, 10 test

The question which faces of a mesh belong to the parts an annotation's part-whole
relationships call for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vertices` | `NDArray[np.float64]` | *(required)* | The mesh's vertices, as rows of x, y and z in the frame of the annotation's root body, its z-axis pointing up. |
| `faces` | `NDArray[np.int64]` | *(required)* | The mesh's triangles, as rows of three indices into `vertices`. |
| `whole_type` | `type[HasParts]` | *(required)* | The type of annotation the mesh belongs to. |
| `relationship_names` | `list[str]` | *(required)* | The names of the part-whole relationships whose parts are wanted. |

#### `PartQuery.from_mesh`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L60-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L60-L77) (18 LOC)

```python
@classmethod
def from_mesh(cls, mesh: trimesh.Trimesh, whole_type: type[HasParts], relationship_names: list[str]) -> PartQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh of an annotation's root body, in its frame.
- `whole_type`: `type[HasParts]` — The type of the annotation.
- `relationship_names`: `list[str]` — The part-whole relationships whose parts are wanted.

**Returns:** `PartQuery` — The query for those parts.

**Implementation Details:**
- Key calls: `cls`, `np.asarray`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:78 (AnnotationPartFinder.find_parts)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:44 (mug_query)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:177 (test_a_query_survives_being_sent_as_json)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:194 (test_the_faces_of_a_handle_are_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:205 (test_a_part_no_view_shows_is_not_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:212 (test_of_two_handles_found_for_one_the_most_likely_is_located)` (+2 more)

#### `PartQuery.mesh`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L80-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L80-L84) (5 LOC)

```python
@cached_property
def mesh(self) -> trimesh.Trimesh
```

**Explanation:** Cached property returning `trimesh.Trimesh(vertices=self.vertices, faces=self.faces, process=False)`.

**Returns:** `trimesh.Trimesh` — The mesh, its faces in the order of `faces`.

**Implementation Details:**
- Key calls: `trimesh.Trimesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:106 (AnnotationPartFinder._add)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:285 (VisionLanguagePartLocator.locate)`

#### `PartQuery.relationships`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L87-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L87-L94) (8 LOC)

```python
@property
def relationships(self) -> list[PartRelationshipInspector]
```

**Explanation:** Read-only property returning `[PartRelationshipInspector.named(whole_type=self.whole_type, name=name) for name in self.relationship_names]`.

**Returns:** `list[PartRelationshipInspector]` — The part-whole relationships whose parts are wanted.

**Implementation Details:**
- Key calls: `PartRelationshipInspector.named`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:288 (VisionLanguagePartLocator.locate)`
- Test references: `test/segmind_test/test_orm.py:51 (test_a_detector_refers_to_its_tracked_body_through_semantic_digital_twin_s_table)`

#### `PartQuery.whole_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L97-L101`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L97-L101) (5 LOC)

```python
@property
def whole_name(self) -> str
```

**Explanation:** Read-only property returning `camel_case_to_words(self.whole_type.__name__)`.

**Returns:** `str` — What the annotation is called in plain words, such as `"mug"`.

**Implementation Details:**
- Key calls: `camel_case_to_words`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:290 (VisionLanguagePartLocator.locate)`

### Class `LocatedPart`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L105-L123`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L105-L123) | **Decorators:** `@dataclass` | **Class references:** 15 prod, 2 test

A part found in the mesh of a `PartQuery`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relationship_name` | `str` | *(required)* | The name of the part-whole relationship the part belongs to. |
| `faces` | `NDArray[np.int64]` | *(required)* | The indices of the mesh's faces that make up the part. |
| `confidence` | `float` | *(required)* | How sure the locator is that these faces are the part, from 0 to 1. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L126-L138`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L126-L138) | **Bases:** `ABC` | **Class references:** 7 prod, 0 test

Finds which faces of a mesh belong to the parts of an annotation.

#### `PartLocator.locate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L132-L138`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L132-L138) (7 LOC)

```python
@abstractmethod
def locate(self, query: PartQuery) -> list[LocatedPart]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `query`: `PartQuery` — The mesh and the parts wanted.

**Returns:** `list[LocatedPart]` — The parts found: for a relationship that holds a single part at most one, for one that holds any number each separate piece. A part that is not found is left out.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Overridden by: `semantic_digital_twin.adapters.part_finding.client.RemotePartLocator.locate`, `semantic_digital_twin.part_finding.locating.KnownPartLocator.locate`, `semantic_digital_twin.part_finding.vision_language.VisionLanguagePartLocator.locate`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:80 (AnnotationPartFinder.find_parts)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:70 (test_a_remote_query_is_answered_like_a_local_one)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:194 (test_the_faces_of_a_handle_are_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:205 (test_a_part_no_view_shows_is_not_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:212 (test_of_two_handles_found_for_one_the_most_likely_is_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:221 (test_each_handle_of_a_pot_is_located_on_its_own)` (+1 more)

### Class `KnownPartLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L142-L160`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L142-L160) | **Bases:** `PartLocator` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 3 test

Answers every query with the same parts: a stand-in for a real locator wherever the
answer is known beforehand, such as in tests.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parts` | `list[LocatedPart]` | `field(default_factory=list)` | The parts every query is answered with. |
| `queries` | `list[PartQuery]` | `field(default_factory=list, init=False)` | The queries asked so far, oldest first. |

#### `KnownPartLocator.locate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L158-L160`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L158-L160) (3 LOC)

```python
def locate(self, query: PartQuery) -> list[LocatedPart]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `PartQuery` — The mesh and the parts wanted.

**Returns:** `list[LocatedPart]` — The parts found: for a relationship that holds a single part at most one, for one that holds any number each separate piece. A part that is not found is left out.

**Implementation Details:**
- Key calls: `list`, `self.queries.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.locating.PartLocator.locate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `semantic_digital_twin.part_finding.locating.PartLocator.locate`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:70 (test_a_remote_query_is_answered_like_a_local_one)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:194 (test_the_faces_of_a_handle_are_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:205 (test_a_part_no_view_shows_is_not_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:212 (test_of_two_handles_found_for_one_the_most_likely_is_located)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:221 (test_each_handle_of_a_pot_is_located_on_its_own)` (+1 more)

### Class `LocatedFacesFinder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L167-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L167-L186) | **Bases:** `PartFinder` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 12 test

Finds a part whose faces were located in a mesh before, either in that mesh or in
what is left of it after other parts were split off, by the faces' centers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `face_centers` | `NDArray[np.float64]` | *(required)* | The centers of the part's faces, as rows of x, y and z. |
| `tolerance` | `float` | `1e-06` | How far a face's center may lie from one of `face_centers` to still be one of the part's faces, in meters. |

#### `LocatedFacesFinder.split`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:L184-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py#L184-L186) (3 LOC)

```python
def split(self, mesh: trimesh.Trimesh) -> MeshSplit | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The object's mesh, in its root body's frame.

**Returns:** `MeshSplit | None` — `mesh` split into the part and the rest; `None` if the mesh has no such part.

**Implementation Details:**
- Key calls: `MeshSplit.from_mesh`, `cKDTree(self.face_centers).query`, `cKDTree`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.part_finding.splitting.PartFinder.split) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.part_finding.splitting.PartFinder.split`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:244 (test_located_faces_are_found_again_by_where_they_are)`
