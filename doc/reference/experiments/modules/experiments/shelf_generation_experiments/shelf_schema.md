[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.shelf_generation_experiments.shelf_schema`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py) (906 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 3 classes, 0 top-level functions, 19 total functions/methods (15 active, 1 test-only, 3 unreferenced)

## Overview

Defines the generative relational shelf schema and Semantic Digital Twin spawners (`RelationalCircuitExperimentObject2D`, `RelationalCircuitExperimentShelfLayer`, `RelationalCircuitExperimentShelf`). Supports spawning a hollow `Cabinet` corpus with evenly spaced `ShelfLayer` slabs (handling top-surface layers specially), matching sampled objects to size-compatible real Sage10k PLY meshes via `MeshTypeMatcher`, centering PLY origins on their footprints, and seating spawned bodies onto slabs with 5 mm overlap so `is_supported_by` triggers cleanly.

## Contents

- **Classes:** [`RelationalCircuitExperimentObject2D`](#class-relationalcircuitexperimentobject2d) (3 methods), [`RelationalCircuitExperimentShelfLayer`](#class-relationalcircuitexperimentshelflayer) (1 methods), [`RelationalCircuitExperimentShelf`](#class-relationalcircuitexperimentshelf) (15 methods)

## Classes

### Class `RelationalCircuitExperimentObject2D`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L41-L251`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L41-L251) | **Bases:** `SpawnSpecification[Body]` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 12 test

An object on a shelf layer -- position is 2-D since z is determined by the layer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_type` | `ObjectType` | *(required)* | The category of the object. |
| `scale` | `Scale` | *(required)* | Physical dimensions of the object. |
| `pose` | `Pose2D` | *(required)* | Pose of the object relative to the centre of the shelf layer's content frame. |
| `source_id` | `str` | *(required)* | Identifier used to look up the PLY mesh file for this object in the dataset. |
| `name` | `str \| None` | `field(default=None, kw_only=True)` | Optional explicit name for the spawned body.  Falls back to `source_id` when unset, replacing the identifier previously carried on a now-removed `id` field. |
| `annotation` | `Body \| None` | `field(default=None, compare=False)` | The body spawned for this object in the world.  `None` until the object is spawned by `spawn`, which sets it to the body it creates. |

#### `RelationalCircuitExperimentObject2D._mesh_centered_on_footprint`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L83-L122`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L83-L122) (40 LOC)

```python
@staticmethod
def _mesh_centered_on_footprint(ply_file_path: Path, texture_file_path: Path, body: KinematicStructureEntity) -> Mesh
```

**Explanation:** Loads a Sage10k PLY mesh and its texture at native identity scale (`Scale(1, 1, 1)`) via `Mesh.from_ply_file`, measures `mesh.mesh.bounds`, and translates `mesh.origin` by `(-center_x, -center_y, -min_z)` relative to `body` so the body's frame sits at the mesh's horizontal center and lowest base point.

**Contract (Docstring):** Load a sage10k PLY mesh with its origin re-centred onto its own footprint.

A sage10k PLY's local origin is wherever the scan happened to put it -- a
corner, an edge, the true centre -- with no guarantee it means anything about
the object. Placing such a mesh at identity origin would seat the body's TF
frame on that arbitrary point instead of the object, so the same recorded
position visually offsets different meshes by different, mesh-specific amounts.
Re-centring here makes the body's TF frame sit at the mesh's true horizontal
centre and lowest point instead of at that arbitrary local origin.

**Parameters:**
- `ply_file_path`: `Path` — Path to the PLY geometry file.
- `texture_file_path`: `Path` — Path to the PLY's texture image.
- `body`: `KinematicStructureEntity` — The body the mesh's origin is expressed relative to.

**Returns:** `Mesh` — The mesh, with its origin re-centred onto its own footprint.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`, `Mesh.from_ply_file`, `str`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:184 (RelationalCircuitExperimentObject2D.spawn)`

#### `RelationalCircuitExperimentObject2D.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L124-L212`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L124-L212) (89 LOC)

```python
def spawn(self, world: World, mesh_path: Path | None, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None, x: float | None=None, y: float | None=None, z: float=0.0) -> Body
```

**Explanation:** Instantiates a `Body` in `world` carrying the footprint-centered PLY mesh loaded from `mesh_path` (raising `PathError` if missing). Attaches it under `parent` (defaulting to `world.root`) via a movable `Connection6DoF`, sets its initial `parent_connection.origin` from `parent_T_self` or `(x, y, z, pose.yaw)`, attaches a `NaturalLanguageWithTypeDescription` semantic annotation with `self.object_type`, stores the body in `self.annotation`, and returns it.

