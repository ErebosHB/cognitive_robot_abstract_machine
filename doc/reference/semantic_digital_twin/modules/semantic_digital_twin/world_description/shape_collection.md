[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.shape_collection`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py) (463 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 1 top-level functions, 32 total functions/methods (30 active, 2 test-only, 0 unreferenced)

## Overview

Implements `ShapeCollection` and `BoundingBoxCollection` containers for frame-bound lists of shapes and axis-aligned bounding boxes, supporting mesh concatenation, frame alignment, dyeing, and conversion from/to `random_events` `Event`s.

> **Module docstring:** Collections of shapes and of bounding boxes.

## Contents

- **Top-Level Functions:** [`_padded_to_3d`](#_padded_to_3d)
- **Classes:** [`ShapeCollection`](#class-shapecollection) (19 methods), [`BoundingBoxCollection`](#class-boundingboxcollection) (12 methods)

## Top-Level Functions

### `_padded_to_3d`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L456-L463`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L456-L463) (8 LOC)

```python
def _padded_to_3d(coordinates: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `coordinates`: `npt.NDArray[np.float64]` — A 2- or 3-element coordinate array.

**Returns:** `npt.NDArray[np.float64]` — The same coordinates, padded with trailing zeros to 3 elements.

**Implementation Details:**
- Key calls: `np.pad`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:377 (BoundingBoxCollection.from_simple_event)`

## Classes

### Class `ShapeCollection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L48-L255`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L48-L255) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

