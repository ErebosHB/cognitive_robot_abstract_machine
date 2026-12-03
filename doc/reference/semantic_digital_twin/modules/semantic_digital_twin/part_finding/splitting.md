[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.part_finding.splitting`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py) (434 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 21 total functions/methods (19 active, 2 test-only, 0 unreferenced)

## Overview

Implements `PartSplitter`, `ColoredShape`, and `CutBody` to partition a body's visual and collision meshes into separate part and remainder `Body` objects while preserving per-face colors, surface finishes, simulator properties, and optional convex collision decomposition.

> **Module docstring:** Splitting a part, such as a handle, off the shape of an object into a body of its own,
annotated as that part of the object's annotation.

## Contents

- **Classes:** [`MeshSplit`](#class-meshsplit) (5 methods), [`PartFinder`](#class-partfinder) (1 methods), [`PartSplitter`](#class-partsplitter) (7 methods), [`CutBody`](#class-cutbody) (1 methods), [`ColoredShape`](#class-coloredshape) (7 methods)

## Classes

### Class `MeshSplit`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L41-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L41-L97) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

A mesh cut into a part and the rest of it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mesh` | `trimesh.Trimesh` | *(required)* | The mesh that is cut. |
| `belongs_to_part_mask` | `NDArray[np.bool_]` | *(required)* | For each face of `mesh`, whether it belongs to the part. |

#### `MeshSplit.from_mesh`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L57-L69`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L57-L69) (13 LOC)

```python
@classmethod
def from_mesh(cls, mesh: trimesh.Trimesh, belongs_to_part_mask: NDArray[np.bool_]) -> MeshSplit | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh to split.
- `belongs_to_part_mask`: `NDArray[np.bool_]` — For each face of `mesh`, whether it belongs to the part.

**Returns:** `MeshSplit | None` — The faces of the part and the remaining faces; `None` if either would be empty.

**Implementation Details:**
- Key calls: `cls`, `belongs_to_part_mask.any`, `belongs_to_part_mask.all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:186 (LocatedFacesFinder.split)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:274 (test_the_pieces_keep_the_colors_of_the_faces_they_were_cut_from)`

#### `MeshSplit.part_faces`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L72-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L72-L76) (5 LOC)

```python
@property
def part_faces(self) -> NDArray[np.int64]
```

**Explanation:** Read-only property returning `np.flatnonzero(self.belongs_to_part_mask)`.

**Returns:** `NDArray[np.int64]` — The indices of the faces of `mesh` that belong to the part.

**Implementation Details:**
- Key calls: `np.flatnonzero`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:90 (MeshSplit.part)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:224 (PartSplitter._cut)`

#### `MeshSplit.rest_faces`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L79-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L79-L83) (5 LOC)

```python
@property
def rest_faces(self) -> NDArray[np.int64]
```

**Explanation:** Read-only property returning `np.flatnonzero(~self.belongs_to_part_mask)`.

**Returns:** `NDArray[np.int64]` — The indices of the remaining faces of `mesh`.

**Implementation Details:**
- Key calls: `np.flatnonzero`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:97 (MeshSplit.rest)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:225 (PartSplitter._cut)`

#### `MeshSplit.part`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L86-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L86-L90) (5 LOC)

```python
@cached_property
def part(self) -> trimesh.Trimesh
```

**Explanation:** Cached property returning `self.mesh.submesh([self.part_faces], append=True)`.

**Returns:** `trimesh.Trimesh` — The faces of the part, as a mesh.

**Implementation Details:**
- Key calls: `self.mesh.submesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 6)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:313 (CutBody.apply)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:315 (CutBody.apply)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:246 (test_located_faces_are_found_again_by_where_they_are)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:247 (test_located_faces_are_found_again_by_where_they_are)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:90 (test_a_shape_is_split_at_the_located_faces)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:94 (test_a_shape_is_split_at_the_located_faces)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:275 (test_the_pieces_keep_the_colors_of_the_faces_they_were_cut_from)` (+1 more)

#### `MeshSplit.rest`

- **Kind:** `cached_property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L93-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L93-L97) (5 LOC)