**Contract (Docstring):** Instantiate this object in *world* at the given absolute pose.

The mesh keeps its own native real-world size, since sage10k PLY assets already
carry their real dimensions; stretching them to an independently sampled scale
would distort them.

**Parameters:**
- `world`: `World` — The world the object is created in.
- `mesh_path`: `Path | None` — Directory containing the `objects/` sub-folder with PLY and texture files for this object.
- `name`: `str | None` = `None` — Overrides `name` for the spawned body's naming; falls back to `source_id` when neither is set.
- `parent`: `KinematicStructureEntity | None` = `None` — The parent kinematic structure entity. Defaults to the world's root when omitted.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — When given, the body is placed at this pose and *x*, *y*, *z* are ignored, so a caller that already computed the pose can reuse it for both spawning and later repositioning.
- `x`: `float | None` = `None` — Absolute x in the parent frame (defaults to `pose`'s x).
- `y`: `float | None` = `None` — Absolute y in the parent frame (defaults to `pose`'s y).
- `z`: `float` = `0.0` — Absolute z in the parent frame.

**Returns:** `Body` — The created `Body`.

**Implementation Details:**
- Mutates state: `self.annotation`
- Key calls: `world.modify_world`, `world.add_semantic_annotation`, `NaturalLanguageWithTypeDescription`, `Connection6DoF.create_with_dofs`, `world.add_body`, `world.add_connection`, `ShapeCollection`, `self._mesh_centered_on_footprint`, `parent_T_self.copy_with_new_reference_frames`, `HomogeneousTransformationMatrix.from_xyz_rpy` (+5 more)
- Raises: `PathError` (If *mesh_path* is `None` or does not exist.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 6)
- Overrides: `semantic_digital_twin.specifications.base.SpawnSpecification.spawn`
- Polymorphic/dynamic production references: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:764 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:847 (RelationalCircuitExperimentShelf.spawn_objects)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing_object.py:72 (test_shelf_object_mesh_is_centered_on_its_body_frame)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:178 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:265 (test_every_slab_spawns_at_the_given_thickness)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:316 (test_each_slab_is_placed_at_its_own_layers_height_rank)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:406 (test_an_object_on_the_shelfs_top_is_not_rejected_for_lack_of_headroom)` (+1 more)

#### `RelationalCircuitExperimentObject2D.local_bounding_box`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L214-L251`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L214-L251) (38 LOC)

```python
def local_bounding_box(self, footprint: Scale, reference_frame: KinematicStructureEntity) -> VolumetricBoundingBox
```

**Explanation:** Computes the yaw-rotated axis-aligned xy footprint of `footprint` around `(self.pose.x, self.pose.y)` in `reference_frame`, extended to `[-inf, +inf]` along z so it composes directly with `VolumetricGraphOfBoundingBoxes.free_space_from_bounding_boxes` without loading a 3D mesh. Currently unreferenced in production code.

**Contract (Docstring):** This object's axis-aligned footprint in *reference_frame*, from *footprint*'s
x/y extents rotated by `pose`'s own yaw around `pose`'s own
position, extended to an infinite z-column.

Matches :meth:`~semantic_digital_twin.semantic_annotations.mixins.
HasSupportingSurface._object_footprint_as_infinite_column`'s own convention, so
the result composes directly with :meth:`~semantic_digital_twin.
world_description.graph_of_convex_sets.boxes.VolumetricGraphOfBoundingBoxes.
free_space_from_bounding_boxes` without a real mesh: an object blocks its whole
vertical column regardless of its actual height, since which shelf layer it
sits on -- not this bound -- is what decides its z.

*footprint* is taken as a parameter rather than read from `scale`, since a
caller with a matched mesh candidate's real extents should pass those instead --
a spawned object keeps its mesh's native size, not `scale` (see
`spawn`).

**Parameters:**
- `footprint`: `Scale` — The x/y extents to rotate and bound.
- `reference_frame`: `KinematicStructureEntity` — The frame the returned box is expressed in.

**Returns:** `VolumetricBoundingBox` — The rotated footprint's axis-aligned bound, extended to all z.

