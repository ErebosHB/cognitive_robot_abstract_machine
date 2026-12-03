[Master Index](../README.md) / [Semantic Digital Twin](README.md)

# Semantic Digital Twin: Robots, Collision Checking & Supporting Subsystems

## 1. Overview & Role in CRAM

This companion guide documents the robot modeling, collision-checking, spatial-computation, grasping, part-finding, specification, callback, datastructure, and ORM persistence subsystems of `semantic_digital_twin`. Together, these modules turn a raw kinematic `World` into an actionable digital twin consumed directly by `giskardpy` (for real-time QP motion control and collision avoidance), `coraplex` (for robot task planning, grasping, and gripper control), and `robokudo` (for calibrated camera projection and ray-traced perception).

Across the 80 substantive modules in this workgroup (1,628 total callables, 306 priority callables), the design follows a consistent pattern:

- **Declarative specifications** (`specifications/`) construct environments, robots, connections, and semantic annotations cleanly without leaking partial state.
- **Typed robot hierarchies & mixins** (`robots/`) expose semantic parts (arms, end effectors, fingertips, cameras, mobile bases) and hardware/simulator bindings (`input_synchronization.py`, `robots/input_source.py`).
- **Event-driven callbacks** (`callbacks/`) keep compiled forward kinematics (`ForwardKinematicsManager`) and collision backends (`BulletCollisionDetector`, `FCLCollisionDetector`, `CollisionManager`) synchronized with every `World` mutation.
- **Symbolic variable buffers** (`collision_variable_managers.py`) expose closest-point geometry directly as CasADi/NumPy `FloatVariable` arrays for zero-copy QP constraint evaluation.

---

## 2. Architecture & Subsystems

```mermaid
flowchart TD
    subgraph Specs["Declarative Specifications (specifications/)"]
        WS["WorldSpecification (from_urdf / from_mjcf / from_gazebo)"]
        RS["RobotSpecification (specify_real_robot / spawn)"]
        SAS["SemanticAnnotationWithRootSpecification"]
        KSES["KinematicStructureEntitySpecification"]
    end

    subgraph WorldCore["World & Callback Spine"]
        W["World & WorldState"]
        CB["Callbacks (ModelChangeCallback / StateChangeCallback)"]
        IS["WorldStateInputs (input_synchronization.py)"]
    end

    subgraph Robots["Robot Modeling (robots/)"]
        AR["AbstractRobot & AbstractRobotPart"]
        MIX["Mixins (HasTwoFingers / Fingertips / HasLeftRightArm / HasInputSource)"]
        GRIP["Gripper Servers (GriplinkGripper / HasParallelGripperCommandServer)"]
        PLAT["Platforms (PR2 / HSRB / Tracy / Garmi / DAiSy / Tiago / Stretch / Armar7 / Justin / ICub3 / UnitreeG1)"]
    end

    subgraph Collision["Collision Checking (collision_checking/)"]
        CM["CollisionManager"]
        CR["CollisionRules & SRDF (Avoid* / Allow* / SelfCollisionMatrixRule)"]
        CG["CollisionGroupConsumer"]
        CD["CollisionDetector (BulletCollisionDetector / FCLCollisionDetector)"]
        CVM["CollisionVariableManagers (External / Self)"]
    end

    subgraph Spatial["Spatial Computations & Perception"]
        FK["ForwardKinematicsManager"]
        RT["RayTracer & CameraRing"]
        CAM["PinholeCameraModel & CameraDistortion"]
    end

    subgraph Semantics["Grasping, Part Finding & Persistence"]
        GRASP["Grasping (GraspCandidate / GraspStrategies / GraspTrials)"]
        PF["Part Finding (AnnotationPartFinder / VisionLanguagePartLocator / PartSplitter)"]
        ORM["ORM & Scripts (orm/model.py / generate_orm.py / ProcTHOR scripts)"]
    end

    WS --> RS
    WS --> SAS
    SAS --> KSES
    RS --> W
    SAS --> W
    IS --> W
    W --> CB
    CB --> FK
    CB --> CM
    CB --> CD
    AR --> W
    MIX --> AR
    GRIP --> AR
    PLAT --> AR
    PLAT --> CR
    CR --> CM
    CM --> CG
    CM --> CD
    CM --> CVM
    CAM --> RT
    W --> RT
    AR --> GRASP
    RT --> PF
    W --> ORM
```