```python
@cached_property
def rest(self) -> trimesh.Trimesh
```

**Explanation:** Cached property returning `self.mesh.submesh([self.rest_faces], append=True)`.

**Returns:** `trimesh.Trimesh` — The remaining faces, as a mesh.

**Implementation Details:**
- Key calls: `self.mesh.submesh`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:93 (test_a_shape_is_split_at_the_located_faces)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:94 (test_a_shape_is_split_at_the_located_faces)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:276 (test_the_pieces_keep_the_colors_of_the_faces_they_were_cut_from)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:277 (test_the_pieces_keep_the_colors_of_the_faces_they_were_cut_from)`

### Class `PartFinder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L100-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L100-L111) | **Bases:** `ABC` | **Class references:** 3 prod, 0 test

Finds the piece of an object's mesh that is one of its parts.

#### `PartFinder.split`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L106-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L106-L111) (6 LOC)

```python
@abstractmethod
def split(self, mesh: trimesh.Trimesh) -> MeshSplit | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The object's mesh, in its root body's frame.

**Returns:** `MeshSplit | None` — `mesh` split into the part and the rest; `None` if the mesh has no such part.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.part_finding.locating.LocatedFacesFinder.split`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:220 (PartSplitter._cut)`

### Class `PartSplitter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L118-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L118-L274) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 13 test

Splits a part off the shape of a body into a new body fixed to it, optionally
annotating the new body as a part of the body's annotation.

The body keeps its inertial properties, which describe the whole object; each split
is one block of the world's modification history.

The visual shapes are cut, and the pieces collide as they look. A body whose
collision shapes differ from its visual shapes, such as a convex decomposition, is
only split with a `decomposer`; otherwise split before decomposing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `part_type` | `type[HasRootBody]` | *(required)* | The type of annotation the part is given, which also names the part's body. |
| `finder` | `PartFinder` | *(required)* | Finds the part in a body's shape. |
| `decomposer` | `MeshDecomposer \| None` | `None` | Gives the part and the rest new collision shapes from their visual shapes, for bodies whose collision shapes differ from their visual shapes. |

#### `PartSplitter.ensure_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L147-L162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L147-L162) (16 LOC)

```python
def ensure_part(self, *, whole: HasParts) -> HasRootBody | None
```

**Explanation:** The part of one annotation, split off its shape the first time it is asked for.

**Parameters:**
- `whole`: `HasParts` — The annotation whose part is wanted.

**Returns:** `HasRootBody | None` — The first part the annotation already has in the relationship field for `part_type`, if any; otherwise the part split off its shape, `None` if there is none to split off.

**Implementation Details:**
- Key calls: `self.split`, `relationship.held_parts`, `PartRelationshipInspector.from_part_type`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:67 (SplitPartFromShape._apply)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:153 (test_a_part_is_split_off_only_the_first_time_it_is_asked_for)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:156 (test_a_part_is_split_off_only_the_first_time_it_is_asked_for)`

#### `PartSplitter.split`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L164-L189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L164-L189) (26 LOC)

```python
def split(self, *, whole: HasParts, field_name: str='') -> HasRootBody | None
```

**Explanation:** Looks up the target part-whole relationship on `whole`, returns `None` if a single-valued relationship is already populated or if `self._cut(whole.root)` yields no part, then inside `world.modify_world()` applies the cut, instantiates `self.part_type(root=cut.apply())`, registers the semantic annotation on `world`, and attaches it via `whole.add`.

**Contract (Docstring):** Split the part off the shape of one annotation's root body and add it to the
annotation, unless the relationship field holds a single part and is set
already.

**Parameters:**
- `whole`: `HasParts` — The annotation whose root body's shape is split.
- `field_name`: `str` = `''` — The part-whole relationship field of the annotation the part is added to; found by the part's type if not given.

**Returns:** `HasRootBody | None` — The part, added to the annotation and its world; `None` if the field is set already, the finder finds none or the root body has no shape.

**Implementation Details:**
- Key calls: `world.modify_world`, `self.part_type`, `cut.apply`, `world.add_semantic_annotation`, `whole.add`, `self._cut`, `relationship.is_filled_in`, `PartRelationshipInspector.from_part_type`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:109 (AnnotationPartFinder._add)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:162 (PartSplitter.ensure_part)`
- Test references: `test/coraplex_test/test_bowl_grasping.py:53 (split_off_rim)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:184 (test_a_field_of_many_handles_gets_every_handle_split_off)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:421 (test_a_decomposer_gives_the_pieces_new_collision_shapes)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:148 (bowl)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:541 (_mug)` (+1 more)