**Implementation Details:**
- Key calls: `VolumetricBoundingBox`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `float`, `abs`, `math.sin`, `math.cos`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `RelationalCircuitExperimentShelfLayer`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L255-L394`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L255-L394) | **Bases:** `SpawnSpecification[ShelfLayer]` | **Decorators:** `@dataclass` | **Class references:** 15 prod, 10 test

A shelf layer for environment generation.

A layer's footprint is always its shelf's own width and length -- that is how layers
are extracted and how they are spawned -- so it carries no dimensions of its own.

It also carries where it sits vertically in its shelf. An object's own position is
two-dimensional, since it simply rests on the slab, so without these the height at
which a category tends to be kept -- books low, display pieces high -- is nowhere in
the data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `objects` | `list[RelationalCircuitExperimentObject2D]` | *(required)* | Objects placed on this layer, with positions relative to the shelf centre. |
| `theme_dominant_type` | `ObjectType` | *(required)* | The object type that occurs most often among this layer's shelf's objects. |
| `height_above_shelf_base` | `float` | `0.0` | Height of the slab above the base of its shelf, in metres.  This is the reachable height a robot has to plan for. Zero for a layer that was not extracted from a real shelf. |
| `relative_height` | `float` | `0.0` | Where the slab sits between its shelf's base (0) and top (1).  Carried alongside `height_above_shelf_base` because it is the form that transfers: "books sit low" holds across shelves of different heights, while a given height in metres does not. |
| `vertical_clearance` | `float` | `0.0` | Space above the slab, in metres, up to the next layer or the shelf's interior ceiling.  This is what decides whether an object fits, so keeping it lets that be learned from real shelves instead of assumed from evenly spaced layers. |
| `slab_top_height` | `float \| None` | `field(default=None, compare=False)` | Height of the slab's top face, in the shelf corpus's own frame.  `None` until `RelationalCircuitExperimentShelf.layers_with_geometry` computes it -- a layer that was only recorded or only sampled, never spawned, carries no real slab yet. |
| `maximum_object_extents` | `Scale \| None` | `field(default=None, compare=False)` | Largest object the layer accepts, as `(length, width, height)` on `(x, y, z)`.  `None` until `RelationalCircuitExperimentShelf.layers_with_geometry` computes it. Its height is the room up to the surface above, which is infinite for a layer resting on the shelf's top. |
| `annotation` | `ShelfLayer \| None` | `field(default=None, compare=False)` | The layer's supporting-surface annotation in the world.  `None` until the layer is spawned by `spawn`, which sets it to the annotation it creates. Each spawned object's own body lives on its `RelationalCircuitExperimentObject2D.annotation`, not here. |
| `name` | `str \| None` | `field(default=None, kw_only=True)` | Optional explicit name for the spawned layer annotation and its body. |

#### `RelationalCircuitExperimentShelfLayer.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L335-L394`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L335-L394) (60 LOC)

```python
def spawn(self, world: World, corpus: KinematicStructureEntity, shelf_scale: Scale, slab_thickness: float, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> ShelfLayer
```

**Explanation:** Spawns a `ShelfLayer` slab with `(shelf_scale.x, shelf_scale.y, slab_thickness)` at the mandatory `parent_T_self` pose (raising `ValueError` if omitted), reparents it under `corpus` via `world.move_branch` so the shelf moves rigidly as one unit, caches it in `self.annotation`, and eagerly runs `layer_annotation.calculate_supporting_surface()`.

**Contract (Docstring):** Spawn this layer's slab and reparent it under the shelf `corpus` so the whole
shelf moves as one unit when it is repositioned.

Calculates the slab's free space eagerly, since it is needed for every
placement query and survives a later
`semantic_digital_twin.world.World.merge_world` of the shelf into
another world intact, even though the annotation object it is calculated on
does not.

**Parameters:**
- `world`: `World` — The world the slab is added to.
- `corpus`: `KinematicStructureEntity` — The shelf corpus this layer belongs to; the slab is reparented under it once spawned.
- `shelf_scale`: `Scale` — The owning shelf's scale -- a layer carries no footprint of its own.
- `slab_thickness`: `float` — Thickness, in metres, of the spawned slab.
- `name`: `str | None` = `None` — Overrides `name` for the spawned annotation and body.
- `parent`: `KinematicStructureEntity | None` = `None` — The frame *parent_T_self* is expressed in, before the slab is reparented onto *corpus*. Defaults to the world's root when omitted.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The slab's pose in *parent*'s frame. Mandatory -- `height_above_shelf_base` is where this layer's objects were *recorded*, not an evenly-spaced slab grid position (see `RelationalCircuitExperimentShelf._layer_heights`), so there is no default pose that is not wrong by construction; the caller (normally `RelationalCircuitExperimentShelf.spawn`) must compute the real slab height itself.

**Returns:** `ShelfLayer` — The spawned layer's supporting-surface annotation.

**Implementation Details:**
- Mutates state: `self.annotation`
- Key calls: `world.modify_world`, `layer_annotation.calculate_supporting_surface`, `world.move_branch`, `ShelfLayer.get_annotation_specification(name or self.name or 'layer', ShelfLayer.get_default_root_kinematic_structure_en`, `ShelfLayer.get_annotation_specification`, `ShelfLayer.get_default_root_kinematic_structure_entity_specification`, `Scale`, `ValueError`
- Raises: `ValueError` (If *parent_T_self* is omitted.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `semantic_digital_twin.specifications.base.SpawnSpecification.spawn`
- Polymorphic/dynamic production references: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:764 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:847 (RelationalCircuitExperimentShelf.spawn_objects)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:178 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:265 (test_every_slab_spawns_at_the_given_thickness)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:316 (test_each_slab_is_placed_at_its_own_layers_height_rank)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:406 (test_an_object_on_the_shelfs_top_is_not_rejected_for_lack_of_headroom)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:425 (test_object_mesh_is_matched_to_its_sampled_size_not_just_its_type)`

### Class `RelationalCircuitExperimentShelf`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L398-L906`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L398-L906) | **Bases:** `SpawnSpecification[Cabinet]` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 13 test

A shelf and the horizontal layers its contents rest on.

The shelf defines the frame its contents are expressed in and always sits at that
frame's origin. Where a shelf happened to stand in the room it was extracted from
says nothing about shelves, so carrying it would only add a near-unique coordinate
per training row for a circuit to split on -- so, unlike
`RelationalCircuitExperimentObject2D`, a shelf carries no pose of its own; a
caller positions it by choosing `spawn`'s `parent` and `parent_T_self`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scale` | `Scale` | *(required)* | Scale of the shelf, as `(length, width, height)` on `(x, y, z)` |
| `layers` | `list[RelationalCircuitExperimentShelfLayer]` | *(required)* | The layers of the Shelf. |
| `theme_dominant_type` | `ObjectType` | *(required)* | The object type that occurs most often among this shelf's own objects, which its dimensions, layer count and contents are conditioned on. |
| `source_ids` | `list[MeshCandidate] \| None` | `field(default=None)` | Pool of candidate meshes used when placing objects on shelf layers. |
| `annotation` | `Cabinet \| None` | `field(default=None, compare=False)` | The shelf corpus's annotation in the world.  `None` until `spawn` is called, which sets it to the annotation it creates. |
| `name` | `str \| None` | `field(default=None, kw_only=True)` | Optional explicit name for the spawned corpus annotation and its body. |

#### `RelationalCircuitExperimentShelf.content_frame_yaw`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L444-L460`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L444-L460) (17 LOC)

```python
@staticmethod
def content_frame_yaw(shelf_yaw_radians: float=0.0, offset_degrees: float=90.0) -> float
```

**Explanation:** Absolute yaw, in radians, of the frame a shelf's layers are stored in.

Extraction rotates a raw object's offset from its shelf into this frame;
`spawn` builds the corpus at this same yaw relative to *parent_T_self*.

**Parameters:**
- `shelf_yaw_radians`: `float` = `0.0` — The raw shelf's own yaw, before extraction. Omitted at spawn time, since a spawned `RelationalCircuitExperimentShelf` carries no pose of its own.
- `offset_degrees`: `float` = `90.0` — Offset, in degrees, between a shelf's own yaw and its content frame's yaw.

**Returns:** `float` — The content frame's yaw, in radians.

**Implementation Details:**
- Key calls: `math.radians`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:504 (ShelfExtractor._object_in_content_frame)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:721 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:189 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:203 (test_content_frame_yaw_adds_the_offset_to_the_shelfs_own_yaw)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:219 (test_content_frame_yaw_defaults_to_the_offset_alone)`

#### `RelationalCircuitExperimentShelf.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L463-L468`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L463-L468) (6 LOC)

```python
@property
def world(self) -> World | None
```

**Explanation:** The world this shelf was spawned into, or `None` before `spawn` is
called.

**Returns:** `World | None` — Returns `None if self.annotation is None else self.annotation.root._world`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:904 (RelationalCircuitExperimentShelf.spawn)`

#### `RelationalCircuitExperimentShelf.parent`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L471-L480`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L471-L480) (10 LOC)

```python
@property
def parent(self) -> KinematicStructureEntity | None
```

**Explanation:** The frame this shelf's objects' poses are expressed relative to, or `None`
before `spawn` is called.

**Returns:** `KinematicStructureEntity | None` — Returns `None if self.annotation is None else self.annotation.root.parent_connection.parent`.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:173 (_cache_off_center_mesh)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1058 (_cache_book_mesh)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:33 (chair_mesh_directory)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:58 (close_and_oversized_book_candidates)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:181 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`

#### `RelationalCircuitExperimentShelf.corpus`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L483-L490`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L483-L490) (8 LOC)

```python
@property
def corpus(self) -> Body | None
```

**Explanation:** The shelf corpus's body, so a caller can check objects for collision against its
walls in addition to each other.

`None` before `spawn` is called.

**Returns:** `Body | None` — Returns `None if self.annotation is None else self.annotation.root`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RelationalCircuitExperimentShelf.corpus_footprint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L492-L513`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L492-L513) (22 LOC)

```python
def corpus_footprint(self, corpus_wall_thickness: float) -> Scale
```

**Explanation:** The footprint the spawned corpus occupies, in the shelf's own frame.

Padded by twice the corpus wall thickness so the carved-out interior is exactly
the shelf's own footprint -- otherwise a wall intrudes into the region objects
were trained to occupy, and an object placed near the training data's edge
margin collides with it (most visible on small shelves, where that margin is
thinner than the wall). A caller placing a shelf against a room wall has to
reserve this, not the bare footprint, or the corpus reaches through by the pad.

Taken from the shelf's own dimensions -- a layer carries none of its own.

**Parameters:**
- `corpus_wall_thickness`: `float` — Thickness, in metres, of the corpus walls.

**Returns:** `Scale` — The padded footprint.

**Implementation Details:**
- Key calls: `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:646 (RelationalCircuitExperimentShelf.layers_with_geometry)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:718 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:284 (test_the_corpus_interior_matches_the_shelfs_learned_dimensions)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:285 (test_the_corpus_interior_matches_the_shelfs_learned_dimensions)`

#### `RelationalCircuitExperimentShelf._seat_object_on_layer`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L516-L544`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L516-L544) (29 LOC)