### Subsystem Responsibilities

1. **Robots, Robot Parts & Gripper Servers (`robots/`)**:
   - `AbstractRobot` and `HasRobotParts` (`robot_parts.py`) introspect dataclass fields via `DataclassOnlyIntrospector` to discover and initialize nested `AbstractRobotPart` trees (`Arm`, `Torso`, `MobileBase`, `EndEffector`, `RobotCamera`, `RobotKinematicChain`).
   - `robot_part_mixins.py` provides composable semantic mixins: `HasFingers` / `HasTwoFingers` / `Fingertips` compute closing axes, facing points, linkage closing travel (`travel_when_closing`), and closed meeting points (`tool_P_grasp_when_closed`); `HasLeftRightArm` resolves arm handedness spatially via `LeftOf`/`RightOf`; `HasInputSource` binds parts to live ROS topics (`use_real_source`).
   - `HasGripperActionServers` (`robot_parts.py`), `GriplinkGripper` (`griplink_gripper.py`), and `HasParallelGripperCommandServer` (`robotiq_85_gripper.py`) standardize ROS gripper action dispatch (`action_topic_serving`), hardware rounding (0.1 mm / 0.1 N for Griplink flex commands), and open/close joint-state interpolation.
   - Concrete platforms (`armar7.py`, `daisy.py`, `garmi.py`, `hsrb.py`, `icub3.py`, `justin.py`, `minimal_robot.py`, `mmp_dresden.py`, `pr2.py`, `stretch.py`, `tiago.py`, `tracy.py`, `unitree_g1.py`, `ur10e_arm.py`) declare joint enums, open/close presets, MuJoCo/PR2/UR10e servo gains, ROS xacro paths, and SRDF-backed collision rules.

2. **Collision Checking (`collision_checking/`)**:
   - `CollisionManager` (`collision_manager.py`) is a `ModelChangeCallback` that compiles `default_rules`, `temporary_rules` (with commutativity checks in `put_temporary_rules_in_force`), `ignore_collision_rules`, and `max_avoided_bodies_rules` into a buffered `CollisionMatrix` (`collision_matrix.py`).
   - `CollisionGroupConsumer` (`collision_groups.py`) partitions the kinematic tree in BFS order at controlled joints and robot-ownership boundaries into rigid `CollisionGroup`s.
   - `CollisionRules` (`collision_rules.py`) includes `AvoidSelfCollisions`, `AvoidExternalCollisions`, `AvoidCollisionBetweenGroups`, and `SelfCollisionMatrixRule` (capable of loading/saving SRDF XML and computing self-collision matrices via adjacent-link, default-state, always-in-collision, and statistically never-in-collision sampling).
   - `CollisionDetector` (`collision_detector.py`) compiles vectorized collision FK matrices bound as zero-copy memory views to `WorldState.positions`. Concrete backends are `BulletCollisionDetector` (`pybullet_collision_detector.py`, with quantized mesh hashing and atomic convex-decomposition OBJ caching) and `FCLCollisionDetector` (`trimesh_collision_detector.py`).
   - `ExternalCollisionVariableManager` and `SelfCollisionVariableManager` (`collision_variable_managers.py`) are `CollisionConsumer`s that pack ranked closest-point witness coordinates, contact normals, distances, buffer zones, and violation thresholds into contiguous `FloatVariable` buffers for QP controllers.

3. **Spatial Computations (`spatial_computations/`)**:
   - `ForwardKinematicsManager` (`forward_kinematics.py`) caches BFS-composed symbolic `root_T_kse` expressions, compiles vectorized FK evaluators on model changes, and answers `compute_np(root, tip)` in O(1) from pre-evaluated buffers.
   - `RayTracer` (`raytracer.py`) synchronizes a `trimesh.Scene` with the `World` to provide `ray_test`, pinhole `create_camera_rays`, `create_segmentation_and_depth`, and full `render` RGB-D output (`RenderedRGBDFrame`).
   - `CameraRing` (`mesh_rendering.py`) renders multi-view orthographic shaded images and face-index maps of a mesh for vision-language part localization.

