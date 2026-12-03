[Master Index](../README.md)

# `segmind` — Architecture & Active-Usage Guide

## 1. Overview & Role in CRAM

`segmind` (*Segmentation of Manipulation Episodes*) is CRAM's episodic event-segmentation subsystem (`segmind/src/segmind/`). It observes a `semantic_digital_twin` `World`—either live while a robot executes a plan or offline while a trajectory player replays recorded object poses—and segments continuous 3D motion into symbolic, timestamped `DetectionEvent` records (contacts, translations, rotations, supports, containments, grasps, drawer/door openings, insertions, pick-ups, and placings).

Built directly on top of **`cramph`** (statechart nodes, shared context extensions, and ticking executors), **`semantic_digital_twin`** (world graph, spatial predicates, robot end-effector and mechanism semantic annotations, URDF/STL loaders), and **`krrood`** (`krrood-core`, `krrood-eql`, `krrood-ormatic`, `krrood-random-events`, `krrood_spatial_math`), `segmind` bridges continuous physical simulation or perception streams into structured episodic memories suitable for logging, callback triggers, Plotly timeline visualization, and ORM persistence.

---

## 2. Architecture & Subsystems

```mermaid
flowchart TB
    subgraph LIVE["Live Execution Entry Point"]
        CORA["coraplex Demonstration.run / demo.py"]
        SEG["Segmind (Context Manager + Daemon Thread)"]
        SEL["DetectorSelection (Topological Dependency Resolver)"]
    end

    subgraph REPLAY["Offline Episode Replay"]
        LOADER["EpisodeSceneLoader (URDF / STL)"]
        PLAY["EpisodePlayer -> DataPlayer -> FilePlayer"]
        CSV["CSVEpisodePlayer"]
        JSONP["JSONPlayer"]
    end

    subgraph CRAMPH["cramph Execution Layer"]
        EXEC["StatechartExecutor"]
        EXT["EpisodeSegmentation (TickingExecutorExtension)"]
        BLD["DetectorStatechartBuilder"]
        CTX["SegmindContext (ContextExtension)"]
    end

    subgraph DET["Detector Dependency Graph (AbstractDetector / EventCombiningDetector)"]
        CD["ContactDetector (InContactWith)"]
        TD["TranslationDetector (Sliding Window)"]
        RD["RotationDetector (Sliding Window)"]
        OD["OpeningDetector (HasMovableJoint)"]
        GD["GraspDetector (EndEffector / HasTwoFingers)"]
        SD["SupportDetector (SupportedBy)"]
        CND["ContainmentDetector (InsideOf)"]
        ID["InsertionDetector (Holes + Containment)"]
        PUD["PickUpDetector (Support Loss + Grasp/Motion)"]
        PLD["PlacingDetector (Support + Release/Stop)"]
    end

    subgraph MEM["Episodic Memory & Reporting"]
        LOG["EventLogger & EventCallbacks"]
        TRK["ObjectTrackerFactory & ObjectEventTracker"]
        PLT["EventPlotter (Plotly Timeline)"]
    end

    CORA -->|"with Segmind.create_for_semantic_annotation_types(...)"| SEG
    SEG --> SEL
    SEG --> BLD
    SEG --> EXEC
    CSV --> PLAY
    JSONP --> PLAY
    PLAY -->|"updates parent_connection.origin"| EXT
    LOADER -->|"spawns scene into World"| EXT
    EXT -->|"installs & detect_holes"| CTX
    BLD --> EXEC
    EXEC -->|"ticks under world._world_lock"| DET
    CD -->|"latest_contact_bodies"| GD
    GD -->|"latest_grasps"| SD
    SD -->|"latest_support"| CND
    CD --> ID
    CND --> ID
    SD --> PUD
    TD --> PUD
    GD -.->|"optional runs_beside"| PUD
    SD --> PLD
    TD --> PLD
    GD -.->|"optional runs_beside"| PLD
    DET -->|"log_event"| LOG
    LOG --> TRK
    LOG --> PLT
```

