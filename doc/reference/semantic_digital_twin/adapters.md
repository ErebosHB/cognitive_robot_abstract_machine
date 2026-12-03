[Master Index](../README.md) / [Semantic Digital Twin](README.md)

# Semantic Digital Twin Adapters (`semantic_digital_twin.adapters`)

## Overview & Role in CRAM

The `semantic_digital_twin.adapters` subpackage (65 substantive modules across 77 files, 852 callables) is the integration boundary between `semantic_digital_twin`'s in-memory `World` model and every external format, physics engine, ROS 2 graph, 3D viewer, vision-language part-finding service, and robotics dataset in the CRAM monorepo.

Rather than embedding format-specific or middleware-specific logic inside `World`, every external bridge lives here:

- **Description & Scene Parsers**: URDF/Xacro (`urdf.py`), MuJoCo MJCF (`mjcf.py`), OpenUSD (`usd/parser.py`), Gazebo SDF (`gazebo.py`), ProcTHOR houses (`procthor/`), Autodesk FBX (`fbx.py`), and standalone 3D meshes (`mesh.py`), unified by composable URI resolution (`package_resolver.py`).
- **Physics Simulation & Video Recording**: Bidirectional MuJoCo export, live synchronization, dynamic entity spawning, deterministic stepped execution, and snapshot capture/restore (`multi_sim.py`), plus headless offscreen EGL/OSMesa video capture (`mujoco_video_recording.py`).
- **ROS 2 Middleware & Visualization**: Process-local shared ROS 2 node lifecycle (`ros/background_node.py`, `ros/node_registry.py`), multi-process `World` replication (`ros/world_synchronizer.py`, `ros/world_fetcher.py`), ROS graph/service introspection (`ros/ros_graph.py`), TF2 publishing and tracking (`ros/tf_publisher.py`, `ros/tfwrapper.py`, `ros/input_synchronization.py`), bidirectional ROS message conversion/JSON serialization, RViz marker publishers (`ros/visualization/`), and Rerun 3D streaming (`rerun.py`).
- **Remote Part-Finding Service**: HTTP client-server protocol, caching server, Qwen3-VL + SAM 2.1 backend, and CLI entry point `semantic-digital-twin-part-finding-server` (`part_finding/`).
- **Dataset Loaders**: RoboCasa (`robocasa_dataset/`), SAGE-10k (`sage_10k_dataset/`), PartNet-Mobility (`partnet_mobility_dataset/`), ArtVIP (`artvip_dataset/`), GraspClutter6D (`grasp_clutter_6d_dataset/`), and WebDAV/HTTP dataset server (`dataset_server.py`).

## Architecture & Subsystems

```mermaid
flowchart LR
    subgraph Parsers["Scene & Description Parsers"]
        URDF["URDFParser (.urdf / .xacro)"]
        MJCF["MJCFParser (MuJoCo MjSpec)"]
        USD["USDParser / USDComponentParser"]
        SDF["GazeboParser (SDF + model.config)"]
        ProcTHOR["ProcTHORParser (Unity JSON + ORM)"]
        MeshFBX["MeshParser & FBXParser"]
        Resolver["CompositePathResolver (package://, model://)"]
    end

    subgraph Datasets["Dataset Loaders"]
        RoboCasa["RoboCasaDatasetLoader + region_extraction"]
        SAGE["Sage10kDatasetLoader"]
        PartNet["PartNetMobilityDatasetLoader"]
        ArtVIP["ArtVipDatasetLoader"]
        GC6D["GraspClutter6DDatasetLoader"]
    end

    World["Semantic Digital Twin World"]

    subgraph Sim["Physics & Recording"]
        MultiSim["MujocoSim / MujocoBuilder / MujocoSynchronizer"]
        Snapshot["MujocoSimulationSnapshot (take / restore)"]
        Video["MujocoVideoRecorder (EGL / OSMesa)"]
    end

    subgraph ROS["ROS 2 & Visualization"]
        BgNode["background_node (init_node / get_node) + ROSNodeRegistry"]
        WorldSync["WorldSynchronizer + FetchWorldServer / join_shared_world"]
        RosGraph["RosGraph + TFPublisher + TfFrameSynchronizer"]
        Viz["VizMarkerPublisher + SpatialTypePublisher + CollisionViz"]
        Rerun["RerunAdapter (SPAWN / CONNECT / SAVE)"]
    end

    subgraph PartFinding["Part-Finding Service"]
        CLI["PartFindingCommandLine (CLI Entry Point)"]
        Server["PartFindingServer + PartFindingCache + QwenBoxDetector"]
        Client["RemotePartLocator"]
    end

    Datasets --> Parsers
    Resolver --> Parsers
    Parsers --> World
    World <--> MultiSim
    MultiSim --> Snapshot
    World --> Video
    World <--> WorldSync
    BgNode --> WorldSync
    BgNode --> RosGraph
    BgNode --> Viz
    World --> RosGraph
    World --> Viz
    World --> Rerun
    CLI --> Server
    Client <--> Server
    Client --> World
```

