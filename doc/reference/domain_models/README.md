[Master Index](../README.md)

# Domain Models (`domain_models/`)

## 1. Overview & Role in CRAM

The `domain_models/` workspace directory hosts self-contained, reusable domain packages that sit between the foundational `krrood` libraries (`krrood-core`, `krrood-serialization`, `krrood-symbolic-math`) and CRAM's high-level robotics, perception, planning, control, and experiment packages. Each package models a single cross-cutting technical domain without depending on any concrete robot, world model, simulator, or middleware (with optional extras or isolated subpackages for heavy or external runtimes such as CasADi, JAX, PyTorch, and ROS 2).

| Subpackage | Domain | Core Dependencies | Optional Extras / Subpackages | Guide |
|---|---|---|---|---|
| `krrood_spatial_math` | Frame-tagged 2D/3D symbolic & numeric rigid-body geometry, rotations, and Lie-group motion rates | `krrood-core`, `krrood-serialization`, `krrood-symbolic-math` | `[casadi]` (`casadi`, `numpy`) | [krrood_spatial_math](krrood_spatial_math/README.md) |
| `krrood_synchronization` | Multi-process stream sequencing, delivery/gap tracking, divergence reporting, and ROS 2 topic synchronization | `krrood-core`, `krrood-serialization` | `krrood_synchronization.ros` (`rclpy`, `std_msgs`) | [krrood_synchronization](krrood_synchronization/README.md) |
| `krrood_compute_resources` | Linux CPU/cgroup memory introspection, GPU memory backends, process share confinement, and memory-bounded worker pools | `krrood-core` (enforced via `[tool.krrood.core-boundary]`) | `[jax]` (`jax`), `[torch]` (`torch`) | [krrood_compute_resources](krrood_compute_resources/README.md) |

## 2. Architecture & Ecosystem Dependencies

The three domain models intentionally decouple foundational abstractions from concrete consumers. Notably, `krrood_spatial_math` acts as the shared geometric lingua franca across all six robotics and experiment packages, `krrood_synchronization` bridges distributed `semantic_digital_twin` worlds, `giskardpy` motion servers, and ROS-free `cramph` statechart reports, and `krrood_compute_resources` serves probabilistic learning and benchmarking workloads.

```mermaid
flowchart TB
    subgraph Foundation["Foundational KRROOD Layer"]
        KCore["krrood-core (DataclassException, Interface, classproperty)"]
        KSer["krrood-serialization (SubclassJSONSerializer, ObjectReference)"]
        KSym["krrood-symbolic-math (CasADi SX wrapper, ExpressionGraph)"]
    end

    subgraph DomainModels["domain_models/"]
        SM["krrood_spatial_math (173 prod consumer files)"]
        SYNC["krrood_synchronization (core + optional .ros)"]
        CR["krrood_compute_resources (core + [jax]/[torch])"]
    end

    subgraph Consumers["CRAM Consumers"]
        SDT["semantic_digital_twin (World, KinematicStructureEntity, WorldSynchronizer)"]
        GISK["giskardpy (QP constraints, monitors, ROS2 causal barriers)"]
        CORA["coraplex (robot plans, costmaps, demos)"]
        RK["robokudo (perception, camera transforms, CAS codecs)"]
        SEG["segmind (event detection, spatial reasoning)"]
        CRAMPH["cramph (ROS-free NodeStatesPublisher/Receiver)"]
        KPM["krrood-probabilistic & krrood-probabilistic-models"]
        EXP["experiments (circuit_learning, control_loop, sage10k)"]
    end

    KCore --> SM
    KSer --> SM
    KSym --> SM
    KCore --> SYNC
    KSer --> SYNC
    KCore --> CR

    SM --> SDT
    SM --> GISK
    SM --> CORA
    SM --> RK
    SM --> SEG
    SM --> EXP

    SYNC --> SDT
    SYNC --> GISK
    SYNC --> CRAMPH

    CR --> KPM
    CR --> EXP
```

## 3. Active Usage Summary Across `domain_models/`

Static call-graph analysis across the monorepo (`manifest.json`: 24 total modules, 16 substantive modules, 344 callables) shows exceptionally high production utilization—over **94%** of all callables are actively invoked in production (`ACTIVE_CROSS_PACKAGE`, `ACTIVE_INTRA_PACKAGE`, `ACTIVE_POLYMORPHIC_OVERRIDE`, or `ACTIVE_FRAMEWORK_HOOK`):

| Subpackage | Substantive Modules | Total Callables | Cross-Pkg Active | Intra-Pkg Active | Polymorphic / Hook | Test-Only | Unreferenced | Primary Production Consumers |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| [krrood_spatial_math](krrood_spatial_math/README.md) | 4 | 275 | 138 | 49 | 74 | 12 | 2 | `semantic_digital_twin`, `coraplex`, `experiments`, `giskardpy`, `robokudo`, `segmind` |
| [krrood_synchronization](krrood_synchronization/README.md) | 5 | 33 | 13 | 14 | 4 | 1 | 1 | `semantic_digital_twin`, `giskardpy`, `cramph` |
| [krrood_compute_resources](krrood_compute_resources/README.md) | 7 | 36 | 13 | 6 | 13 | 1 | 3 | `experiments/circuit_learning`, `krrood-probabilistic-models`, `krrood-probabilistic` |
| **Total** | **16** | **344** | **164** | **69** | **91** | **14** | **6** | **8 workspace packages** |

### Highlights
- **`krrood_spatial_math` is the #1 most cross-package-called library in CRAM**: `HomogeneousTransformationMatrix.from_xyz_rpy` alone has 224 exact cross-package production call sites (plus 578 test sites), followed by `Pose.from_xyz_rpy` (45), `Vector3.Z` (43), `Vector3.X` (35), and `HomogeneousTransformationMatrix.position` (34 exact + 147 inferred).
- **`krrood_synchronization` enables ROS-free statechart reporting alongside ROS 2 world sync**: `cramph` consumes only the pure-Python `messages` and `stream_participants` modules (honoring its ROS-isolation rule), while `semantic_digital_twin` subclasses `TopicSynchronizer` and `giskardpy` builds causal execution barriers on `StreamPosition`, `PublicationProgress`, and `StreamReceiver`.
- **`krrood_compute_resources` prevents OOM crashes in parallel ML and benchmark workloads**: enforces cgroup-aware host memory accounting, per-share CPU affinity (`os.sched_setaffinity`) and BLAS/CUDA/JAX environment confinement, and memory-sized `ProcessPoolExecutor` workers with cooperative signal shutdown.

## 4. Key Shared Design Patterns

- **Light Core / Optional Runtime Extras**: `krrood_compute_resources` enforces a `[tool.krrood.core-boundary]` excluding JAX and PyTorch from core imports; `krrood_synchronization` isolates `rclpy`/`std_msgs` inside `krrood_synchronization.ros`; `krrood_spatial_math` separates dependency-free frame interfaces (`cartesian_frame_3d`) from CasADi-backed `spatial_types`.
- **Structured Exceptions**: Every package defines `DataclassException` subclasses (`krrood.exceptions`) carrying structured diagnostic fields, `error_message()`, and `suggest_correction()`.
- **Dual Constant/Symbolic & Deferred Serialization**: `krrood_spatial_math` serializes constant geometry as compact numbers and symbolic geometry as `ExpressionGraph`s with `CartesianFrame3DReference` UUID resolution; `krrood_synchronization` parses only `StreamPosition` upfront via `ReceivedMessage` and defers domain payload reconstruction until apply time.