### 2.1 Detector Architecture, Dependency Resolution & Shared Context

Every detector subclasses `AbstractDetector` (`segmind/detectors/base.py`), which combines `cramph.node.EndedByOwner` and `cramph.node.StatechartNode` with `ticking_framework = Framework.SEGMIND`.

- **Shared `SegmindContext` (`cramph.context.ContextExtension`)**: Installed onto `StatechartContext` by `EpisodeSegmentation.extend_context`. Holds live body-pair caches (`latest_contact_bodies`, `latest_support`, `latest_grasps`, `latest_containments`), active motion states (`latest_motion_events`, `latest_rotation_events`), deduplication registries (`spent_interaction_events`, `placing_pairs`, `insertion_pairs`), detected `holes`, the run's `EventLogger`, and `tracker_registry` (`ObjectTrackerFactory`).
- **Uniform tick contract (`AbstractDetector.on_tick`)**: Resolves `objects_to_check` (either `[self.tracked_object]` or every `Body` attached by a `Connection6DoF`), invokes subclass-specific `update_context_and_events(segmind_context, objects_to_check)`, logs every emitted `DetectionEvent` into `segmind_context.logger` (which also updates `tracker_registry`), and returns `ObservationStateValue.TRUE` if any events fired (`FALSE` otherwise).
- **Automatic dependency ordering (`DetectorSelection`)**: Callers only request the high-level detectors they want (e.g., `PickUpDetector`, `PlacingDetector`, `ContainmentDetector`, `GraspDetector`). `DetectorSelection.of(*asked_for)` recursively expands `get_required_detector_types()` so upstream producers are always added to the statechart ahead of downstream consumers. `DetectorSelection.of_every_kind()` discovers every concrete `AbstractDetector` subclass across all five detector modules via `krrood.utils.recursive_subclasses`.
- **Per-body vs singleton instantiation**: Standard body detectors create one node per watched body (`AbstractDetector.create_for_run`), while `EventCombiningDetector` subclasses (`InsertionDetector`, `PickUpDetector`, `PlacingDetector`) create a single shared node per run that reads aggregated events from `EventLogger`.

### 2.2 The Five Detector Families

1. **Atomic Geometric & Kinematic Detectors (`detectors/atomic_event_detectors_nodes.py`)**:
   - **`ContactDetector`**: Evaluates `semantic_digital_twin`'s `InContactWith` predicate via `get_relation`, updating `latest_contact_bodies` with `remember_new_relations` / `forget_lost_relations`. Crucially, its overridden `bodies_left_out` keeps robot end-effector bodies included in `latest_contact_bodies` (so `GraspDetector` can infer grasps without running its own collision queries), while `update_context_and_events` filters end-effector contacts out of emitted `ContactEvent` / `LossOfContactEvent` records when `exclude_robot=True`.
   - **`MotionDetector` -> `TranslationDetector` & `RotationDetector`**: Each instance maintains a private sliding pose window `_pose_history[body]` of length `window_size` (default `4` ticks). `TranslationDetector` tests `euclidean_distance > distance_threshold` (`0.005` m) to emit `TranslationEvent` / `StopTranslationEvent`; `RotationDetector` tests `rotational_distance > rotation_threshold` (`0.1` rad) to emit `RotationEvent` / `StopRotationEvent`. Both preserve the initial `world_T_start_pose` in their stop events.