#### `PartSplitter.split_body`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L191-L203`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L191-L203) (13 LOC)

```python
def split_body(self, body: Body) -> Body | None
```

**Explanation:** Split the part off the shape of a body, without annotating either of them.

**Parameters:**
- `body`: `Body` — The body whose shape is split; it keeps the rest of its shape.

**Returns:** `Body | None` — The new body of the part, fixed to `body` in its world; `None` if the finder finds none or the body has no shape.

**Implementation Details:**
- Key calls: `body._world.modify_world`, `cut.apply`, `self._cut`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:247 (test_a_part_is_split_off_a_single_body_without_annotating_it)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:301 (test_parts_of_the_same_type_split_off_the_same_body_share_a_name)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:302 (test_parts_of_the_same_type_split_off_the_same_body_share_a_name)`

#### `PartSplitter._cut`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L205-L234`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L205-L234) (30 LOC)

```python
def _cut(self, body: Body) -> CutBody | None
```

**Explanation:** Extracts `body.visual or body.collision`, validates that a `decomposer` is configured if `body` has distinct collision geometry (`CollisionDiffersFromVisualError`), wraps the shapes in `ColoredShape`, and runs `self.finder.split(colored.mesh)`. Builds a new negligible-inertia part `Body` and remainder `ShapeCollection` via `colored.piece`, optionally decomposing both collision meshes, and returns a `CutBody`.

**Parameters:**
- `body`: `Body` — The body whose shape is split.

**Returns:** `CutBody | None` — The part's body and the rest of the shape, not yet in the world; `None` if the finder finds no part or the body has no shape.

**Implementation Details:**
- Key calls: `CutBody`, `self._decomposed`, `ShapeCollection`, `colored.piece`, `Body`, `self._part_name`, `Inertial.negligible`, `self.finder.split`, `ColoredShape`, `CollisionDiffersFromVisualError` (+1 more)
- Raises: `CollisionDiffersFromVisualError` (If the body's collision shapes differ from its visual shapes and there is no `decomposer`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:181 (PartSplitter.split)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:199 (PartSplitter.split_body)`

#### `PartSplitter._has_own_collision`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L237-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L237-L252) (16 LOC)

```python
@staticmethod
def _has_own_collision(body: Body) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — A body.

**Returns:** `bool` — Whether it has both visual and collision shapes, and they differ.

**Implementation Details:**
- Key calls: `np.array_equal`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:216 (PartSplitter._cut)`

#### `PartSplitter._decomposed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L254-L267`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L254-L267) (14 LOC)

```python
def _decomposed(self, shapes: ShapeCollection, body: Body) -> ShapeCollection
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `shapes`: `ShapeCollection` — The visual shapes of a piece.
- `body`: `Body` — The body the piece belongs to.

**Returns:** `ShapeCollection` — The collision shapes `decomposer` makes of them.

**Implementation Details:**
- Key calls: `ShapeCollection`, `self.decomposer.apply_to_shape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:228 (PartSplitter._cut)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:227 (PartSplitter._cut)`

#### `PartSplitter._part_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L269-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L269-L274) (6 LOC)

