[Master Index](../README.md)

# `experiments` — End-to-End Robot Demos, Interactive Live Sessions & Full-Stack CRAM Benchmarks

## 1. Overview & Role in CRAM

`experiments` sits at **Layer 6** (the top application and validation layer) of the CRAM monorepo. Unlike the lower library packages, it owns no core runtime abstractions required by other Python packages; instead, it **exercises and benchmarks the entire CRAM stack end-to-end**, combining robot hardware/simulation demonstrations, interactive IPython MuJoCo live sessions, scientific paper benchmarks, ETL preprocessing pipelines, and reproducible Typst/Plotly/JSON reporting.

Across the monorepo, `experiments` is also the primary empirical validation harness for seven workspace dependencies (`krrood`, `semantic_digital_twin`, `krrood_spatial_math`, `cramph`, `coraplex`, `krrood_compute_resources`, and `giskardpy`), transitively exercising `physics_simulators` (stepped MuJoCo via `MujocoSim`) and `robokudo` (via `coraplex` `DetectAction` / `DetectBeforeGrasp`), and exporting five cross-package entry APIs consumed directly by `.claude/skills/cram-live-session/`.

- **Total indexed scope (`wg07_experiments`)**: **102 Python modules** (**77 substantive modules** across 16 experiment suites plus 25 `__init__.py` / `_version.py` / empty `orm/model.py` / `scripts/generate_orm.py` modules), **25,064 LOC**, **299 classes**, and **826 callables** (**799 / 96.7% active**, including **34 executable entry points** and **5 cross-package APIs**).
- **Five core pillars**:
  1. **Interactive IPython Robot Driving (`live_session/`, `robocasa_kitchen_demo.py`)**: Stateful cell-by-cell stepped MuJoCo execution with automatic pre-cell physics snapshots, named checkpoints, single-step undo, and partial replay—driven remotely through `.claude/skills/cram-live-session/`.
  2. **End-to-End Robot Manipulation Demos (`robocasa_kitchen_demo.py`, `sage_10k/`, `tool_based_actions/simple_demo/`, `daisy_gripper_demo/`, `real_stretch_apartment_demo/`)**: Concrete single- and dual-arm mobile manipulation workflows on **PR2**, **HSRB**, **DAiSy**, and **Hello Robot Stretch** spanning RoboCasa kitchens, 9 Sage10k environments, the IAI apartment, and real ROS 2 / Griplink / RoboKudo hardware stacks. *(Note: Additional standalone robot demos for **Garmi**, **Tracy**, **Unitree G1**, **HSR MuJoCo**, and **PR2 failure handling** live in [`coraplex/demos/`](../coraplex/README.md).)*
  3. **Whole-Body Control-Loop & Free-Space Geometry Benchmarks (`control_loop_experiments/`, `graph_of_convex_sets_experiments.py`, `free_space_volume_estimation.py`)**: Subprocess-isolated GiskardPy real-time cycle latency profiling across 6 PR2 scenarios, and exact box-subtraction GCS vs. Drake IRIS convex-region comparisons backed by VHACD Monte Carlo volume estimation.
  4. **Probabilistic Circuit Learning, Speed & Random-Events Suites (`circuit_learning/`, `probabilistic_model_experiments/`, `probabilistic_circuit_experiments/`, `random_events_experiments/`)**: Multi-process GPU/CPU circuit-learning benchmarks over 14 datasets and 7 learners, rustworkx vs. tensorized layered circuit speed/correctness comparisons, product-algebra worst-case/scalability/polytope/curved-region studies, RoboCasa 5-track constraint export, and a static AST task-condition survey across RoboCasa, ManiSkill, and RLBench.
  5. **Knowledge Representation, EQL, ORMatic, Causal & Generative Scene Suites (`querying.py`, `eql_experiments/`, `ormatic_experiments/`, `confidence_aware_eql/`, `causal_reasoning/`, `shelf_generation_experiments/`)**: In-memory EQL vs. SQLite `eql_to_sql` behaviour querying, EQL monitoring-layer line profiling, ORMatic maintainability/reliability/scalability measurements, OOD-guarded EQL rule evaluation, Mutagenesis backdoor-adjusted relational causal queries, and parallel Sage10k shelf ETL + relational generative spawning.

---

## 2. Architecture & Subsystems

```mermaid
flowchart TD
    subgraph External["External Interactive Consumer"]
        SKILL[".claude/skills/cram-live-session\nlive_kernel.py, perform_cells.py,\ntemplates/robocasa_session.py"]
    end

    subgraph Demos["Interactive Sessions & Robot Demos"]
        LIVE["live_session\nCellScript, LiveSession,\nPerformedCell, StepReport"]
        ROBO["robocasa_kitchen_demo\nRoboCasa MuJoCo + PR2 Apple Pickup"]
        SAGE["sage_10k\n9 HSRB Scenes, Sage10kOpenDoor,\nDB Seeder"]
        TOOL["tool_based_actions/simple_demo\nPR2 Cutting, Mixing, Pouring, Wiping"]
        REAL["Real & Hybrid Robot Demos\ndaisy_gripper_demo (DAiSy)\nreal_stretch_apartment_demo (Stretch)"]
    end

    subgraph ControlGeo["Control-Loop & Spatial Geometry Benchmarks"]
        CTRL["control_loop_experiments\n6 PR2 Scenarios, ControlLoopProfiler,\nSubprocess Multi-Run CLI"]
        GCS["graph_of_convex_sets_experiments\n+ free_space_volume_estimation\nVolumetricBoxGCS vs Drake IRIS + VHACD"]
    end

    subgraph KRR["EQL, ORMatic, Causal & Generative Scene Suites"]
        EQLQ["querying & eql_experiments\nEQL vs SQL Trace Queries,\nMonitoring Overhead Profiler"]
        ORM["ormatic_experiments\nMaintainability, HSRB SQLite\nReliability & Schema Scalability"]
        CAUSAL["causal_reasoning & confidence_aware_eql\nMutagenesis do() Queries,\nOOD ConfidenceGuardObserver"]
        SHELF["shelf_generation_experiments\nParallel Sage10k ETL,\nGenerative Cabinet & Mesh Spawner"]
    end

    subgraph ProbRE["Probabilistic Circuits & Random Events Suites"]
        CIRC["circuit_learning\n14 Datasets, 7 Learners, JAX/PyTorch/NumPy,\nMachineDivision Runner & SQLite Resume"]
        PMOD["probabilistic_model_experiments &\nprobabilistic_circuit_experiments\nLayered vs Rustworkx, EM, GMM vs JPT"]
        RAND["random_events_experiments\nComplement, Curved, Polytope, Scalability,\nRoboCasa Export & 3-Suite AST Survey"]
    end

    subgraph Shared["Shared Reporting, Network & ORM Glue"]
        DEFS["experiment_definitions\nUnit, MeanAndStandardDeviation,\nExperimentsTable, TypstRenderer"]
        NET["network_limits\nLinux UDP Fragment & Buffer Validator"]
        GENORM["scripts/generate_orm.py\nORMatic Interface Builder"]
    end

    subgraph Stack["Underlying CRAM Workspace Stack"]
        CORA["coraplex\nPlanExecutors, Actions, PlanRewriting"]
        GISK["giskardpy\nControlLoop, QPController, CollisionManager"]
        CRAMPH["cramph\nStatechart, Sequence, Parallel, StatementNode"]
        SDT["semantic_digital_twin\nWorld, PR2/HSRB/DAiSy/Stretch,\nMujocoSim, RoboCasa/Sage10k/URDF Loaders"]
        DM["domain_models\nkrrood_spatial_math,\nkrrood_compute_resources"]
        KRROOD["krrood\nEQL, ORMatic, Probabilistic Circuits,\nRandom Events, Symbolic Math"]
    end

    SKILL --> LIVE
    SKILL --> ROBO
    LIVE --> CORA
    LIVE --> SDT
    ROBO --> CORA
    ROBO --> SDT
    SAGE --> CORA
    SAGE --> SDT
    TOOL --> CORA
    TOOL --> SDT
    REAL --> CORA
    REAL --> SDT

    CTRL --> GISK
    CTRL --> CRAMPH
    CTRL --> SDT
    GCS --> SDT
    GCS --> DM

    EQLQ --> CORA
    EQLQ --> KRROOD
    ORM --> CORA
    ORM --> KRROOD
    CAUSAL --> KRROOD
    CAUSAL --> SDT
    SHELF --> SDT
    SHELF --> KRROOD

    CIRC --> KRROOD
    CIRC --> DM
    PMOD --> KRROOD
    RAND --> KRROOD
    RAND --> SDT

    CTRL --> DEFS
    GCS --> DEFS
    EQLQ --> DEFS
    ORM --> DEFS
    CIRC --> DEFS
    PMOD --> DEFS
    RAND --> DEFS
    GENORM --> CORA
    GENORM --> KRROOD
    NET --> KRROOD
```

### 2.1 Shared Benchmarking, Reporting, Network & ORM Infrastructure

Three cross-cutting modules standardize measurements, hardware readiness, and persistence across the package:

- **Scientific Statistics & Typst Export (`experiment_definitions.py`)**:
  - `Unit` (`MILLISECONDS`, `SECONDS`, `MINUTES`, `HOURS`, `BYTES`, `KILOBYTES`, `MEGABYTES`, `GIGABYTES`, `COUNT`, `PERCENT`, `RATIO`, `NAT`, `CUBIC_METERS`, etc.) paired with `MeanAndStandardDeviation` (`from_measurements`, `to(unit=...)`, raising `IncompatibleUnitConversionError` across incompatible dimensions) is the single most-called intra-package helper in `experiments` (**30 production call sites**).
  - `VolumeBound` and `PercentageBound` store point estimates with Wilson/normal confidence intervals and format as compact scientific strings.
  - `ExperimentResult` and `ExperimentsTable` recursively flatten nested dataclass fields into column headers, serialize flat JSON manifests, and render publication-ready Typst `#table` and `#figure` blocks via `TypstRenderer` (`render_figure` — **22 call sites**; `render_table` — **7 call sites**).