2. **Spatial-Relation Detectors (`detectors/spatial_relation_detector_nodes.py`)**:
   - **`SupportDetector`**: Evaluates `SupportedBy` against `bodies_outside_end_effectors(world)`. Bodies currently held in `latest_grasps` are excluded from *new* supports (preventing spurious `SupportEvent`s when a carried object brushes a surface), while full `supports_now` is passed to `forget_lost_relations` so grasping a resting body does not falsely trigger `LossOfSupportEvent` until it lifts off.
   - **`ContainmentDetector`** *(requires `SupportDetector`)*: Avoids expensive mesh containment tests on every tick by running full candidate scans (`get_containment_pairs` testing `InsideOf.compute_containment_ratio() > 0.9`) only when a body gains a new support (`bodies_come_to_rest`), while re-verifying only currently active containers (`containers_still_holding`) for bodies already known to be contained. Emits `ContainmentEvent` / `LossOfContainmentEvent`.
   - **`InsertionDetector`** *(an `EventCombiningDetector` requiring `ContactDetector`, `ContainmentDetector`)*: Pairs logged `ContactEvent`s involving bodies in `segmind_context.holes` with `ContainmentEvent`s on the same object within `shift_threshold` (`15 s`), deduplicating via `insertion_pairs` to emit `InsertionEvent`.
3. **Agent Manipulation Detector (`detectors/agent_event_detector_nodes.py`)**:
   - **`GraspDetector`** *(requires `ContactDetector`)*: Checks no geometry itself; instead inspects `latest_contact_bodies` against every `EndEffector` semantic annotation in the world. For `HasTwoFingers` grippers, `has_hold_of` requires contact with at least one `thumb` body *and* at least one `finger` body (filtering incidental single-finger brushes); other end effectors match any body contact. Emits `GraspEvent` / `LossOfGraspEvent` with `with_object=end_effector.tool_frame` and updates `latest_grasps`.
4. **Articulated Mechanism Detector (`detectors/mechanism_detector_nodes.py`)**:
   - **`OpeningDetector`**: Scans `HasMovableJoint` semantic annotations (doors, drawers) whose `root` is tracked and reads `opening_ratio` against hysteresis thresholds (`open_ratio=0.9`, `closed_ratio=0.05`). Suppresses reporting the initial observed state on tick 1 (`seen_before`) and emits `OpenedEvent` or `ClosedEvent` on subsequent transitions.
5. **Coarse Interaction Detectors (`detectors/coarse_event_detector_nodes.py`)**:
   - **`AbstractInteractionDetector` -> `PickUpDetector` & `PlacingDetector`** *(both `EventCombiningDetector` subclasses requiring `SupportDetector`, `TranslationDetector`)*: Correlate primary and secondary logged events on the same tracked object within `shift_threshold` (`15 s`), deduplicating via `placing_pairs` and `spent_interaction_events`. Both dynamically inspect `self.runs_beside(GraspDetector)` on their statechart:
     - When `GraspDetector` is active: `PickUpDetector` pairs `GraspEvent` + `LossOfSupportEvent` (keyed once per grasp); `PlacingDetector` pairs `LossOfGraspEvent` + `SupportEvent` (keyed once per `(object, supporter)`).
     - When no agent/grasp detector runs: `PickUpDetector` falls back to `TranslationEvent` + `LossOfSupportEvent`, and `PlacingDetector` falls back to `StopTranslationEvent` + `SupportEvent`.

### 2.3 Event Taxonomy, Episodic Memory & Visualization

- **Event hierarchy (`datastructures/events.py`)**: 22 dataclasses rooted at abstract `DetectionEvent` (carrying `timestamp`) and `EventWithTrackedObjects` (`tracked_object: Body`, optional `with_object: Body | None`, value equality and hashing over `(cls, tracked_objects, timestamp)`). `AbstractContactEvent.__post_init__` eagerly snapshots `VolumetricBoundingBox.from_mesh(...)` and world poses for contacting bodies; `MotionEvent` stores `world_T_start_pose` and `world_T_current_pose`; `OpeningEvent` stores `opening_ratio`.
- **Event logging & dispatch (`event_logger.py`)**: `EventLogger` appends unique events into a lock-guarded `timeline`, enqueues them onto `event_queue`, registers them on per-object trackers via `EventWithTrackedObjects.update_object_trackers_with_event(factory)`, optionally queues events for `EventAnnotationThread`, and invokes conditional callbacks stored in `EventCallbacks` (which propagates registrations recursively to subclasses in `__setitem__`).
- **Per-object episodic histories (`datastructures/object_tracker.py`)**: `ObjectTrackerFactory` caches one `ObjectEventTracker` per `Body`. Each tracker keeps `_event_history` sorted by timestamp and provides NumPy-backed queries (events by type, latest event, first before/after timestamp, nearest within `timedelta` tolerance, and interval queries).
- **Timeline plotting & ORM persistence**: `EventPlotter` renders an interactive Plotly Express Gantt timeline (`px.timeline`) with relative second timestamps and optional HTML export. `segmind/scripts/generate_orm.py` configures `krrood.ormatic.ORMatic` (depending on `cramph.orm.ormatic_interface` and ignoring `Segmind` and `NoSemanticAnnotationToWatch`) to generate SQLAlchemy tables for episodic events.