A collection of shapes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes` | `list[Shape]` | `field(default_factory=list)` | The shapes contained in this collection. |
| `reference_frame` | `KinematicStructureEntity \| None` | `None` | Backreference to the kinematic structure entity this collection belongs to. |

#### `ShapeCollection.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L64-L70`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L64-L70) (7 LOC)

```python
@property
def world(self) -> World | None
```

**Explanation:** The world this collection belongs to.

**Returns:** `World | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 61, tests: 83)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:137 (ShapeCollection.append)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:235 (ShapeCollection.center_of_mass_in_world)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:95 (KitchenWithFilledDrawer.kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:104 (KitchenWithFilledDrawer.world_T_bowl_goal)`, `test/coraplex_test/test_bowl_and_cup.py:102 (KitchenWithFilledDrawer.world_T_bowl_goal)`, `test/coraplex_test/test_bowl_and_cup.py:116 (KitchenWithFilledDrawer.world_T_cup_goal)`, `test/coraplex_test/test_bowl_and_cup.py:112 (KitchenWithFilledDrawer.world_T_cup_goal)` (+78 more)

#### `ShapeCollection.dye_shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L72-L79`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L72-L79) (8 LOC)

```python
def dye_shapes(self, color: Color)
```

**Explanation:** Sets `shape.color = color` on every `Shape` in `self.shapes`. Used cross-package in visualization, demos, and semantic highlighting.

**Contract (Docstring):** Dye all shapes in this collection with the given color.

**Parameters:**
- `color`: `Color` — The color to dye the shapes with.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 1, tests: 4)
- Cross-package callers: `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:348 (CollisionMatrixTable._table_item_callback)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:347 (CollisionMatrixTable._table_item_callback)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1088 (HasSupportingSurface.spawn_bounding_boxes_as_region)`
- Test references: `test/experiments_test/test_sage10k.py:56 (wall_door_handle_world)`, `test/experiments_test/test_sage10k.py:48 (wall_door_handle_world)`, `test/experiments_test/test_sage10k.py:73 (wall_door_handle_world)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:263 (test_the_pieces_keep_the_color_of_the_shape)`

#### `ShapeCollection.transform_all_shapes_to_own_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L81-L88`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L81-L88) (8 LOC)

```python
def transform_all_shapes_to_own_frame(self)
```

**Explanation:** Transform all shapes into this collections' frame in-place.

**Implementation Details:**
- Key calls: `self._transform_shape_to_reference_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:977 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:582 (Body.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:583 (Body.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:681 (Region.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape_collections.py:34 (test_post_init_transformation)`, `test/semantic_digital_twin_test/test_geometry/test_shape_collections.py:45 (test_post_init_transformation)`

#### `ShapeCollection._transform_shape_to_reference_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L90-L122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L90-L122) (33 LOC)

```python
def _transform_shape_to_reference_frame(self, shape: Shape) -> None
```

**Explanation:** Aligns `shape.origin` in place to `self.reference_frame`: assigns `self.reference_frame` if `shape.origin.reference_frame` is `None`, returns early if already matching or unbound to a world, raises `MismatchingWorld` if the frames belong to different worlds, and otherwise transforms `shape.origin` via `self.reference_frame._world.transform` while logging a warning.

**Contract (Docstring):** Transform `shape`'s origin into this collection's reference frame in-place.

A shape without a reference frame adopts the collection's frame. Cross-frame
transforms are logged; transforming across worlds raises
`MismatchingWorld`.

**Parameters:**
- `shape`: `Shape`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.reference_frame._world.transform`, `logger.warning`, `MismatchingWorld`
- Raises: `MismatchingWorld`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:88 (ShapeCollection.transform_all_shapes_to_own_frame)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:138 (ShapeCollection.append)`

#### `ShapeCollection.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L124-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L124-L125) (2 LOC)

```python
def __getitem__(self, index: int) -> Shape
```

**Explanation:** Returns the `Shape` at integer position `index` from `self.shapes`.

**Parameters:**
- `index`: `int`

**Returns:** `Shape`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ShapeCollection.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L127-L128`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L127-L128) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of shapes (`len(self.shapes)`) in this collection.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ShapeCollection.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L130-L131`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L130-L131) (2 LOC)

```python
def __iter__(self) -> Iterator[Shape]
```

**Explanation:** Returns an iterator over `self.shapes`.

**Returns:** `Iterator[Shape]`

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.shape_collection.BoundingBoxCollection.__iter__`

#### `ShapeCollection.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L133-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L133-L134) (2 LOC)

```python
def __contains__(self, shape: Shape) -> bool
```

**Explanation:** Returns `True` if `shape` is present in `self.shapes`, `False` otherwise.

**Parameters:**
- `shape`: `Shape`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ShapeCollection.append`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L136-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L136-L139) (4 LOC)

```python
def append(self, shape: Shape)
```

**Explanation:** Appends `shape` to `self.shapes`, first transforming its origin into `self.reference_frame` via `_transform_shape_to_reference_frame` whenever the collection is attached to a `world`. Currently only exercised in tests.

**Parameters:**
- `shape`: `Shape`

**Implementation Details:**
- Key calls: `self.shapes.append`, `self._transform_shape_to_reference_frame`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape_collections.py:44 (test_post_init_transformation)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:105 (add_box_body)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:105 (add_box_body)`

#### `ShapeCollection.copy_without_reference_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L141-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L141-L147) (7 LOC)

```python
def copy_without_reference_frame(self) -> ShapeCollection
```

**Explanation:** Returns a new `ShapeCollection` whose shapes are detached copies created via `shape.copy_without_reference_frame()`, stripping world/frame bindings so the geometry can be reused across worlds.

**Contract (Docstring):** Creates a copy of this shape collection without the reference frame.

**Returns:** `ShapeCollection`

**Implementation Details:**
- Key calls: `ShapeCollection`, `shape.copy_without_reference_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 1, tests: 1)
- Cross-package callers: `robokudo/src/robokudo/perception_beliefs.py:126 (PerceptionBelief.from_hypothesis)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:126 (KinematicStructureEntitySpecification.to_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:410 (KinematicStructureEntitySpecification.from_event)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:449 (KinematicStructureEntitySpecification.from_3d_points)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:501 (BodySpecification.to_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:499 (BodySpecification.to_domain_object)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:190 (test_create_shape_from_geometry_reuses_shape_for_repeated_geometry)`

#### `ShapeCollection.combined_mesh`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L150-L162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L150-L162) (13 LOC)

```python
@cached_property
def combined_mesh(self) -> Trimesh
```

**Explanation:** Cached property that copies each `Shape.mesh` in `self.shapes`, applies its local `shape.origin.to_np()` transform, and concatenates them into a single `trimesh.Trimesh` via `concatenate`. Widely used for collision geometry inspection, bounds queries, and raytracing.

**Contract (Docstring):** Combines all shapes into a single mesh, applying the respective transformations.

**Returns:** `Trimesh` — A single Trimesh representing the combined collision geometry.

**Implementation Details:**
- Key calls: `concatenate`, `shape.origin.to_np`, `shape.mesh.copy`, `mesh.apply_transform`, `transformed_meshes.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 7, dynamic: 3, tests: 37)
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:536 (RelationalCircuitExperimentShelf._seat_object_on_layer)`, `robokudo/src/robokudo/utils/region.py:73 (region_obb)`, `segmind/src/segmind/datastructures/events.py:223 (AbstractContactEvent.__post_init__)`, `segmind/src/segmind/datastructures/events.py:230 (AbstractContactEvent.__post_init__)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:248 (PartSplitter._has_own_collision)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:108 (KinematicStructureEntitySpecification.scale)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:227 (ShapeCollection.center_of_mass_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:250 (ShapeCollection.min_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:255 (ShapeCollection.max_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:626 (Body.combined_mesh)` (+1 more)
- Test references: `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:36 (body_visual_mesh)`, `test/semantic_digital_twin_test/test_gltf_loader.py:148 (TestGLTFLoader.test_trimesh_to_body)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:291 (test_a_found_handle_becomes_the_mugs_handle)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:292 (test_a_found_handle_becomes_the_mugs_handle)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:163 (test_a_set_handle_field_is_not_split_again)` (+32 more)

#### `ShapeCollection.as_bounding_box_collection_at_origin`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L164-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L164-L186) (23 LOC)

```python
def as_bounding_box_collection_at_origin(self, origin: HomogeneousTransformationMatrix) -> BoundingBoxCollection
```

**Explanation:** Provides the bounding box collection for this entity given a transformation
matrix as origin.

**Parameters:**
- `origin`: `HomogeneousTransformationMatrix` — The origin to express the bounding boxes from.

**Returns:** `BoundingBoxCollection` — A collection of bounding boxes in world-space coordinates.

**Implementation Details:**
- Key calls: `BoundingBoxCollection`, `local_bb.transform_to_origin`, `world_bboxes.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 3, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1151 (HasSupportingSurface.planar_free_space)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:198 (ShapeCollection.as_bounding_box_collection_in_frame)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:240 (ShapeCollection.scale)`
- Test references: `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:86 (PipelineTestCase.test_center_local_geometry_and_preserve_world_pose)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:110 (PipelineTestCase.test_center_local_geometry_and_preserve_world_pose)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:715 (test_planar_free_space_computes_a_missing_supporting_surface)`

#### `ShapeCollection.as_bounding_box_collection_in_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L188-L200`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L188-L200) (13 LOC)

```python
def as_bounding_box_collection_in_frame(self, reference_frame: KinematicStructureEntity) -> BoundingBoxCollection
```

**Explanation:** Computes a `BoundingBoxCollection` of all shapes in this collection expressed in `reference_frame` by delegating to `as_bounding_box_collection_at_origin(HomogeneousTransformationMatrix(reference_frame=reference_frame))`.

**Contract (Docstring):** Provides the bounding box collection for this entity in the given reference
frame.

**Parameters:**
- `reference_frame`: `KinematicStructureEntity` — The reference frame to express the bounding boxes in.

**Returns:** `BoundingBoxCollection` — A collection of bounding boxes in world-space coordinates.

**Implementation Details:**
- Key calls: `self.as_bounding_box_collection_at_origin`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 3, dynamic: 14, tests: 12)
- Cross-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:253 (MilkTransportDemonstration._milk_pose_on)`, `coraplex/src/coraplex/robot_plans/mixins.py:500 (HasGraspApproach.distance_to_boundary)`, `robokudo/src/robokudo/annotators/static_object_detector.py:260 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/perception_beliefs.py:397 (ObjectMatcher.visual_center)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:272 (Fingertips._facing_point)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:292 (Fingertips._bounding_box)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:293 (Aperture.create_with_new_region_in_world_from_body)`
- Test references: `test/coraplex_test/test_container_actions.py:157 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`, `test/coraplex_test/test_tracy_montessori_demo.py:66 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/segmind_test/test_detectors/test_grasps.py:85 (_bottom_of)`, `test/segmind_test/test_detectors/test_robot_bodies.py:70 (_top_of)`, `test/segmind_test/test_detectors/test_robot_bodies.py:79 (_bottom_of)` (+7 more)

#### `ShapeCollection.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L202-L206`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L202-L206) (5 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2394 (test_a_carry_runs_where_the_statechart_was_received)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:346 (test_connection_json_serialization_with_world)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:389 (test_screw_connection_json_serialization_with_world)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:467 (test_joint_state_resolves_the_connection_it_was_built_from)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:495 (test_a_spatial_type_survives_a_json_round_trip)` (+1 more)

#### `ShapeCollection._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L209-L220`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L209-L220) (12 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** The collection belongs to the frame all its shapes are expressed in, which is
the entity it was written from, such as a body whose shapes are replaced.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `len`, `next`, `iter`, `frames.values`, `id`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `ShapeCollection.center_of_mass_in_world`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L222-L235`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L222-L235) (14 LOC)

```python
def center_of_mass_in_world(self) -> Point3
```

**Explanation:** Implementation defined in source.

**Returns:** `Point3` — The center of mass of this shape collection in the world coordinate frame.

**Implementation Details:**
- Key calls: `self.world.transform`, `Point3`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:522 (test_is_body_in_gripper)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:523 (test_is_body_in_gripper)`

#### `ShapeCollection.scale`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L238-L245`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L238-L245) (8 LOC)

```python
@property
def scale(self)
```

**Explanation:** Property returning the overall 3D `Scale` (depth, width, height) of the axis-aligned bounding box enclosing all shapes in `self.reference_frame`.

**Implementation Details:**
- Key calls: `self.as_bounding_box_collection_at_origin(HomogeneousTransformationMatrix(reference_frame=self.reference_frame)).boundin`, `self.as_bounding_box_collection_at_origin`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 21, tests: 13)
- Cross-package callers: `robokudo/src/robokudo/perception_beliefs.py:426 (ObjectMatcher._agree_in_size)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:43 (drawer_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:81 (door_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:96 (door_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:130 (dresser_from_body_in_world)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1289 (test_elevator_navigation)`, `test/robokudo_test/test_perception_beliefs.py:294 (TestNewObjects.test_new_object_is_a_box_of_the_size_of_its_bounding_box)`, `test/robokudo_test/test_perception_beliefs.py:310 (TestNewObjects.test_new_object_collides_with_the_shape_it_was_seen_with)`, `test/robokudo_test/test_perception_beliefs.py:528 (TestObjectsWithoutABoundingBox.test_object_without_a_bounding_box_becomes_a_box_around_its_points)`, `test/robokudo_test/test_perception_beliefs.py:546 (TestObjectsWithoutABoundingBox.test_bounding_box_is_used_over_the_points)` (+8 more)

#### `ShapeCollection.min_point`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L248-L251`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L248-L251) (4 LOC)

```python
@property
def min_point(self) -> Point3
```

**Explanation:** Property returning the minimum corner `(min_x, min_y, min_z)` of `self.combined_mesh.bounds[0]` as a `Point3` expressed in `self.reference_frame`.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `Point3.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/sage_10k/sage10k_actions.py:51 (Sage10kOpenDoor.create_steps)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:685 (Sage10kDoor._create_handle_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:885 (Level.floor_plane)`

#### `ShapeCollection.max_point`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L254-L255`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L254-L255) (2 LOC)

```python
@property
def max_point(self) -> Point3
```

**Explanation:** Property returning the maximum corner `(max_x, max_y, max_z)` of `self.combined_mesh.bounds[1]` as a `Point3` expressed in `self.reference_frame`.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `Point3.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:911 (HasSupportingSurface.sample_points_from_surface)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:470 (grasp_near_the_top)`

### Class `BoundingBoxCollection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L259-L453`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L259-L453) | **Bases:** `Generic[BoxT, PointT]`, `ShapeCollection` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 46 test

A collection of axis-aligned bounding boxes, sharing one reference frame.

Generic over the box type -- `VolumetricBoundingBox` for a volumetric collection,
`PlanarBoundingBox` for a planar one -- since every operation here depends only
on the shared `AxisAlignedBox` interface. `as_shapes`/`from_shapes`
additionally need `AxisAlignedBox.as_shape`, so they are only meaningful for
a `VolumetricBoundingBox` collection.

The second parameter is the point type the boxes are asked about. It follows from the
first, but Python cannot derive one type parameter from another, so both are spelled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes` | `list[BoxT]` | `field(default_factory=list)` |  |

#### `BoundingBoxCollection.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L275-L281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L275-L281) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that validates `self.reference_frame` is present (raising `ValueError` if missing) and asserts that every bounding box in `self.bounding_boxes` has `box.origin.reference_frame == self.reference_frame`.

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BoundingBoxCollection.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L283-L284`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L283-L284) (2 LOC)

```python
def __iter__(self) -> Iterator[BoxT]
```

**Explanation:** Returns an iterator over `self.bounding_boxes`.

**Returns:** `Iterator[BoxT]`

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.shape_collection.ShapeCollection.__iter__`

#### `BoundingBoxCollection.bounding_boxes`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L287-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L287-L288) (2 LOC)

```python
@property
def bounding_boxes(self) -> list[BoxT]
```

**Explanation:** Property returning the underlying list of typed axis-aligned bounding boxes (`self.shapes`).

**Returns:** `list[BoxT]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 11, dynamic: 3, tests: 12)
- Cross-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:255 (_counter_top_surface)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:451 (NavigationScene.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:222 (_validate_and_convert_domain)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:278 (BoundingBoxCollection.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:284 (BoundingBoxCollection.__iter__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:296 (BoundingBoxCollection.event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:306 (BoundingBoxCollection.contains)` (+5 more)
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:66 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:86 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:87 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:196 (test_planar_bounding_box_collection_merge)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:129 (test_event_casting)` (+7 more)

#### `BoundingBoxCollection.event`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L291-L297`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L291-L297) (7 LOC)

```python
@property
def event(self) -> Event
```

**Explanation:** Read-only property returning `Event.from_simple_sets(*[box.simple_event for box in self.bounding_boxes])`.

**Returns:** `Event` — The bounding boxes as a random event.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 4, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:978 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:657 (VolumetricGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:845 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:861 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:449 (NavigationScene.__post_init__)`

#### `BoundingBoxCollection.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L299-L306`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L299-L306) (8 LOC)

```python
def contains(self, point: PointT) -> bool
```

**Explanation:** Check whether a point lies in any of the bounding boxes.

**Parameters:**
- `point`: `PointT` — The point to check, in any reference frame.

**Returns:** `bool` — True if one of the bounding boxes contains the point.

**Implementation Details:**
- Key calls: `any`, `box.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:260 (GraphOfBoundingBoxes._node_of_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:275 (GraphOfBoundingBoxes.node_of_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:289 (GraphOfBoundingBoxes.is_free)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:919 (test_node_of_point_answers_with_the_free_box_a_point_falls_into)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1118 (test_free_space_from_world_keeps_the_given_height_clearance_off_obstacles)`

#### `BoundingBoxCollection.merge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L308-L321`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L308-L321) (14 LOC)

```python
def merge(self, other: Self) -> Self
```

**Explanation:** Merge another bounding box collection into this one.

**Parameters:**
- `other`: `Self` — The other bounding box collection.

**Returns:** `Self` — The merged bounding box collection.

**Implementation Details:**
- Key calls: `type(self)`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2681 (SemanticEnvironmentAnnotation.build_bloated_obstacle_collection)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:194 (test_planar_bounding_box_collection_merge)`

#### `BoundingBoxCollection.merge_all`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L324-L340`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L324-L340) (17 LOC)

```python
@classmethod
def merge_all(cls, collections: Iterable[BoundingBoxCollection[BoxT, PointT]], reference_frame: KinematicStructureEntity) -> BoundingBoxCollection[BoxT, PointT]
```

**Explanation:** Merge a sequence of bounding box collections into one.

**Parameters:**
- `collections`: `Iterable[BoundingBoxCollection[BoxT, PointT]]` — The collections to merge, in the given `reference_frame`.
- `reference_frame`: `KinematicStructureEntity` — The reference frame of the result, and of every collection in `collections`.

**Returns:** `BoundingBoxCollection[BoxT, PointT]` — The merged collection, empty if `collections` is empty.

**Implementation Details:**
- Key calls: `result.merge`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2666 (SemanticEnvironmentAnnotation.build_bloated_obstacle_collection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:900 (SemanticAnnotation.as_bounding_box_collection_at_origin)`

#### `BoundingBoxCollection.from_simple_event`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L343-L386`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L343-L386) (44 LOC)

```python
@classmethod
def from_simple_event(cls, box_type: type[BoxT], reference_frame: KinematicStructureEntity, simple_event: SimpleEvent, keep_surface: bool=False) -> BoundingBoxCollection[BoxT, PointT]
```

**Explanation:** Constructs a `BoundingBoxCollection` of `box_type` (`VolumetricBoundingBox` or `PlanarBoundingBox`) from a `SimpleEvent` by taking the Cartesian product of each spatial axis's simple intervals. Each box is centered at its interval midpoint in `reference_frame`, with zero-thickness degenerate boxes filtered out unless `keep_surface=True`.

**Contract (Docstring):** Create a collection of bounding boxes from a simple random event.

**Parameters:**
- `box_type`: `type[BoxT]` — The bounding box type to build -- `VolumetricBoundingBox` for a volumetric collection, `PlanarBoundingBox` for a planar one.
- `reference_frame`: `KinematicStructureEntity` — The reference frame of the bounding boxes.
- `simple_event`: `SimpleEvent` — The random event.
- `keep_surface`: `bool` = `False` — Whether to keep boxes that are infinitely thin.

**Returns:** `BoundingBoxCollection[BoxT, PointT]` — The bounding box collection.

**Implementation Details:**
- Key calls: `cls`, `itertools.product`, `box_type.axes`, `np.array`, `interval.center`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3.from_iterable`, `_padded_to_3d`, `box_type.from_array_bounds`, `any` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:936 (PlanarGraphOfBoundingBoxes.navigation_map_at_target)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:407 (BoundingBoxCollection.from_event)`

#### `BoundingBoxCollection.from_event`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L389-L412`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L389-L412) (24 LOC)

```python
@classmethod
def from_event(cls, box_type: type[BoxT], reference_frame: KinematicStructureEntity, event: Event) -> Self
```

**Explanation:** Converts a composite `random_events` `Event` into a `BoundingBoxCollection` of `box_type` in `reference_frame` by flattening the results of `cls.from_simple_event` across every `SimpleEvent` in `event.simple_sets`.

**Contract (Docstring):** Create a collection of bounding boxes from a random event.

**Parameters:**
- `box_type`: `type[BoxT]` — The bounding box type to build.
- `reference_frame`: `KinematicStructureEntity` — The reference frame of the bounding boxes.
- `event`: `Event` — The random event.

**Returns:** `Self` — The bounding box collection.

**Implementation Details:**
- Key calls: `cls`, `cls.from_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 6, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:401 (GraphOfConvexSetsFreespaceBenchmark.run._materialise_free_space)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:337 (Aperture._remove_aperture_geometry_from_parent)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:410 (KinematicStructureEntitySpecification.from_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:672 (VolumetricGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:842 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:866 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:452 (NavigationScene.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:85 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:126 (test_event_casting)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:594 (TestFactories.test_calculate_supporting_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:618 (TestFactories.test_supporting_surface_position_on_top_of_table)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:103 (graph_of_convex_sets_unit_box)`

#### `BoundingBoxCollection.from_shapes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L415-L433`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L415-L433) (19 LOC)

```python
@classmethod
def from_shapes(cls, shapes: ShapeCollection) -> Self
```

**Explanation:** Create a bounding box collection from a list of shapes.

**Parameters:**
- `shapes`: `ShapeCollection` — The list of shapes.

**Returns:** `Self` — The bounding box collection.

**Implementation Details:**
- Key calls: `cls`, `bb.transform_to_origin`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:976 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`

#### `BoundingBoxCollection.as_shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L435-L439`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L435-L439) (5 LOC)

```python
def as_shapes(self) -> ShapeCollection
```

**Explanation:** Converts every bounding box in `self.bounding_boxes` into a `Box` shape via `box.as_shape()` and returns them wrapped in a `ShapeCollection` bound to `self.reference_frame`.

**Returns:** `ShapeCollection`

**Implementation Details:**
- Key calls: `ShapeCollection`, `box.as_shape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1087 (HasSupportingSurface.spawn_bounding_boxes_as_region)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:337 (Aperture._remove_aperture_geometry_from_parent)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:410 (KinematicStructureEntitySpecification.from_event)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:594 (TestFactories.test_calculate_supporting_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:618 (TestFactories.test_supporting_surface_position_on_top_of_table)`

#### `BoundingBoxCollection.bounding_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:L441-L453`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py#L441-L453) (13 LOC)

```python
def bounding_box(self) -> BoxT
```

**Explanation:** Computes the minimal enclosing axis-aligned bounding box covering all boxes in `self.bounding_boxes` by taking the elementwise `np.min` of lower bounds and `np.max` of upper bounds across `to_array_bounds()` and constructing a box of the same concrete type in `self.reference_frame`.

**Returns:** `BoxT` — The box that contains every bounding box in this collection.

**Implementation Details:**
- Key calls: `box_type.from_array_bounds`, `HomogeneousTransformationMatrix`, `type`, `np.max`, `np.min`, `box.to_array_bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 9, dynamic: 13, tests: 16)
- Cross-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:253 (MilkTransportDemonstration._milk_pose_on)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:224 (PathPlanningNavigateAction._extent_of)`, `coraplex/src/coraplex/robot_plans/mixins.py:500 (HasGraspApproach.distance_to_boundary)`, `robokudo/src/robokudo/annotators/static_object_detector.py:260 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/perception_beliefs.py:397 (ObjectMatcher.visual_center)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:272 (Fingertips._facing_point)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:292 (Fingertips._bounding_box)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1151 (HasSupportingSurface.planar_free_space)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:293 (Aperture.create_with_new_region_in_world_from_body)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:791 (Floor.navigable_space)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:471 (NavigationScene.extent)` (+3 more)
- Test references: `test/conftest.py:715 (_apartment_world_setup)`, `test/coraplex_test/test_container_actions.py:157 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:953 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/robokudo_test/test_foundation_pose.py:925 (test_mesh_frame_bounding_box_spans_the_mesh)`, `test/robokudo_test/test_foundation_pose.py:944 (test_smallest_bounding_box_frame_uses_the_oriented_box)` (+11 more)