4. **Datastructures (`datastructures/`)**:
   - Camera calibration & rendering: `PinholeCameraModel`, `CameraDistortion` / `CameraDistortionModel`, `CameraResolution`, `FieldOfView`, `ColorRenderingMode`, and `DepthMode`.
   - Kinematics & state: `JointState`, `PrefixedName`, `UniqueEntityNames`, `ScanPattern`, `LidarReading`, `AlignmentPair`, `GripperConfiguration`, `SpatialVariables`, and continuum `SoftTrunk` (PCC and Cosserat Rod builders).

5. **Grasping (`grasping/`) & Part Finding (`part_finding/`)**:
   - `GraspCandidate` (`grasp_candidates.py`) represents an object-relative grasp frame with bounding-box closing-width estimation (`width_along_closing_axis`), `world_T_grasp`, and placement projection (`moved_to`). `grasp_strategies.py` (e.g., `PinchAWall.depth_unit`), `axial_grasp.py`, `surface_grasp.py`, `object_relative_grasp.py`, and `grasp_trials.py` support geometric grasp synthesis and data collection.
   - `AnnotationPartFinder` (`annotation_part_finder.py`) inspects unfilled `PartRelationshipInspector` slots (`relationships.py`), queries a `PartLocator` (`locating.py` or `VisionLanguagePartLocator` in `vision_language.py` with multi-view face voting and KD-tree occlusion interpolation), and splits meshes into separate `Body` objects via `PartSplitter` / `ColoredShape` (`splitting.py`).

6. **Callbacks, Input Synchronization, Specifications & ORM**:
   - `Callback` / `StateChangeCallback` / `ModelChangeCallback` (`callbacks/callback.py`) provide pause/resume/stop hooks and world-scoped discovery (`all_callbacks_of_this_type_from_world`).
   - `WorldStateInputs` (`input_synchronization.py`) aggregates `InputSynchronizer` instances from robots or parts and announces state changes only when inputs actually write (`synchronize`).
   - `WorldSpecification`, `RobotSpecification`, `SemanticAnnotationWithRootSpecification`, `KinematicStructureEntitySpecification`, and `ConnectionSpecification` (`specifications/`) provide declarative scene and robot assembly.
   - `orm/model.py`, `orm/utils.py`, and `scripts/generate_orm.py` define ORMatic mappings, binary STL `TrimeshType` column serialization, database session helpers, and ProcTHOR ingestion scripts.

---

## 3. What Is Currently Used

Based on static and call-graph analysis in `manifest.json` across all 1,628 callables in this workgroup:

| Usage Status | Count | Meaning |
| --- | ---: | --- |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 1,021 | Concrete robot/rule/exception/ORM overrides dispatched via base interfaces |
| `ACTIVE_INTRA_PACKAGE` | 389 | Actively called within `semantic_digital_twin` |
| `ACTIVE_CROSS_PACKAGE` | 128 | Actively called by `coraplex`, `giskardpy`, `robokudo`, and `experiments` |
| `ACTIVE_FRAMEWORK_HOOK` | 45 | Dataclass/Python dunder hooks (`__post_init__`, `__hash__`, `__eq__`, context managers) |
| `ACTIVE_ENTRY_POINT` | 5 | Standalone CLI/script entry points under `semantic_digital_twin/scripts/` |
| `TEST_ONLY` | 24 | Referenced only by pytest suites (e.g., `testing.py` fixtures, `SoftTrunk` builders) |
| `UNREFERENCED` | 16 | No static callers found (includes SQLAlchemy hooks and legacy helpers) |

### Top Cross-Package APIs & Live Workflows

