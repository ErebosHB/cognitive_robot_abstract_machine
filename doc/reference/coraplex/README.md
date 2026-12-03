[Master Index](../README.md)

# `coraplex` — CRAM Plan Language, Action Designators & High-Level Robot Execution

## 1. Overview & Role in CRAM

`coraplex` (Cognitive Robot Action Plan Execution) is CRAM's high-level robot planning, action designator, plan-rewriting, underspecified grounding, and failure-diagnosis library. Rather than maintaining a separate legacy plan tree (`Plan`/`PlanNode`/`ActionNode`/`MotionNode`) translated at runtime into motion commands, modern `coraplex` builds robot plans **directly on top of `cramph` statecharts** and expands high-level actions into **`giskardpy` motion statechart tasks and monitors** inside the very same statechart. As a result, high-level control structures (`Sequence`, `Parallel`, `TryInOrder`, `TryAll`, `PausedUntilTrue`, `StartedWhenTrue`, `HandledOnFailure`, `StatementNode`), robot actions, perception tasks, and whole-body QP motion constraints share one unified execution loop, one history record, one JSON wire format, and one ORMatic persistence schema.

Across the CRAM monorepo stack, `coraplex` sits directly above `cramph`, `giskardpy`, `semantic_digital_twin`, and `krrood` (`krrood-eql`, `krrood-ormatic`, `krrood-probabilistic`, `krrood-spatial-math`, `krrood-symbolic-math`), and directly below `experiments`, `coraplex/demos`, and interactive `.claude` live-session workflows:

- **Total indexed scope (`wg05_coraplex`)**: **76 Python modules** (**59 substantive modules**: 42 under `src/coraplex/`, 14 under `demos/`, 3 under `doc/source/`, plus 17 `__init__.py` / `_version.py` / config / script modules) and **664 callables**.
- **Core responsibilities**:
  1. **Unified Statechart Plan & Action Layer (`robot_plans/actions/`, `robot_plans/mixins.py`)**: Reusable parameter/behavioural mixins and concrete core + composite actions (navigation, grasping, pick-and-place, container articulation, visual search, and full-body tool manipulation).
  2. **Plan Compilation, Adaptation & Execution (`plans/executors.py`, `plans/plan_transformation.py`, `robot_plans/*plan_transformations.py`, gripper adapters)**: One plan description runs unchanged across kinematic simulation, stepped MuJoCo physics, and real ROS 2 robots via GiskardPy by rewriting nodes with robot- and backend-specific `PlanTransformation` rules.
  3. **EQL Underspecified Grounding & Spatial Costmaps (`plans/underspecified.py`, `locations/`, `querying/`)**: Lazily resolves underspecified `a(...)` EQL `StatementNode` queries against the live world by sampling 2D `Costmap` locations, ranking grasps by proximity/approach alignment (`GraspsByCloseness`), and testing candidate groundings (alone or jointly across `Parallel` branches) in an incrementally synchronized world copy (`ActionTrial`) before committing.
  4. **Failure Recovery & Counterfactual Root-Cause Diagnosis (`plans/failures.py`, `plans/failure_diagnosis/`)**: Typed recoverable `PlanFailure` exceptions, dynamic runtime plan repair (`RecoveryByInsertion`), causal execution graph construction (`RunCausalGraph`), and counterfactual simulation retries (`FailureDiagnoser`, `StallCounterfactual`).
  5. **Perception, Demonstrations, Training & ORM Persistence (`perception.py`, `demonstrations.py`, `training_environments/`, `scripts/generate_orm.py`)**: World-model and RoboKudo perception tasks, shared ROS 2/MuJoCo demo scaffolding, probabilistic action-parameter training environments, and automated SQLAlchemy ORMatic schema generation.

---

## 2. Architecture & Subsystems

```mermaid
flowchart TD
    subgraph Plans["Plan & Execution Layer (coraplex.plans)"]
        CTX["Context Extensions\nRobotAccess, StatementGrounding"]
        EXEC["PlanExecutor Hierarchy\nKinematic / Physical (MuJoCo) / Real (Giskard)"]
        RW["PlanRewriting & PlanTransformation\nConfig / Sequential / Parallel / RecoveryByInsertion"]
        UG["Underspecified Grounding\nUnderspecifiedChildChooser, SubtreeRebuild, ActionTrial"]
        FD["Failure Diagnosis\nRunCausalGraph, FailureDiagnoser, Counterfactuals"]
        FAIL["PlanFailure Hierarchy\nStall, Collision, Infeasible, CandidateExhaustion"]
        EXEC --> CTX
        EXEC --> RW
        EXEC --> UG
        EXEC --> FAIL
        UG --> EXEC
        FD --> FAIL
        FD --> UG
    end

    subgraph Actions["Action Designators (coraplex.robot_plans)"]
        BASE["Action Hierarchy\nGoalAction, SequentialAction, ParallelAction, TryAllAction"]
        MIX["Parameter & Behaviour Mixins\nHasGraspApproach, MovesToolCenterPoint, OperatesGripper,\nReattachesBranches, HasVariablePoses"]
        CORE["Core Actions\nNavigate / PathPlanning / Elevator / LookAt / FaceAt\nReach / Grasp / PickUp / Fixate / Place\nOpen / Close / MoveTorso / SetGripper / ParkArms / Detect"]
        COMP["Composite Actions\nTransport / PickAndPlace / MoveAndPickUp / MoveAndPlace\nMoveAndOpen / Carry / FaceAndLookAt / Search\nMixing / Cutting / Wiping / Pouring + tool_paths"]
        TRANS["Domain & Robot Transformations\nOpenDrawerBefore*, DetectBeforeGrasp, CloseFingersToObjectWidth,\nStretch / Justin / DifferentialDrive / Gripper Drivers"]
        CORE --> BASE
        CORE --> MIX
        COMP --> CORE
        RW --> TRANS
    end

    subgraph Grounding["Spatial Reasoning, Querying & Perception"]
        LOC["Costmap Locations\nOccupancy / Visibility / Ring / Gaussian\nReachabilityLocation, VisibilityLocation"]
        EQL["EQL Functions & Predicates\nGraspsByCloseness, GraspCloseness, GripperHolds"]
        PERC["Perception Layer\nPerceptionQuery, Detection, PerceptionTask\nWorldPerception / RoboKudoPerception"]
        TRAIN["TrainingEnvironment\nMoveToReachTrainingEnvironment + ProbabilisticBackend"]
    end

    subgraph Stack["Upstream CRAM Workspace Foundations"]
        CRAMPH["cramph\nStatechart, Sequence, Parallel, TryInOrder, TryAll,\nStatementNode, HandledOnFailure, CausalEdges"]
        GISK["giskardpy\nMotionControl, QPControllerConfig, GiskardClientExecutor,\nCartesianPose, ArticulateGraspedMechanism, CollisionAvoidance"]
        SDT["semantic_digital_twin\nWorld, AbstractRobot, GraspCandidate, MujocoSim, RayTracer"]
        KRROOD["krrood\nEQL, ORMatic, SubClassSafeGeneric, ProbabilisticCircuit"]
    end

    subgraph Consumers["Active Consumers"]
        EXP["experiments\nquerying, sage_10k, ormatic_experiments,\ntool_based_actions, live_session, real demos"]
        DEMOS["coraplex/demos\nbullet_world, failure_handling, garmi_clean_up,\nhsr_mujoco, tracy_montessori, unitree_g1"]
        CLAUDE[".claude live session\nrobocasa_session.py"]
    end

    EXP --> EXEC
    EXP --> COMP
    DEMOS --> EXEC
    CLAUDE --> EXEC
    BASE --> CRAMPH
    CORE --> GISK
    COMP --> LOC
    COMP --> EQL
    CORE --> PERC
    EXEC --> GISK
    UG --> KRROOD
    LOC --> SDT
    TRAIN --> EXEC
    TRAIN --> KRROOD
```

### 2.1 Statechart Plan Representation & Action Hierarchy