### 2.4 Live Watching vs Offline Episode Players

- **Live `Segmind` context manager (`event_segmentation.py`)**:
  - Compiles detectors into a `cramph.StatechartExecutor` via `DetectorStatechartBuilder` and `EpisodeSegmentation()`.
  - Entering `with segmind:` spawns a background daemon thread (`_tick_until_stopped`) that acquires `world._world_lock` for each `executor.tick()`.
  - Adaptive pacing waits `max(tick_period - held_for, held_for, pause_between_ticks)` so event detection never holds the world lock for more than 50% of wall-clock time.
  - Exiting `with segmind:` stops the loop, runs `ticks_to_see_the_world_at_rest` extra ticks (equal to the largest `MotionDetector.window_size`, minimum 1) so objects coming to rest flush final stop/placing events, and prints all detected events via `report_detected_events()`.
- **Offline timeline players (`episode_player.py`, `episode_segmenter.py`, `players/`)**:
  - `EpisodeSceneLoader` populates a `World` from `.urdf` (via `URDFParser`, honoring `ignored_objects` and `fixed_objects`) and `.stl` (`Mesh.from_file` + `Connection6DoF`) files.
  - `EpisodePlayer` combines `SingletonABCMeta` with `PropagatingThread` (`utils.py`), managing `PlayerStatus` (`CREATED`, `PLAYING`, `PAUSED`, `STOPPED`), cooperative pause loops, and `pause_resume` / `pause_resume_with_condition` decorators.
  - `DataPlayer._run` streams `FrameData` from a generator, updates `obj.parent_connection.origin` for collidable bodies in `self.world`, and supports both fixed `time_between_frames` and `use_realtime` pacing.
  - Concrete `FilePlayer` implementations include `CSVEpisodePlayer` (parses `<name>:position_0..2` and WXYZ `<name>:quaternion_0..3` columns via `pandas`, swapping index 0 and 3 to XYZW and applying optional `position_shift`) and `JSONPlayer` (parses scene/frame JSON dicts with 3x3 `R` rotation matrices and `t` translations filtered by `obj_id_to_name`, plus a `.ply` -> `.stl` `trimesh` converter).
  - Passing a player to `EpisodeSegmentation(player=player)` starts playback automatically in `after_compile()`.

### 2.5 Integration with `semantic_digital_twin` and `cramph`

- **From `semantic_digital_twin`**: `World` (including `_world_lock`, `bodies`, `bodies_with_collision`, `robot_bodies_with_collision`, `get_semantic_annotations_by_type`, `get_body_by_name`, `modify_world`, `merge_world`), `Body`, `Connection6DoF`, `FixedConnection`, `VolumetricBoundingBox`, `Mesh`, `ShapeCollection`, `URDFParser`, `FileUriResolver`, spatial predicates (`InContactWith`, `SupportedBy`, `InsideOf`), and semantic annotations (`SemanticAnnotation`, `EndEffector`, `HasTwoFingers`, `HasMovableJoint`, `Aperture`).
- **From `cramph`**: `Statechart`, `StatechartNode`, `EndedByOwner`, `StatechartContext`, `ContextExtension`, `StatechartExecutor`, `TickingExecutorExtension`, `Framework.SEGMIND`, and `ObservationStateValue`.