- **Linux Kernel Network Pre-Flight Validator (`network_limits.py`)**:
  - Prevents silent UDP packet drops when fetching ~30 MB ROS 2 `/semantic_digital_twin/fetch_world` snapshots over wireless links. `MachineSettings` inspects `/proc/net/route`, `/sys/class/net`, and `/proc/sys` to compute IPv4 fragment cache and socket receive-buffer limits; `LargeMessageReceiver.unmet_requirements` uses an EQL query over `KernelSetting` entries and raises `LargeMessagesCannotArrive` containing the exact `sudo sysctl -w ...` command needed to fix deficits.
- **ORM Interface Generation (`scripts/generate_orm.py`)**:
  - Builds `experiments/src/experiments/orm/ormatic_interface.py` via `ORMatic.from_package(packages=[experiments], ormatic_interface_dependencies=[coraplex.orm.ormatic_interface])`, deliberately excluding live runtime benchmarking classes in `control_loop_experiments` (`scenarios`, `benchmark`, `control_loop_profiler`).

### 2.2 Interactive IPython Robot Driving (`live_session` & `cram-live-session`)

`experiments.live_session` (`cells.py`, `session.py`, `exceptions.py`) enables developers and agents to drive a physically simulated MuJoCo robot one instruction at a time inside a persistent IPython kernel without rebuilding the world between iterations:

```mermaid
flowchart LR
    DEV["Developer / Agent\nwrites # %% cell script"] --> LK[".claude live_kernel.py\nSSH + Docker dispatch"]
    LK --> PC["perform_cells.py\nCellScript.from_file()"]
    PC -->|"Jupyter BlockingKernelClient"| LS["LiveSession.perform()\n1. capture MujocoSimulationSnapshot\n2. append PerformedCell\n3. exec(cell.source, namespace)"]
    LS --> EXEC["run(*actions)\nPhysicallySimulatedPlanExecutor\n.attempt() -> PlanOutcome"]
    EXEC --> RPT["LiveSession.report(label, outcome)\nlogs aligned StepReport ('ok' / failure class)"]
    RPT -.->|"Undo / Checkpoint / Replay"| TIME["revert_last_cell()\ntake_snapshot() / restore_snapshot()\nreplay(first_cell, namespace)"]
```

- **Cell Parsing (`live_session/cells.py`)**: `CellScript.from_file` splits scripts on `# %% cell <title>` markers (`CellMarker`) into ordered immutable `Cell(title, source)` objects.
- **Stateful Time-Travel Execution (`live_session/session.py`)**: `LiveSession` binds a stepped `MujocoSim`, snapshots simulation state immediately before every `perform()` call inside a `PerformedCell`, records `StepReport` lines (`"ok"` on `PlanOutcome.succeeded` or `type(outcome.failure).__name__`), and exposes `take_snapshot`, `restore_snapshot` (raising `UnknownSnapshotError`), `revert_last_cell`, and `replay` (raising `NoPerformedCellError`).
- **RoboCasa Starter Session (`.claude/skills/cram-live-session/templates/robocasa_session.py`)**: Reuses `experiments.robocasa_kitchen_demo.load_kitchen` and `_spawn_robot_and_prepare_pick_up` to initialize a PR2 facing a RoboCasa counter with an apple, starts stepped headless MuJoCo (`MujocoSim`), defines a `run(*actions) -> PlanOutcome` helper over `PhysicallySimulatedPlanExecutor`, and saves an initial `"composed"` snapshot.

### 2.3 End-to-End Robot Manipulation & Multi-Scene Demos

| Demo Suite | Robot Platform(s) | Environments & Backends | Core Capabilities Exercised |
| --- | --- | --- | --- |
| **`robocasa_kitchen_demo.py`** | **PR2** (`OmniDrive`) | RoboCasa MuJoCo kitchens (`LayoutType`/`StyleType`), optional RViz TF/Marker daemon (`_start_rviz_publisher`), kinematic `KinematicallySimulatedPlanExecutor` | `RoboCasaDatasetLoader`, `KitchenSceneSummary` semantic inventory, automatic largest-`CounterTop` surface geometry computation, apple spawning, park-torso-pickup `Statechart`; reused directly by `robocasa_session.py` |
| **`sage_10k/`** (`demos.py`, `sage10k_actions.py`, `sage10k_demo.py`, `create_sage10k_scene_in_database.py`) | **HSRB** | 9 `Sage10kActionableScenes` environments (`GYM`, `TV_STUDIO`, `CRAFTSMAN_LOBBY`, `TROPICAL_WAREHOUSE`, `VAPORWAVE`, `ECLECTIC_RESIDENCE`, `SOUTHWESTERN_STORE`, `BRUTALIST_STORE`, `AMERICAN_BUFFET_RESTAURANT`) + SQLAlchemy DB cache | `Sage10kOpenDoor` (`PlanarGraphOfBoundingBoxes` connected component + underspecified `MoveToReach` `StatementNode` + `OpenAction.from_handle`), EQL queries over `NaturalLanguageWithTypeDescription`, `RoomWithWallsAndDoors`, `DoorWithType`, and `SupportedBy`, `ProbabilisticBackend` grounding, `MoveAndPickUpAction` / `MoveAndPlaceAction`, ORMatic `World` DB seeding (~5x faster reload) |
| **`tool_based_actions/simple_demo/`** (`demo_cutting.py`, `demo_mixing.py`, `demo_pouring.py`, `demo_wiping.py`, `demo_world.py`, + 4 `test_demo_*.py`) | **PR2** | IAI Apartment kitchen counter (`coraplex.testing.setup_world`), kinematic simulation + optional ROS 2 RViz markers | Tool mounting (`attach_tool`, `attach_sponge`) with fixed mount transforms (`CUT_MOUNT`, `MIX_MOUNT`, `POUR_MOUNT`, `WIPE_MOUNT`), `CuttingAction` (`CuttingTechnique.SLICE`), `MixingAction`, `PouringAction`, `WipingAction` |
| **`daisy_gripper_demo/`** (`demo.py`, `test_demo.py`) | **DAiSy** (dual-arm) | Empty `WorldSpecification`; `--execution {simulated, standalone, real}` | `RobotDemonstration` subclass cycling left, right, and parallel dual grippers through preset (`OPEN`/`CLOSE`) and flex (`FLEXOPEN`/`FLEXCLOSE`) states across `KinematicallySimulatedPlanExecutor`, `RealRobotPlanExecutor`, and `RealDAiSyPlanExecutor` (Griplink action servers) |
| **`real_stretch_apartment_demo/`** (`demo.py`, `test_demo.py`) | **Hello Robot Stretch** | `ApartmentEnvironment` (`shelf_layer2` <-> `bedside_table.dae`); kinematic simulation or real robot + RoboKudo | `RobotDemonstration` with `PlanRewriting([DetectBeforeGrasp()])`, 6DoF `CheezeIt` box connection updated by `DetectAction` (`DetectionTechnique.TYPES`), `LookAtAction`, `StatementNode(a(NavigateAction))`, `PickUpAction`, `PlaceAction` (5 repetitions in live mode) |

> **Cross-reference for other robot platforms**: Standalone demonstrations for **Garmi** (`coraplex_garmi_clean_up_demo`), **Tracy** (`coraplex_tracy_montessori_demo` across MuJoCo/RViz/real), **Unitree G1** (`coraplex_unitree_g1_warehouse_demo`), **HSRB in MuJoCo** (`coraplex_hsr_mujoco_demo`), and **PR2 bullet-world / failure handling** live inside [`coraplex`](../coraplex/README.md) under `coraplex/demos/`.

### 2.4 Control-Loop Latency Profiling & Free-Space GCS Benchmarks

- **Giskard Control-Loop Benchmark (`control_loop_experiments/`)**:
  - `scenarios.py` defines `BenchmarkRobot` (PR2 with `RealTimeStandAloneRobotInterfaceConfig`), `IsolatedBenchmarkSession`, `ScenarioRunner`, `PlotterMode` (`OFF`, `PER_TICK`, `END_ONLY`), and six progressively harder `BENCHMARK_SCENARIOS`: `CartesianGoalScenario`, `CollisionAvoidanceScenario`, `ApartmentDrivingScenario`, `KitchenPointingScenario`, `LongSequenceScenario`, and `DeeplyNestedCascadeScenario`.
  - `control_loop_profiler.py` implements `ControlLoopProfiler`, a non-invasive, thread-local call-tree profiler using `contextlib.ExitStack` to temporarily instrument 15 core methods across `ControlLoop`, `WorldStateInputs`, `StatechartExecutor`, `CollisionManager`, `Statechart`, `CompiledTick`, `QPController`, `World`, `ForwardKinematicsManager`, and `ActionFeedbackPublisher` (plus `compile()`), recording inclusive and exclusive phase timings into `CallTreeProfile`.
  - `benchmark.py` (`python -m experiments.control_loop_experiments.benchmark`) runs every `(scenario, plotter_mode, repetition)` in a fresh subprocess (`BenchmarkMultiRun._measure_in_subprocess`) to prevent symbol-graph/ROS/world cross-talk, supports optional `--profile-to` `cProfile` capture, and renders `ControlLoopBenchmarkResult` and hierarchical `PhaseBreakdownResult` Typst tables.
- **Graph of Convex Sets & Free-Space Volume Estimation (`graph_of_convex_sets_experiments.py`, `free_space_volume_estimation.py`)**:
  - Benchmarks `VolumetricGraphOfBoundingBoxes` (exact disjoint axis-aligned box subtraction + R-tree connectivity) against `GraphOfConvexPolygons` (Drake IRIS convex regions) across ROS URDF environments (`BenchmarkedUrdfEnvironment`), PartNet-Mobility articulated meshes, and optional Hugging Face `nvidia/SAGE-10k` scenes.
  - `MonteCarloFreeSpaceSampler` + `ObstacleContainmentChecker` use watertight obstacle meshes directly or VHACD convex decompositions (`VHACDMeshDecomposer`) for non-watertight assets, evaluating identical deterministic 3D sample batches to produce Wilson-score `VolumeBound` intervals for both true free volume and IRIS region union coverage.

### 2.5 Circuit Learning & Probabilistic Model Benchmarks