`coraplex` defines every action as a `cramph` `CompositeNode` via `CoraplexTickedNode` (`ticking_framework = Framework.CORAPLEX`) in `robot_plans/actions/base.py`:

- **Plan Control Structures (from `cramph.composites`)**: Developers compose actions with `Sequence`, `Parallel`, `TryInOrder`, `TryAll`, `PausedUntilTrue`, `StartedWhenTrue`, `HandledOnFailure`, and `StatementNode` (automatically created when an EQL `a(...)` match is passed to a composite).
- **Action Base Shapes (`robot_plans/actions/base.py`)**:
  - `Action`: Declares `RobotAccess` as required for expansion, exposes `designator_parameter` and `rebound_to(world=...)` (used by `SubtreeRebuild` to clone plans onto trial world copies), invokes `PlanRewriting.configure(node=self)` immediately before expanding, creates and manages scoped `temporary_collision_rules` across `on_start`/`on_end`/`on_reset`/`cleanup`, and provides `keep_base_still()` (`HoldPose` on the base when the robot is not full-body-controlled).
  - `GoalAction`: Expands into a single child node via `create_goal()`, wires trinary observation artifacts (`SUCCEEDED -> TRUE`, `FAILED/INTERRUPTED -> FALSE`), and ends the child once it reaches its goal.
  - `ActionOfSteps` (`SequentialAction`, `ParallelAction`, `TryAllAction`): Multiple-inherits `Action` with `cramph`'s `Sequence`, `Parallel`, or `TryAll`, adopting the list returned by `create_steps()`. `ParallelAction` sets `inherent_success_condition = self.observes_true` so it finishes cleanly as a step inside an outer sequence.
- **Parameter & Behavioural Mixins (`robot_plans/mixins.py`)**:
  - Deliberately omits `from __future__ import annotations` so inherited field annotations remain live type objects for introspection, EQL matching, ORMatic mapping, and the `parameter-mixin-map` Sphinx directive.
  - Combines fine-grained `ParameterMixin` dataclasses (e.g., `HasArmParameter`, `HasGraspCandidateParameter`, `HasPlanarGoalPoseParameter`, cruise/closing/opening velocity mixins) with five shared behavioural mixins:
    - `HasGraspApproach`: Computes `GraspPoseSequence(pre_grasp, grasp, retreat)` using ray-to-AABB `distance_to_boundary` along the negative grasp x-axis plus `approach_clearance`, and vertical world `+z` lift by `retreat_distance`.
    - `MovesToolCenterPoint`: Builds GiskardPy `CartesianPose` goals from `self.controlled_root` to `arm.end_effector.tool_frame` with tightened thresholds (`0.005 m`, `0.02 rad`) and embedded `keep_base_still()` holds.
    - `OperatesGripper`: Indirection point (`gripper_goal_type`, defaulting to `MoveFingers`) reconfigured by hardware gripper transformations.
    - `ReattachesBranches`: Inserts `MoveBranch` world-model attachment steps unless disabled by `LetContactCarryTheBodies` in physics simulation.
    - `HasVariablePoses`: Allocates symbolic float-variable `Pose` expressions at expansion time and populates them at `on_start()`—used by `PlaceAction` so release poses are measured from the live grasp when placing starts rather than before pick-up.

### 2.2 Core & Composite Action Catalog

| Layer | Module | Concrete Actions | Key GiskardPy / World Primitives |
| --- | --- | --- | --- |
| **Core Navigation** | `actions/core/navigation.py` | `NavigateAction`, `LookAtAction`, `FaceAtAction`, `PathPlanningNavigateAction`, `ElevatorNavigation` | `HolonomicBaseGoal` / `DifferentialDriveBaseGoal` / `SetOdometry`, `Pointing`, `CartesianPosition`, `Floor.navigable_space`, `PausedUntilTrue` + `JointPositionReached`, `MoveBranch` |
| **Core Pick-Up** | `actions/core/pick_up.py` | `ReachAction`, `GraspingAction`, `PickUpAction`, `FixateObjectAction` | `GraspPoseSequence`, `CartesianPose`, `MoveFingers`, `MoveBranch`, `AllowCollisionForEndEffector` |
| **Core Placing** | `actions/core/placing.py` | `PlaceAction` | `HasVariablePoses` (measured via `end_effector.body_T_grasp` in `on_start`), reverse approach sequence, `MoveBranch` to `world.root` |
| **Core Containers** | `actions/core/container.py` | `OpenAction`, `CloseAction` (via `MovesContainerByItsHandle`) | `GraspingAction`, `ArticulateGraspedMechanism` on parent `ActiveConnection1DOF`, `back_off_pose` |
| **Core Robot Body** | `actions/core/robot_body.py` | `MoveTorsoAction`, `SetGripperAction`, `MoveFingersToWidthAction`, `ParkArmsAction`, `FollowToolCenterPointPathAction`, `MoveManipulatorAction` | `JointPositionList`, `JointVelocityLimit`, `MoveGripper` (width + squeeze + finger stall tolerance), `CartesianPose` (`Bind_on_start`) |
| **Core Perception & Reach** | `actions/core/misc.py` | `DetectAction`, `MoveToReach` | `PerceptionTask` + `PerceptionQuery`, `NavigateAction` + `MoveManipulatorAction` |
| **Composite Transport** | `actions/composite/transporting.py`, `carrying.py`, `facing.py` | `TransportAction`, `PickAndPlaceAction`, `MoveAndPlaceAction`, `MoveAndPickUpAction`, `MoveAndOpenAction`, `CarryAction`, `FaceAndLookAtAction` | `KeepHeldBodyUpright`, `ReachabilityLocation`, `GraspsByCloseness`, `ParkArmsAction` |
| **Composite Search** | `actions/composite/searching.py` | `LookAtAndDetectAction`, `SearchAction` | `VisibilityLocation`, `TryInOrder` over 5-point cross around target |
| **Composite Tool Use** | `actions/composite/tool_based.py`, `tool_paths.py` | `MixingAction`, `CuttingAction`, `WipingAction`, `PouringAction` | `FullBodyControlledAction`, `CartesianPositionTrajectory`, `AlignPlanes`, `ToolPath` builders (`build_container_path`, `build_surface_path`, `build_cutting_path` + `SliceAnchorPlacement`, `_top_surface_hull_xy`, cylinder/hull clamping), `Stalled` + `PositionReached` fallback |

### 2.3 Plan Execution, Compilation & Plan Transformations

`PlanExecutor` (`plans/executors.py`) decouples plan authoring from how and where motions run:

1. **Initialization (`PlanExecutor.__post_init__`)**: Snapshots `supplied_context_extensions`, registers `ChildChooserAccess(choosers=[UnderspecifiedChildChooser(...)])` on the `StatechartContext`, and prepends `self.adaptations` (`[*robot_adaptations, *plan_adaptations]`) ahead of any user-provided `PlanRewriting` extension.
2. **Preparation & Compilation (`prepare` / `compile`)**:
   - Rewrites every top-level node through `PlanRewriting.rewrite(root=...)` (configuration transforms fire right before each `Action.expand()` via `PlanRewriting.configure`, whereas structural/insertion transforms walk expanded trees in execution order and re-offer newly inserted nodes).
   - Optionally injects `ExternalCollisionAvoidance` and `SelfCollisionAvoidance` for `RobotAccess.robot`.
   - Wires `EndMotion.when_all_true(nodes=self.plan_nodes)` OR-ed with any top-level `is_failed_or_interrupted` so failed plans stop immediately.
   - Adds `StillProgressing` + `cancel_motion()` stall monitors for every plan node containing a `ConvergingTask`.
   - For `SimulatedPlanExecutor`, computes `simulation_time_limit = simulation_time_per_action * max(1, action_count)` (recomputed on dynamic recompilation in `after_recompile`).