```python
def _part_name(self, body: Body) -> PrefixedName
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body the part is split off.

**Returns:** `PrefixedName` — The part's type, under the body's name.

**Implementation Details:**
- Key calls: `PrefixedName`, `self.part_type.__name__.lower`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:223 (PartSplitter._cut)`

### Class `CutBody`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L278-L315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L278-L315) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A body's shape cut into the part's body and the rest, to be applied to the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body whose shape is cut. |
| `part` | `Body` | *(required)* | The part's body, not yet in the world. |
| `visual` | `ShapeCollection` | *(required)* | What the body looks like without the part. |
| `collision` | `ShapeCollection` | *(required)* | How the body collides without the part. |

#### `CutBody.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L303-L315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L303-L315) (13 LOC)

```python
def apply(self) -> Body
```

**Explanation:** Give the body the rest of its shape and fix the part's body to it.

Must be called while the world is being modified.

**Returns:** `Body` — The part's body.

**Implementation Details:**
- Key calls: `self.body._world.add_connection`, `FixedConnection`, `self.body.update_shapes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:186 (PartSplitter.split)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:203 (PartSplitter.split_body)`

### Class `ColoredShape`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L319-L434`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L319-L434) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

The shapes of a body as one mesh whose faces keep the colors of the shapes, so that
the pieces cut from it can be colored like it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes` | `ShapeCollection` | *(required)* | The shapes of the body. |

#### `ColoredShape.mesh`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L331-L352`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L331-L352) (22 LOC)

```python
@cached_property
def mesh(self) -> trimesh.Trimesh
```

**Explanation:** Cached property returning `trimesh.Trimesh(vertices=np.concatenate(vertices), faces=np.concatenate(faces), face_colors=np.concatenate(face_colors), process=False)`.

**Returns:** `trimesh.Trimesh` — The shapes as one mesh in the body's frame, each face colored as its shape looks there.

**Implementation Details:**
- Key calls: `trimesh.Trimesh`, `np.concatenate`, `vertices.append`, `trimesh.transform_points`, `shape.origin.to_np`, `faces.append`, `face_colors.append`, `self._face_colors`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:220 (PartSplitter._cut)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:383 (ColoredShape.faces)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:390 (ColoredShape.vertices)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:397 (ColoredShape.face_colors)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:342 (test_the_mesh_pieces_are_cut_from_copies_none_of_the_shapes)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:360 (test_the_faces_of_a_textured_shape_take_the_colour_of_its_texture)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:375 (ConvexHullDecomposer.apply_to_mesh_and_save)`

#### `ColoredShape._face_colors`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L355-L372`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L355-L372) (18 LOC)

```python
@staticmethod
def _face_colors(shape: Shape) -> NDArray[np.uint8]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `shape`: `Shape` — One of `shapes`.

**Returns:** `NDArray[np.uint8]` — The RGBA colour of each face of the shape's mesh, as the shape looks.

**Implementation Details:**
- Key calls: `np.asarray`, `np.tile`, `trimesh.visual.color.to_rgba`, `shape.color.to_rgba`, `len`, `isinstance`, `trimesh.visual.color.vertex_to_face_color`, `visual.to_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:345 (ColoredShape.mesh)`

#### `ColoredShape.faces`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L379-L383`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L379-L383) (5 LOC)

```python
@cached_property
def faces(self) -> NDArray[np.int64]
```

**Explanation:** Cached property returning `self.mesh.faces.view(np.ndarray)`.

**Returns:** `NDArray[np.int64]` — The vertex indices of each face of `mesh`.

**Implementation Details:**
- Key calls: `self.mesh.faces.view`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 32, tests: 49)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:408 (ColoredShape.piece)`
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:69 (_non_watertight_ring_mesh)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:160 (TestCopiedMeshLoads.test_reading_through_the_server_matches_reading_the_file)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:52 (server)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:73 (test_a_remote_query_is_answered_like_a_local_one)`, `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:85 (test_a_repeated_query_is_answered_from_the_cache)` (+44 more)