- **Multi-Backend Circuit Learning Suite (`circuit_learning/`)**:
  - **14 Benchmark Datasets (`datasets.py`)**: 4 binary (`NLTCS`, `MSNBC`, `PLANTS`, `AD`), 5 continuous MAF (`POWER`, `GAS` with `LegacyPandasUnpickler`, `HEPMASS`, `MINIBOONE`, `BSDS300`), and 5 mixed OpenML (`DIAMONDS`, `ALLSTATE_CLAIMS_SEVERITY`, `NYC_GREEN_TAXI`, `KDD_CUP_99`, `ZURICH_TRANSPORT_DELAYS`), atomically downloaded and pickle-cached via `PreparedDatasets`.
  - **7 Learning Methods (`methods.py`)**: RAT-SPN trained with Adam, full-batch/host EM, and online EM; `JointProbabilityTreeBaseline`; two-phase EM `HiddenChowLiuTreeByExpectationMaximization`; masked-autoencoder `LatentVariableDistillationByExpectationMaximization`; and validation-grid `LearnSumProductNetworkByValidation` (hyperparameter grid built via `EntityQueryLanguageGenerativeBackend`).
  - **Computation Settings (`settings.py`)**: Cartesian `ComputationSetting` grid over `ArrayLibrary` (`NUMPY`, `TORCH`, `JAX`), device, `FloatingPointType`, and `EdgeRepresentation` (`SPARSE`, `DENSE`, `BLOCK`) with circuit folding and `placed()` transfer.
  - **Measurements, Persistence & Process Runner (`measurements.py`, `evaluation.py`, `database.py`, `records.py`, `rows.py`, `runner.py`)**: `BenchmarkRunner` partitions host CPU cores and GPUs via `krrood_compute_resources.machine.MachineDivision`, isolates every `TRAINING` and `QUERIES` run in its own subprocess with wall-clock timeouts and `psutil` RSS limits, caches XLA-padded `ChunkedLogLikelihoodEvaluation` chunks, writes ORMatic rows (`TrainingResult`, `ExactQueriesResult`, `LikelihoodSpeedResult`, `SamplingSpeedResult`, `ConditioningSpeedResult`, `TruncationSpeedResult`) and `RunRecord` checkpoints to a shared SQLite `BenchmarkDatabase` so interrupted runs resume seamlessly, and serializes trained circuits via `TrainedCircuitFiles`.
- **Probabilistic Model & Circuit Speed Comparisons (`probabilistic_model_experiments/`, `probabilistic_circuit_experiments/`)**:
  - `layered_circuit_speed.py`: Reusable `TimedCall` (**27 call sites**), `raise_if_answers_disagree` (**9 call sites**), and `staircase_of_boxes` harness comparing `RustworkxProbabilisticCircuit` vs. NumPy `LayeredProbabilisticCircuit` on a 4-variable correlated-normal `JointProbabilityTree` (query speeds, 5–100 box staircase truncation scaling, and incremental conditioning).
  - `gaussian_mixture_speed.py`: Extends the rustworkx vs. layered comparison to 4-variable correlated Gaussian mixtures with 5, 20, and 80 components.
  - `expectation_maximization_speed.py`: Compares KRROOD's rustworkx `ExpectationMaximizationLearning` against `sklearn.mixture.GaussianMixture` from matched `StartingParameters` on Iris, Wine, and Breast Cancer.
  - `probabilistic_circuit_experiments/gaussian_mixture_benchmark.py`: Compares `GaussianMixtureModel`, `StepMixModel`, and `JointProbabilityTree` across 5 standardized float32 scikit-learn datasets (`IRIS`, `WINE`, `BREAST_CANCER`, `DIABETES`, `CALIFORNIA_HOUSING`).

### 2.6 EQL, ORMatic, Confidence-Aware OOD, Causal & Generative Shelf Suites

- **Behaviour Querying (`querying.py`)**: Replays a PR2 apartment manipulation plan (`build_executor`, `build_plan`: park arms, lift torso, recover via `TryInOrder` from an injected `PlanFailure`, transport milk/bowl/spoon), persists the executed `StatechartNode` tree to SQLite via `coraplex.orm.ormatic_interface`, and compares in-memory EQL against ORMatic `eql_to_sql` across 12 natural-language `BehaviourQuery` questions.
- **EQL Monitoring Overhead Profiling (`eql_experiments/monitoring_profile.py`)**: Benchmarks Layer 1 (`@monitored` / `MonitoredRegistry.disabled`) and Layer 2 (`EvaluationTracker`, `SatisfiedConditionTracker`, `InferenceRecorder`) across 4 workloads (`filter`, `multi_source`, `aggregation`, `inference`) in `BOTH_OFF`, `MONITORING_OFF`, and `FULL` modes, line-profiles hot hooks via `LineProfiler`, and emits Markdown, CSV, and Typst reports.
- **ORMatic Evaluation (`ormatic_experiments/`)**:
  - `maintainability.py`: Compares hand-maintained `orm/model.py` files in `coraplex` and `semantic_digital_twin` against generated `coraplex/src/coraplex/orm/ormatic_interface.py` via non-blank LOC ratio, Radon Maintainability Index, AST-counted `DataAccessObject` classes, and `AlternativeMapping` counts.
  - `reliability.py`: Executes underspecified HSRB navigation plans in `iai_apartment` (`ProbabilisticBackend`), timing `to_dao()`, SQLite commit, `selectin_loading`, and `from_dao()` reconstruction, exporting Typst tables and grouped Plotly violins.
  - `scalability.py`: Subsamples `coraplex.orm.ormatic_interface` classes across drop probabilities `0.9 -> 0.0`, timing `ClassDiagram`, `ORMatic.make_all_tables()`, and `to_sqlalchemy_file()`.
- **Confidence-Aware EQL (`confidence_aware_eql/`)**: Generates synthetic SDT objects with Gaussian masses via `ProbabilisticBackend` (`data_generation.py`), fits per-class `RelationalProbabilisticCircuit` models calibrated at the 1st-percentile log-likelihood threshold (`confidence_model.py`), bridges SDT objects to feature DataFrames (`feature_pipeline.py`), and aborts rule conclusions on OOD bindings via `ConfidenceGuardObserver` (`EvaluationObserver.on_conclusions_processed`, raising `UnfamiliarInstanceError`).
- **Relational Causal Reasoning (`causal_reasoning/`)**: Models the CTU Mutagenesis benchmark (`domain.py`, `dataset.py` with live MariaDB loader + CI-safe synthetic generator), defines generic `CauseRegion` / `DoQueryAnswer` containers (`do_query.py`), and runs stratified `RelationalCausalCircuit` backdoor adjustment (`mutagenesis/causal_query.py`, `mutagenesis/do_query.py` with a structured `question_catalogue`).
- **Generative Shelf Preprocessing & Spawning (`shelf_generation_experiments/`)**:
  - `preprocessing/preprocess_sage10k.py` shards Sage10k rooms across a `ProcessPoolExecutor`, classifies raw `object_type` strings (`classification.py`), centers PLY footprints via memoized `trimesh` bounds (`mesh_measurement.py`), clusters vertical layers with 1D `DBSCAN`, and writes ORM records in bounded-RAM 500-row batches (`record_writer.py`).
  - `shelf_schema.py`, `shelf_schema_aggregations.py`, and `utils.py` define `RelationalCircuitExperimentShelf` / `ShelfLayer` / `Object2D`, KRROOD `AggregationStatistic` fields (`layer_count`, `total_count`), and `MeshTypeMatcher` for spawning hollow `Cabinet` + real Sage10k PLY scenes into a `World` with 5 mm slab overlap so `is_supported_by` triggers cleanly.

### 2.7 Random Events & Cross-Benchmark Task Condition Survey (`random_events_experiments/`)

- **Product-Algebra Studies**: `complement_worst_case_experiment.py` (exponential `2**n` blow-up on disjoint private variable pairs vs. linear shared-dimension control), `curved_region_approximation.py` (`EuclideanDisc` / `EuclideanBall` slab covering IoU), `polytope_approximation_benchmark.py` (2D/3D `ConvexHull` inner vs. outer box approximations), and `scalability_experiment.py` (all 6 `ProductAlgebraOperation`s across variable count, symbolic domain size, and simple-set count sweeps with normalized Plotly summary).
- **RoboCasa 5-Track Constraint Export (`robocasa_set_export.py`)**: Exports RoboCasa task constraints as SDT `Region`s (`PlacementRegionAttacher`), oriented vs. axis-aligned IoU fidelity (`PlacementRegionFidelityMeasurer`), gripper exclusion zones (`ForbiddenZoneAttacher`), physical door intervals (`ScalarStateExporter`), and flattened discrete fixture states (`SymbolicStateExporter`).
- **Static AST Task Condition Survey (`task_condition_survey/`)**: Parses benchmark source files without importing simulator dependencies (`condition_extraction.py`, `task_conditions.py`) across **RoboCasa** (`robocasa_condition_survey.py`), **ManiSkill** (`mani_skill_condition_survey.py`), and **RLBench** (`rlbench_condition_survey.py`), translates propositional conditions to `Event` DNF (`condition_event_translation.py`), and aggregates discrete/continuous/hybrid frequencies, first-order quantification counts, DNF sizes, and analytic IoU bounds (`set_kind_survey.py`).

---

## 3. What Is Currently Used

### Usage Status Distribution (`wg07_experiments` Manifest)

Across **826 callables** in `wg07_experiments`, **96.7% (799/826)** are statically active:

| Usage Status | Count | Meaning in `experiments` |
| --- | ---: | --- |
| `ACTIVE_INTRA_PACKAGE` | 605 | Benchmark kernels, dataset loaders, AST extractors, EQL query properties, reporting/plotting helpers, and demo sub-builders invoked inside `experiments`. |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 138 | Concrete overrides of `Sage10kAbstractDemoHSRB` (`plan`, `robot_starting_pose`, `main_entrance`), `BenchmarkMethod` (`learn`, `settings`, `supports`), `DatasetSource`, `RobotDemonstration`, `BenchmarkScenario`, `MutagenesisQuestion`, `EvaluationObserver`, and `DataclassException` hooks. |
| `ACTIVE_ENTRY_POINT` | 34 | Runnable CLI benchmark scripts, robot demonstrations, ETL runners, and smoke-test wrappers (full catalog below). |
| `ACTIVE_FRAMEWORK_HOOK` | 17 | Dataclass `__post_init__` hooks, context managers (`ControlLoopProfiler`, `IsolatedBenchmarkSession`), and `__str__`/`__repr__`/`__init__` formatting hooks on active classes. |
| `ACTIVE_CROSS_PACKAGE` | 5 | Public APIs directly imported and called by `.claude/skills/cram-live-session/` (detailed below). |
| `TEST_ONLY` | 21 | Validated research pipelines (causal reasoning, confidence-aware EQL, shelf schema), kernel-interactive `LiveSession` methods, and `network_limits` check (audited below). |
| `UNREFERENCED` | 6 | 2 static-analysis false positives (dynamic `pickle` hook + polymorphic base method) and 4 unused schema/dataset helpers (audited below). |