3. **Execution Backends**:
   - `KinematicallySimulatedPlanExecutor`: Runs locally with `QPControllerConfig.create_with_fast_simulation_defaults()`, adapting holonomic base drives to instant `SetOdometry` (`WriteTheOdometryInsteadOfCommandingAPose`) and keeping Stretch squared during container closing (`KeepStretchInFrontOfTheContainerItCloses`).
   - `PhysicallySimulatedPlanExecutor`: Steps a `MujocoSim` via `SteppedSimulationPacer` between QP control ticks (`create_with_physical_simulation_defaults()`), disables world-model body reattachment (`LetContactCarryTheBodies`) so gravity and friction govern holds, and inserts `CloseFingersToObjectWidth` using the gripper's `squeeze`.
   - `RealRobotPlanExecutor`: Serializes and dispatches the statechart to a running Giskard ROS 2 server via `GiskardClientExecutor`, activating `DriveRobotiqGrippersThroughTheirActionServers`, `CloseFingersToObjectWidth`, and `DetectWithRoboKudo`. Specialized subclasses add hardware drivers: `RealGarmiPlanExecutor` (`garmi_franka_grippers.py` using `franka_msgs` move/grasp tasks) and `RealDAiSyPlanExecutor` (`griplink_grippers.py` using `GriplinkActionServerTask`).
4. **Built-In Robot Adaptations (`PlanExecutor.robot_adaptations`)**: Applied automatically across all executors—`DriveWithTheDifferentialDrive`, `MoveStretchToolCenterPointInAStraightLine` (`CartesianPose` -> `CartesianPoseStraight`), `KeepStretchFromTurningWhileMovingItsTool`, and `KeepTheTorsoUprightWhileUsingATool` (for `Justin`). Domain transformations (`OpenDrawerBeforePickUp`, `OpenDrawerBeforeMoveAndPickUp`, `DetectBeforeGrasp`, `ParkArmsAroundPickAndPlaceSteps`, `ParkArmsBeforeFirstAction`) are opt-in via `PlanRewriting`.

### 2.4 Query-Driven Grounding with EQL & Spatial Costmaps

When a plan contains underspecified EQL expressions (`a(MoveAndPickUpAction)(...)`, `a(TransportAction)(...)`, `OpenAction.from_handle(...)`), `cramph` wraps them in `StatementNode` instances resolved dynamically at runtime by `UnderspecifiedChildChooser` (`plans/underspecified.py`):

```mermaid
flowchart LR
    SN["StatementNode\n(waits for next child)"] --> SCOPE{"Parallel sibling\nstatements starting\ntogether?"}
    SCOPE -- "Single statement" --> ALONE["node.next_candidate\n(EQL QueryBackend)"]
    SCOPE -- "Multiple in Parallel" --> JOINT["StatementsGroundedTogether\n(lowest rank-sum combinations)"]
    ALONE --> REBUILD["SubtreeRebuild.unfinished_nodes\n(omit terminal nodes, cut ungrounded branches,\ncarry over transition conditions)"]
    JOINT --> REBUILD
    REBUILD --> TRIAL["ActionTrial.succeeds\n(incremental world copy +\nKinematicallySimulatedPlanExecutor +\nversion rollback)"]
    TRIAL -- "ExecutionFailure\n(recorded in FailedTrial)" --> SCOPE
    TRIAL -- "Success" --> ADOPT["Wrap in Sequence +\nPlanRewriting.rewrite +\nStalled monitor\n(+ CandidateHandOver for siblings)"]
```

- **Lazy Spatial Domains (`locations/base.py`, `costmaps.py`, `locations.py`)**: `Location.__iter__` is a generator (`yield from self.candidates()`) so EQL `variable(Pose2D, domain=...)` never computes costmaps until runtime grounding. `ReachabilityLocation` intersects `OccupancyCostmap` (ray-cast obstacle mask + base-radius inflation) with `RingCostmap` (arm-length * `ReachFraction.GRASPING` or `ReachFraction.ACCESSING`), filtering samples outside `arm.approximate_length()`. `VisibilityLocation` intersects `OccupancyCostmap` with Mösenlechner's 4-depth-map `VisibilityCostmap`. `Costmap._sample` segments connected components with `skimage.measure.label`, budgets samples proportionally to component mass, samples cells without replacement, and aims every candidate toward the map origin.
- **Lazy Grasp Ranking (`querying/grasp_closeness.py`)**: `GraspsByCloseness` is an EQL `SymbolicFunction` that sorts `graspable.grasp_candidates()` by `GraspCloseness(horizontal_distance, approach_angle)` relative to the candidate standing position (or live robot pose).
- **Incremental World-Copy Trials (`ActionTrial`)**: Reuses a single deep-copied `World` across all candidate evaluations, replaying only new `model_modification_blocks` and merging state whenever `(model_version, state_version)` advances, and rolling back model modifications before `reset_state_context()` restores joint state. In `debug=True` mode, publishes trial copies to RViz under `action_trial/` and `/semworld/action_trial/viz_marker`.
- **Probabilistic Parameterization (`training_environments/training_environment.py`)**: `MoveToReachTrainingEnvironment` swaps `StatementGrounding.query_backend` to `krrood`'s `ProbabilisticBackend` backed by a `ProbabilisticCircuit` (default factorized Gaussian or JSON-loaded circuit), running kinematic episodes to gather execution data on tried parameterizations.

### 2.5 Failure Handling, Recovery & Counterfactual Diagnosis

`coraplex` separates **runtime failure recovery** from **post-hoc causal failure diagnosis**:

- **Typed Recoverable Failures (`plans/failures.py`)**: `PlanExecutor.attempt()` catches GiskardPy/QP exceptions (`NoProgressError`, `CollisionViolatedError`, `InfeasibleException`) and wraps them into `PlanFailure` subclasses (`MotionMadeNoProgress`, `MotionViolatedCollisionAvoidance` with colliding DoFs resolved from `world`, `MotionWasInfeasible`), alongside `MotionExceededSimulationTimeLimit`, `EmptyUnderspecified`, `CandidateLimitReached`, and `MotionDidNotFinish`.
- **Runtime Recovery (`plans/plan_transformation.py` + `cramph.failure_handling`)**:
  - `HandledOnFailure` + `RetryFailedNode`: Retries a failed subtree (e.g., `PickUpAction` after a failed `GraspCheck`) up to `maximum_attempts`.
  - `HandledOnFailure` + `RecoveryByInsertion`: Applies an `InsertionTransformation` to the running compiled statechart (e.g., inserting `SetGripperAction(OPEN)` before a failed `JointReading`), rewrites the inserted nodes with `PlanRewriting`, and resets the enclosing step.
- **Causal Graph & Counterfactual Diagnosis (`plans/failure_diagnosis/`)**:
  - `RunCausalGraph.from_statechart` builds vertices over `StatechartRuns` and edges from `ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`, and `PlanConflictEdges` (which stops goal membership below `Action` nodes).
  - `FailureDiagnoser` dispatches on the raised `PlanFailure` (`@singledispatchmethod`), locates the innermost `origin_run`, and classifies it via `TaskStalled`, `TaskCollided`, `StatementRanOutOfCandidates`, `NodeFailedByACondition`, or `NodeFailedOnItsOwn`.
  - For stalled tasks (`find_causes_of_stall`), it tests three hypotheses in order: (1) concurrent `ConflictEdge` DoF contention, (2) `PositionLimitRetry` counterfactuals (`RetryWithJointsUnwound` turning full-turn revolute joints back by `math.tau`, then `RetryFromEarlierPositions` restoring blocked joints from `RunStartPositions`), and (3) `retry_task_with_chain_from_world_root` testing whether freeing unmovable read DoFs allows the task to reach its goal.
  - For exhausted `StatementNode` runs (`find_causes_shared_by_candidates`), it diagnoses both real failed child runs and all sandboxed `ActionTrial.failed_trials`, mapping trial-world DoF IDs back to earlier real-plan movers via `last_plan_runs_moving`.

### 2.6 Perception & ORMatic Persistence

