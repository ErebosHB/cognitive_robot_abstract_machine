[Master Index](../README.md) / [Semantic Digital Twin](README.md)

# Semantic Annotations, Reasoning, Predefined Maps & Pipelines

## 1. Overview & Role in CRAM

Within `semantic_digital_twin`, the **semantic annotations**, **reasoning**, **predefined maps**, and **pipeline** subsystems turn raw kinematic trees (`Body`, `Region`, `Connection`) into semantically meaningful, queryable, and manipulable digital twins. They sit directly above the core `World` and geometry layers and serve as the primary semantic contract consumed by higher-level CRAM packages:

- **`coraplex`** queries grasp candidates (`IsGraspable.grasp_candidates`), navigable floor space (`Floor.navigable_space`), articulated joints (`HasMovableJoint.movable_joint`, `Elevator.drive_position_for_floor`), tool frames and alignments (`Tool.get_tool_frame`, `Tool.tool_alignment`), containment ratios (`InsideOf.compute_containment_ratio`), gripper occupancy (`bodies_in_gripper`), and world reasoning (`WorldReasoner.reason` / `infer_semantic_annotations`).
- **`segmind`** uses `InsideOf.compute_containment_ratio` in its spatial-relation event detectors (`ContainmentDetector`).
- **`robokudo`** maps perception string labels to ontology classes via `annotation_class_by_label`.
- **`experiments`** spawns structured scenes and evaluates spatial proximity using `HasRootKinematicStructureEntity.get_annotation_specification`, `HasCaseAsRootBody` / `HasRootBody` specifications, `ApartmentEnvironment.mesh_path`, `IsGraspable.grasp_candidates`, and `compute_euclidean_planar_distance`.

---

## 2. Architecture & Subsystems

```mermaid
flowchart TB
    subgraph Pipeline["World Processing Pipeline (pipeline/)"]
        GLTF["GLTFLoader (trimesh.Scene -> World)"]
        Steps["Step & Pipeline (BodyFilter, CenterLocalGeometry, BodyFactoryReplace)"]
        MeshDec["MeshDecomposer (BoxDecomposer, CoACD, V-HACD, Bullet V-HACD)"]
        PartStep["Part-Finding Steps (FindParts, SplitPartFromShape)"]
    end

    subgraph Maps["Predefined Maps (predefined_maps/)"]
        Apt["ApartmentEnvironment (iai_apartment meshes)"]
        Kitchen["KitchenEnvironment (procedural 4-room map)"]
        FloorMap["BuildingFloor & SingleDoorRoom"]
    end

    subgraph Semantics["Semantic Annotations (semantic_annotations/)"]
        Rel["HasSemanticRelationships & IsSemanticRelationship"]
        Mixins["Core Mixins (HasRootBody, HasRootRegion, HasCaseAsRootBody, HasMovableJoint, IsGraspable, HasSupportingSurface)"]
        PartWhole["Part-Whole Mixins (HasParts: furniture_parts, fruit_parts, egg_parts)"]
        Qualities["Qualities (HasQualities: Ripeness, MassDensity, MaterialElasticity, PhysicalThickness)"]
        Ontology["Domain Ontology (semantic_annotations.py: 170+ classes, NaturalLanguage, USDSemanticLabels, PositionDescriptions)"]
    end

    subgraph Reasoning["Reasoning & Predicates (reasoning/)"]
        WR["WorldReasoner (version-cached facade)"]
        CR["CaseReasoner (GeneralRDR wrapper)"]
        MCRDR["world_rdr MCRDR Classifier & EQL Rules (rules.py)"]
        Preds["Spatial & Robot Predicates (InsideOf, SupportedBy, PlaceIsOccupied, ViewDependent, bodies_in_gripper)"]
        Queries["EQL Queries (annotation_class_by_label, goal_surface_of_object, filter/sort)"]
    end

    GLTF --> Steps --> MeshDec --> PartStep
    Maps -->|"spawn specifications"| Semantics
    PartStep --> Semantics
    Rel --> PartWhole
    Rel --> Qualities
    Mixins --> Ontology
    PartWhole --> Ontology
    Qualities --> Ontology
    WR --> CR --> MCRDR
    MCRDR -->|"infers annotations"| Semantics
    Preds -->|"evaluates geometry & kinematics"| Semantics
    Queries --> Preds
    Queries --> Semantics
```