---

## 3. What Is Currently Used (Active Execution Analysis)

Across its 21 substantive modules (29 modules total including `__init__.py`, `_version.py`, and `scripts/generate_orm.py`), `segmind` defines **180 callables**:

| Usage Status | Count | Notes |
| --- | ---: | --- |
| `ACTIVE_CROSS_PACKAGE` | 1 | `Segmind.create_for_semantic_annotation_types` (consumed by `coraplex`) |
| `ACTIVE_INTRA_PACKAGE` | 100 | Detector base helpers, `DetectorSelection`, `Segmind`, `EventLogger`, players, trackers |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 39 | Detector `update_context_and_events`, `EpisodeSegmentation` hooks, player/event overrides |
| `ACTIVE_FRAMEWORK_HOOK` | 12 | Context manager dunders (`Segmind.__enter__`/`__exit__`), event equality/hash/post-init, `EventCallbacks.__setitem__` |
| `TEST_ONLY` | 18 | 13 `ObjectEventTracker` query methods + 5 helper/introspection methods |
| `UNREFERENCED` | 10 | Unused convenience/legacy methods (see details below) |

### Active Cross-Package API & Live Workflow

- **`Segmind.create_for_semantic_annotation_types`** (`segmind/src/segmind/event_segmentation.py:129`): Called by `BulletWorldDemonstration.segment_events` in `coraplex/demos/coraplex_bullet_world_demo/demo.py:330` with `detector_types=(PickUpDetector, PlacingDetector, ContainmentDetector, GraspDetector)` over the demo's place-setting annotation types (milk, bowl, spoon). `DetectorSelection` automatically adds `ContactDetector`, `SupportDetector`, and `TranslationDetector` in topological order.
- **`coraplex.demonstrations.Demonstration.run`** (`coraplex/src/coraplex/demonstrations.py:429-436`) wraps `executor.compile()` and `executor.execute()` inside `with self.segment_events(world=world):`, activating `Segmind.__enter__`, background ticking, and `Segmind.__exit__` reporting during live MuJoCo/robot plan execution.

### Test-Only & Unreferenced Summary

- **`TEST_ONLY` (18 callables)**:
  - **13 temporal query methods on `ObjectEventTracker`** (`get_all_events_of_type`, `get_event_history`, `clear_event_history`, `get_latest_event`, `get_latest_event_of_type`, `get_first_event_before`, `get_first_event_after`, `get_nearest_event_of_type_to_event`, `get_nearest_event_to`, `get_nearest_event_to_event_with_conditions`, `get_first_event_of_type_after_event`, `get_first_event_of_type_before_event`, `get_events_between_two_events`) — populated in production by `EventLogger.log_event` via `add_event`, but currently queried only by `test/segmind_test/test_object_tracker/`.
  - **5 utility/inspection callables**: `EpisodeSceneLoader.spawn_scene` (used in episode-replay tests), `EventLogger.add_callback`, `Segmind.watched_bodies`, `Segmind.is_watching`, and `JSONPlayer.transform_to_stl`.
- **`UNREFERENCED` (10 callables)**:
  - `EventWithTrackedObjects.object_tracker` and `with_object_tracker` (note: both call `ObjectTrackerFactory.get_tracker(...)` on the class rather than an instance, which would raise `TypeError` if invoked).
  - `EventLogger.reset` (note: calls `ObjectTrackerFactory.get_all_trackers()` on the class and `obj_tracker.reset()`, neither of which matches the current `ObjectTrackerFactory`/`ObjectEventTracker` signatures).
  - `EventLogger.plot_events`, `EventLogger.get_next_event`, `EventLogger.join`.
  - `InsertionEvent.through_hole` (assumes an `Aperture` annotation on `with_object`, whereas `detect_holes` matches `"hole"` in body names).
  - `EpisodePlayer.pause_resume`, `JSONPlayer.get_joint_states` (stub `pass`), and `PropagatingThread.stop`.

---

## 4. Key Classes & Abstractions