- **Perception (`perception.py`, `actions/core/misc.py`)**: `PerceptionQuery` carries a `SemanticAnnotation` class, a `VolumetricBoundingBox`, and references to `robot`/`world` (serializing `robot_id` for remote Giskard dispatch). `PerceptionTask` executes the query on its first tick through either `WorldPerception` (world-model lookup + `VisibleTo` check) or `RoboKudoPerception` (ROS 2 action client on `robokudo/query`, configured by `DetectWithRoboKudo`). `Detection.apply_to` canonicalizes inverted/upside-down poses (`_frame_with_z_up_and_x_towards`) and updates the unique matching body's pose with optional orientation preservation (`trust_detected_orientation=False`).
- **ORMatic Persistence (`scripts/generate_orm.py`, `src/coraplex/orm/`)**: `coraplex/scripts/generate_orm.py` builds the SQLAlchemy/ORMatic interface for `coraplex` on top of `giskardpy.orm.ormatic_interface` (excluding `coraplex.locations.costmaps`), emitting the git-ignored generated module `src/coraplex/orm/ormatic_interface.py`. Executed statecharts and their `Action` trees can be persisted directly via `krrood.ormatic` `to_dao(plan)` -> SQLAlchemy `session.add(dao)` -> `fetched.from_dao()`, as exercised in `experiments/src/experiments/ormatic_experiments/reliability.py` and `test/coraplex_test/`.

---

## 3. What Is Currently Used

### Usage Status Distribution (`wg05_coraplex` Manifest)

Across **664 callables** in `wg05_coraplex`, **97.0% (644/664)** are statically classified as active:

| Usage Status | Count | Meaning in `coraplex` |
| --- | ---: | --- |
| `ACTIVE_INTRA_PACKAGE` | 331 | Internal helpers, geometry/path builders, costmap sampling, causal graph traversal, and action expansion helpers invoked within `coraplex`. |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 268 | Concrete overrides of `Action.create_steps`/`create_goal`/`create_temporary_collision_rules`, `PlanTransformation.is_applicable`/`apply`/`nodes_to_insert`, `FailureDiagnosis.diagnose_if_failed_this_way`, `RobotDemonstration` hooks, and exception `error_message`/`suggest_correction`. |
| `ACTIVE_FRAMEWORK_HOOK` | 17 | Dataclass `__post_init__`, context-manager `__enter__`/`__exit__`, `__str__`, `__deepcopy__`, `__iter__`, and EQL `_verbalization_fragment_` / `__call__` hooks. |
| `ACTIVE_CROSS_PACKAGE` | 15 | Public APIs directly called by `experiments` and `.claude/skills/cram-live-session/` (detailed below). |
| `ACTIVE_ENTRY_POINT` | 13 | Runnable demo `main()` / `Runner.run()` scripts (11 under `coraplex/demos/`) and Sphinx extension `setup()` hooks (2 under `coraplex/doc/source/_ext/`). |
| `TEST_ONLY` | 9 | Public APIs and helpers currently invoked only by the test suite (see audit below). |
| `UNREFERENCED` | 8 | Mix of abstract/dynamic Sphinx/demo methods and two debug costmap utilities (see audit below). |
| `FRAMEWORK_HOOK_INACTIVE_CLASS` | 3 | Dunder hooks on `GaussianCostmap` and `StandaloneProcess` (see audit below). |

### Active Cross-Package APIs & Live End-to-End Execution Paths

All **15 `ACTIVE_CROSS_PACKAGE` callables** trace directly into six live downstream workflows in `experiments/` and `.claude/`:

1. **Sage10k Multi-Scene HSRB Benchmark (`experiments/src/experiments/sage_10k/`)**:
   - `sage10k/demos.py` builds concrete mobile-manipulation plans using `MoveAndPickUpAction.from_standing_position` (**9 call sites**, highest cross-package count in `coraplex`) and `MoveAndPlaceAction.from_standing_position` (**6 call sites**).
   - `sage10k/sage10k_actions.py` (`Sage10kOpenDoor`) subclasses `SequentialAction`, reads `Action.robot`, combines a GCS-constrained `a(MoveToReach)` `StatementNode` with `MovesContainerByItsHandle.from_handle` (`OpenAction.from_handle`).
   - `sage10k/sage10k_demo.py` (`run_demo`) executes every scene via `KinematicallySimulatedPlanExecutor` -> `SimulatedPlanExecutor.compile` -> `PlanExecutor.execute`.
2. **EQL Behaviour-Querying Benchmark (`experiments/src/experiments/querying.py`)**:
   - `build_executor` initializes the apartment PR2 world with `coraplex.testing.setup_world` and constructs `KinematicallySimulatedPlanExecutor`.
   - `build_plan` executes a `Sequence` with `TryInOrder` and three underspecified `TransportAction.from_graspable_by_closest_grasps` calls (milk, bowl, spoon) via `compile()` + `execute()`, then evaluates EQL/SQL queries over the completed statechart trace.
3. **ORMatic Plan Persistence Reliability Benchmark (`experiments/src/experiments/ormatic_experiments/reliability.py`)**:
   - `reliability_experiment` compiles and executes randomized `coraplex` plans through `KinematicallySimulatedPlanExecutor` (`compile` + `execute`), converts the executed plan tree via `to_dao(plan)`, persists it into SQLite using `coraplex.orm.ormatic_interface.Base`, reloads via `SequenceDAO`, and benchmarks `from_dao()` reconstruction.
4. **Tool-Based Manipulation Demos (`experiments/src/experiments/tool_based_actions/simple_demo/`)**:
   - `demo_cutting.py`, `demo_mixing.py`, `demo_pouring.py`, and `demo_wiping.py` all bootstrap the PR2 apartment via `setup_world`, mount tool meshes with `attach_tool`, run `RobotDemonstrationRosSession.start`, enable RViz markers via `selected_visualizations`, and execute `CuttingAction`, `MixingAction`, `PouringAction`, and `WipingAction` on `KinematicallySimulatedPlanExecutor`.
5. **Real-Robot Experiment Demonstrations (`experiments/src/experiments/daisy_gripper_demo/demo.py`, `real_stretch_apartment_demo/demo.py`)**:
   - Subclass `RobotDemonstration` and invoke `RobotDemonstration.run` to run the same statechart against either `KinematicallySimulatedPlanExecutor` or `RealRobotPlanExecutor` (with `DetectAction` + RoboKudo on Stretch and `SetGripperAction` on DAiSy).
6. **Interactive MuJoCo Live Session (`.claude/skills/cram-live-session/templates/robocasa_session.py` & `experiments/src/experiments/live_session/session.py`)**:
   - `robocasa_session.run` compiles actions onto `PhysicallySimulatedPlanExecutor`, executes non-raising `PlanExecutor.attempt()` (returning `PlanOutcome`), and calls `PlanExecutor.close()`.
   - `live_session/session.py` (`StepReport.status`) reads `PlanOutcome.succeeded` to report `"ok"` vs. failure class names per interactive cell.

### Live Standalone Demos & Documentation Extensions (`ACTIVE_ENTRY_POINT`)

- **Demos (`coraplex/demos/`)**:
  - `coraplex_bullet_world_demo` (`demo.py`, `test_demo.py`): PR2 table setting with `TransportAction.from_graspable_by_closest_grasps`, `OpenDrawerBeforeMoveAndPickUp`, and `Segmind` event segmentation.
  - `coraplex_failure_handling_demo` (`demo.py`, `test_demo.py`): PR2 live recovery using both `RecoveryByInsertion` and `RetryFailedNode`.
  - `coraplex_garmi_clean_up_demo` (`demo.py`, `test_demo.py`): Bimanual GARMI milk-into-drawer cleanup exercising joint `Parallel` grounding (`GraspSelection.BY_CLOSENESS`).
  - `coraplex_hsr_mujoco_demo` (`demo.py`, `test_demo.py`): HSRB contact-friction pick-and-place in stepped MuJoCo physics.
  - `coraplex_tracy_montessori_demo` (`mujoco_demo.py`, `rviz_demo.py`, `real_demo.py`): One `ShapeSortingPlan` + mesh-sliced `ShapeSortingBoard` executed across MuJoCo physics, kinematic RViz, and real-robot Giskard stacks.
  - `coraplex_unitree_g1_warehouse_demo/demo.py`: Humanoid `UnitreeG1` parcel shuttling in the AWS RoboMaker warehouse.