```python
@staticmethod
def _seat_object_on_layer(object_: RelationalCircuitExperimentObject2D, body: Body, slab_top_z: float, corpus: KinematicStructureEntity) -> None
```

**Explanation:** Repositions a spawned object `body` vertically so its collision mesh underside (`body.collision.combined_mesh.bounds[0][2]`) sits 5 mm below `slab_top_z` (`slab_top_z - mesh_bottom - 0.005`) in `corpus` coordinates, ensuring visual contact and reliable `is_supported_by` detection.

**Contract (Docstring):** Lower *body* so its mesh rests on the layer slab with a small contact overlap.

Object meshes carry their own, mesh-specific origin offset, so seating them by
their measured collision bottom -- rather than by a fixed origin height -- both
makes them actually rest on the slab and gives the slight overlap that
`is_supported_by` needs to register support. Assumes the object is
upright, so its body-frame vertical extent equals its corpus-frame one.

**Parameters:**
- `object_`: `RelationalCircuitExperimentObject2D` — The object being seated, used to recompute the pose.
- `body`: `Body` — The already-spawned body to lower.
- `slab_top_z`: `float` — Height of the layer slab's top face in the corpus frame.
- `corpus`: `KinematicStructureEntity` — The shelf corpus body the pose is expressed relative to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:859 (RelationalCircuitExperimentShelf.spawn_objects)`

#### `RelationalCircuitExperimentShelf._rests_on_top`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L546-L568`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L546-L568) (23 LOC)