#### `ColoredShape.vertices`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L386-L390`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L386-L390) (5 LOC)

```python
@cached_property
def vertices(self) -> NDArray[np.float64]
```

**Explanation:** Cached property returning `self.mesh.vertices.view(np.ndarray)`.

**Returns:** `NDArray[np.float64]` — The positions of the vertices of `mesh`.

**Implementation Details:**
- Key calls: `self.mesh.vertices.view`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 35, tests: 35)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:410 (ColoredShape.piece)`
- Test references: `test/robokudo_test/test_foundation_pose.py:426 (test_multi_part_mesh_is_rewritten_as_one_mesh)`, `test/robokudo_test/test_utils_o3d_helper.py:769 (TestUtilsO3DHelper.test_create_sphere_from_translation)`, `test/robokudo_test/test_utils_o3d_helper.py:768 (TestUtilsO3DHelper.test_create_sphere_from_translation)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:159 (TestCopiedMeshLoads.test_reading_through_the_server_matches_reading_the_file)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:566 (world_mesh_vertex_bounds)` (+30 more)

#### `ColoredShape.face_colors`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L393-L397`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L393-L397) (5 LOC)

```python
@cached_property
def face_colors(self) -> NDArray[np.uint8]
```

**Explanation:** Cached property returning `np.asarray(self.mesh.visual.face_colors).view(np.ndarray)`.

**Returns:** `NDArray[np.uint8]` — The RGBA colour of each face of `mesh`.

**Implementation Details:**
- Key calls: `np.asarray(self.mesh.visual.face_colors).view`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:415 (ColoredShape.piece)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:268 (test_the_pieces_keep_the_color_of_the_shape)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:275 (test_the_pieces_keep_the_colors_of_the_faces_they_were_cut_from)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:276 (test_the_pieces_keep_the_colors_of_the_faces_they_were_cut_from)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:360 (test_the_faces_of_a_textured_shape_take_the_colour_of_its_texture)`

#### `ColoredShape.piece`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L399-L425`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L399-L425) (27 LOC)

```python
def piece(self, faces: NDArray[np.int64], body: Body) -> ShapeCollection
```

**Explanation:** Constructs a standalone `ShapeCollection` for the subset of triangle indices `faces` by compacting vertex indices with `np.unique(..., return_inverse=True)`, creating a `trimesh.Trimesh` with preserved `ColorVisuals` face colors, wrapping it in `Mesh.from_trimesh` in `body`'s frame, and propagating shared `finish` and `simulator_additional_properties`.

**Parameters:**
- `faces`: `NDArray[np.int64]` — The indices of the faces of `mesh` that make up the piece.
- `body`: `Body` — The body the piece belongs to, whose frame is the frame of `mesh`.

**Returns:** `ShapeCollection` — The piece as the shapes of `body`, colored like its faces, and with the surface finish and simulator properties that all of `shapes` share.

**Implementation Details:**
- Key calls: `ShapeCollection`, `list`, `self.shared`, `Mesh.from_trimesh`, `HomogeneousTransformationMatrix`, `trimesh.visual.ColorVisuals`, `trimesh.Trimesh`, `piece_faces.reshape`, `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:224 (PartSplitter._cut)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:225 (PartSplitter._cut)`

#### `ColoredShape.shared`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:L427-L434`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py#L427-L434) (8 LOC)

```python
def shared(self, attribute: Callable[[Shape], T]) -> T | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute`: `Callable[[Shape], T]` — Reads an attribute of a shape.

**Returns:** `T | None` — The attribute's value, if all `shapes` have the same; otherwise `None`.

**Implementation Details:**
- Key calls: `all`, `attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:420 (ColoredShape.piece)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:423 (ColoredShape.piece)`