---

## 3. Semantic Annotations, Mixins, Part-Whole & Qualities

### 3.1 Core Trait Mixins (`semantic_annotations/mixins.py`)

Semantic annotations compose reusable behavioral traits rather than deep single-inheritance hierarchies:

| Mixin | Responsibility | Key Operations |
| :--- | :--- | :--- |
| `HasRootKinematicStructureEntity` | Anchors an annotation to a single root `Body` or `Region` and owns specification wrapping. | `get_annotation_specification`, `get_default_root_kinematic_structure_entity_specification`, `scale`, `min_max_points`, `global_transform`, `connections`, `__hash__` |
| `HasRootBody` / `HasRootRegion` | Specializes root entity creation for solid bodies vs. spatial regions. | `create_with_new_body_in_world`, `create_with_new_region_in_world` |
| `HasCaseAsRootBody` | Models hollow container/case bodies (`Shelf`, `Fridge`, `Drawer`, `TrashCan`, `Elevator`) with configurable `wall_thickness` and opening direction. | `hole_direction`, `get_default_root_kinematic_structure_entity_specification` |
| `HasMovableJoint` | Exposes 1-DOF articulated parent joints (`ActiveConnection1DOF`) on doors, drawers, and elevators. | `movable_joint`, `opening_ratio` |
| `IsGraspable` | Provides grasp pose generation via delegated parts, analytic defaults, or learned models. | `grasp_candidates` (delegates to `grasped_part()`, `default_grasp_candidates()`, or `drawn_grasp_candidates()`) |
| `IsStorageSpace` & `HasSupportingSurface` | Tracks supported objects, extracts upward-facing horizontal `Region`s via normal filtering and upward ray-casting, samples placement poses using truncated 2D Gaussian/uniform `ProbabilisticCircuit`s, and builds 2D obstacle-free navigation graphs. | `add_object`, `calculate_supporting_surface`, `infer_objects_on_surface`, `sample_points_from_surface`, `planar_free_space` |

### 3.2 Semantic Relationships: Part-Whole & Qualities

`semantic_annotations/semantic_relationship.py` defines `IsSemanticRelationship` (field metadata marker) and `HasSemanticRelationships` (field introspection and type/name routing via `_choose_field_for_entity`). Two relationship families build on this foundation:

- **Part-Whole (`semantic_annotations/part_whole/`)**: `HasParts.add(part=..., field_name=...)` resolves the target `IsPartWholeRelationship`-marked field, executes `part._mount_strategy(...)` (supporting geometry subtraction when `removes_part_geometry_from_whole=True`, as in `HasApertures`), and stores the part. Domain part mixins live in `furniture_parts.py` (`HasDoors`, `HasDrawers`, `HasShelfLayers`, `HasApertures`, `HasHandle`, `HasLegs`, `HasRim`), `fruit_parts.py`, and `egg_parts.py`.
- **Qualities (`semantic_annotations/qualities/`)**: Following DUL/SOMA, `Quality` (`quality.py`) models bearer-dependent aspects whose values are `SimpleInterval` ranges validated against a legal scale (`Quality.closed_range`, raising `QualityOutsideScale` or `RipenessInNoSingleStage` from `exceptions.py`). Implemented qualities include `Ripeness` (with `RipenessStage`: `UNRIPE`, `RIPE`, `OVERRIPE`), `MassDensity`, `MaterialElasticity`, and `PhysicalThickness`, attached via `HasQualities` (`relationship.py`) and mixins in `qualities/mixins.py`.

### 3.3 Domain Ontology, Open-Vocabulary & Position Descriptions