```python
def _rests_on_top(self, layer: RelationalCircuitExperimentShelfLayer, max_allowed_layer_height: float=1.6) -> bool
```

**Explanation:** Whether *layer* describes objects standing on the shelf rather than in it.

A shelf has one top, but layers are drawn independently and several can come
back recorded there, so only the highest takes it; the rest are ordinary levels.
Otherwise their slabs would land on each other with no room between them.

**Parameters:**
- `layer`: `RelationalCircuitExperimentShelfLayer` — The layer to classify.
- `max_allowed_layer_height`: `float` = `1.6` — The maximum height, in metres, at which a layer can be considered to rest on the shelf's top surface. Layers above this height are treated as not resting on the top surface, regardless of their relative height.

**Returns:** `bool` — `True` when its objects belong on the shelf's top surface.

**Implementation Details:**
- Key calls: `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:586 (RelationalCircuitExperimentShelf._layer_heights)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:594 (RelationalCircuitExperimentShelf._layer_heights)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:623 (RelationalCircuitExperimentShelf._surface_above_height)`

#### `RelationalCircuitExperimentShelf._layer_heights`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L570-L598`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L570-L598) (29 LOC)

```python
def _layer_heights(self, corpus_height: float) -> list[float]
```

**Explanation:** Computes evenly spaced slab heights across `corpus_height` for all interior layers (`step * (i + 1)` where `step = corpus_height / (len(interior_layers) + 1)`) while placing at most one qualifying top-surface layer (`_rests_on_top`) at `corpus_height`, mapping heights back in the original order of `self.layers` keyed by `id(layer)`.

