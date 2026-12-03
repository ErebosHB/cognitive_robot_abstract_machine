[Master Index](../../README.md) / [Domain Models](../README.md)

# `krrood_spatial_math` — Symbolic & Numeric Spatial Mathematics

## 1. Overview & Role in CRAM

`krrood_spatial_math` is the **#1 most cross-package-called library in CRAM**, imported across **173 production files** spanning `semantic_digital_twin` (80 files), `coraplex` (30), `giskardpy` (20), `robokudo` (19), `experiments` (19), and `segmind` (5). It provides a unified, frame-tagged representation of 3D and 2D rigid-body geometry, orientations, and Lie-group motion rates built on top of `krrood.symbolic_math` (CasADi `SX`) and `krrood.adapters.json_serializer`.

Every spatial value carries the exact same Python API whether its entries are plain floating-point constants or symbolic CasADi expressions parameterized by robot joint variables:

- **Single source of geometric truth**: Kinematics (`semantic_digital_twin`), whole-body QP motion control (`giskardpy`), task planning and costmaps (`coraplex`), perception (`robokudo`), and event detection (`segmind`) all exchange `HomogeneousTransformationMatrix`, `Pose`, `Pose2D`, `Point3`, `Point2`, `Vector3`, `RotationMatrix`, `Quaternion`, `AxisAngle`, `Displacement`, `Twist`, and `ScrewAxis` without wrapper translation layers.
- **Explicit frame semantics**: Every `SpatialType` carries a `reference_frame: CartesianFrame3D | None` (and `HomogeneousTransformationMatrix` additionally carries `child_frame`), following Lynch & Park's Modern Robotics notation (`a_T_b` expresses frame `b` in frame `a`, chaining via subscript cancellation `a_T_c = a_T_b @ b_T_c`).
- **Symbolic differentiability + numeric fast paths**: Every operation—including Rodrigues rotations, Shepperd quaternion extraction, gimbal-lock-safe RPY extraction, cone/line projections, and the SE(3) left-Jacobian exponential map—is symbolically differentiable by CasADi while selectively taking fast NumPy paths (`_from_constant_quaternion`, `_normalize_numerically`, `invert_numeric_matrix`) on constant data.

## 2. Architecture & Subsystems

`krrood_spatial_math` is organized into four substantive modules:

1. **Frame Abstraction & Resolution (`cartesian_frame_3d.py`)**: Dependency-free interfaces (`CartesianFrame3D`, `ValueInCartesianFrame3D`, `CartesianFrame3DResolver`) and `CartesianFrame3DReference` (subclassing `ObjectReference`) that decouple spatial types from `semantic_digital_twin.World`. During JSON deserialization, `CartesianFrame3DReference.resolve` locates a `CartesianFrame3DResolver` passed in `from_json(**kwargs)` and resolves serialized frame UUIDs back to live kinematic entities.
2. **Spatial Types Engine (`spatial_types.py`, ~3,558 LOC)**:
   - **Homogeneous 4x4 & 4x1 types**: `HomogeneousTransformationMatrix` (`[R, p; 0, 1]`), `Pose` (`[R, p; 0, 1]` without `child_frame`), `RotationMatrix` (`[R, 0; 0, 1]`), `Point3` (`[x, y, z, 1]`), and `Vector3` (`[x, y, z, 0]`). Using homogeneous coordinates ensures `a_T_b @ b_P_q` applies translation while `a_T_b @ b_V` applies rotation only, `Point3 - Point3 -> Vector3`, and `Point3 + Vector3 -> Point3`.
   - **Alternative rotation representations**: `Quaternion` (`[x, y, z, w]`, unit-normalized on constant init) and `AxisAngle` (`[ax, ay, az, angle]`), all mutually convertible with `RotationMatrix` and fixed-XYZ / intrinsic-ZYX `(roll, pitch, yaw)` Euler angles.
   - **Planar 2D geometry & projection**: `Point` (shared `x`/`y` ABC), `Point2` (bare 2x1 `[x, y]`), `Pose2D` (bare 3x1 `[x, y, yaw]`), `Line3`, `LineSegment3`, and `OrthogonalProjection` (explicit `project`/`unproject`/`projection_line` mapping between a frame's x-y plane and 3D space).
   - **SE(3) Lie-group motions & rates**: `VectorPair` (6x1 `[rotational; translational]`) specialized into `Displacement`, `RigidMotionRate`, `Twist`, and `ScrewAxis`. `RigidMotionRate._integrate` computes the exact symbolic SE(3) exponential via the left Jacobian `J(r) t = t + A(phi)(r x t) + B(phi)(r x (r x t))`, switching smoothly to 3-term Taylor series below `phi = (8! * eps)^(1/8) ≈ 0.042 rad` to eliminate `0/0` singularities and catastrophic cancellation while keeping CasADi derivatives finite.
   - **Dual JSON serialization**: `SpatialType.to_json` / `_from_json` writes compact numeric fields when `is_constant()` holds and falls back to `sm.ExpressionGraph` for symbolic expressions, always attaching frame UUID references via `SpatialFrameKey`.
3. **Structured Exceptions (`exceptions.py`)**: `SpatialTypesError` hierarchy (`InsufficientVectorsError`, `ReferenceFrameMismatchError`, `MissingReferenceFrameError`, `MissingCartesianFrame3DResolver`).
4. **Orientation Test Utilities (`testing/orientation_comparison.py`)**: Numerical tolerances and double-cover-aware assertions (`assert_same_orientation` for `q == -q`, `assert_same_axis_angle` for `(axis, angle) == (-axis, -angle)` and zero-angle rotations).

```mermaid
flowchart TB
    subgraph FrameLayer["cartesian_frame_3d.py (Zero CasADi Dependency)"]
        CF["CartesianFrame3D (HasName, HasID, express_in_own_frame)"]
        VCF["ValueInCartesianFrame3D (reference_frame)"]
        RES["CartesianFrame3DResolver (get by UUID)"]
        REF["CartesianFrame3DReference (ObjectReference.resolve)"]
        REF --> RES
        RES --> CF
    end

    subgraph Base["SpatialType Base"]
        ST["SpatialType (SymbolicMathType + ValueInCartesianFrame3D + SubclassJSONSerializer)"]
        VCF --> ST
        ST -. "JSON frame refs" .-> REF
    end

    subgraph Rigid3D["Homogeneous 3D Geometry"]
        HTM["HomogeneousTransformationMatrix (4x4, reference + child frame)"]
        POSE["Pose (4x4, position + orientation)"]
        PT3["Point3 (4x1, trailing 1)"]
        VEC3["Vector3 (4x1, trailing 0)"]
        LINE["Line3 & LineSegment3"]
    end

    subgraph Rotations["SO(3) Orientation Forms"]
        RM["RotationMatrix (4x4, zero translation)"]
        QUAT["Quaternion (4x1: x, y, z, w)"]
        AA["AxisAngle (4x1: axis, angle)"]
        R2Q["rotation_matrix_to_quaternion (@substitution_cache)"]
        RM <--> QUAT
        RM <--> AA
        QUAT <--> AA
        QUAT --> R2Q
    end

    subgraph Planar2D["Planar 2D & Projections"]
        PT["Point (shared x, y)"]
        PT2["Point2 (2x1)"]
        P2D["Pose2D (3x1: x, y, yaw)"]
        OP["OrthogonalProjection (project / unproject)"]
        PT --> PT3
        PT --> PT2
        PT3 <--> OP
        OP <--> PT2
        POSE <--> P2D
    end

    subgraph LieGroup["SE(3) Displacements & Rates"]
        VP["VectorPair (6x1)"]
        DISP["Displacement (rotation_vector, translation)"]
        RMR["RigidMotionRate (left Jacobian exp map)"]
        TW["Twist (angular_velocity, linear_velocity)"]
        SA["ScrewAxis (omega, v, pitch, unit_direction)"]
        VP --> DISP
        VP --> RMR
        RMR --> TW
        RMR --> SA
        TW -. "to_displacement" .-> DISP
        SA -. "to_twist" .-> TW
        SA -. "to_displacement" .-> DISP
    end

    ST --> HTM
    ST --> POSE
    ST --> RM
    ST --> QUAT
    ST --> AA
    ST --> PT
    ST --> VEC3
    ST --> P2D
    ST --> VP
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **275 total callables** across 4 substantive modules:
- **138** `ACTIVE_CROSS_PACKAGE` (643 exact cross-package production call hits across 108 distinct files, plus 173 importing files)
- **49** `ACTIVE_INTRA_PACKAGE`
- **54** `ACTIVE_POLYMORPHIC_OVERRIDE`
- **20** `ACTIVE_FRAMEWORK_HOOK` (dunders such as `__matmul__`, `__add__`, `__sub__`, `__deepcopy__`, `_from_json`)
- **12** `TEST_ONLY`
- **2** `UNREFERENCED`

### Cross-Package Consumer Distribution

| Consumer Package | Distinct Importing Prod Files | Exact Cross-Pkg Call Hits | Primary Spatial Workflows |
|---|---:|---:|---|
| `semantic_digital_twin` | 80 | 247 | Kinematic chain FK/IK (`KinematicStructureEntity` implements `CartesianFrame3D`), `ScrewAxisConnection`, MuJoCo/URDF/MJCF/Gazebo/ProcTHOR adapters, ROS 2 converters, ORM mappings, grasp generation |
| `coraplex` | 30 | 158 | Robot action plans (`MoveToReach`, `PickUpAction`, `PouringAction`, `MixingAction`, `SearchAction`, `PathPlanningNavigateAction`), costmap sampling, perception detections, robot demos |
| `experiments` | 19 | 115 | Control-loop scenarios, RoboCasa/Sage10k preprocessing & placement regions, shelf generation & footprint checks |
| `giskardpy` | 20 | 85 | Symbolic QP motion tasks (`CartesianPositionStraight`, `CartesianOrientation`, `Pointing`, `GraspBar`, `WiggleInsert`), monitors (`PoseReached`, `OrientationReached`, `DistanceToLine`, `VectorsAligned`), `GeometricConstraintBuilder`, `ForwardKinematicsBinding` |
| `robokudo` | 19 | 30 | Camera extrinsic transforms (`CameraObservation.camera_T_world`), FoundationPose bounding boxes, CAS view JSON codecs (`HomogeneousTransformationMatrixCodec`) |
| `segmind` | 5 | 8 | Spatial predicate evaluation and motion event detection |

### Top Actively-Called Cross-Package APIs

| Callable | Exact X-Pkg Prod Hits | Inferred Prod Hits | Test Hits | Key Production Consumers |
|---|---:|---:|---:|---|
| `HomogeneousTransformationMatrix.from_xyz_rpy` | 224 | 0 | 578 | `coraplex` demos/plans, `semantic_digital_twin` builders/adapters, `experiments` |
| `Pose.from_xyz_rpy` | 45 | 1 | 209 | `coraplex` demos & actions, `experiments`, `semantic_digital_twin` |
| `Vector3.Z` | 43 | 3 | 137 | `coraplex` (`MoveToReach`, plan transforms), `experiments`, `giskardpy`, `semantic_digital_twin` |
| `Vector3.X` | 35 | 1 | 88 | `coraplex`, `semantic_digital_twin` (`SoftEndEffector`, `predicates`), `experiments` |
| `HomogeneousTransformationMatrix.position` | 34 | 147 | 397 | `giskardpy` (`PoseReached`, `PositionReached`), `coraplex` perception, `experiments` |
| `HomogeneousTransformationMatrix.from_point_rotation_matrix` | 27 | 0 | 15 | `coraplex` (`Detection`, `MoveToReach`, `SearchAction`), `giskardpy`, `robokudo` |
| `Pose.position` / `Pose.homogeneous_matrix` | 27 / 27 | 54 / 5 | 195 / 12 | `coraplex` costmaps, demos, `MixingAction`, `semantic_digital_twin` |
| `Point.x` / `Point.y` (getter & setter) | 26 / 26 | 27 / 28 | 27 / 26 | `coraplex` costmaps, `experiments` mesh measurement & placement regions |
| `HomogeneousTransformationMatrix.from_xyz_quaternion` | 23 | 0 | 31 | `experiments` control-loop scenarios, `semantic_digital_twin` parsers |
| `Vector3.Y` | 19 | 0 | 32 | `semantic_digital_twin` (`MujocoCamera`, `ProcthorDoor`), `experiments` |
| `HomogeneousTransformationMatrix.rotation_matrix` / `inverse` | 18 / 18 | 7 / 7 | 31 / 18 | `giskardpy` monitors/tasks, `robokudo` cameras, `semantic_digital_twin` Gazebo parser |
| `Pose2D.from_xy_yaw` | 16 | 28 | 79 | `coraplex` navigation (`ElevatorNavigation`, warehouse/failure demos), `experiments` |
| `RotationMatrix.quaternion` / `from_vectors` | 14 / 13 | 6 / 0 | 13 / 13 | `giskardpy` (`GeometricConstraintBuilder`, `BaseHeading`), `semantic_digital_twin` grasps/cameras, `coraplex` |
| `Point3.from_iterable` | 11 | 1 | 20 | `semantic_digital_twin` (`MJCFParser`, `MujocoCamera`, `min_max_points`) |

### Live Production Workflows

1. **Symbolic Kinematic Trees & Live QP Constraints**: `semantic_digital_twin`'s `KinematicStructureEntity` implements `CartesianFrame3D` and constructs symbolic `HomogeneousTransformationMatrix` chains over joint `FloatVariable`s. `giskardpy` binds live transforms via `HomogeneousTransformationMatrix.create_with_variables`, `Point3.create_with_variables`, and `Vector3.create_with_variables`, then formulates symbolic tracking errors using `RotationMatrix.rotational_distance`, `Quaternion.diff`, `Vector3.slerp`, `Point3.distance_to_line_segment`, and `Point3.euclidean_distance`.
2. **High-Frequency Simulation Sync Without Symbolic Overhead**: Hot MuJoCo synchronization loops (`MujocoSynchronizer._read_6dof_from_qpos`, `MujocoWheeledDriveJoints.build`) call `HomogeneousTransformationMatrix.invert_numeric_matrix` directly on 4x4 NumPy arrays, while constant quaternion loads automatically route through `RotationMatrix._from_constant_quaternion` and `Quaternion._normalize_numerically`.
3. **Screw-Axis Joint Modeling & Persistence**: `semantic_digital_twin`'s `ScrewAxisConnection` validates and decomposes joints via `ScrewAxis.is_normalized`, `RigidMotionRate.turns_body`, `ScrewAxis.passes_through_origin`, `ScrewAxis.translation_per_radian`, `ScrewAxis.axis_point_closest_to_origin`, and `ScrewAxis.unit_direction`, while ORM mappings (`DisplacementMapping`, `TwistMapping`, `ScrewAxisMapping`) persist their vector pairs.
4. **2D Navigation & Planar Footprint Projection**: `coraplex` (`PathPlanningNavigateAction`, `ElevatorNavigation`, costmaps) and `experiments` project 3D goals onto planar coordinates via `Point2.from_pose`, `Pose2D.from_pose`, `Pose2D.from_xy_yaw`, and `Point2.transform`.
5. **Cross-Process & CAS Serialization**: `WorldEntityWithIDKwargsTracker` in `semantic_digital_twin` implements `CartesianFrame3DResolver`, allowing `SpatialType.to_json` / `_from_json` (and `robokudo`'s `HomogeneousTransformationMatrixCodec`) to round-trip both numeric values and symbolic `ExpressionGraph`s while resolving `reference_frame` / `child_frame` UUIDs.

### Test-Only & Unreferenced Callables

- **Test-Only (12)**:
  - `testing/orientation_comparison.py` (`assert_same_orientation`, `assert_same_axis_angle`) — dedicated test assertion helpers.
  - `SpatialType.transform` — convenience wrapper `target_frame_T_reference_frame @ self` (production code uses `@` directly; `Point2.transform` and `Pose2D.transform` are actively called).
  - `RotationMatrix.z_vector`, `Point3.project_to_plane`, `OrthogonalProjection.projection_line`, `Vector3.unit_vector`, `Vector3.project_to_cone`, `Quaternion.slerp` — geometric utility operations tested in unit suites but not yet invoked in production modules.
  - `Twist.to_displacement`, `ScrewAxis.to_twist`, `ScrewAxis.to_displacement` — SE(3) exponential-map integration methods thoroughly tested and documented in `doc/rates_of_motion.md` (`semantic_digital_twin`'s `ScrewAxisConnection` currently reads `ScrewAxis` properties directly).
- **Unreferenced (2)**:
  - `CartesianFrame3DResolver.get` — flagged as unreferenced by static call-site matching because it is an abstract interface method invoked dynamically via `resolvers[0].get(...)` inside `CartesianFrame3DReference.resolve` (with concrete implementation on `WorldEntityWithIDKwargsTracker`).
  - `RotationMatrix.normalize` — in-place column normalization helper not currently called in production or tests.

## 4. Key Classes & Abstractions

| Class | Shape / Representation | Purpose & Key Details |
|---|---|---|
| `CartesianFrame3D` | Interface (`HasName`, `HasID`) | Abstract right-handed 3D frame in metres with `express_in_own_frame`; implemented by `KinematicStructureEntity`. |
| `CartesianFrame3DResolver` / `CartesianFrame3DReference` | Interface / `ObjectReference` | Resolves serialized frame UUID keys (`reference_frame`, `child_frame`) during `from_json` deserialization. |
| `SpatialType` | Abstract Mixin | Attaches `reference_frame`, implements dual constant/expression `to_json`/`_from_json`, frame-sharing `__deepcopy__`, and `_ensure_consistent_frame`. |
| `HomogeneousTransformationMatrix` | 4x4 `ca.SX` (`[R, p; 0, 1]`) | Rigid transformation `a_T_b` carrying both `reference_frame` and `child_frame`; supports `@` chaining (skipping inner-frame comparison for speed), exact SE(3) `inverse()`, `invert_numeric_matrix()`, and factories (`from_xyz_rpy`, `from_xyz_quaternion`, `from_xyz_axis_angle`, `from_point_rotation_matrix`, `create_with_variables`). |
| `RotationMatrix` | 4x4 `ca.SX` (`[R, 0; 0, 1]`) | Pure SO(3) orientation matrix; supports `from_rpy`, `from_quaternion`, `from_axis_angle`, `from_vectors`, `from_x_axis`, `rpy` (gimbal-lock safe), `rotational_distance`, and transpose `inverse()`. |
| `Quaternion` | 4x1 `ca.SX` (`[x, y, z, w]`) | Unit quaternion (auto-normalized on constant init); supports Hamilton `multiply`, `conjugate`, `diff`, double-cover-aware `rotational_distance`, `slerp`, and cached `rotation_matrix_to_quaternion`. |
| `AxisAngle` | 4x1 `ca.SX` (`[ax, ay, az, theta]`) | Rotation axis + angle in radians; singularity-free `from_rotation_matrix` handles `theta = 0` and `theta = pi` cleanly. |
| `Point` / `Point3` / `Point2` | 4x1 (`[..., 1]`) / 2x1 (`[x, y]`) | `Point3` enforces affine algebra (`Point3 - Point3 -> Vector3`, `Point3 + Vector3 -> Point3`) plus line/segment/plane projections; `Point2` is strictly planar with explicit `OrthogonalProjection` conversions. |
| `Vector3` | 4x1 `ca.SX` (`[x, y, z, 0]`) | Free 3D vector invariant to frame translation; provides basis factories (`X`, `Y`, `Z`, `NEGATIVE_*`), `dot`/`@`, `cross`, `norm`, NaN-safe `safe_division`/`scale`, `angle_between`, `slerp`, and `project_to_cone`. |
| `Pose` / `Pose2D` | 4x4 `ca.SX` / 3x1 `[x, y, yaw]` | Frame-tagged 3D and planar poses; `Pose` drops `child_frame` relative to `HomogeneousTransformationMatrix`, while `Pose2D` lifts via `.pose` and projects via `from_pose`. |
| `VectorPair` / `Displacement` / `RigidMotionRate` / `Twist` / `ScrewAxis` | 6x1 `ca.SX` (`[rot; trans]`) | Rigid-body displacements, instantaneous velocities (`Twist`), and kinematic joint axes (`ScrewAxis`) with Taylor/closed-form switched left-Jacobian exponential integration (`_integrate`). |
| `Line3` / `LineSegment3` / `OrthogonalProjection` | Dataclasses | Infinite 3D lines, finite segments (with normalized `.direction`), and frame-aware orthogonal projection onto a frame's x-y plane. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **7 Python files** and **275 functions/methods** (261 active, 12 test-only, 2 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood_spatial_math` *(exports/metadata only)* | [`__init__.py`](../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood_spatial_math._version` *(exports/metadata only)* | [`_version.py`](../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood_spatial_math.cartesian_frame_3d`](modules/krrood_spatial_math/cartesian_frame_3d.md) | [`cartesian_frame_3d.py`](../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py) | 4 | 3 | 2 | 0 | 1 | Defines the dependency-free spatial frame abstraction layer shared across CRAM: `CartesianFrame3D` (a right-handed 3D frame in ... |
| [`krrood_spatial_math.exceptions`](modules/krrood_spatial_math/exceptions.md) | [`exceptions.py`](../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py) | 5 | 9 | 9 | 0 | 0 | Defines the `SpatialTypesError` (`DataclassException`) hierarchy for `krrood_spatial_math`: `InsufficientVectorsError` (constru... |
| [`krrood_spatial_math.spatial_types`](modules/krrood_spatial_math/spatial_types.md) | [`spatial_types.py`](../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py) | 21 | 259 | 248 | 10 | 1 | Core symbolic and numeric 3D/2D spatial mathematics library (~3,558 LOC) backed by CasADi `SX` expressions via `krrood.symbolic... |
| `krrood_spatial_math.testing` *(exports/metadata only)* | [`__init__.py`](../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood_spatial_math.testing.orientation_comparison`](modules/krrood_spatial_math/testing/orientation_comparison.md) | [`orientation_comparison.py`](../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py) | 0 | 4 | 2 | 2 | 0 | Provides numerical comparison helpers (`is_almost_equal`, `is_angle_almost_equal`) and rotation-equivalence assertions (`assert... |
<!-- END_MODULE_INDEX -->