- **Sphinx Extensions (`coraplex/doc/source/_ext/`)**: `console_lexer.setup` and `parameter_mixin_map.setup` run during documentation builds.

### Test-Only, Unreferenced & Inactive-Class Audit

Only **20 of 664 callables (3.0%)** lack direct production call sites; inspecting each explains why:

- **`TEST_ONLY` (9 callables — exercised exclusively by `test/coraplex_test/`)**:
  - `FailureDiagnoser.from_statechart` (14 test refs) and `FailureDiagnoser.diagnose_node` (1 test ref): The entire `plans/failure_diagnosis/` subsystem is currently exercised via comprehensive unit/integration tests rather than wired automatically into `PlanExecutor` or `experiments`.
  - `PickUpAction.from_above` (7 test refs), `SearchAction.looking_around` (4 test refs), `MoveAndOpenAction.from_standing_position` (2 test refs), and `Location.ground` (1 test ref): Public convenience/EQL factories currently covered only by tests.
  - `RobotDemonstrationRosSession.fetch_world` (3 test refs): Single-shot world fetch helper (`RobotDemonstration.fetch_real_world` uses `join_shared_world` instead).
  - `coraplex.testing._make_sine_scan_poses` (1 test ref): Test-only trajectory generator.
  - `TrainingEnvironment.generate_episodes` (1 test ref): Episodic training loop for `MoveToReachTrainingEnvironment`, exercised only by training tests.
- **`UNREFERENCED` (8 callables)**:
  - *Dynamic/script-relative false positives (5)*: `DemoRunner.run` and `ShapeSortingPlan.build` in `coraplex_tracy_montessori_demo/demo.py` (imported via relative `from demo import ...` in sibling runners), `ParameterMixinMapDirective.run` (invoked by Sphinx), `BashLexerExtended.analyse_text` (invoked by Pygments), and `TrainingEnvironment.setup_world` (abstract base overridden by `MoveToReachTrainingEnvironment.setup_world`).
  - *Genuine unused helpers (3)*: `Costmap.close_visualization`, `costmaps.plot_grid` (manual matplotlib debugging helper), and `BoardGeometry.height` (unused property in `montessori_board.py`).
- **`FRAMEWORK_HOOK_INACTIVE_CLASS` (3 callables)**:
  - `GaussianCostmap.__post_init__`: `GaussianCostmap` has no production callers (`ReachabilityLocation` uses `RingCostmap` instead).
  - `StandaloneProcess.__enter__` / `__exit__`: Process-spawning helper in `testing.py` currently unused by production or active test modules.

---

## 4. Key Classes & Abstractions