**Contract (Docstring):** Height of each layer's slab in the parent frame, aligned to `layers`.

Slabs are spaced evenly across the corpus. A layer's `relative_height` records
where its objects were *found*, not where a slab is: a shelf level holding
nothing leaves no layer behind, so a measured gap is the distance to the next
*occupied* level rather than to the next shelf. Placing slabs at those heights
would carry that bias into the geometry and cluster them, while real shelves are
evenly divided. What the data does supply is how many levels a kind of shelf
has, and that decides how many slabs there are.

**Parameters:**
- `corpus_height`: `float` — Interior height of the shelf corpus, in metres.

**Returns:** `list[float]` — One height per layer, in the order of `layers`.

**Implementation Details:**
- Key calls: `id`, `self._rests_on_top`, `next`, `sorted`, `iter`, `range`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:647 (RelationalCircuitExperimentShelf.layers_with_geometry)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:745 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`

#### `RelationalCircuitExperimentShelf._surface_above_height`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L600-L628`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L600-L628) (29 LOC)

```python
def _surface_above_height(self, layer: RelationalCircuitExperimentShelfLayer, own_height: float, layer_heights: list[float], corpus_height: float, slab_thickness: float, corpus_wall_thickness: float) -> float
```

**Explanation:** Returns the corpus-frame z-height of the ceiling constraining objects on `layer`: `+inf` if the layer rests on top of the shelf, the corpus interior ceiling (`corpus_height / 2 - corpus_wall_thickness`) for the topmost interior layer, or the underside of the next higher slab (`min(heights_above) - corpus_height / 2 - slab_thickness / 2`).

**Contract (Docstring):** Height, in the corpus frame, of the surface a *layer*'s objects would pierce.

**Parameters:**
- `layer`: `RelationalCircuitExperimentShelfLayer` — The layer whose ceiling is wanted.
- `own_height`: `float` — That layer's own slab height above the shelf base, passed in rather than looked up: layers compare equal whenever they hold equal objects, so searching for one by value finds the wrong height.
- `layer_heights`: `list[float]` — Every layer's slab height above the shelf base.
- `corpus_height`: `float` — Interior height of the shelf corpus, in metres.
- `slab_thickness`: `float` — Thickness, in metres, of every layer slab.
- `corpus_wall_thickness`: `float` — Thickness, in metres, of the corpus walls.

**Returns:** `float` — The next slab's underside, the corpus interior ceiling, or infinity for a layer resting on the shelf's top, which has open air above it.

**Implementation Details:**
- Key calls: `min`, `self._rests_on_top`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:651 (RelationalCircuitExperimentShelf.layers_with_geometry)`

#### `RelationalCircuitExperimentShelf.layers_with_geometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L630-L670`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L630-L670) (41 LOC)

```python
def layers_with_geometry(self, slab_thickness: float=0.02, corpus_wall_thickness: float=0.03) -> list[RelationalCircuitExperimentShelfLayer]
```

**Explanation:** Returns shallow `dataclasses.replace` copies of `self.layers` populated with computed corpus-frame `slab_top_height` and `maximum_object_extents` (using a 1 cm vertical margin below `_surface_above_height`), enabling pre-spawn mesh matching and clearance validation.

**Contract (Docstring):** Copies of `layers`, each with
`RelationalCircuitExperimentShelfLayer.slab_top_height` and
`RelationalCircuitExperimentShelfLayer.maximum_object_extents` filled in,
in the order of `layers`.

An object taller than the room above its slab would pierce the surface above,
which no in-plane repair can fix, so that room is what a layer accepts.

**Parameters:**
- `slab_thickness`: `float` = `0.02` — Thickness, in metres, of every layer slab.
- `corpus_wall_thickness`: `float` = `0.03` — Thickness, in metres, of the corpus walls.

**Returns:** `list[RelationalCircuitExperimentShelfLayer]` — One geometry-populated layer per entry in `layers`.

**Implementation Details:**
- Key calls: `zip`, `self._surface_above_height`, `result.append`, `dataclasses.replace`, `Scale`, `self._layer_heights`, `self.corpus_footprint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:774 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:439 (test_a_shelf_without_mesh_candidates_matches_no_meshes)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:474 (test_layer_geometry_reports_the_height_its_slab_spawns_at)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:494 (test_a_layer_accepts_an_object_that_reaches_just_under_the_next_slab)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:511 (test_a_layer_on_the_shelfs_top_accepts_an_object_of_any_height)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:524 (test_every_layer_accepts_an_object_as_wide_as_the_shelf)` (+1 more)

#### `RelationalCircuitExperimentShelf.layer_named`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L672-L683`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L672-L683) (12 LOC)