### Active Cross-Package APIs (`ACTIVE_CROSS_PACKAGE` — 5 Callables)

Because `experiments` sits at Layer 6, no library package imports it; its **5 cross-package callers** all come from the monorepo's interactive live-session tooling under `.claude/skills/cram-live-session/`:

| Callable | Module | Caller | Role |
| --- | --- | --- | --- |
| `load_kitchen` | `robocasa_kitchen_demo.py` | `.claude/skills/cram-live-session/templates/robocasa_session.py:34` | Loads `LayoutType.LAYOUT001` / `StyleType.STYLE001` RoboCasa kitchen into a `World`. |
| `_spawn_robot_and_prepare_pick_up` | `robocasa_kitchen_demo.py` | `.claude/skills/cram-live-session/templates/robocasa_session.py:35` | Spawns a PR2 facing the largest counter with a RoboCasa apple placed on it. |
| `LiveSession.take_snapshot` | `live_session/session.py` | `.claude/skills/cram-live-session/templates/robocasa_session.py:68` | Saves the initial `"composed"` MuJoCo checkpoint before interactive cells begin. |
| `LiveSession.report` | `live_session/session.py` | `.claude/skills/cram-live-session/templates/robocasa_session.py:69` | Logs `"session started"` and each subsequent cell's aligned `StepReport`. |
| `CellScript.from_file` | `live_session/cells.py` | `.claude/skills/cram-live-session/scripts/perform_cells.py:205` | Parses `# %% cell ...` scripts into ordered `Cell` blocks dispatched to the live IPython kernel. |

*(Note: `perform_cells.py:173` also dynamically dispatches `LiveSession.perform(cell=_Cell(...), namespace=globals())` as generated Python code executed inside the remote Jupyter kernel.)*

### Complete Executable Entry-Point Catalog (`ACTIVE_ENTRY_POINT` — 34 Entry Points)

#### Robot Demonstrations & Demo Smoke Tests (16 Entry Points)

| Entry Point | Module | Invocation / Purpose |
| --- | --- | --- |
| `robocasa_kitchen_demo.main` | `robocasa_kitchen_demo.py` | `python -m experiments.robocasa_kitchen_demo [--layout ...] [--style ...] [--robot] [--visualize]` |
| `sage10k_demo.run_demo` | `sage_10k/sage10k_demo.py` | `python -m experiments.sage_10k.sage10k_demo` — iterates all 9 `Sage10kAbstractDemoHSRB` subclasses with RViz markers |
| `create_sage10k_scene_in_database.main` | `sage_10k/create_sage10k_scene_in_database.py` | `python -m experiments.sage_10k.create_sage10k_scene_in_database` — resets `SAGE10k_DATABASE_URI` and persists `Sage10kSouthwesternStoreDemo` |
| `daisy_gripper_demo.demo.run_from_command_line` | `daisy_gripper_demo/demo.py` | `python -m experiments.daisy_gripper_demo.demo --execution {simulated,standalone,real}` |
| `daisy_gripper_demo.test_demo.main` | `daisy_gripper_demo/test_demo.py` | Smoke-test CLI verifying simulated DAiSy demo (skips cleanly if description missing) |
| `real_stretch_apartment_demo.demo.main` | `real_stretch_apartment_demo/demo.py` | `python -m experiments.real_stretch_apartment_demo.demo` (simulated default or real Stretch + RoboKudo) |
| `real_stretch_apartment_demo.test_demo.main` | `real_stretch_apartment_demo/test_demo.py` | Smoke-test CLI running simulated Stretch apartment demo |
| `demo_cutting.main` / `test_demo_cutting.main` | `tool_based_actions/simple_demo/` | PR2 bread-slicing demo (`CuttingAction`) and its standalone smoke-test runner |
| `demo_mixing.main` / `test_demo_mixing.main` | `tool_based_actions/simple_demo/` | PR2 bowl-whisking demo (`MixingAction`) and its standalone smoke-test runner |
| `demo_pouring.main` / `test_demo_pouring.main` | `tool_based_actions/simple_demo/` | PR2 cup-to-bowl pouring demo (`PouringAction`) and its standalone smoke-test runner |
| `demo_wiping.main` / `test_demo_wiping.main` | `tool_based_actions/simple_demo/` | PR2 counter-wiping demo (`WipingAction`) and its standalone smoke-test runner |
| `preprocess_sage10k.main` | `shelf_generation_experiments/preprocessing/preprocess_sage10k.py` | Parallel multi-process Sage10k raw-DB + PLY ETL into fitting-ready shelf ORM database |

#### Scientific Benchmarks & Profiling Suites (18 Entry Points)

| Category | Entry Point (`main`) | Module | What It Measures |
| --- | --- | --- | --- |
| **Control & GCS** | `control_loop_experiments.benchmark.main` | `control_loop_experiments/benchmark.py` | Subprocess-isolated GiskardPy control-loop cycle & compile latency + 15-method call tree |
| **Control & GCS** | `graph_of_convex_sets_experiments.main` | `graph_of_convex_sets_experiments.py` | `VolumetricGraphOfBoundingBoxes` vs. Drake IRIS runtime & VHACD Monte Carlo volume coverage |
| **EQL & ORMatic** | `querying.main` | `querying.py` | In-memory EQL vs. SQLite `eql_to_sql` across 12 behaviour queries over a PR2 plan trace |
| **EQL & ORMatic** | `eql_experiments.monitoring_profile.main` | `eql_experiments/monitoring_profile.py` | EQL Layer-1 (`@monitored`) & Layer-2 observer overhead + `LineProfiler` report |
| **EQL & ORMatic** | `ormatic_experiments.maintainability.main` | `ormatic_experiments/maintainability.py` | Hand-written `orm/model.py` vs. generated `ormatic_interface.py` LOC & Radon MI |
| **EQL & ORMatic** | `ormatic_experiments.reliability.main` | `ormatic_experiments/reliability.py` | HSRB `iai_apartment` plan execution & ORMatic SQLite round-trip reliability + Plotly violins |
| **EQL & ORMatic** | `ormatic_experiments.scalability.main` | `ormatic_experiments/scalability.py` | ORMatic `ClassDiagram`, `make_all_tables()`, and codegen time vs. schema class count |
| **Circuits & Prob** | `circuit_learning.runner.main` | `circuit_learning/runner.py` | Full 14-dataset x 7-method x multi-backend resumable circuit learning & query benchmark |
| **Circuits & Prob** | `gaussian_mixture_benchmark.main` | `probabilistic_circuit_experiments/gaussian_mixture_benchmark.py` | `GaussianMixtureModel` vs. `StepMixModel` vs. `JointProbabilityTree` on 5 sklearn datasets |
| **Circuits & Prob** | `expectation_maximization_speed.main` | `probabilistic_model_experiments/expectation_maximization_speed.py` | KRROOD rustworkx EM vs. scikit-learn diagonal `GaussianMixture` |
| **Circuits & Prob** | `gaussian_mixture_speed.main` | `probabilistic_model_experiments/gaussian_mixture_speed.py` | Rustworkx vs. layered NumPy circuit speed & agreement on 5/20/80-component GMMs |
| **Circuits & Prob** | `layered_circuit_speed.main` | `probabilistic_model_experiments/layered_circuit_speed.py` | Rustworkx vs. layered NumPy JPT speed, staircase truncation scaling & conditioning |
| **Random Events** | `complement_worst_case_experiment.main` | `random_events_experiments/complement_worst_case_experiment.py` | Disjoint-clause exponential (`2**n`) vs. shared-dimension linear `Event.complement` |
| **Random Events** | `curved_region_approximation.main` | `random_events_experiments/curved_region_approximation.py` | Axis-aligned slab covering IoU on 2D discs and 3D balls |
| **Random Events** | `polytope_approximation_benchmark.main` | `random_events_experiments/polytope_approximation_benchmark.py` | Inner & outer box approximation accuracy/speed vs. `scipy.spatial.ConvexHull` |
| **Random Events** | `robocasa_set_export.main` | `random_events_experiments/robocasa_set_export.py` | 5-track RoboCasa constraint export (regions, IoU fidelity, forbidden zones, scalar & symbolic state) |
| **Random Events** | `scalability_experiment.main` | `random_events_experiments/scalability_experiment.py` | All 6 `Event` operations across variable, domain, and simple-set scaling sweeps |
| **Random Events** | `set_kind_survey.main` | `random_events_experiments/task_condition_survey/set_kind_survey.py` | Static AST success-condition survey & DNF/IoU metrics across RoboCasa, ManiSkill, and RLBench |

### How `experiments` Exercises the Full CRAM Stack

Direct AST import counts across the 77 substantive modules of `experiments/src/experiments/`:

| Workspace Package | Direct Importing Files | Primary Capabilities Exercised |
| --- | ---: | --- |
| `krrood` | 49 | EQL (`a`/`an`/`entity`/`variable`/`@symbolic_function`/`EvaluationObserver`), ORMatic (`to_dao`, `eql_to_sql`, `ORMatic`), `ProbabilisticBackend`, `LayeredProbabilisticCircuit` / `RustworkxProbabilisticCircuit` / `RelationalCausalCircuit`, `random_events` (`Event`, `Polytope`, `SimpleEvent`), `DataclassException` |
| `semantic_digital_twin` | 28 | `World`, `PR2`/`HSRB`/`DAiSy`/`Stretch`, `RoboCasaDatasetLoader`, `Sage10kDatasetLoader`, `ApartmentEnvironment`, `URDFParser`, `MujocoSim` + `MujocoSimulationSnapshot`, `PlanarGraphOfBoundingBoxes` / `VolumetricGraphOfBoundingBoxes` / `GraphOfConvexPolygons`, `VizMarkerPublisher` & `TFPublisher` |
| `krrood_spatial_math` | 19 | `Pose`, `Pose2D`, `Point2`, `Point3`, `Vector3`, `HomogeneousTransformationMatrix`, `RotationMatrix` |
| `cramph` | 15 | `Statechart`, `Sequence`, `Parallel`, `TryInOrder`, `StatementNode`, `StatechartContext`, `ContextExtension`, `Print`, `CountSimulationTimeSeconds`, `CompiledTick` |
| `coraplex` | 14 | `KinematicallySimulatedPlanExecutor`, `PhysicallySimulatedPlanExecutor`, `RealRobotPlanExecutor`, `RealDAiSyPlanExecutor`, `RobotDemonstration`, `PlanRewriting` (`DetectBeforeGrasp`), core/composite/tool actions, `coraplex.orm.ormatic_interface` |
| `krrood_compute_resources` | 4 | `MachineDivision`, `MachineShare`, `HostMemory`, device/core confinement in `circuit_learning` |
| `giskardpy` | 2 | Direct instrumentation and real-time standalone driving of `ControlLoop`, `QPController`, `CollisionManager`, `StatechartExecutor`, `ActionFeedbackPublisher` in `control_loop_experiments` |

### Test-Only & Unreferenced Callable Audit

Only **27 of 826 callables (3.3%)** lack direct static production call sites; almost all belong to validated pytest-driven research harnesses or interactive kernel commands:

- **`TEST_ONLY` (21 callables — all exercised by `test/experiments_test/`)**:
  - *Mutagenesis causal reasoning (`causal_reasoning/`, 9 callables)*: `DoQueryAnswer.largest_shift_from_adjusting`, `BranchingAtomCountCausalQuery.run`, `classify_by_branching_atom_count_and_indicator_1`, `ConfusionMatrix.accuracy`, `fetch_mutagenesis_molecules`, `is_mutagenesis_dataset_reachable`, `synthetic_mutagenesis_molecules`, `MutagenesisDoQuery.run`, and `question_catalogue`. This entire experiment suite is executed as pytest verification suites (`test_causal_query.py`, `test_do_query.py`, `test_mutagenesis_pipeline.py`) rather than via a standalone CLI `main()`.
  - *Confidence-aware OOD EQL (`confidence_aware_eql/`, 5 callables)*: `evaluate_with_confidence_guard`, `ConfidenceModel.fit_from_instances`, `ConfidenceModel.is_familiar`, `generate_familiar_objects`, and `extract_feature_dataframe`. Likewise driven end-to-end by `test/experiments_test/confidence_aware_eql/`.
  - *Interactive `LiveSession` time-travel controls (`live_session/session.py`, 3 callables)*: `LiveSession.replay`, `LiveSession.restore_snapshot`, and `LiveSession.revert_last_cell`. Designed to be typed or pasted interactively inside the persistent IPython kernel (documented in `.claude/skills/cram-live-session/SKILL.md`), so static repository imports only hit them in `test_session.py`.
  - *Generative shelf schema & aggregations (`shelf_generation_experiments/`, 3 callables)*: `RelationalCircuitExperimentShelf.parent`, `RelationalCircuitExperimentShelfAggregations.layer_count`, and `RelationalCircuitExperimentShelfLayerAggregations.total_count`. Exercised by `test_circuit_shelves_experiments/` and discovered dynamically by `RelationalProbabilisticCircuit`.
  - *Network pre-flight check (`network_limits.py`, 1 callable)*: `LargeMessageReceiver.check_messages_can_arrive` (validated by `test_network_limits.py`, intended as a pre-flight check before live ROS 2 world fetches).
- **`UNREFERENCED` (6 callables)**:
  - *Static-analysis false positives (2)*: `LegacyPandasUnpickler.find_class` (`circuit_learning/datasets.py`, dispatched dynamically by stdlib `pickle.Unpickler.load()` inside `GasSource.splits()`) and `BenchmarkMethod.supports` (`circuit_learning/methods.py:334`, invoked polymorphically at `circuit_learning/runner.py:345` via `method.supports(dataset=dataset)`).
  - *Genuine unused helpers (4)*: `BenchmarkDataset.is_symbolic` (`circuit_learning/datasets.py:109`) and three shelf-schema convenience helpers in `shelf_generation_experiments/shelf_schema.py` (`RelationalCircuitExperimentObject2D.local_bounding_box`, `RelationalCircuitExperimentShelf.corpus`, `RelationalCircuitExperimentShelf.layer_named`).

---

## 4. Key Classes & Abstractions

| Subsystem | Class / Symbol | Module | Role |
| --- | --- | --- | --- |
| **Shared Reporting** | `MeanAndStandardDeviation`, `Unit`, `VolumeBound`, `PercentageBound` | `experiment_definitions.py` | Unit-aware statistics and confidence-interval measurements shared across benchmark suites. |
| **Shared Reporting** | `ExperimentResult`, `ExperimentsTable`, `TypstRenderer` | `experiment_definitions.py` | Dataclass-introspected tabular result containers, JSON manifest export, and Typst `#table`/`#figure` generation. |
| **Network Validation** | `MachineSettings`, `LargeMessageReceiver`, `LargeMessagesCannotArrive` | `network_limits.py` | Linux `/proc` & `/sys` UDP fragment/buffer checker using EQL to prevent ROS 2 world-fetch hangs. |
| **Live Sessions** | `Cell`, `CellScript`, `LiveSession`, `PerformedCell`, `StepReport` | `live_session/cells.py`, `live_session/session.py` | Cell-script parser and snapshot-backed interactive MuJoCo session supporting undo, named checkpoints, and replay. |
| **RoboCasa Demo** | `KitchenSceneSummary`, `CounterSurface`, `load_kitchen`, `_spawn_robot_and_prepare_pick_up` | `robocasa_kitchen_demo.py` | RoboCasa kitchen loader, semantic summary printer, and PR2 apple-pickup setup shared with `cram-live-session`. |
| **Sage10k Demos** | `Sage10kAbstractDemoHSRB`, `Sage10kOpenDoor`, `run_demo` | `sage_10k/demos.py`, `sage_10k/sage10k_actions.py`, `sage_10k/sage10k_demo.py` | 9-scene HSRB mobile-manipulation benchmark combining GCS-constrained `MoveToReach`, `OpenAction`, and EQL target queries. |
| **Real Robot Demos** | `DAiSyGripperDemonstration`, `ExecutionChoice`, `StretchApartmentDemonstration` | `daisy_gripper_demo/demo.py`, `real_stretch_apartment_demo/demo.py` | Multi-backend `RobotDemonstration` workflows targeting kinematic simulation, standalone Giskard, Griplink DAiSy, and RoboKudo-equipped Stretch. |
| **Control Loop** | `ControlLoopProfiler`, `CallTreeProfile`, `BenchmarkRobot`, `BenchmarkMultiRun` | `control_loop_experiments/` | 15-method non-invasive `ExitStack` call-tree profiler and subprocess-isolated PR2 GiskardPy cycle benchmark. |
| **GCS & Volume** | `GraphOfConvexSetsFreespaceBenchmark`, `MonteCarloFreeSpaceSampler`, `VHACDMeshDecomposer` | `graph_of_convex_sets_experiments.py`, `free_space_volume_estimation.py` | Volumetric box GCS vs. Drake IRIS benchmark with watertight/VHACD Monte Carlo Wilson-interval volume bounds. |
| **Circuit Learning** | `BenchmarkRunner`, `BenchmarkDatabase`, `BenchmarkDataset`, `BenchmarkMethod`, `ComputationSetting`, `TrainingMeasurement`, `QueryMeasurement` | `circuit_learning/` | Resumable, `MachineDivision`-confined multi-process benchmark across 14 datasets, 7 learners, and JAX/PyTorch/NumPy settings. |
| **Probabilistic Speed** | `TimedCall`, `GaussianMixtureBenchmark`, `ExpectationMaximizationSpeedComparison`, `raise_if_answers_disagree` | `probabilistic_model_experiments/` | Reusable timing and numerical-agreement verification suite comparing rustworkx, layered NumPy, and scikit-learn models. |
| **Random Events** | `RandomEventFactory`, `PolytopeApproximationBenchmarkSweep`, `PlacementRegionAttacher`, `ConditionExtractor`, `SetKindSurvey` | `random_events_experiments/` | Product-algebra benchmarks, 5-track RoboCasa constraint export, and static AST task-condition survey across RoboCasa/ManiSkill/RLBench. |
| **EQL & ORMatic** | `BehaviourQuery`, `MaintainabilityResult`, `ConfidenceModel`, `ConfidenceGuardObserver` | `querying.py`, `ormatic_experiments/`, `confidence_aware_eql/` | EQL-vs-SQL trace querying, ORMatic maintainability/reliability/scalability evaluation, and OOD-guarded rule evaluation. |
| **Causal & Shelves** | `MutagenesisDoQuery`, `BranchingAtomCountCausalQuery`, `Sage10kPreprocessingRun`, `RelationalCircuitExperimentShelf`, `MeshTypeMatcher` | `causal_reasoning/mutagenesis/`, `shelf_generation_experiments/` | Stratified relational backdoor `do()` queries on Mutagenesis and parallel Sage10k shelf ETL + generative cabinet/PLY spawning. |