### 1. `multi_sim` & MuJoCo Snapshots

`semantic_digital_twin/adapters/multi_sim.py` (~5,100 LOC, 95 classes) is the primary physics bridge between `World` and `physics_simulators.mujoco_simulator.MujocoSimulator`:

- **World Export (`MultiSimBuilder` / `MujocoBuilder`)**: `build_world(world, file_path)` ensures a top-level `world` root body exists and reparents top-level `Connection6DoF` branches onto it (satisfying MuJoCo's free-joint rule). `MujocoBuilder` converts bodies, regions, 1-DoF/6-DoF connections, mimic `mjEQ_JOINT` equalities, tendons, `PositionServo` PD actuators (`MujocoActuator.create_servo`), intra-robot contact exclusions, and meshes (converting `.dae` to `.stl`, `.glb` to `.obj` + textures, thickening coplanar CAD sheets via `_thicken_if_near_planar`, and MD5-hashing texture names to prevent RoboCasa collisions). `_end_build` compiles `MjSpec`, writes explicit `<inertial>` and `<compiler>` attributes, and emits a `home` `<keyframe>`.
- **Bidirectional Synchronization (`MujocoSynchronizer`)**: Subscribes to both `World` model changes (dynamically spawning new bodies/connections/actuators via `MujocoEntitySpawner`) and state changes (`_on_state_change` -> `_write_connections_to_qpos`), while installing `_sim_to_world` as the post-`mj_step` simulator callback. Lock ordering strictly acquires `World._world_lock` before `simulator._model_lock`, pauses `_state_callback` during sim-to-world pulls to avoid echo loops, and skips mimic joint `qpos` addresses (`_mimic_qpos_addresses`) so follower joints do not overwrite primary DoFs.
- **Stepped Execution & Snapshots (`MujocoSim`)**: `start_stepped_simulation()` runs MuJoCo synchronously with `UNTHROTTLED_SYNC_RATE_HZ`, paired with `step_simulation(duration)`. `take_snapshot()` captures a `MujocoSimulationSnapshot` containing MuJoCo's `mjSTATE_INTEGRATION` vector (`mujoco.mj_getState`), all `Derivatives` rows of `world.state`, and `synchronizer.servo_commands`. `restore_snapshot(snapshot=...)` validates array shapes, restores world/servo state via `synchronizer.restore_world_state`, loads physics state with `mujoco.mj_setState`, and runs `mujoco.mj_forward`.
- **Offscreen Video Recording (`MujocoVideoRecorder`)**: Mirrors a `World` into a headless `MujocoSim` (defaulting `MUJOCO_GL=egl`), attaches an overview `MujocoCamera` if none is specified, captures frames on state changes or synchronous `advance_simulation(duration)` calls, and returns a `RecordedVideo`.

### 2. File & Scene Parsers (URDF, MJCF, USD, Gazebo SDF, ProcTHOR, FBX, Mesh)

- **URDF / Xacro (`urdf.py`)**: `URDFParser.from_file` (automatically delegating `.xacro` files to `from_xacro`) and `create_world()` parse links, rotated link-frame inertials, visual/collision geometries, safety-clamped `DegreeOfFreedomLimits`, and non-mimic before mimic `ScrewAxisConnection`s.
- **MuJoCo MJCF (`mjcf.py`)**: `MJCFParser` parses uncompiled `mujoco.MjSpec` trees, composing nested `<frame>` chains (`_compose_frame_chain`), attaching `ContactParameters` and `MujocoGeom` properties, handling MuJoCo `< 3.7` vs `>= 3.7` damping/stiffness APIs, and importing equalities, fixed tendons, actuators, cameras, and lights.
- **OpenUSD (`usd/parser.py`)**: `USDParser` handles both articulated `UsdPhysics.Joint` graphs and jointless stages (with `Usd.TraverseInstanceProxies()` and `UsdShade` diffuse texture resolution in `USDMeshShapeBuilder`). `USDComponentParser` enforces strict per-component articulation boundaries and unscaled articulated links, validating all joints before entering `world.modify_world()`.
- **Gazebo SDF (`gazebo.py`)**: `GazeboParser` resolves `model.config` (selecting the highest SDF version), handles both canonical `<include>` and `<model><include>` wrappers, converts child-relative SDF joint poses into `parent_T_connection` and `connection_T_child`, and merges static vs dynamic models.
- **ProcTHOR (`procthor/`)**: `ProcTHORParser` converts Unity left-handed Y-up/Z-forward house JSONs via `unity_to_semantic_digital_twin_transform`, pairs wall polygons and doors, loads furniture assets from the ORM database (`get_world_by_asset_id`), and provides `procthor_pipelines.py` (`drawer_from_body_in_world`, `door_from_body_in_world`, `dresser_from_body_in_world`) and `ProcthorResolver`.
- **URI Resolution & Deserialization Tracking**: `package_resolver.py` chains `ModelUriResolver`, `SearchPathFileResolver`, `FileUriResolver`, and `PackageUriResolver` inside `CompositePathResolver`. `WorldEntityWithIDKwargsTracker.from_world(world)` provides the `from_json` context required to resolve `WorldEntityWithID` references across ROS sync, ORM, and action servers.

### 3. ROS 2 Adapters & Visualization (`ros/`, `rerun.py`)

- **Shared Background Node (`ros/background_node.py`, `ros/node_registry.py`)**: `ROSNodeRegistry` holds a single process-local ROS 2 `Node`. `init_node(node_name)` creates the node, registers it, and spins it on a daemon `MultiThreadedExecutor`; `get_node()` retrieves it anywhere in the process; `shutdown()` cleanly stops the executor, clears the registry, and destroys the node.
- **Multi-Process World Sync (`ros/world_synchronizer.py`, `ros/world_fetcher.py`, `ros/messages.py`)**: `FetchWorldServer` serves a JSON `WorldModelSnapshot` over a `std_srvs/srv/Trigger` service. Remote processes call `join_shared_world(node)` to attach a deferring `WorldSynchronizer`, fetch and apply the snapshot without echoing, record applied stream positions, and drain buffered updates atomically. `WorldSynchronizer` publishes incremental `compute_state_changes()` diffs and `ModificationBlock`s, supports partial draining (`apply_missed_state_updates`), and checks incoming DoF IDs and numeric types.
- **ROS Graph, TF2, and Input Sync (`ros/ros_graph.py`, `ros/tf_publisher.py`, `ros/tfwrapper.py`, `ros/input_synchronization.py`)**: `RosGraph` provides `robot_description()`, `wait_for_message()`, topic discovery (`unique_publisher_of_type`, `publisher_of_node_with_type`), `call_service()`, and `get_parameters()`. `TFPublisher` compiles stacked dynamic TF expressions bound to `world.state.positions` and publishes `/tf` and `/tf_static` (with `create_with_ignore_existing_tf`). `TfFrameSynchronizer` and `JointStateInputSynchronizer` stream external ROS TF/joint states back into `World`.
- **RViz & Rerun Visualization (`ros/visualization/`, `rerun.py`)**: `VizMarkerPublisher` publishes body and region `MarkerArray`s (using `RvizLoadableMeshes` to split meshes that trigger RViz's 16-bit index bug) and optionally launches `CollisionVisualizationMarkerPublisher`. `SpatialTypePublisher` batch-compiles and evaluates symbolic spatial types (`CompiledSpatialTypeVisualizations`) for RViz markers. `RerunAdapter` streams static meshes and compiled body FK transforms to Rerun (`SPAWN`, `CONNECT`, `SAVE`, or `NONE`).

### 4. Part-Finding Server CLI (`part_finding/`)

- **Entry Point (`part_finding/command_line.py`)**: Installed as `semantic-digital-twin-part-finding-server` (`PartFindingCommandLine.run`), accepting `--model`, `--quantization`, `--device`, `--port`, and `--cache` (defaulting to Qwen3-VL-8B + SAM 2.1 on GPU).
- **Server & Client (`server.py`, `client.py`, `protocol.py`, `vision_language_models.py`)**: `PartFindingServer` wraps a `ThreadingHTTPServer` with a disk/memory `PartFindingCache` and `_locator_lock` to serialize GPU inference (`QwenBoxDetector`, supporting 4-bit NF4 `BitsAndBytesConfig`). GPU-less clients use `RemotePartLocator` (configured via `PART_FINDING_SERVER_URL`) to query the server over HTTP.

### 5. Dataset Loaders

- **RoboCasa (`robocasa_dataset/`)**: `RoboCasaDatasetLoader` composes kitchens (`load_kitchen`), standalone appliances/objects (`load_kitchen_appliance`, `load_object`), and reset manipulation tasks (`build_task_environment` + `load_task_from_environment`), relabeling robosuite group-0 collision proxies via `_parse_robosuite_mjcf` and stripping robot bodies while baking sampled object poses. `mujoco_compat.robocasa_version_assertions_relaxed` bypasses RoboCasa's strict import-time version pins, and `region_extraction.py` extracts `PlacementArea` and `GripperExclusionZone` regions from live robosuite samplers.
- **SAGE-10k (`sage_10k_dataset/`)**: `Sage10kDatasetLoader` lists and downloads zipped scenes from `nvidia/SAGE-10k`; `Sage10kScene.create_world()` builds rooms, UV-textured walls/floors, hinged doors with inward/outward handles, and `.ply` objects; `create_hsrb_in_world` spawns an omni-drive HSRB robot.
- **PartNet-Mobility (`partnet_mobility_dataset/`)**: Downloads articulated URDFs via SAPIEN, patches missing limit attributes, parses via `URDFParser`, and attaches typed annotations from 107 generated `PartNetLabel` subclasses.
- **ArtVIP (`artvip_dataset/`) & GraspClutter6D (`grasp_clutter_6d_dataset/`)**: Download and parse Hugging Face USD articulated objects (`ArtVipDatasetLoader`) and BOP-style `.7z` cluttered grasping scenes (`GraspClutter6DDatasetLoader` / `GraspClutter6DScene.create_world`).

## What Is Currently Used

Grounded in the static call-graph analysis (`manifest.json` for `wg18_sdt_adapters`):

| Usage Status | Callable Count | Share of 852 Callables |
| --- | ---: | ---: |
| `ACTIVE_INTRA_PACKAGE` | 495 | 58.1% |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 220 | 25.8% |
| `ACTIVE_CROSS_PACKAGE` | 69 | 8.1% |
| `TEST_ONLY` | 29 | 3.4% |
| `ACTIVE_FRAMEWORK_HOOK` | 23 | 2.7% |
| `UNREFERENCED` | 14 | 1.6% |
| `ACTIVE_ENTRY_POINT` | 1 | 0.1% |
| `FRAMEWORK_HOOK_INACTIVE_CLASS` | 1 | 0.1% |

### Active Cross-Package APIs & Live Workflows

1. **Shared ROS 2 Node Lifecycle (`background_node` & `ROSNodeRegistry`)**:
   - `get_node` (60 cross-pkg prod refs, 49 test refs) and `init_node` / `shutdown` (9 / 3 cross-pkg prod refs) are the backbone of ROS 2 communication across `cramph` (`statechart_inspector.py`), `giskardpy` (`Giskard.launch`, `ActionServerHandler`, robot launch scripts, `collision_matrix_tool.py`), and `experiments` (`IsolatedBenchmarkSession`).
   - `ROSNodeRegistry.register` / `get` / `clear` (3 cross-pkg prod refs each) are used directly by `robokudo` (`scripts/main.py`, `query_test_client.py`, `ROSCameraInterface`, annotators).
2. **World Loading & URI Resolution (`URDFParser`, `MeshParser`, `PackageUriResolver`, `WorldEntityWithIDKwargsTracker`)**:
   - `URDFParser.from_file` and `URDFParser.create_world` (12 cross-pkg prod refs each) power `coraplex` demos, training environments, and test harnesses, plus `giskardpy` and `robokudo`.
   - `WorldEntityWithIDKwargsTracker.from_world` (7 cross-pkg prod refs, 59 test refs) is invoked in `cramph/orm/model.py`, `giskardpy/middleware/ros2/` (`motion_server.py`, `giskard_client_executor.py`, `child_choices.py`), and `robokudo/io/storage.py`.
   - `MeshParser.create_world` (5 cross-pkg prod refs) is used in `coraplex/testing.py` and `experiments` demos; `PackageUriResolver.resolve` (2 cross-pkg prod refs) is used by `robokudo` and `experiments`.
3. **Distributed Shared World & RViz/TF Visualization**:
   - `join_shared_world` (5 cross-pkg prod refs) connects `coraplex` real-robot demos/demonstrations, `giskardpy`'s `GiskardClientExecutor`, and `robokudo`'s `RoboKudo` process to a served `World`.
   - `RosGraph.robot_description` (5 cross-pkg prod refs) is called by `giskardpy` velocity-controller scripts for Daisy, HSR, Stretch, Tracy, and Universal Robots.
   - `VizMarkerPublisher.stop` (4 cross-pkg prod refs), `TFPublisher.stop` (3 cross-pkg prod refs), and `WorldSynchronizer.close` (2 cross-pkg prod refs, 93 test refs) are wired into teardown paths in `cramph/visualization.py`, `giskardpy/middleware/ros2/giskard.py`, `robokudo/process.py`, and `experiments/sage_10k/sage10k_demo.py`.
4. **Stepped MuJoCo Simulation & Live-Session Snapshots**:
   - `MujocoSim.step_simulation` (4 cross-pkg prod refs, 49 test refs), `start_stepped_simulation` (3 cross-pkg prod refs), and `MultiSim.stop_simulation` (2 cross-pkg prod refs) drive `cramph.executor.SteppedSimulationPacer`, `coraplex` MuJoCo demos, and live session templates.
   - `MujocoSim.take_snapshot` (2 cross-pkg prod refs) and `restore_snapshot` (3 cross-pkg prod refs) back `experiments.live_session.LiveSession` checkpointing, cell revert, and replay.
5. **RoboCasa & SAGE-10k Experiment Pipelines**:
   - `RoboCasaDatasetLoader.build_task_environment` (5 cross-pkg prod refs), `load_task_from_environment` (2), `robocasa_version_assertions_relaxed` (3), and `region_extraction` readers (`PlacementSamplerRegionReader.read_all`, `GripperExclusionZoneReader.read`) drive `experiments/random_events_experiments/robocasa_set_export.py` and `robocasa_kitchen_demo.py`.
   - `Sage10kDatasetLoader.create_scene` and `Sage10kScene.create_world` (2 cross-pkg prod refs each) drive `experiments/sage_10k/sage10k_demo.py`.
6. **Active Entry Point**:
   - `PartFindingCommandLine.run` (`semantic-digital-twin-part-finding-server`) is the sole `ACTIVE_ENTRY_POINT` in `adapters/`.

### Test-Only & Unreferenced Summary

- **Test-Only (29 callables)**: Primarily `MujocoVideoRecorder` (`start`, `stop`, `advance_simulation`), `GraspClutter6DScene.create_world` and `GraspClutter6DDatasetLoader` helpers, `ArtVipDatasetLoader`, `ProcTHORParser.from_file`, `SpatialTypePublisher.publish_once`, `RoboCasaDatasetLoader.load_kitchen_appliance`, and `MultiSim.is_running`—exercised extensively in unit/integration tests without direct cross-package production callers yet.
- **Unreferenced (14 callables) & Inactive Hook (1)**: Include maintenance/codegen utilities (`PartNetMobilityDatasetLoader._create_python_file_with_semantic_annotations_from_dataset`), HTTP logging overrides (`PartFindingRequestHandler.log_message`), unused `TFWrapper` helpers (3), `multi_sim.py` helpers (4) plus `InertialConverter.__post_init__` (`FRAMEWORK_HOOK_INACTIVE_CLASS`), and minor helpers in `artvip_dataset`, `sage_10k_dataset`, and `ros/msg_converter.py`.

## Key Classes & Abstractions

| Class / Function | Module | Responsibility |
| --- | --- | --- |
| `MujocoSim`, `MujocoBuilder`, `MujocoSynchronizer` | `adapters/multi_sim.py` | World-to-MuJoCo compilation, live bidirectional state/model sync, stepped execution, and `MujocoSimulationSnapshot` capture/restore. |
| `URDFParser`, `MJCFParser`, `GazeboParser`, `USDParser`, `USDComponentParser` | `adapters/urdf.py`, `mjcf.py`, `gazebo.py`, `usd/parser.py` | Format parsers converting robot/scene descriptions into `World` instances with inertials, limits, mimics, textures, and simulator properties. |
| `CompositePathResolver`, `PackageUriResolver` | `adapters/package_resolver.py` | Composable resolution of `package://`, `model://`, `file://`, and search-path URIs. |
| `init_node`, `get_node`, `shutdown`, `ROSNodeRegistry` | `adapters/ros/background_node.py`, `node_registry.py` | Process-local shared ROS 2 node lifecycle and singleton registry. |
| `WorldSynchronizer`, `FetchWorldServer`, `join_shared_world` | `adapters/ros/world_synchronizer.py`, `world_fetcher.py` | Multi-process `World` model/state replication and atomic snapshot joining over ROS 2. |
| `RosGraph`, `TFPublisher`, `TfFrameSynchronizer` | `adapters/ros/ros_graph.py`, `tf_publisher.py`, `input_synchronization.py` | ROS 2 graph/service/parameter queries, compiled `/tf` + `/tf_static` publishing, and live TF/joint-state ingestion. |
| `VizMarkerPublisher`, `SpatialTypePublisher`, `RerunAdapter` | `adapters/ros/visualization/`, `adapters/rerun.py` | RViz `MarkerArray` (geometry, collisions, symbolic spatial types) and Rerun 3D visualization adapters. |
| `PartFindingCommandLine`, `PartFindingServer`, `RemotePartLocator`, `QwenBoxDetector` | `adapters/part_finding/` | Cached HTTP server, CLI entry point, remote client, and Qwen3-VL detector for 3D semantic part localization. |
| `RoboCasaDatasetLoader`, `Sage10kDatasetLoader`, `PartNetMobilityDatasetLoader`, `ArtVipDatasetLoader`, `GraspClutter6DDatasetLoader` | `adapters/*_dataset/` | Automated download, parsing, and semantic annotation pipelines for robotics benchmarks and datasets. |
| `WorldEntityWithIDKwargsTracker` | `adapters/world_entity_kwargs_tracker.py` | World-backed entity lookup context for JSON deserialization of `WorldEntityWithID` references. |