```python
def layer_named(self, name: str) -> RelationalCircuitExperimentShelfLayer
```

**Explanation:** Resolve one of `layers` by the name its spawned annotation carries.

**Parameters:**
- `name`: `str` — The layer's spawned name, such as one returned by a placement query alongside the object it placed.

**Returns:** `RelationalCircuitExperimentShelfLayer` — The matching layer.

**Implementation Details:**
- Key calls: `next`, `str`
- Raises: `StopIteration` (If no layer of this shelf carries that name.)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RelationalCircuitExperimentShelf._spawn_corpus_and_slabs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L685-L776`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L685-L776) (92 LOC)

```python
def _spawn_corpus_and_slabs(self, world: World, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None, *, slab_thickness: float, corpus_wall_thickness: float) -> tuple[Body, list[RelationalCircuitExperimentShelfLayer]]
```

**Explanation:** Spawns the padded hollow `Cabinet` corpus (oriented by `content_frame_yaw()` and composed with optional `parent_T_self`) plus every `ShelfLayer` slab before any items are loaded. Sets `self.annotation` immediately and returns `(corpus_body, self.layers_with_geometry(...))`.

**Contract (Docstring):** Instantiate the shelf's corpus and every layer's slab, but none of its objects.

Sets `annotation` to the created corpus, so `world`, `parent`
and `corpus` read from it immediately -- a caller that wants to inspect or
resolve the layout before any mesh is loaded can do so between this and
`spawn_objects`.

**Parameters:**
- `world`: `World` — The world the shelf is added to.
- `name`: `str | None` = `None` — Overrides `name` for the spawned corpus annotation and body.
- `parent`: `KinematicStructureEntity | None` = `None` — The parent entity the shelf is placed under. Defaults to the world's root when omitted.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Where the shelf's own origin sits in *parent*'s frame. Applied on top of the shelf's intrinsic offset (identity, shifted only by `content_frame_yaw`'s offset and half its height) rather than replacing it, so the corpus and every layer move together as one rigid placement. Identity when omitted.
- `slab_thickness`: `float` — Thickness, in metres, of every layer slab.
- `corpus_wall_thickness`: `float` — Thickness, in metres, of the corpus walls.

**Returns:** `tuple[Body, list[RelationalCircuitExperimentShelfLayer]]` — The spawned corpus body, and `layers_with_geometry`.

**Implementation Details:**
- Mutates state: `self.annotation`
- Key calls: `self.layers_with_geometry`, `enumerate`, `zip`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `parent_T_self.dot`, `layer.spawn`, `self._layer_heights`, `Cabinet.get_annotation_specification(name or self.name or 'shelf_corpus', Cabinet.get_default_root_kinematic_structure_e`, `Cabinet.get_annotation_specification`, `Cabinet.get_default_root_kinematic_structure_entity_specification` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:894 (RelationalCircuitExperimentShelf.spawn)`

#### `RelationalCircuitExperimentShelf.match_meshes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L778-L816`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L778-L816) (39 LOC)

```python
def match_meshes(self, layers: list[RelationalCircuitExperimentShelfLayer]) -> dict[int, dict[int, MeshCandidate]]
```

**Explanation:** Matches every constant-pose `RelationalCircuitExperimentObject2D` across `layers` against `self.source_ids` using `MeshTypeMatcher.random_match` constrained by `layer.maximum_object_extents` and targeted at `object_.scale`, returning a nested `{layer_index: {object_index: MeshCandidate}}` map without requiring a live `World`.

**Contract (Docstring):** Pick a real mesh candidate for every constant-pose object this shelf's layers
hold, without spawning anything.

Needs no live `World`: every input (*layers*, `source_ids`) is
plain data, so a caller can match meshes -- and read off their
`MeshCandidate.scale` -- before deciding whether to spawn the layout at
all.

**Parameters:**
- `layers`: `list[RelationalCircuitExperimentShelfLayer]` — This shelf's own `layers_with_geometry`, passed in rather than recomputed so a caller that already has them (e.g. right after `_spawn_corpus_and_slabs`) reads the same heights spawning used.

**Returns:** `dict[int, dict[int, MeshCandidate]]` — Per layer index, per object index, the matched candidate. An object with a non-constant pose or no eligible candidate is simply absent.

**Implementation Details:**
- Key calls: `enumerate`, `object_.pose.x.is_constant`, `mesh_matcher.random_match`, `MeshTypeMatcher`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:902 (RelationalCircuitExperimentShelf.spawn)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:439 (test_a_shelf_without_mesh_candidates_matches_no_meshes)`

#### `RelationalCircuitExperimentShelf.spawn_objects`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L819-L861`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L819-L861) (43 LOC)