1. **Robot Construction & Part Queries (`coraplex`, `giskardpy`, `experiments`)**:
   - `AbstractRobot.all_arms` (25 cross-pkg refs): used in `coraplex` `CarryAction`, `TransportAction`, and Montessori demos to select available manipulators.
   - `RobotSpecification.specify_real_robot` (15 cross-pkg refs): standard entry point across `giskardpy` ROS 2 launch scripts (`daisy_standalone.py`, `hsr_velocity.py`, etc.) and `experiments` control-loop benchmarks.
   - `AbstractRobot.from_world` (11 cross-pkg refs): used in `coraplex` demos, training environments, and `experiments` to bind a typed robot view onto an existing `World`.
   - `AbstractRobot.get_default_camera` (3 cross-pkg refs) and `AbstractRobot.all_end_effectors` (2 cross-pkg refs): drive `coraplex` perception queries (`VisibilityLocation.costmap`, `PerceptionQuery.from_world`) and gripper action server adapters (`DriveGriplinkGrippersThroughTheirActionServers`, `DriveRobotiqGrippersThroughTheirActionServers`).

2. **Calibrated Camera Projection (`robokudo`)**:
   - `PinholeCameraModel.intrinsic_matrix` (11 cross-pkg refs), `PinholeCameraModel.scaled` (8 cross-pkg refs), `PinholeCameraModel.resolution` (5 cross-pkg refs), `PinholeCameraModel.from_field_of_view` (2 cross-pkg refs), and `CameraDistortion.model` (2 cross-pkg refs): power `robokudo` FoundationPose estimation, human-pose depth alignment, image preprocessing, ROS/Open3D camera adapters, and ray-traced world descriptors.

3. **Real-Time Collision Avoidance & State Synchronization (`giskardpy`, `coraplex`)**:
   - `CollisionManager.update_collision_matrix`, `add_collision_consumer`, `clear_temporary_rules`, `extend_temporary_rule`, `put_temporary_rules_in_force`, and `take_temporary_rules_out_of_force` are called by `giskardpy`'s `MotionControl.after_compile`, `MotionControlContext`, `UpdateTemporaryCollisionRules`, and `coraplex`'s `Action.on_start` / `on_end`.
   - `ExternalCollisionVariableManager` and `SelfCollisionVariableManager` symbolic getters (`register_group_of_body`, `register_groups_of_body_combination`, `get_contact_distance_symbol`, `get_buffer_distance_symbol`, `get_violated_distance_symbol`) feed `giskardpy`'s QP collision avoidance tasks.
   - `WorldStateInputs.add_robot_inputs` / `add_robot_part_input` / `synchronize` are invoked by `giskardpy`'s `ClosedLoopRobotInterfaceConfig` to synchronize live hardware/simulator inputs.

4. **Declarative Scene Population & Grasping (`coraplex`, `experiments`)**:
   - `SemanticAnnotationWithRootSpecification.spawn` (7 cross-pkg, 34 same-pkg refs), `KinematicStructureEntitySpecification.mesh` (5 cross-pkg refs), and `KinematicStructureEntitySpecification.box` (4 cross-pkg refs) populate demonstration and benchmark scenes across `coraplex` and `experiments`.
   - `GraspCandidate.moved_to`, `width_along_closing_axis`, `from_body_origin`, and `world_T_grasp` bridge object-relative grasp planning with `coraplex` `PlaceAction` and cleanup demos.

5. **Active CLI Entry Points (`semantic_digital_twin/scripts/`)**:
   - `scripts/generate_orm.py:generate_orm`: regenerates `orm/ormatic_interface.py`.
   - `scripts/benchmark_mesh_decomposers.py:main`: benchmarks CoACD, VHACD, and Bullet VHACD convex mesh decomposers.
   - `scripts/fetch_and_safe_to_db.py:save_fetched_world`: snapshots a live ROS world service into the SQL database.
   - `scripts/parse_procthor_files_and_save_to_database.py:parse_procthor_files_and_save_to_database` and `scripts/parse_procthor_worlds_and_calculate_containment_ratio.py:parse_procthor_worlds_and_calculate_containment_ratio`: ingest ProcTHOR FBX assets and compute pairwise `InsideOf` containment ratios.

### Test-Only & Unreferenced Summary