| Subsystem | Class / Symbol | Module | Role |
| --- | --- | --- | --- |
| **Context** | `RobotAccess`, `StatementGrounding` | `plans/context_extensions.py` | Carry performing `AbstractRobot` (and `controlled_root`), EQL `QueryBackend`, candidate budget, and sampling seed on `StatechartContext`. |
| **Execution** | `PlanExecutor`, `SimulatedPlanExecutor`, `KinematicallySimulatedPlanExecutor`, `PhysicallySimulatedPlanExecutor`, `RealRobotPlanExecutor`, `PlanOutcome` | `plans/executors.py` | Compile, adapt, collision-guard, stall-monitor, and execute statecharts across kinematic sim, stepped MuJoCo physics, and remote ROS 2 Giskard. |
| **Hardware Drivers** | `RealGarmiPlanExecutor`, `RealDAiSyPlanExecutor`, `DriveRobotiqGrippersThroughTheirActionServers` | `garmi_franka_grippers.py`, `griplink_grippers.py`, `robotiq_grippers.py` | Swap simulated finger goals for Franka, Griplink, or `ParallelGripperCommand` ROS 2 gripper action servers. |
| **Rewriting & Recovery** | `PlanTransformation`, `ConfigurationTransformation`, `InsertionTransformation`, `SequentialInsertion`, `ParallelInsertion`, `PlanRewriting`, `RecoveryByInsertion` | `plans/plan_transformation.py` | Generic type-matched statechart rewriting before expansion/compilation and during runtime failure recovery. |
| **Grounding** | `PlanChildChooser`, `UnderspecifiedChildChooser`, `CandidateHandOver`, `SubtreeRebuild`, `ActionTrial`, `FailedTrial` | `plans/underspecified.py` | Online trial-based grounding of lone or parallel-joint EQL `StatementNode` queries in an incrementally synced world copy. |
| **Failures** | `PlanFailure`, `MotionMadeNoProgress`, `MotionViolatedCollisionAvoidance`, `MotionWasInfeasible`, `MotionExceededSimulationTimeLimit`, `EmptyUnderspecified`, `CandidateLimitReached` | `plans/failures.py` | Unified recoverable exception hierarchy bridging GiskardPy/QP errors and plan-level control flow. |
| **Diagnosis** | `RunCausalGraph`, `PlanConflictEdges`, `RootCause`, `FailureDiagnoser`, `FailureDiagnosis` (`TaskStalled`, `TaskCollided`, `StatementRanOutOfCandidates`, `NodeFailedByACondition`, `NodeFailedOnItsOwn`), `PositionLimitRetry` | `plans/failure_diagnosis/` | Post-hoc causal graph root-cause analysis and counterfactual stall/position-limit verification. |
| **Action Base & Mixins** | `CoraplexTickedNode`, `Action`, `GoalAction`, `ActionOfSteps`, `SequentialAction`, `ParallelAction`, `TryAllAction`, `HasGraspApproach`, `MovesToolCenterPoint`, `OperatesGripper`, `ReattachesBranches`, `HasVariablePoses` | `ticked_node.py`, `robot_plans/actions/base.py`, `robot_plans/mixins.py` | Core action-as-statechart-node contract, collision-rule scoping, parameter mixins, and reusable grasp/TCP/variable-pose behaviours. |
| **Core Actions** | `NavigateAction`, `PathPlanningNavigateAction`, `ElevatorNavigation`, `LookAtAction`, `FaceAtAction`, `ReachAction`, `GraspingAction`, `PickUpAction`, `FixateObjectAction`, `PlaceAction`, `OpenAction`, `CloseAction`, `MoveTorsoAction`, `SetGripperAction`, `MoveFingersToWidthAction`, `ParkArmsAction`, `FollowToolCenterPointPathAction`, `MoveManipulatorAction`, `DetectAction`, `MoveToReach` | `robot_plans/actions/core/` | Atomic/core manipulation, navigation, container articulation, body control, and perception actions expanding to GiskardPy tasks. |
| **Composite Actions** | `TransportAction`, `PickAndPlaceAction`, `MoveAndPickUpAction`, `MoveAndPlaceAction`, `MoveAndOpenAction`, `CarryAction`, `FaceAndLookAtAction`, `LookAtAndDetectAction`, `SearchAction`, `ToolMotionAction`, `MixingAction`, `CuttingAction`, `WipingAction`, `PouringAction`, `ToolPath`, `SliceAnchorPlacement` | `robot_plans/actions/composite/` | Multi-step mobile manipulation, search, and parametric geometry-driven tool-use actions. |
| **Spatial Costmaps & EQL** | `Location`, `CostmapLocation`, `ReachabilityLocation`, `VisibilityLocation`, `Costmap`, `OccupancyCostmap`, `VisibilityCostmap`, `RingCostmap`, `GraspsByCloseness`, `GraspCloseness`, `GripperHolds` | `locations/`, `querying/` | Lazy costmap-sampled standing-pose domains and EQL grasp-ranking / gripper-occupancy predicates. |
| **Perception** | `PerceptionQuery`, `Detection`, `PerceptionInterface`, `WorldPerception`, `RoboKudoPerception`, `PerceptionTask` | `perception.py` | World-model and RoboKudo ROS 2 action perception integrated as single-tick statechart nodes. |
| **Demonstrations & Training** | `RobotDemonstrationRosSession`, `RobotDemonstration`, `TrainingEnvironment`, `MoveToReachTrainingEnvironment` | `demonstrations.py`, `training_environments/training_environment.py` | Shared sim/real/MuJoCo demonstration lifecycle harness and probabilistic parameterization data generation. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **76 Python files** and **664 functions/methods** (644 active, 9 test-only, 11 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| [`coraplex.demos.coraplex_bullet_world_demo.demo`](modules/demos/coraplex_bullet_world_demo/demo.md) | [`demo.py`](../../../coraplex/demos/coraplex_bullet_world_demo/demo.py) | 4 | 13 | 13 | 0 | 0 | End-to-end PR2 table-setting demonstration (`BulletWorldDemonstration`) in the IAI apartment built on `RobotDemonstration`. It ... |
| [`coraplex.demos.coraplex_bullet_world_demo.test_demo`](modules/demos/coraplex_bullet_world_demo/test_demo.md) | [`test_demo.py`](../../../coraplex/demos/coraplex_bullet_world_demo/test_demo.py) | 0 | 1 | 1 | 0 | 0 | CLI test-runner entry point wrapping `coraplex_bullet_world_demo/demo.py` so CI or shell checks can execute `demo.main()` and e... |
| [`coraplex.demos.coraplex_failure_handling_demo.demo`](modules/demos/coraplex_failure_handling_demo/demo.md) | [`demo.py`](../../../coraplex/demos/coraplex_failure_handling_demo/demo.py) | 9 | 23 | 23 | 0 | 0 | Self-contained PR2 demonstration (`FailureHandlingDemonstration`) exercising both runtime failure-recovery mechanisms in `corap... |
| [`coraplex.demos.coraplex_failure_handling_demo.test_demo`](modules/demos/coraplex_failure_handling_demo/test_demo.md) | [`test_demo.py`](../../../coraplex/demos/coraplex_failure_handling_demo/test_demo.py) | 0 | 1 | 1 | 0 | 0 | CLI test-runner entry point wrapping `coraplex_failure_handling_demo/demo.py` to execute `demo.main()` and exit non-zero with a... |
| [`coraplex.demos.coraplex_garmi_clean_up_demo.demo`](modules/demos/coraplex_garmi_clean_up_demo/demo.md) | [`demo.py`](../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py) | 7 | 12 | 12 | 0 | 0 | Bimanual GARMI clean-up demonstration (`GarmiCleanUpDemonstration`) in the `iai_garmi_apartment` MuJoCo scene that puts a milk ... |
| [`coraplex.demos.coraplex_garmi_clean_up_demo.test_demo`](modules/demos/coraplex_garmi_clean_up_demo/test_demo.md) | [`test_demo.py`](../../../coraplex/demos/coraplex_garmi_clean_up_demo/test_demo.py) | 0 | 1 | 1 | 0 | 0 | CLI test-runner entry point for the GARMI clean-up demo that iterates over every `GraspSelection` mode (`GIVEN` and `BY_CLOSENE... |
| [`coraplex.demos.coraplex_hsr_mujoco_demo.demo`](modules/demos/coraplex_hsr_mujoco_demo/demo.md) | [`demo.py`](../../../coraplex/demos/coraplex_hsr_mujoco_demo/demo.py) | 3 | 11 | 11 | 0 | 0 | Physics-simulated HSRB demonstration (`MilkTransportDemonstration`) using `PhysicallySimulatedPlanExecutor` and `MujocoSim` wit... |
| [`coraplex.demos.coraplex_hsr_mujoco_demo.test_demo`](modules/demos/coraplex_hsr_mujoco_demo/test_demo.md) | [`test_demo.py`](../../../coraplex/demos/coraplex_hsr_mujoco_demo/test_demo.py) | 0 | 1 | 1 | 0 | 0 | CLI test-runner entry point for the HSR MuJoCo demo that invokes `demo.main(headless=True)` without opening a viewer and exits ... |
| `coraplex.demos.coraplex_real_tracy.demo` *(exports/metadata only)* | [`demo.py`](../../../coraplex/demos/coraplex_real_tracy/demo.py) | 0 | 0 | 0 | 0 | 0 | Tracy picks up gelatin boxes and places them, on the real robot through Giskard or in a |
| `coraplex.demos.coraplex_real_tracy.test_demo` *(exports/metadata only)* | [`test_demo.py`](../../../coraplex/demos/coraplex_real_tracy/test_demo.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| [`coraplex.demos.coraplex_tracy_montessori_demo.demo`](modules/demos/coraplex_tracy_montessori_demo/demo.md) | [`demo.py`](../../../coraplex/demos/coraplex_tracy_montessori_demo/demo.py) | 6 | 11 | 9 | 0 | 2 | Shared scene and plan definitions (`ShapeSortingPieceSet`, `SolidContact`, `PieceGrip`, `MontessoriScene`, `ShapeSortingPlan`, ... |
| [`coraplex.demos.coraplex_tracy_montessori_demo.montessori_board`](modules/demos/coraplex_tracy_montessori_demo/montessori_board.md) | [`montessori_board.py`](../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py) | 7 | 20 | 19 | 0 | 1 | Geometry extraction and collision-box decomposition for the Montessori shape-sorting board (`BoardResource`, `HoleShape`, `Hole... |
| [`coraplex.demos.coraplex_tracy_montessori_demo.mujoco_demo`](modules/demos/coraplex_tracy_montessori_demo/mujoco_demo.md) | [`mujoco_demo.py`](../../../coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py) | 1 | 1 | 1 | 0 | 0 | Stepped-physics runner (`MujocoRunner`) for the Tracy Montessori shape-sorting demo. Configures `MujocoSim` with 1 ms steps, el... |
| [`coraplex.demos.coraplex_tracy_montessori_demo.real_demo`](modules/demos/coraplex_tracy_montessori_demo/real_demo.md) | [`real_demo.py`](../../../coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py) | 2 | 3 | 3 | 0 | 0 | Real-robot runner (`RealRunner` and `RunningRobot`) for the Tracy Montessori shape-sorting demo. Launches `giskardpy_ros` with ... |
| [`coraplex.demos.coraplex_tracy_montessori_demo.rviz_demo`](modules/demos/coraplex_tracy_montessori_demo/rviz_demo.md) | [`rviz_demo.py`](../../../coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py) | 1 | 1 | 1 | 0 | 0 | Kinematic RViz runner (`RvizRunner`) for the Tracy Montessori shape-sorting demo. Builds Tracy's world locally, attaches event-... |
| [`coraplex.demos.coraplex_unitree_g1_warehouse_demo.demo`](modules/demos/coraplex_unitree_g1_warehouse_demo/demo.md) | [`demo.py`](../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py) | 0 | 6 | 6 | 0 | 0 | Standalone humanoid warehouse demonstration moving a parcel repeatedly between two pallet stacks using a `UnitreeG1` in the `aw... |
| `coraplex.demos.coraplex_unitree_g1_warehouse_demo.test_demo` *(exports/metadata only)* | [`test_demo.py`](../../../coraplex/demos/coraplex_unitree_g1_warehouse_demo/test_demo.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| [`coraplex.doc.source._ext.console_lexer`](modules/doc/source/_ext/console_lexer.md) | [`console_lexer.py`](../../../coraplex/doc/source/_ext/console_lexer.py) | 1 | 2 | 1 | 0 | 1 | Sphinx Pygments extension registering `BashLexerExtended` for `shell` and `console` code blocks in the `coraplex` documentation... |
| [`coraplex.doc.source._ext.parameter_mixin_map`](modules/doc/source/_ext/parameter_mixin_map/__init__.md) | [`__init__.py`](../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py) | 13 | 20 | 19 | 0 | 1 | Sphinx extension providing the `parameter-mixin-map` directive that dynamically introspects installed `coraplex` actions and `g... |
| [`coraplex.doc.source._pygments.style`](modules/doc/source/_pygments/style.md) | [`style.py`](../../../coraplex/doc/source/_pygments/style.py) | 1 | 0 | 0 | 0 | 0 | Defines `BetterGruvboxLightStyle`, a minimal Pygments style subclassing `GruvboxLightStyle` with a custom warm highlight color ... |
| `coraplex.doc.source.conf` *(exports/metadata only)* | [`conf.py`](../../../coraplex/doc/source/conf.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| `coraplex.scripts.generate_orm` *(exports/metadata only)* | [`generate_orm.py`](../../../coraplex/scripts/generate_orm.py) | 0 | 0 | 0 | 0 | 0 | Constants / module-level definitions. |
| `coraplex` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `coraplex._version` *(exports/metadata only)* | [`_version.py`](../../../coraplex/src/coraplex/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| `coraplex.datastructures` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/datastructures/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.datastructures.enums`](modules/coraplex/datastructures/enums.md) | [`enums.py`](../../../coraplex/src/coraplex/datastructures/enums.py) | 13 | 0 | 0 | 0 | 0 | Centralizes all enumerations used across `coraplex`, covering spatial standoff ratios (`ReachFraction`), perception backends an... |
| [`coraplex.datastructures.trajectory`](modules/coraplex/datastructures/trajectory.md) | [`trajectory.py`](../../../coraplex/src/coraplex/datastructures/trajectory.py) | 1 | 0 | 0 | 0 | 0 | Defines the `PoseTrajectory` dataclass wrapping an ordered `list[Pose]` of 3D waypoints consumed by `FollowToolCenterPointPathA... |
| [`coraplex.demonstrations`](modules/coraplex/demonstrations.md) | [`demonstrations.py`](../../../coraplex/src/coraplex/demonstrations.py) | 2 | 22 | 21 | 1 | 0 | Provides the reusable execution harness (`RobotDemonstrationRosSession` and abstract `RobotDemonstration`) shared by `coraplex`... |
| [`coraplex.exceptions`](modules/coraplex/exceptions.md) | [`exceptions.py`](../../../coraplex/src/coraplex/exceptions.py) | 19 | 34 | 34 | 0 | 0 | Defines cross-cutting `DataclassException` and `PlanFailure` error types raised across `coraplex`: plan execution lifecycle gua... |
| [`coraplex.garmi_franka_grippers`](modules/coraplex/garmi_franka_grippers.md) | [`garmi_franka_grippers.py`](../../../coraplex/src/coraplex/garmi_franka_grippers.py) | 5 | 7 | 7 | 0 | 0 | Provides hardware-specific `PlanTransformation` rules and `RealGarmiPlanExecutor` for driving the real GARMI robot's left and r... |
| [`coraplex.griplink_grippers`](modules/coraplex/griplink_grippers.md) | [`griplink_grippers.py`](../../../coraplex/src/coraplex/griplink_grippers.py) | 2 | 3 | 3 | 0 | 0 | Provides `DriveGriplinkGrippersThroughTheirActionServers` (a `ConfigurationTransformation[OperatesGripper]`) and `RealDAiSyPlan... |
| `coraplex.locations` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/locations/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.locations.base`](modules/coraplex/locations/base.md) | [`base.py`](../../../coraplex/src/coraplex/locations/base.py) | 1 | 3 | 2 | 1 | 0 | Defines the abstract `Location` base class implementing `Iterable[Pose2D]` for regions of 2D standing poses sampled lazily duri... |
| [`coraplex.locations.costmaps`](modules/coraplex/locations/costmaps.md) | [`costmaps.py`](../../../coraplex/src/coraplex/locations/costmaps.py) | 5 | 26 | 23 | 0 | 3 | Implements 2D spatial costmap distributions (`Costmap`, `OccupancyCostmap`, `VisibilityCostmap`, `GaussianCostmap`, and `RingCo... |
| [`coraplex.locations.locations`](modules/coraplex/locations/locations.md) | [`locations.py`](../../../coraplex/src/coraplex/locations/locations.py) | 3 | 8 | 8 | 0 | 0 | Defines `CostmapLocation` and its two concrete world-aware location samplers: `ReachabilityLocation` and `VisibilityLocation`. ... |
| `coraplex.orm` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/orm/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.perception`](modules/coraplex/perception.md) | [`perception.py`](../../../coraplex/src/coraplex/perception.py) | 6 | 18 | 18 | 0 | 0 | Implements the perception abstraction layer for `coraplex` plans: JSON-serializable `PerceptionQuery`, pose-updating `Detection... |
| `coraplex.plans` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/plans/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.plans.context_extensions`](modules/coraplex/plans/context_extensions.md) | [`context_extensions.py`](../../../coraplex/src/coraplex/plans/context_extensions.py) | 2 | 1 | 1 | 0 | 0 | Defines the `cramph` `ContextExtension` dataclasses attached to a `StatechartContext` so plan nodes can read robot and groundin... |
| [`coraplex.plans.executors`](modules/coraplex/plans/executors.md) | [`executors.py`](../../../coraplex/src/coraplex/plans/executors.py) | 6 | 33 | 33 | 0 | 0 | Implements the core plan execution hierarchy (`PlanExecutor`, `SimulatedPlanExecutor`, `KinematicallySimulatedPlanExecutor`, `P... |
| `coraplex.plans.failure_diagnosis` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/plans/failure_diagnosis/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.plans.failure_diagnosis.causal_graph`](modules/coraplex/plans/failure_diagnosis/causal_graph.md) | [`causal_graph.py`](../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py) | 3 | 4 | 4 | 0 | 0 | Constructs the causal execution graph (`RunCausalGraph`) over the `NodeRun` history of a statechart to support root-cause analy... |
| [`coraplex.plans.failure_diagnosis.counterfactual`](modules/coraplex/plans/failure_diagnosis/counterfactual.md) | [`counterfactual.py`](../../../coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py) | 7 | 19 | 19 | 0 | 0 | Implements counterfactual simulation probes (`StallCounterfactual`, `TaskWithChainFromWorldRoot`, `TaskWithJointsUnwound`, `Tas... |
| [`coraplex.plans.failure_diagnosis.diagnosis`](modules/coraplex/plans/failure_diagnosis/diagnosis.md) | [`diagnosis.py`](../../../coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py) | 1 | 23 | 21 | 2 | 0 | Implements `FailureDiagnoser`, which explains why a plan failed by tracing from reported `NodeRun` instances through `RunCausal... |
| [`coraplex.plans.failure_diagnosis.exceptions`](modules/coraplex/plans/failure_diagnosis/exceptions.md) | [`exceptions.py`](../../../coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py) | 7 | 20 | 20 | 0 | 0 | Defines the `Verdict` enum and the `FailureDiagnosis` exception hierarchy (`TaskStalled`, `TaskCollided`, `StatementRanOutOfCan... |
| [`coraplex.plans.failures`](modules/coraplex/plans/failures.md) | [`failures.py`](../../../coraplex/src/coraplex/plans/failures.py) | 11 | 23 | 23 | 0 | 0 | Defines `PlanFailure` (subclassing `cramph.exceptions.ExecutionFailure`) and all recoverable runtime plan failure dataclasses r... |
| [`coraplex.plans.plan_transformation`](modules/coraplex/plans/plan_transformation.md) | [`plan_transformation.py`](../../../coraplex/src/coraplex/plans/plan_transformation.py) | 7 | 19 | 19 | 0 | 0 | Provides the generic `PlanTransformation[MatchedType]` framework for declarative AST-style rewriting of plan statecharts before... |
| [`coraplex.plans.underspecified`](modules/coraplex/plans/underspecified.md) | [`underspecified.py`](../../../coraplex/src/coraplex/plans/underspecified.py) | 7 | 32 | 32 | 0 | 0 | Implements trial-based online grounding of underspecified `StatementNode` queries in a copy of the world before committing a ca... |
| [`coraplex.querying.grasp_closeness`](modules/coraplex/querying/grasp_closeness.md) | [`grasp_closeness.py`](../../../coraplex/src/coraplex/querying/grasp_closeness.py) | 2 | 3 | 3 | 0 | 0 | Defines `GraspCloseness` (an ordered frozen dataclass ranking grasps by horizontal distance then approach-axis alignment angle)... |
| [`coraplex.querying.predicates`](modules/coraplex/querying/predicates.md) | [`predicates.py`](../../../coraplex/src/coraplex/querying/predicates.py) | 2 | 3 | 3 | 0 | 0 | Defines EQL predicates over gripper occupancy: `GripperOccupancy` inspects all kinematic structure entities under `end_effector... |
| `coraplex.robot_plans` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/robot_plans/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `coraplex.robot_plans.actions` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/robot_plans/actions/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.robot_plans.actions.base`](modules/coraplex/robot_plans/actions/base.md) | [`base.py`](../../../coraplex/src/coraplex/robot_plans/actions/base.py) | 6 | 21 | 21 | 0 | 0 | Defines the abstract action hierarchy that bridges high-level CRAM robot plans with `cramph` statechart composite nodes and Gis... |
| `coraplex.robot_plans.actions.composite` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/robot_plans/actions/composite/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.robot_plans.actions.composite.carrying`](modules/coraplex/robot_plans/actions/composite/carrying.md) | [`carrying.py`](../../../coraplex/src/coraplex/robot_plans/actions/composite/carrying.py) | 1 | 1 | 1 | 0 | 0 | Implements `CarryAction`, a `ParallelAction` that drives the robot's mobile base via `NavigateAction` while keeping objects hel... |
| [`coraplex.robot_plans.actions.composite.facing`](modules/coraplex/robot_plans/actions/composite/facing.md) | [`facing.py`](../../../coraplex/src/coraplex/robot_plans/actions/composite/facing.py) | 1 | 1 | 1 | 0 | 0 | Implements `FaceAndLookAtAction`, a minimal two-step `SequentialAction` that turns the robot's base toward a target via `FaceAt... |
| [`coraplex.robot_plans.actions.composite.searching`](modules/coraplex/robot_plans/actions/composite/searching.md) | [`searching.py`](../../../coraplex/src/coraplex/robot_plans/actions/composite/searching.py) | 2 | 3 | 2 | 1 | 0 | Implements composite visual search actions `LookAtAndDetectAction` (sequentially pointing the camera and running `DetectAction`... |
| [`coraplex.robot_plans.actions.composite.tool_based`](modules/coraplex/robot_plans/actions/composite/tool_based.md) | [`tool_based.py`](../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py) | 6 | 27 | 27 | 0 | 0 | Implements full-body tool-manipulation composite actions (`FullBodyControlledAction`, `ToolMotionAction`, `MixingAction`, `Cutt... |
| [`coraplex.robot_plans.actions.composite.tool_paths`](modules/coraplex/robot_plans/actions/composite/tool_paths.md) | [`tool_paths.py`](../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py) | 5 | 32 | 32 | 0 | 0 | Provides parametric 3D trajectory primitives, geometric clamping/convex-hull utilities, and object-sized path builders (`ToolPa... |
| [`coraplex.robot_plans.actions.composite.transporting`](modules/coraplex/robot_plans/actions/composite/transporting.md) | [`transporting.py`](../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py) | 5 | 11 | 10 | 1 | 0 | Implements high-level mobile manipulation composite actions (`TransportAction`, `PickAndPlaceAction`, `MoveAndPlaceAction`, `Mo... |
| `coraplex.robot_plans.actions.core` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.robot_plans.actions.core.container`](modules/coraplex/robot_plans/actions/core/container.md) | [`container.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/container.py) | 3 | 8 | 8 | 0 | 0 | Implements container articulation actions built around `MovesContainerByItsHandle` and its concrete subclasses `OpenAction` and... |
| [`coraplex.robot_plans.actions.core.exceptions`](modules/coraplex/robot_plans/actions/core/exceptions.md) | [`exceptions.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/exceptions.py) | 2 | 4 | 4 | 0 | 0 | Defines custom `DataclassException` types raised during expansion of core robot actions when required inputs are missing or phy... |
| [`coraplex.robot_plans.actions.core.misc`](modules/coraplex/robot_plans/actions/core/misc.md) | [`misc.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py) | 2 | 6 | 6 | 0 | 0 | Provides perception and reach-positioning core actions: `DetectAction` and `MoveToReach`. `DetectAction` validates target param... |
| [`coraplex.robot_plans.actions.core.navigation`](modules/coraplex/robot_plans/actions/core/navigation.md) | [`navigation.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py) | 6 | 15 | 15 | 0 | 0 | Implements base-motion, head/base orientation, free-space path-planning, and multi-floor elevator navigation actions (`DrivesBa... |
| [`coraplex.robot_plans.actions.core.pick_up`](modules/coraplex/robot_plans/actions/core/pick_up.md) | [`pick_up.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py) | 4 | 12 | 11 | 1 | 0 | Implements core object acquisition and holding actions: `ReachAction`, `GraspingAction`, `PickUpAction`, and `FixateObjectActio... |
| [`coraplex.robot_plans.actions.core.placing`](modules/coraplex/robot_plans/actions/core/placing.md) | [`placing.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py) | 1 | 5 | 5 | 0 | 0 | Implements `PlaceAction`, which sets a held `graspable` down at `goal_pose` regardless of how it was originally grasped. Using ... |
| [`coraplex.robot_plans.actions.core.robot_body`](modules/coraplex/robot_plans/actions/core/robot_body.md) | [`robot_body.py`](../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py) | 6 | 9 | 9 | 0 | 0 | Implements robot-internal articulation actions: `MoveTorsoAction`, `SetGripperAction`, `MoveFingersToWidthAction`, `ParkArmsAct... |
| [`coraplex.robot_plans.mixins`](modules/coraplex/robot_plans/mixins.md) | [`mixins.py`](../../../coraplex/src/coraplex/robot_plans/mixins.py) | 28 | 13 | 13 | 0 | 0 | Provides reusable `ParameterMixin` dataclasses for action inputs, velocity/threshold tuning knobs, and shared behavioural mixin... |
| [`coraplex.robot_plans.plan_transformations`](modules/coraplex/robot_plans/plan_transformations.md) | [`plan_transformations.py`](../../../coraplex/src/coraplex/robot_plans/plan_transformations.py) | 12 | 34 | 34 | 0 | 0 | Defines reusable domain- and execution-mode `PlanTransformation` rules applied to plan statecharts before compilation or during... |
| [`coraplex.robot_plans.robot_specific_plan_transformations`](modules/coraplex/robot_plans/robot_specific_plan_transformations.md) | [`robot_specific_plan_transformations.py`](../../../coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py) | 5 | 14 | 14 | 0 | 0 | Implements embodiment-specific `PlanTransformation` rules installed by default in `PlanExecutor.robot_adaptations` and `Kinemat... |
| [`coraplex.robotiq_grippers`](modules/coraplex/robotiq_grippers.md) | [`robotiq_grippers.py`](../../../coraplex/src/coraplex/robotiq_grippers.py) | 1 | 2 | 2 | 0 | 0 | Defines `DriveRobotiqGrippersThroughTheirActionServers`, a `ConfigurationTransformation[OperatesGripper]` included by default i... |
| [`coraplex.testing`](modules/coraplex/testing.md) | [`testing.py`](../../../coraplex/src/coraplex/testing.py) | 1 | 9 | 6 | 1 | 2 | Provides shared world builders, visualization helpers, tool mounting, scan-pose generation, and subprocess lifecycle utilities ... |
| [`coraplex.ticked_node`](modules/coraplex/ticked_node.md) | [`ticked_node.py`](../../../coraplex/src/coraplex/ticked_node.py) | 1 | 0 | 0 | 0 | 0 | Defines `CoraplexTickedNode`, the thin `StatechartNode` base class inherited first by every `coraplex` ticked node (`Action`, `... |
| `coraplex.training_environments` *(exports/metadata only)* | [`__init__.py`](../../../coraplex/src/coraplex/training_environments/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`coraplex.training_environments.training_environment`](modules/coraplex/training_environments/training_environment.md) | [`training_environment.py`](../../../coraplex/src/coraplex/training_environments/training_environment.py) | 3 | 9 | 7 | 1 | 1 | Implements episodic data-generation environments (`TrainingEpisode`, generic `TrainingEnvironment[TrainedAction]`, and `MoveToR... |
<!-- END_MODULE_INDEX -->