```python
@staticmethod
def spawn_objects(world: World, corpus_body: Body, layers: list[RelationalCircuitExperimentShelfLayer], matches: dict[int, dict[int, MeshCandidate]]) -> None
```

**Explanation:** Spawns the concrete PLY meshes for every `(layer_index, object_index)` entry in `matches` under `corpus_body` at `(object_.pose.x, object_.pose.y, layer.slab_top_height)`, updates `object_.source_id`, and lowers each spawned body into slab contact via `_seat_object_on_layer`.

**Contract (Docstring):** Spawn the real mesh for every object *matches* names, and seat it on its layer.

Unavoidably needs the real loaded mesh -- seating an object on its slab reads
the mesh's own collision bottom (see `_seat_object_on_layer`) -- so this
is the one phase of spawning that cannot run before mesh geometry exists.

**Parameters:**
- `world`: `World` — The world *corpus_body* was spawned into.
- `corpus_body`: `Body` — The shelf corpus body, from `_spawn_corpus_and_slabs`.
- `layers`: `list[RelationalCircuitExperimentShelfLayer]` — This shelf's own `layers_with_geometry`.
- `matches`: `dict[int, dict[int, MeshCandidate]]` — Per layer index, per object index, the candidate to spawn -- typically from `match_meshes`, possibly narrowed by a resolver. An object absent from its layer's matches is left unspawned.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `matches.get`, `layer_matches.get`, `object_.spawn`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `RelationalCircuitExperimentShelf._seat_object_on_layer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:903 (RelationalCircuitExperimentShelf.spawn)`

#### `RelationalCircuitExperimentShelf.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:L863-L906`](../../../../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py#L863-L906) (44 LOC)

```python
def spawn(self, world: World, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None, slab_thickness: float=0.02, corpus_wall_thickness: float=0.03) -> Cabinet
```

**Explanation:** End-to-end spawner for a `RelationalCircuitExperimentShelf` in `world`: instantiates the corpus and all slabs via `_spawn_corpus_and_slabs`, resolves size-compatible mesh candidates via `match_meshes`, spawns and seats every matched item via `spawn_objects`, mutating `self.annotation` and child annotations in place and returning the `Cabinet` annotation.

**Contract (Docstring):** Instantiate the shelf and its objects inside a `World`.

Mutates `self` in place: `annotation` is set to the created corpus (so
`world`, `parent` and `corpus` read from it), each
`RelationalCircuitExperimentShelfLayer`'s own `RelationalCircuitExperimentShelfLayer.annotation` is set to its slab,
and each spawned `RelationalCircuitExperimentObject2D`'s `RelationalCircuitExperimentObject2D.annotation` is set to
its body -- so a caller keeps using this same shelf afterwards instead of a
separate handle.

**Parameters:**
- `world`: `World` — The world the shelf is added to.
- `name`: `str | None` = `None` — Overrides `name` for the spawned corpus annotation and body.
- `parent`: `KinematicStructureEntity | None` = `None` — The parent entity the shelf is placed under. Defaults to the world's root when omitted.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Where the shelf's own origin sits in *parent*'s frame. Applied on top of the shelf's intrinsic offset rather than replacing it, so the corpus and every layer move together as one rigid placement. Identity when omitted.
- `slab_thickness`: `float` = `0.02` — Thickness, in metres, of every layer slab.
- `corpus_wall_thickness`: `float` = `0.03` — Thickness, in metres, of the corpus walls.

**Returns:** `Cabinet` — The spawned corpus annotation.

**Implementation Details:**
- Key calls: `RelationalCircuitExperimentShelf.spawn_objects`, `self.match_meshes`, `self._spawn_corpus_and_slabs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 8)
- Overrides: `semantic_digital_twin.specifications.base.SpawnSpecification.spawn`
- Polymorphic/dynamic production references: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:764 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:847 (RelationalCircuitExperimentShelf.spawn_objects)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1114 (test_extracted_contents_spawn_within_the_layer_footprint)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:132 (_slab_footprints)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:149 (_slab_heights)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:178 (test_shelf_mounts_at_the_origin_of_the_parent_it_is_given)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:265 (test_every_slab_spawns_at_the_given_thickness)` (+3 more)