| Class / Enum | Module | Role |
| --- | --- | --- |
| `Segmind` | `segmind.event_segmentation` | High-level live context manager orchestrating detector selection, `StatechartExecutor`, throttled background ticking, and event reporting |
| `DetectorSelection` | `segmind.detector_selection` | Frozen topological dependency resolver over `AbstractDetector` subclasses |
| `SegmindContext` | `segmind.detectors.base` | `cramph.ContextExtension` sharing live contact/support/grasp/containment caches, `EventLogger`, holes, and `ObjectTrackerFactory` |
| `AbstractDetector` / `EventCombiningDetector` | `segmind.detectors.base` | `cramph.StatechartNode` bases implementing `on_tick`, relation diffing, robot filtering, and per-body vs singleton instantiation |
| `ContactDetector`, `TranslationDetector`, `RotationDetector` | `segmind.detectors.atomic_event_detectors_nodes` | Low-level contact and sliding-window translation/rotation detectors |
| `SupportDetector`, `ContainmentDetector`, `InsertionDetector` | `segmind.detectors.spatial_relation_detector_nodes` | Spatial support, lazy support-triggered containment, and hole-insertion detectors |
| `GraspDetector` | `segmind.detectors.agent_event_detector_nodes` | Contact-derived end-effector grasp/release detector (`HasTwoFingers`-aware) |
| `OpeningDetector` | `segmind.detectors.mechanism_detector_nodes` | Hysteresis threshold detector over `HasMovableJoint.opening_ratio` |
| `AbstractInteractionDetector`, `PickUpDetector`, `PlacingDetector` | `segmind.detectors.coarse_event_detector_nodes` | Adaptive coarse manipulation detectors switching between grasp-driven and motion-driven primary events |
| `DetectionEvent`, `EventWithTrackedObjects`, and 20 subclasses | `segmind.datastructures.events` | Complete symbolic event hierarchy with pose/bounding-box/ratio snapshots |
| `EventLogger` / `EventCallbacks` | `segmind.event_logger` | Thread-safe deduplicated timeline, event queue, and subclass-propagating conditional callback bus |
| `ObjectTrackerFactory` / `ObjectEventTracker` | `segmind.datastructures.object_tracker` | Per-`Body` sorted episodic event store with NumPy temporal queries |
| `EpisodeSegmentation` / `EpisodeSceneLoader` | `segmind.episode_segmenter` | `cramph.TickingExecutorExtension` for context setup, hole discovery, player startup, and URDF/STL scene loading |
| `EpisodePlayer`, `DataPlayer`, `FilePlayer`, `CSVEpisodePlayer`, `JSONPlayer` | `segmind.episode_player`, `segmind.players.*` | Threaded singleton episode replay hierarchy streaming CSV and JSON 6D pose trajectories into a `World` |
| `DetectorStatechartBuilder` | `segmind.statecharts.segmind_statechart` | Assembles detector nodes into a runnable `cramph.Statechart` |
| `EventPlotter` | `segmind.datastructures.event_plotter` | Plotly Express interactive timeline visualizer and HTML exporter |
| `NoSemanticAnnotationToWatch` | `segmind.exceptions` | `DataclassException` raised when a watched semantic annotation type is absent from the world |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **29 Python files** and **180 functions/methods** (152 active, 18 test-only, 10 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `segmind.scripts.generate_orm` *(exports/metadata only)* | [`generate_orm.py`](../../../segmind/scripts/generate_orm.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| `segmind` *(exports/metadata only)* | [`__init__.py`](../../../segmind/src/segmind/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `segmind._version` *(exports/metadata only)* | [`_version.py`](../../../segmind/src/segmind/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| `segmind.datastructures` *(exports/metadata only)* | [`__init__.py`](../../../segmind/src/segmind/datastructures/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`segmind.datastructures.enums`](modules/segmind/datastructures/enums.md) | [`enums.py`](../../../segmind/src/segmind/datastructures/enums.py) | 1 | 0 | 0 | 0 | 0 | Defines the `PlayerStatus` enum (`CREATED`, `PLAYING`, `PAUSED`, `STOPPED`) that tracks the execution lifecycle of `EpisodePlay... |
| [`segmind.datastructures.event_plotter`](modules/segmind/datastructures/event_plotter.md) | [`event_plotter.py`](../../../segmind/src/segmind/datastructures/event_plotter.py) | 1 | 5 | 5 | 0 | 0 | Implements `EventPlotter`, a visualization helper that converts a list of `DetectionEvent` records into a normalized `pandas.Da... |
| [`segmind.datastructures.events`](modules/segmind/datastructures/events.md) | [`events.py`](../../../segmind/src/segmind/datastructures/events.py) | 22 | 14 | 11 | 0 | 3 | Defines SegMind's complete 22-class taxonomy of episode events rooted at `DetectionEvent` and `EventWithTrackedObjects`, all re... |
| [`segmind.datastructures.object_tracker`](modules/segmind/datastructures/object_tracker.md) | [`object_tracker.py`](../../../segmind/src/segmind/datastructures/object_tracker.py) | 2 | 28 | 15 | 13 | 0 | Implements `ObjectEventTracker` and `ObjectTrackerFactory`, providing per-`Body` chronological event histories and temporal que... |
| [`segmind.detector_selection`](modules/segmind/detector_selection.md) | [`detector_selection.py`](../../../segmind/src/segmind/detector_selection.py) | 1 | 3 | 3 | 0 | 0 | Implements `DetectorSelection`, a frozen dependency-resolving selector that computes a topologically ordered tuple of `Abstract... |
| `segmind.detectors` *(exports/metadata only)* | [`__init__.py`](../../../segmind/src/segmind/detectors/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`segmind.detectors.agent_event_detector_nodes`](modules/segmind/detectors/agent_event_detector_nodes.md) | [`agent_event_detector_nodes.py`](../../../segmind/src/segmind/detectors/agent_event_detector_nodes.py) | 1 | 4 | 4 | 0 | 0 | Implements `GraspDetector`, an `AbstractDetector` node that infers agent grasping (`GraspEvent`) and releasing (`LossOfGraspEve... |
| [`segmind.detectors.atomic_event_detectors_nodes`](modules/segmind/detectors/atomic_event_detectors_nodes.md) | [`atomic_event_detectors_nodes.py`](../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py) | 4 | 8 | 8 | 0 | 0 | Implements SegMind's low-level geometric and kinematic event detector nodes: `ContactDetector`, abstract `MotionDetector`, `Tra... |
| [`segmind.detectors.base`](modules/segmind/detectors/base.md) | [`base.py`](../../../segmind/src/segmind/detectors/base.py) | 3 | 12 | 12 | 0 | 0 | Provides the foundational statechart integration for all SegMind detectors: `SegmindContext` (a `cramph.context.ContextExtensio... |
| [`segmind.detectors.coarse_event_detector_nodes`](modules/segmind/detectors/coarse_event_detector_nodes.md) | [`coarse_event_detector_nodes.py`](../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py) | 3 | 17 | 17 | 0 | 0 | Implements high-level manipulation interaction detectors built on `EventCombiningDetector`: `AbstractInteractionDetector`, `Pla... |
| [`segmind.detectors.mechanism_detector_nodes`](modules/segmind/detectors/mechanism_detector_nodes.md) | [`mechanism_detector_nodes.py`](../../../segmind/src/segmind/detectors/mechanism_detector_nodes.py) | 1 | 2 | 2 | 0 | 0 | Implements `OpeningDetector`, an `AbstractDetector` that tracks articulated furniture or scene mechanisms annotated with `seman... |
| [`segmind.detectors.spatial_relation_detector_nodes`](modules/segmind/detectors/spatial_relation_detector_nodes.md) | [`spatial_relation_detector_nodes.py`](../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py) | 3 | 9 | 9 | 0 | 0 | Implements spatial-relation detector nodes: `SupportDetector` (emitting `SupportEvent` / `LossOfSupportEvent` via `SupportedBy`... |
| [`segmind.episode_player`](modules/segmind/episode_player.md) | [`episode_player.py`](../../../segmind/src/segmind/episode_player.py) | 2 | 16 | 15 | 0 | 1 | Defines `SingletonABCMeta` and the abstract `EpisodePlayer` base class (a singleton `PropagatingThread` subclass) for replaying... |
| [`segmind.episode_segmenter`](modules/segmind/episode_segmenter.md) | [`episode_segmenter.py`](../../../segmind/src/segmind/episode_segmenter.py) | 2 | 6 | 5 | 1 | 0 | Bridges SegMind into `cramph`'s execution engine and offline scene replay via `EpisodeSegmentation` (a `TickingExecutorExtensio... |
| [`segmind.event_logger`](modules/segmind/event_logger.md) | [`event_logger.py`](../../../segmind/src/segmind/event_logger.py) | 3 | 16 | 11 | 1 | 4 | Implements thread-safe episodic event recording and dispatch via `EventLogger`, `EventCallbacks`, and `EventAnnotationThread`. ... |
| [`segmind.event_segmentation`](modules/segmind/event_segmentation.md) | [`event_segmentation.py`](../../../segmind/src/segmind/event_segmentation.py) | 1 | 15 | 13 | 2 | 0 | Provides the primary high-level runtime facade `Segmind`, a context manager that compiles selected detector nodes into a `cramp... |
| [`segmind.exceptions`](modules/segmind/exceptions.md) | [`exceptions.py`](../../../segmind/src/segmind/exceptions.py) | 1 | 2 | 2 | 0 | 0 | Defines SegMind's domain-specific exception hierarchy, currently containing `NoSemanticAnnotationToWatch` (a `krrood.exceptions... |
| `segmind.orm` *(exports/metadata only)* | [`__init__.py`](../../../segmind/src/segmind/orm/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `segmind.players` *(exports/metadata only)* | [`__init__.py`](../../../segmind/src/segmind/players/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`segmind.players.csv_player`](modules/segmind/players/csv_player.md) | [`csv_player.py`](../../../segmind/src/segmind/players/csv_player.py) | 1 | 4 | 4 | 0 | 0 | Implements `CSVEpisodePlayer`, a concrete `FilePlayer` that streams episode frames from a CSV table using `pandas.read_csv`. It... |
| [`segmind.players.data_player`](modules/segmind/players/data_player.md) | [`data_player.py`](../../../segmind/src/segmind/players/data_player.py) | 3 | 7 | 7 | 0 | 0 | Defines `FrameData`, `FrameDataGenerator`, abstract `DataPlayer`, and abstract `FilePlayer` for driving a `World` from sequenti... |
| [`segmind.players.json_player`](modules/segmind/players/json_player.md) | [`json_player.py`](../../../segmind/src/segmind/players/json_player.py) | 1 | 6 | 4 | 1 | 1 | Implements `JSONPlayer`, a concrete `FilePlayer` for replaying recorded multi-object pose trajectories stored in JSON scene dic... |
| `segmind.statecharts` *(exports/metadata only)* | [`__init__.py`](../../../segmind/src/segmind/statecharts/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`segmind.statecharts.segmind_statechart`](modules/segmind/statecharts/segmind_statechart.md) | [`segmind_statechart.py`](../../../segmind/src/segmind/statecharts/segmind_statechart.py) | 1 | 1 | 1 | 0 | 0 | Implements `DetectorStatechartBuilder`, a thin builder dataclass that packages a list of `AbstractDetector` nodes (defaulting t... |
| [`segmind.utils`](modules/segmind/utils.md) | [`utils.py`](../../../segmind/src/segmind/utils.py) | 1 | 5 | 4 | 0 | 1 | Defines `PropagatingThread`, an abstract dataclass-compatible `threading.Thread` base class (`eq=False` to preserve thread iden... |
<!-- END_MODULE_INDEX -->