- **`semantic_annotations/semantic_annotations.py`** defines 170+ concrete indoor domain types: articulated fixtures (`Handle`, `Door` with auto-bundled `EntryWay`, `Drawer`, `Wall` with directional `bloated_bounding_box_collection` and `doors` lookup, `Floor` with `navigable_space`, `Elevator` with `drive_position_for_floor`), environment containers (`SemanticEnvironmentAnnotation.build_bloated_obstacle_collection`), graspable objects (`Cutlery`, `ShapeSortingPiece`, `_axial_top_down_grasp_candidates`), and tools (`Tool.get_tool_frame`, `Tool.tool_alignment`, `ToolWithHandle` auto-spawning a tip body).
- **`natural_language.py`** attaches free-form (`NaturalLanguageDescription`) and graspable typed (`NaturalLanguageWithTypeDescription`) descriptions (e.g., for Sage10k objects).
- **`usd_semantics.py`** (`USDSemanticLabels`) preserves open-vocabulary `UsdSemantics.LabelsAPI` taxonomy/label lists from USD assets without forcing them into a fixed class.
- **`position_descriptions.py`** (`SemanticPositionDescription`) iteratively zooms `SimpleInterval` bounds along Y (`HorizontalSemanticDirection`) and Z (`VerticalSemanticDirection`) and samples 2D `(y, z)` points via `uniform_measure_of_simple_event`.

---

## 4. Reasoning Engines, Predicates & Queries

### 4.1 Ripple Down Rules (`WorldReasoner`, `CaseReasoner`, `world_rdr`)

- **`CaseReasoner`** (`reasoning/reasoner.py`) wraps `krrood.ripple_down_rules.rdr.GeneralRDR`, loading the model named `<class_name>_rdr` from `model_directory` and running `rdr.classify(case=self.case, modify_case=True)`.
- **`WorldReasoner`** (`reasoning/world_reasoner.py`) wraps `CaseReasoner` for `World` instances and caches inference results against `world.get_world_model_manager().version`. When the world version advances, `reason()` invokes `self.reasoner.rdr.classify(case=self.world)` and commits inferred attributes inside `world.modify_world()`; `infer_semantic_annotations()` exposes the inferred `'semantic_annotations'` list directly.
- **`world_rdr/`** implements the Multi-Class RDR (`world_semantic_annotations_mcrdr.py` and generated `conditions_*`/`conclusion_*` pairs in `world_semantic_annotations_mcrdr_defs.py`) backed by hand-authored EQL inference rules in **`rules.py`**. Kinematic structure takes priority over names: `handles` matches collision bodies rigidly fixed to actively jointed parents; `doors_with_a_handle`, `doors_without_a_handle` (mimic follower leaves), and `drawers_*` infer openable parts from screw-axis and 1-DOF joints; `_containers_of_kind` groups openable parts into `Cabinet`, `Fridge`, `Dishwasher`, or `Wardrobe`; and `asserted_kind` resolves compound body names from right to left with specificity tie-breaking.

### 4.2 Spatial & Robot Predicates and EQL Queries

- **Spatial predicates (`reasoning/predicates.py`)**:
  - `InsideOf.compute_containment_ratio()` computes the vertex fraction of `body.combined_mesh` lying inside `other`'s world-aligned bounding box.
  - `PlaceIsOccupied.__call__()` tests a posed `Box` against all collidable bodies via `trimesh.collision.CollisionManager`.
  - `ViewDependentSpatialRelation._signed_distance_along_direction(index)` projects positions onto a column of `point_of_view` for `LeftOf`, `RightOf`, `InFrontOf`, `Behind`, `Above`, and `Below`.
  - `compute_euclidean_planar_distance(body1, body2, ignore_dimension)` computes 2D planar distance ignoring X, Y, or Z.
- **Robot predicates (`reasoning/robot_predicates.py`)**:
  - `bodies_in_gripper(gripper, sample_size=100)` samples surface points on `thumb.tip` and `finger.tip` collision meshes and casts rays via `world.ray_tracer.ray_test` to detect grasped bodies.
  - `robot_in_collision` configures temporary collision rules (`AvoidExternalCollisions`, `AllowSelfCollisions`, `AllowCollisionBetweenGroups`) and returns `ClosestPoints` contacts.
  - `is_pose_free_for_robot` wraps `PlaceIsOccupied` for `robot.mobile_base.bounding_box`, ignoring the robot itself and `Floor` entities.
  - `occluding_bodies(camera, body)` compares ray-traced segmentation masks of an isolated copy of `body` against the full scene.