- **Test-Only (24 total, 9 priority)**: Primarily shared pytest helpers in `testing.py` (`world_setup`, `world_setup_simple`, `ray_test_world`), continuum robot prototypes (`SoftTrunk.build_piecewise_constant_curvature`, `SoftTrunk.build_cosserat`), `CollisionMatrix.create_all_checks`, `SpatialVariables.xz`, `KinematicStructureEntitySpecification.sphere`, and `utils.rclpy_installed`.
- **Unreferenced (16 total, 10 priority)**: Includes SQLAlchemy `TypeDecorator` callbacks invoked dynamically by SQLAlchemy (`TrimeshType.process_bind_param`, `TrimeshType.process_result_value`), plus unused/placeholder methods such as `CollisionDetector.get_collision_fk`, `CollisionDetectorModelUpdater.compute`, `CollisionManager.has_consumers`, `JointState.from_lists`, `PoseMapping.from_point_mapping_quaternion_mapping`, `AbstractRobot.validate`, `testing.pr2_world`, and `utils.bpy_installed`.

---

## 4. Key Classes & Abstractions

| Class / Symbol | Module | Role |
| --- | --- | --- |
| `AbstractRobot`, `AbstractRobotPart`, `EndEffector`, `MobileBase`, `RobotCamera` | `robots/robot_parts.py` | Core semantic robot hierarchy, recursive part discovery, servo declaration, and base/gripper queries |
| `HasTwoFingers`, `Fingertips`, `HasLeftRightArm`, `HasInputSource` | `robots/robot_part_mixins.py` | Composable capabilities for gripper geometry, spatial arm handedness, and live input binding |
| `GriplinkGripper`, `GriplinkFlexConfiguration` | `robots/griplink_gripper.py` | Griplink controller presets, 0.1 mm / 0.1 N flex rounding, and ROS action topic routing |
| `CollisionManager`, `CollisionConsumer` | `collision_checking/collision_manager.py` | Rule-based `CollisionMatrix` orchestration, commutativity checks, and consumer notification |
| `BulletCollisionDetector`, `FCLCollisionDetector` | `collision_checking/pybullet_collision_detector.py`, `trimesh_collision_detector.py` | Vectorized-FK collision backends with cached convex decomposition (`betterpybullet` / `python-fcl`) |
| `ExternalCollisionVariableManager`, `SelfCollisionVariableManager` | `collision_checking/collision_variable_managers.py` | Contiguous `FloatVariable` contact buffers driving symbolic QP collision avoidance |
| `ForwardKinematicsManager` | `spatial_computations/forward_kinematics.py` | Compiled vectorized forward kinematics and O(1) numeric relative transform lookup |
| `RayTracer`, `CameraRing` | `spatial_computations/raytracer.py`, `mesh_rendering.py` | Batched ray queries, segmentation/depth/RGB-D rendering, and multi-view orthographic mesh rendering |
| `PinholeCameraModel`, `CameraDistortion` | `datastructures/camera_model.py` | Camera intrinsics, FOV/scaling transforms, and ROS `CameraInfo` distortion conversion |
| `GraspCandidate`, `PinchAWall` | `grasping/grasp_candidates.py`, `grasp_strategies.py` | Object-relative grasp poses, closing-width estimation, and geometric grasp synthesis |
| `AnnotationPartFinder`, `VisionLanguagePartLocator`, `PartSplitter` | `part_finding/` | Multi-view VLM part localization, face voting, and mesh splitting into child `Body` annotations |
| `WorldSpecification`, `RobotSpecification`, `SemanticAnnotationWithRootSpecification` | `specifications/` | Declarative world, robot, connection, and semantic-annotation spawning |
| `Callback`, `StateChangeCallback`, `ModelChangeCallback` | `callbacks/callback.py` | World state/model observer lifecycle and world-scoped callback lookup |
| `WorldStateInputs` | `input_synchronization.py` | Batched synchronization of robot hardware/simulator inputs into `WorldState` |
| `TrimeshType`, `PoseMapping` | `orm/model.py` | ORMatic SQLAlchemy mappings and binary STL mesh persistence |