---

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **102 Python files** and **826 functions/methods** (799 active, 21 test-only, 6 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `experiments.scripts.generate_orm` *(exports/metadata only)* | [`generate_orm.py`](../../../experiments/scripts/generate_orm.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| `__init__` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `experiments._version` *(exports/metadata only)* | [`_version.py`](../../../experiments/src/experiments/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| `experiments.causal_reasoning` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/causal_reasoning/__init__.py) | 0 | 0 | 0 | 0 | 0 | Experiments validating the relational causal-reasoning pipeline |
| [`experiments.causal_reasoning.do_query`](modules/experiments/causal_reasoning/do_query.md) | [`do_query.py`](../../../experiments/src/experiments/causal_reasoning/do_query.py) | 2 | 2 | 1 | 1 | 0 | Defines domain-agnostic immutable result types (`CauseRegion` and `DoQueryAnswer`) for reporting interventional `do()` query ou... |
| `experiments.causal_reasoning.mutagenesis` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/causal_reasoning/mutagenesis/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.causal_reasoning.mutagenesis.causal_query`](modules/experiments/causal_reasoning/mutagenesis/causal_query.md) | [`causal_query.py`](../../../experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py) | 4 | 7 | 4 | 3 | 0 | Implements a focused causal-reasoning experiment on the CTU Mutagenesis dataset (`BranchingAtomCountCausalQuery`) that fits a `... |
| [`experiments.causal_reasoning.mutagenesis.dataset`](modules/experiments/causal_reasoning/mutagenesis/dataset.md) | [`dataset.py`](../../../experiments/src/experiments/causal_reasoning/mutagenesis/dataset.py) | 1 | 4 | 1 | 3 | 0 | Provides data loaders for the CTU relational-learning Mutagenesis benchmark (`mutagenesis_188`) over MariaDB (`MutagenesisDatab... |
| [`experiments.causal_reasoning.mutagenesis.do_query`](modules/experiments/causal_reasoning/mutagenesis/do_query.md) | [`do_query.py`](../../../experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py) | 8 | 41 | 39 | 2 | 0 | Generalizes Mutagenesis causal experiments into a structured question catalogue (`MutagenesisQuestion` hierarchy: `CountCausesM... |
| [`experiments.causal_reasoning.mutagenesis.domain`](modules/experiments/causal_reasoning/mutagenesis/domain.md) | [`domain.py`](../../../experiments/src/experiments/causal_reasoning/mutagenesis/domain.py) | 6 | 5 | 5 | 0 | 0 | Defines the relational domain model mirroring the CTU Mutagenesis database schema (`MutagenesisElement`, `MutagenesisBondType`,... |
| [`experiments.causal_reasoning.mutagenesis.exceptions`](modules/experiments/causal_reasoning/mutagenesis/exceptions.md) | [`exceptions.py`](../../../experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py) | 1 | 2 | 2 | 0 | 0 | Declares the `MutagenesisDatasetUnavailableError` `DataclassException` raised when the remote CTU MariaDB server (`relational.f... |
| `experiments.circuit_learning` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/circuit_learning/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.circuit_learning.database`](modules/experiments/circuit_learning/database.md) | [`database.py`](../../../experiments/src/experiments/circuit_learning/database.py) | 2 | 6 | 6 | 0 | 0 | Provides SQLite-backed persistence (`BenchmarkDatabase`) and JSON serialization storage (`TrainedCircuitFiles`) shared across w... |
| [`experiments.circuit_learning.datasets`](modules/experiments/circuit_learning/datasets.md) | [`datasets.py`](../../../experiments/src/experiments/circuit_learning/datasets.py) | 20 | 32 | 30 | 0 | 2 | Defines the 14 benchmark datasets spanning binary Density-Estimation-Datasets (`NLTCS`, `MSNBC`, `PLANTS`, `AD`), continuous Ma... |
| [`experiments.circuit_learning.evaluation`](modules/experiments/circuit_learning/evaluation.md) | [`evaluation.py`](../../../experiments/src/experiments/circuit_learning/evaluation.py) | 1 | 3 | 3 | 0 | 0 | Implements bounded-memory chunked log-likelihood evaluation (`ChunkedLogLikelihoodEvaluation`) for `LayeredProbabilisticCircuit... |
| [`experiments.circuit_learning.exceptions`](modules/experiments/circuit_learning/exceptions.md) | [`exceptions.py`](../../../experiments/src/experiments/circuit_learning/exceptions.py) | 1 | 2 | 2 | 0 | 0 | Declares `NoShareForRunError`, a `DataclassException` and `RuntimeError` raised by `BenchmarkRunner.run_pending` when scheduled... |
| [`experiments.circuit_learning.measurements`](modules/experiments/circuit_learning/measurements.md) | [`measurements.py`](../../../experiments/src/experiments/circuit_learning/measurements.py) | 4 | 14 | 14 | 0 | 0 | Implements the core measurement harnesses of the circuit learning benchmark: `TrainingMeasurement` (recording training wall-clo... |
| [`experiments.circuit_learning.methods`](modules/experiments/circuit_learning/methods.md) | [`methods.py`](../../../experiments/src/experiments/circuit_learning/methods.py) | 17 | 38 | 37 | 0 | 1 | Defines all seven circuit learning methods (`LearningMethod` enum and `BenchmarkMethod` subclasses) plus shared training orches... |
| [`experiments.circuit_learning.records`](modules/experiments/circuit_learning/records.md) | [`records.py`](../../../experiments/src/experiments/circuit_learning/records.py) | 4 | 2 | 2 | 0 | 0 | Defines execution metadata types for the circuit learning benchmark: `RunKind` (`TRAINING`, `QUERIES`), `RunStatus` (`FINISHED`... |
| [`experiments.circuit_learning.rows`](modules/experiments/circuit_learning/rows.md) | [`rows.py`](../../../experiments/src/experiments/circuit_learning/rows.py) | 8 | 1 | 1 | 0 | 0 | Defines the ORM-mapped `ExperimentResult` row dataclasses written to the benchmark SQLite database: `BenchmarkConfiguration`, `... |
| [`experiments.circuit_learning.runner`](modules/experiments/circuit_learning/runner.md) | [`runner.py`](../../../experiments/src/experiments/circuit_learning/runner.py) | 6 | 15 | 15 | 0 | 0 | Orchestrates the full multi-process circuit learning benchmark (`BenchmarkRunner`, `RunExecution`, `RunLimits`, `RunInProgress`... |
| [`experiments.circuit_learning.settings`](modules/experiments/circuit_learning/settings.md) | [`settings.py`](../../../experiments/src/experiments/circuit_learning/settings.py) | 4 | 11 | 11 | 0 | 0 | Encapsulates the computational axes (`ArrayLibrary`, `FloatingPointType`, `EdgeRepresentation`) into immutable `ComputationSett... |
| `experiments.confidence_aware_eql` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/confidence_aware_eql/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.confidence_aware_eql.confidence_guard`](modules/experiments/confidence_aware_eql/confidence_guard.md) | [`confidence_guard.py`](../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py) | 2 | 4 | 3 | 1 | 0 | Integrates out-of-distribution (OOD) detection directly into EQL rule evaluation via `ConfidenceGuardObserver` (an `EvaluationO... |
| [`experiments.confidence_aware_eql.confidence_model`](modules/experiments/confidence_aware_eql/confidence_model.md) | [`confidence_model.py`](../../../experiments/src/experiments/confidence_aware_eql/confidence_model.py) | 4 | 13 | 11 | 2 | 0 | Implements per-class familiarity scoring (`ConfidenceModel`, `PerClassConfidenceModel`) backed by `RelationalProbabilisticCircu... |
| [`experiments.confidence_aware_eql.data_generation`](modules/experiments/confidence_aware_eql/data_generation.md) | [`data_generation.py`](../../../experiments/src/experiments/confidence_aware_eql/data_generation.py) | 1 | 2 | 1 | 1 | 0 | Generates synthetic Semantic Digital Twin (`Cup`, `Pot`, etc.) object populations with Gaussian-distributed inertial masses (`M... |
| [`experiments.confidence_aware_eql.feature_pipeline`](modules/experiments/confidence_aware_eql/feature_pipeline.md) | [`feature_pipeline.py`](../../../experiments/src/experiments/confidence_aware_eql/feature_pipeline.py) | 2 | 1 | 0 | 1 | 0 | Bridges Semantic Digital Twin objects to a tabular pandas DataFrame (`extract_feature_dataframe`) containing stable `mass` and ... |
| `experiments.control_loop_experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/control_loop_experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.control_loop_experiments.benchmark`](modules/experiments/control_loop_experiments/benchmark.md) | [`benchmark.py`](../../../experiments/src/experiments/control_loop_experiments/benchmark.py) | 5 | 14 | 14 | 0 | 0 | CLI driver and aggregation layer (`python -m experiments.control_loop_experiments.benchmark`) for measuring Giskard's per-cycle... |
| [`experiments.control_loop_experiments.control_loop_profiler`](modules/experiments/control_loop_experiments/control_loop_profiler.md) | [`control_loop_profiler.py`](../../../experiments/src/experiments/control_loop_experiments/control_loop_profiler.py) | 7 | 27 | 27 | 0 | 0 | Implements a non-invasive, thread-local call-tree profiler (`ControlLoopProfiler`) for Giskard's real-time control loop. Tempor... |
| [`experiments.control_loop_experiments.scenarios`](modules/experiments/control_loop_experiments/scenarios.md) | [`scenarios.py`](../../../experiments/src/experiments/control_loop_experiments/scenarios.py) | 13 | 37 | 37 | 0 | 0 | Defines the PR2 test harness (`BenchmarkRobot`, `RealTimeStandAloneRobotInterfaceConfig`, `IsolatedBenchmarkSession`, `Scenario... |
| `experiments.daisy_gripper_demo` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/daisy_gripper_demo/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.daisy_gripper_demo.demo`](modules/experiments/daisy_gripper_demo/demo.md) | [`demo.py`](../../../experiments/src/experiments/daisy_gripper_demo/demo.py) | 2 | 10 | 10 | 0 | 0 | End-to-end gripper actuation demonstration (`DAiSyGripperDemonstration`, `ExecutionChoice`, `main`, `run_from_command_line`) fo... |
| [`experiments.daisy_gripper_demo.test_demo`](modules/experiments/daisy_gripper_demo/test_demo.md) | [`test_demo.py`](../../../experiments/src/experiments/daisy_gripper_demo/test_demo.py) | 0 | 1 | 1 | 0 | 0 | Smoke-test CLI wrapper (`main`) that verifies the simulated DAiSy gripper demo runs cleanly when the DAiSy robot description is... |
| `experiments.eql_experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/eql_experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.eql_experiments.monitoring_profile`](modules/experiments/eql_experiments/monitoring_profile.md) | [`monitoring_profile.py`](../../../experiments/src/experiments/eql_experiments/monitoring_profile.py) | 5 | 16 | 16 | 0 | 0 | Benchmarks and line-profiles the runtime overhead of KRROOD EQL's two monitoring layers: Layer 1 call-stack capture (`@monitore... |
| [`experiments.experiment_definitions`](modules/experiments/experiment_definitions.md) | [`experiment_definitions.py`](../../../experiments/src/experiments/experiment_definitions.py) | 10 | 21 | 21 | 0 | 0 | Shared scientific reporting and measurement primitives used across nearly every benchmark in `experiments`. Provides unit-aware... |
| [`experiments.free_space_volume_estimation`](modules/experiments/free_space_volume_estimation.md) | [`free_space_volume_estimation.py`](../../../experiments/src/experiments/free_space_volume_estimation.py) | 2 | 11 | 11 | 0 | 0 | Implements mesh-accurate Monte Carlo free-space volume estimation (`MonteCarloFreeSpaceSampler`, `ObstacleContainmentChecker`) ... |
| [`experiments.graph_of_convex_sets_experiments`](modules/experiments/graph_of_convex_sets_experiments.md) | [`graph_of_convex_sets_experiments.py`](../../../experiments/src/experiments/graph_of_convex_sets_experiments.py) | 3 | 19 | 19 | 0 | 0 | End-to-end benchmark (`python -m experiments.graph_of_convex_sets_experiments`) comparing `VolumetricGraphOfBoundingBoxes` (exa... |
| `experiments.live_session` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/live_session/__init__.py) | 0 | 0 | 0 | 0 | 0 | Driving a simulated robot step by step from a persistent Python kernel while a developer |
| [`experiments.live_session.cells`](modules/experiments/live_session/cells.md) | [`cells.py`](../../../experiments/src/experiments/live_session/cells.py) | 3 | 1 | 1 | 0 | 0 | Defines the cell-script parsing primitives (`CellMarker`, `Cell`, `CellScript`) used by CRAM's interactive live-session workflo... |
| [`experiments.live_session.exceptions`](modules/experiments/live_session/exceptions.md) | [`exceptions.py`](../../../experiments/src/experiments/live_session/exceptions.py) | 2 | 4 | 4 | 0 | 0 | Declares `DataclassException` error types for `LiveSession` history and snapshot operations: `UnknownSnapshotError` (listing av... |
| [`experiments.live_session.session`](modules/experiments/live_session/session.md) | [`session.py`](../../../experiments/src/experiments/live_session/session.py) | 4 | 9 | 6 | 3 | 0 | Implements `LiveSession`, the stateful interactive MuJoCo robot-driving controller used in IPython live sessions and the `cram-... |
| [`experiments.network_limits`](modules/experiments/network_limits.md) | [`network_limits.py`](../../../experiments/src/experiments/network_limits.py) | 5 | 9 | 8 | 1 | 0 | Pre-flight Linux kernel networking validator (`KernelSetting`, `SettingValue`, `MachineSettings`, `LargeMessageReceiver`, `Larg... |
| `experiments.orm` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/orm/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `experiments.orm.model` *(exports/metadata only)* | [`model.py`](../../../experiments/src/experiments/orm/model.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| `experiments.ormatic_experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/ormatic_experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.ormatic_experiments.maintainability`](modules/experiments/ormatic_experiments/maintainability.md) | [`maintainability.py`](../../../experiments/src/experiments/ormatic_experiments/maintainability.py) | 1 | 7 | 7 | 0 | 0 | Quantifies ORMatic's maintainability impact on CRAM (`measure_maintainability`, `MaintainabilityResult`, `main`) by comparing t... |
| [`experiments.ormatic_experiments.reliability`](modules/experiments/ormatic_experiments/reliability.md) | [`reliability.py`](../../../experiments/src/experiments/ormatic_experiments/reliability.py) | 2 | 8 | 8 | 0 | 0 | Benchmarks end-to-end ORMatic serialization and SQLite round-trip reliability (`reliability_experiment`, `run_reliability_exper... |
| [`experiments.ormatic_experiments.scalability`](modules/experiments/ormatic_experiments/scalability.md) | [`scalability.py`](../../../experiments/src/experiments/ormatic_experiments/scalability.py) | 2 | 7 | 7 | 0 | 0 | Measures how ORMatic's class-diagram analysis and SQLAlchemy code generation scale with schema size (`build_cram_class_sets`, `... |
| `experiments.probabilistic_circuit_experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/probabilistic_circuit_experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark`](modules/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.md) | [`gaussian_mixture_benchmark.py`](../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py) | 6 | 17 | 17 | 0 | 0 | Compares `GaussianMixtureModel`, `StepMixModel`, and `JointProbabilityTree` (`Dataset`, `Method`, `MixtureSetting`, `TreeSettin... |
| `experiments.probabilistic_model_experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/probabilistic_model_experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.probabilistic_model_experiments.expectation_maximization_speed`](modules/experiments/probabilistic_model_experiments/expectation_maximization_speed.md) | [`expectation_maximization_speed.py`](../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py) | 3 | 4 | 4 | 0 | 0 | Benchmarks KRROOD's rustworkx `ExpectationMaximizationLearning` on a factorized Gaussian mixture against scikit-learn's diagona... |
| [`experiments.probabilistic_model_experiments.gaussian_mixture_speed`](modules/experiments/probabilistic_model_experiments/gaussian_mixture_speed.md) | [`gaussian_mixture_speed.py`](../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py) | 5 | 13 | 13 | 0 | 0 | Benchmarks query speed and numerical agreement between `RustworkxProbabilisticCircuit` and converted `LayeredProbabilisticCircu... |
| [`experiments.probabilistic_model_experiments.layered_circuit_speed`](modules/experiments/probabilistic_model_experiments/layered_circuit_speed.md) | [`layered_circuit_speed.py`](../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py) | 9 | 14 | 14 | 0 | 0 | Core speed-benchmark suite and reusable timing/validation harness (`TimedCall`, `raise_if_answers_disagree`, `speedup_of`, `sta... |
| [`experiments.querying`](modules/experiments/querying.md) | [`querying.py`](../../../experiments/src/experiments/querying.py) | 2 | 23 | 23 | 0 | 0 | End-to-end experiment comparing in-memory KRROOD EQL evaluation against ORMatic `eql_to_sql` SQLite execution over a completed ... |
| `experiments.random_events_experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/random_events_experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.random_events_experiments.complement_worst_case_experiment`](modules/experiments/random_events_experiments/complement_worst_case_experiment.md) | [`complement_worst_case_experiment.py`](../../../experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py) | 2 | 5 | 5 | 0 | 0 | Constructs and benchmarks an adversarial worst-case input (`disjoint_clause_event`) vs. a polynomial control (`shared_dimension... |
| [`experiments.random_events_experiments.curved_region_approximation`](modules/experiments/random_events_experiments/curved_region_approximation.md) | [`curved_region_approximation.py`](../../../experiments/src/experiments/random_events_experiments/curved_region_approximation.py) | 6 | 13 | 13 | 0 | 0 | Quantifies how accurately axis-aligned box unions (`CoveringApproximation`) capture curved Euclidean distance regions (`Euclide... |
| [`experiments.random_events_experiments.polytope_approximation_benchmark`](modules/experiments/random_events_experiments/polytope_approximation_benchmark.md) | [`polytope_approximation_benchmark.py`](../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py) | 2 | 4 | 4 | 0 | 0 | Benchmarks `krrood.random_events.polytope.Polytope.inner_box_approximation` and `outer_box_approximation` (`run_benchmark`, `Po... |
| [`experiments.random_events_experiments.robocasa_set_export`](modules/experiments/random_events_experiments/robocasa_set_export.md) | [`robocasa_set_export.py`](../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py) | 11 | 20 | 20 | 0 | 0 | Exports RoboCasa's ground-truth task constraints across five tracks for curated kitchen tasks: placement regions attached as `s... |
| [`experiments.random_events_experiments.scalability_experiment`](modules/experiments/random_events_experiments/scalability_experiment.md) | [`scalability_experiment.py`](../../../experiments/src/experiments/random_events_experiments/scalability_experiment.py) | 8 | 22 | 22 | 0 | 0 | Benchmarks all six `krrood.random_events.product_algebra.Event` operations (`UNION`, `INTERSECTION`, `DIFFERENCE`, `COMPLEMENT`... |
| `experiments.random_events_experiments.task_condition_survey` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.random_events_experiments.task_condition_survey.condition_event_translation`](modules/experiments/random_events_experiments/task_condition_survey/condition_event_translation.md) | [`condition_event_translation.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py) | 2 | 9 | 9 | 0 | 0 | Translates propositional EQL `StatedTaskCondition` expressions into `krrood.random_events.product_algebra.Event` DNF representa... |
| [`experiments.random_events_experiments.task_condition_survey.condition_extraction`](modules/experiments/random_events_experiments/task_condition_survey/condition_extraction.md) | [`condition_extraction.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py) | 8 | 46 | 46 | 0 | 0 | Static Python AST analyzer (`ConditionExtractor`, `TaskConditionReader`, `ComputedConditionReader`) that recovers EQL `StatedTa... |
| [`experiments.random_events_experiments.task_condition_survey.mani_skill_condition_survey`](modules/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.md) | [`mani_skill_condition_survey.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py) | 2 | 1 | 1 | 0 | 0 | Configures static condition extraction for the ManiSkill benchmark (`ManiSkillPredicateVocabulary`, `ManiSkillConditionSurvey`)... |
| [`experiments.random_events_experiments.task_condition_survey.rlbench_condition_survey`](modules/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.md) | [`rlbench_condition_survey.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py) | 2 | 10 | 10 | 0 | 0 | Static AST reader (`RLBenchPredicateVocabulary`, `RLBenchConditionSurvey`) for RLBench task success conditions. Instead of cont... |
| [`experiments.random_events_experiments.task_condition_survey.robocasa_condition_survey`](modules/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.md) | [`robocasa_condition_survey.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py) | 2 | 1 | 1 | 0 | 0 | Configures static condition extraction for the RoboCasa kitchen benchmark (`RoboCasaPredicateVocabulary`, `RoboCasaConditionSur... |
| [`experiments.random_events_experiments.task_condition_survey.set_kind_survey`](modules/experiments/random_events_experiments/task_condition_survey/set_kind_survey.md) | [`set_kind_survey.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py) | 9 | 10 | 10 | 0 | 0 | Aggregates static condition surveys across RoboCasa, ManiSkill, and RLBench (`SetKindSurvey`, `SurveyedDataset`, `PredicateGeom... |
| [`experiments.random_events_experiments.task_condition_survey.task_conditions`](modules/experiments/random_events_experiments/task_condition_survey/task_conditions.md) | [`task_conditions.py`](../../../experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py) | 20 | 43 | 43 | 0 | 0 | Defines the symbolic EQL vocabulary for representing statically extracted task success conditions (`SceneObject`, `PredicateKin... |
| `experiments.real_stretch_apartment_demo` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/real_stretch_apartment_demo/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.real_stretch_apartment_demo.demo`](modules/experiments/real_stretch_apartment_demo/demo.md) | [`demo.py`](../../../experiments/src/experiments/real_stretch_apartment_demo/demo.py) | 1 | 7 | 7 | 0 | 0 | End-to-end mobile manipulation demonstration (`StretchApartmentDemonstration`, `main`) in which a Hello Robot Stretch fetches a... |
| [`experiments.real_stretch_apartment_demo.test_demo`](modules/experiments/real_stretch_apartment_demo/test_demo.md) | [`test_demo.py`](../../../experiments/src/experiments/real_stretch_apartment_demo/test_demo.py) | 0 | 1 | 1 | 0 | 0 | Smoke-test CLI runner (`main`) that invokes `experiments.real_stretch_apartment_demo.demo.main()` in kinematic simulation mode ... |
| [`experiments.robocasa_kitchen_demo`](modules/experiments/robocasa_kitchen_demo.md) | [`robocasa_kitchen_demo.py`](../../../experiments/src/experiments/robocasa_kitchen_demo.py) | 3 | 12 | 12 | 0 | 0 | Interactive CLI demo and reusable live-session loader (`load_kitchen`, `_spawn_robot_and_prepare_pick_up`, `_start_rviz_publish... |
| `experiments.sage_10k` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/sage_10k/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.sage_10k.create_sage10k_scene_in_database`](modules/experiments/sage_10k/create_sage10k_scene_in_database.md) | [`create_sage10k_scene_in_database.py`](../../../experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py) | 0 | 1 | 1 | 0 | 0 | Standalone database-seeding CLI script (`main`) that drops and recreates a SQLAlchemy database at `SAGE10k_DATABASE_URI` using ... |
| [`experiments.sage_10k.demos`](modules/experiments/sage_10k/demos.md) | [`demos.py`](../../../experiments/src/experiments/sage_10k/demos.py) | 10 | 65 | 65 | 0 | 0 | Defines the `Sage10kAbstractDemoHSRB` base class and nine concrete HSRB mobile-manipulation demonstration scenarios spanning th... |
| [`experiments.sage_10k.sage10k_actions`](modules/experiments/sage_10k/sage10k_actions.md) | [`sage10k_actions.py`](../../../experiments/src/experiments/sage_10k/sage10k_actions.py) | 1 | 1 | 1 | 0 | 0 | Defines `Sage10kOpenDoor`, a `coraplex` `SequentialAction` extending standard container manipulation for Sage10k scenes. Builds... |
| [`experiments.sage_10k.sage10k_demo`](modules/experiments/sage_10k/sage10k_demo.md) | [`sage10k_demo.py`](../../../experiments/src/experiments/sage_10k/sage10k_demo.py) | 0 | 1 | 1 | 0 | 0 | Batch entry-point runner (`run_demo` and `__main__` loop) that discovers every concrete subclass of `Sage10kAbstractDemoHSRB` v... |
| `experiments.shelf_generation_experiments` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/shelf_generation_experiments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.shelf_generation_experiments.exceptions`](modules/experiments/shelf_generation_experiments/exceptions.md) | [`exceptions.py`](../../../experiments/src/experiments/shelf_generation_experiments/exceptions.py) | 1 | 2 | 2 | 0 | 0 | Declares `PathError`, a `DataclassException` raised when a required mesh directory path passed to `RelationalCircuitExperimentO... |
| `experiments.shelf_generation_experiments.preprocessing` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.shelf_generation_experiments.preprocessing.classification`](modules/experiments/shelf_generation_experiments/preprocessing/classification.md) | [`classification.py`](../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/classification.py) | 3 | 2 | 2 | 0 | 0 | Provides ordered keyword-matching classifiers (`ClassificationRule`, `ObjectTypeClassifier`, `ShelfMembershipClassifier`) that ... |
| [`experiments.shelf_generation_experiments.preprocessing.mesh_measurement`](modules/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.md) | [`mesh_measurement.py`](../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py) | 2 | 5 | 5 | 0 | 0 | Measures cached Sage10k PLY meshes lazily via `trimesh` (`MeshMeasurements`, `CorrectedPosition`) to convert raw dataset local ... |
| [`experiments.shelf_generation_experiments.preprocessing.preprocess_sage10k`](modules/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.md) | [`preprocess_sage10k.py`](../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py) | 6 | 29 | 29 | 0 | 0 | Parallelized multi-process ETL pipeline (`PreprocessedObject`, `ShelfContents`, `ShelfExtractor`, `Sage10kPreprocessingRun`, `O... |
| [`experiments.shelf_generation_experiments.preprocessing.record_writer`](modules/experiments/shelf_generation_experiments/preprocessing/record_writer.md) | [`record_writer.py`](../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py) | 1 | 4 | 4 | 0 | 0 | Implements `BatchedRecordWriter`, a streaming SQLAlchemy ORM writer that converts processed records via `to_dao()`, commits eve... |
| [`experiments.shelf_generation_experiments.shelf_schema`](modules/experiments/shelf_generation_experiments/shelf_schema.md) | [`shelf_schema.py`](../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema.py) | 3 | 19 | 15 | 1 | 3 | Defines the generative relational shelf schema and Semantic Digital Twin spawners (`RelationalCircuitExperimentObject2D`, `Rela... |
| [`experiments.shelf_generation_experiments.shelf_schema_aggregations`](modules/experiments/shelf_generation_experiments/shelf_schema_aggregations.md) | [`shelf_schema_aggregations.py`](../../../experiments/src/experiments/shelf_generation_experiments/shelf_schema_aggregations.py) | 2 | 2 | 0 | 2 | 0 | Defines KRROOD `AggregationStatistic` classes (`RelationalCircuitExperimentShelfLayerAggregations.total_count`, `RelationalCirc... |
| [`experiments.shelf_generation_experiments.utils`](modules/experiments/shelf_generation_experiments/utils.md) | [`utils.py`](../../../experiments/src/experiments/shelf_generation_experiments/utils.py) | 3 | 4 | 4 | 0 | 0 | Defines the 100+ generalized `ObjectType` enum categories, `MeshCandidate` asset descriptors, `MeshTypeMatcher` (selecting cate... |
| `experiments.tool_based_actions` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/tool_based_actions/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `experiments.tool_based_actions.simple_demo` *(exports/metadata only)* | [`__init__.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`experiments.tool_based_actions.simple_demo.demo_cutting`](modules/experiments/tool_based_actions/simple_demo/demo_cutting.md) | [`demo_cutting.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py) | 0 | 1 | 1 | 0 | 0 | PR2 cutting demonstration (`main`) built on `coraplex` tool-based actions. Loads `bread.stl` on the apartment kitchen counter, ... |
| [`experiments.tool_based_actions.simple_demo.demo_mixing`](modules/experiments/tool_based_actions/simple_demo/demo_mixing.md) | [`demo_mixing.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py) | 0 | 1 | 1 | 0 | 0 | PR2 mixing demonstration (`main`) that spawns `bowl.stl` on the kitchen counter, attaches `whisk.stl` to the right gripper (`MI... |
| [`experiments.tool_based_actions.simple_demo.demo_pouring`](modules/experiments/tool_based_actions/simple_demo/demo_pouring.md) | [`demo_pouring.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py) | 0 | 1 | 1 | 0 | 0 | PR2 pouring demonstration (`main`) that places `bowl.stl` on the counter, mounts `jeroen_cup.stl` (`CUP_COLOR`, `POUR_MOUNT`) o... |
| [`experiments.tool_based_actions.simple_demo.demo_wiping`](modules/experiments/tool_based_actions/simple_demo/demo_wiping.md) | [`demo_wiping.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py) | 0 | 1 | 1 | 0 | 0 | PR2 wiping demonstration (`main`) that attaches a primitive yellow box sponge (`attach_sponge`) to the PR2's right tool frame, ... |
| [`experiments.tool_based_actions.simple_demo.demo_world`](modules/experiments/tool_based_actions/simple_demo/demo_world.md) | [`demo_world.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py) | 0 | 2 | 2 | 0 | 0 | Shared scene constants (`TARGET_POSITION_XYZ`, `BASE_POSITION_XYZ`, tool mount transforms `CUT_MOUNT`/`MIX_MOUNT`/`POUR_MOUNT`/... |
| [`experiments.tool_based_actions.simple_demo.test_demo_cutting`](modules/experiments/tool_based_actions/simple_demo/test_demo_cutting.md) | [`test_demo_cutting.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py) | 0 | 1 | 1 | 0 | 0 | Standalone smoke-test CLI runner (`main`) that executes `demo_cutting.main()`, printing a traceback and exiting with code 1 on ... |
| [`experiments.tool_based_actions.simple_demo.test_demo_mixing`](modules/experiments/tool_based_actions/simple_demo/test_demo_mixing.md) | [`test_demo_mixing.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/test_demo_mixing.py) | 0 | 1 | 1 | 0 | 0 | Standalone smoke-test CLI runner (`main`) that executes `demo_mixing.main()`, printing a traceback and exiting with code 1 on a... |
| [`experiments.tool_based_actions.simple_demo.test_demo_pouring`](modules/experiments/tool_based_actions/simple_demo/test_demo_pouring.md) | [`test_demo_pouring.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/test_demo_pouring.py) | 0 | 1 | 1 | 0 | 0 | Standalone smoke-test CLI runner (`main`) that executes `demo_pouring.main()`, printing a traceback and exiting with code 1 on ... |
| [`experiments.tool_based_actions.simple_demo.test_demo_wiping`](modules/experiments/tool_based_actions/simple_demo/test_demo_wiping.md) | [`test_demo_wiping.py`](../../../experiments/src/experiments/tool_based_actions/simple_demo/test_demo_wiping.py) | 0 | 1 | 1 | 0 | 0 | Standalone smoke-test CLI runner (`main`) that executes `demo_wiping.main()`, printing a traceback and exiting with code 1 on a... |
<!-- END_MODULE_INDEX -->