- **Declarative EQL queries (`reasoning/queries.py`)**: `annotation_class_by_label` matches perception strings against `recursive_subclasses(IsPerceivable)`; `goal_surface_of_object` ranks candidate `HasSupportingSurface` targets by `inheritance_distance` (falling back to an empty surface); `filter_annotations_by_color`, `get_next_object_using_planar_distance`, and `sort_annotations_by_volume` provide composable EQL filters and orderings.

---

## 5. Predefined Maps & World-Processing Pipelines

### 5.1 Predefined Maps (`predefined_maps/`)

- **`ApartmentEnvironment`** (`apartment_environment.py`): Builds the `iai_apartment` scene from `.dae` visual meshes resolved via `ApartmentEnvironment.mesh_path` (`CompositePathResolver`), including a 4-tier `Shelf` with `ShelfLayer` parts and a `Wardrobe` with opposing revolute-jointed `Door`s and `Handle`s.
- **`KitchenEnvironment`** (`kitchen_environment.py`): Procedurally constructs a 4-room apartment (`kitchen`, `living_room`, `bed_room`, `office`) with parametric walls (`WallStrip`, `WindowRecess` with `Aperture` + translucent glass `WallPanel` + sill), manifold-unioned `KitchenSofa` with tilted seat supporting surface, articulated fridge/cabinets/drawers, multi-part coffee/dining tables, and polygonal `Floor`/`Room` annotations.
- **`BuildingFloor` & `SingleDoorRoom`** (`building_floor.py`): Generates a modular floor slab populated with four corner rooms, each having four walls and a hinged `Door` whose `EntryWay` cuts a doorway into its wall.

### 5.2 Composable Pipelines (`pipeline/`)

`pipeline/pipeline.py` defines `Step` (whose `apply(world)` wraps `_apply(world)` in `world.modify_world()`) and `Pipeline` (chaining steps sequentially), alongside built-in steps:
- **`GLTFLoader`** (`gltf_loader.py`): Loads `.gltf`/`.glb` scenes via `trimesh.load`, groups related mesh nodes by extracted base name, merges duplicate base names, and builds a `FixedConnection` kinematic hierarchy.
- **`BodyFilter`**, **`CenterLocalGeometryAndPreserveWorldPose`** (re-centers local mesh vertices to their AABB midpoint while adjusting parent/child transforms to preserve world poses), and **`BodyFactoryReplace`** (replaces matching bodies with newly created semantic-annotation branches).
- **Part-finding adapters** (`part_finding.py`): `FindParts` and `SplitPartFromShape` run part finders/splitters over all annotations of `whole_type`.
- **Convex mesh decomposition** (`mesh_decomposition/`): Abstract `MeshDecomposer` (`base.py`) replaces each body's `collision` shapes from its `visual` meshes via four backends:
  - `BoxDecomposer` (`box_decomposer.py`): Voxelizes meshes, fills cavities/thin cracks (`clean_occupancy`), extracts and deduplicates planar boards (`detect_planar_boards`, `deduplicate_index_boxes`), and greedily merges residual voxels (`greedy_merge_boxes`) into `Box` primitives.
  - `COACDMeshDecomposer` (`coacd.py`): Runs `coacd.run_coacd` with MCTS search, concavity threshold, decimation, and extrusion controls.
  - `VHACDMeshDecomposer` (`vhacd.py`): Runs `trimesh.Trimesh.convex_decomposition` with a rank-checked `convex_hull` fallback (raising `MeshWithoutConvexPartsError` on degenerate geometry).
  - `BulletVHACDMeshDecomposer` (`bullet_vhacd.py`): Invokes `pybullet.vhacd` through temporary `.obj` files and splits the output via `_load_convex_parts`.

---

## 6. What Is Currently Used

Static reference analysis across all **37 substantive modules** and **414 callables** (148 priority callables) in this workgroup (`manifest.json`) shows:

| Usage Status | Callable Count | Share | Notes |
| :--- | ---: | ---: | :--- |
| `ACTIVE_INTRA_PACKAGE` | 179 | 43.2% | Core internal builders, EQL rules, mesh decomposers, mixins, and map generators |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 100 | 24.2% | `Step._apply`, predicate `__call__`, `default_grasp_candidates`, exception hooks |
| `ACTIVE_CROSS_PACKAGE` | 21 | 5.1% | Primary public APIs actively called by `coraplex`, `segmind`, `robokudo`, and `experiments` |
| `ACTIVE_FRAMEWORK_HOOK` | 6 | 1.4% | Dataclass `__post_init__` and `__hash__` hooks |
| `TEST_ONLY` | 23 | 5.6% | Helpers exercised exclusively in unit/integration tests |
| `UNREFERENCED` | 85 | 20.5% | Dominated by 80 generated `conditions_*`/`conclusion_*` functions in `world_semantic_annotations_mcrdr_defs.py` (invoked dynamically via generated MCRDR classifier) |

### Top Actively Used Cross-Package APIs

| Callable | Cross-Pkg Refs | Active Consumers |
| :--- | ---: | :--- |
| `IsGraspable.grasp_candidates` | 9 | `coraplex` (`GraspsByCloseness`), `experiments.sage_10k` demos |
| `HasRootKinematicStructureEntity.get_annotation_specification` | 4 | `coraplex` (`GarmiCleanUpDemonstration`), `experiments` (`StretchApartmentDemonstration`, `shelf_generation_experiments`) |
| `InsideOf.compute_containment_ratio` | 3 | `coraplex` (`DrawerOpening`), `segmind` (`ContainmentDetector`) |
| `HasMovableJoint.movable_joint` | 2 | `coraplex` (`ElevatorNavigation._elevator_open_at_floor`) |
| `compute_euclidean_planar_distance` | 2 | `experiments.sage_10k` (`Sage10kAbstractDemoHSRB`, `Sage10kSouthwesternStoreDemo`) |
| `WorldReasoner.reason` / `infer_semantic_annotations` | 2 | `coraplex` (`BulletWorldDemonstration`, `GarmiCleanUpDemonstration`) |
| `Tool.get_tool_frame` / `Tool.tool_alignment` | 2 | `coraplex` (`ToolMotionAction`) |
| `HasRootKinematicStructureEntity.scale` & `HasCaseAsRootBody.hole_direction` | 2 | `coraplex` (`ElevatorNavigation._pose_infront_of_elevator`) |
| `Floor.navigable_space` | 1 | `coraplex` (`PathPlanningNavigateAction._waypoints`) |
| `Elevator.drive_position_for_floor` | 1 | `coraplex` (`ElevatorNavigation._elevator_open_at_floor`) |
| `bodies_in_gripper` | 1 | `coraplex` (`GraspCheck.on_tick`) |
| `annotation_class_by_label` | 1 | `robokudo` (`ObjectHypothesis.determine_semantic_class`) |
| `ApartmentEnvironment.mesh_path` | 1 | `experiments` (`StretchApartmentDemonstration.populate_scene`) |
| `HasRootBody` / `HasCaseAsRootBody` default root specs | 2 | `experiments.shelf_generation_experiments` |

### Test-Only & Unreferenced Summary

- **Test-only (`23` callables)**: Includes `BuildingFloor.spawn`, `HasSupportingSurface.sample_points_from_surface` and `spawn_bounding_boxes_as_region`, `Aperture.create_with_new_region_in_world_from_body`, `world_rdr.classify`, EQL query helpers (`goal_surface_of_object`, `filter_annotations_by_color`, `get_next_object_using_planar_distance`, `sort_annotations_by_volume`), and robot predicates (`robot_in_collision`, `is_pose_free_for_robot`, `occluding_bodies`).
- **Unreferenced (`85` callables)**: `81` of these are generated MCRDR functions in `world_semantic_annotations_mcrdr.py` (1) and `world_semantic_annotations_mcrdr_defs.py` (80), which are loaded dynamically at runtime by `CaseReasoner`'s `GeneralRDR` rather than imported statically; the remaining 4 are minor unused helpers/abstract bases (`HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`, `CaseReasoner.reason`, and 1 helper each in `predicates.py` and `robot_predicates.py`).
