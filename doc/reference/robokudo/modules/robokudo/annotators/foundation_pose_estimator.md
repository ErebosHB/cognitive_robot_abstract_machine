[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.foundation_pose_estimator`

- **Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py) (180 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (5 active, 0 test-only, 1 unreferenced)

## Overview

Wraps the NVIDIA TensorRT-backed FoundationPose runtime (`robokudo_foundation_pose_tensorrt`) in `FoundationPoseEstimator` to provide mesh selection, initial 6D pose estimation, and frame-to-frame pose tracking from RGB-D observations and binary object masks. Includes synthetic warm-up observations (`warm_up_object_observation`) to initialize CUDA/TensorRT kernels prior to live inference.

> **Module docstring:** FoundationPose running on the GPU, inside the RoboKudo process.

> **Note:**
    Needs the ROS package `robokudo_foundation_pose_tensorrt` of `cram_ros2_packages`,
    built with a CUDA compiler and the `tensorrt-cu12` wheel of the active environment.

## Contents

- **Classes:** [`EnginePrecision`](#class-engineprecision) (0 methods), [`FoundationPoseEstimator`](#class-foundationposeestimator) (6 methods)

## Classes

### Class `EnginePrecision`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L38-L51`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L38-L51) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Floating point precision the TensorRT engines compute in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FoundationPoseEstimator`

**Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L58-L180`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L58-L180) | **Bases:** `MeshBasedPoseEstimator` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 7 test

FoundationPose with its refine and score networks running as TensorRT engines.

Missing engines are built on construction, once per GPU and TensorRT version, which
takes a few minutes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `precision` | `EnginePrecision` | `EnginePrecision.FP16` | Precision of the refine and score engines. |
| `refine_iterations` | `int` | `3` | Refinement steps of a pose estimate; fewer are faster but less accurate. |
| `track_iterations` | `int` | `2` | Refinement steps when tracking a pose. |
| `usable_depth_range` | `CameraRange` | `field(default_factory=lambda: CameraRange(minimum_distance=0.1, maximum_distance=4.0))` | Depth measurements outside this range are ignored. |
| `foundation_pose` | `FoundationPose` | `field(init=False, repr=False)` | The estimator holding the engines and the loaded meshes on the GPU. |

#### `FoundationPoseEstimator.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L93-L104`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L93-L104) (12 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Load the engines of `precision`, building them first if they are missing.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.foundation_pose`
- Key calls: `FoundationPose`, `ensure_engines`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FoundationPoseEstimator.load_meshes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L106-L120`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L106-L120) (15 LOC)

```python
def load_meshes(self, *, mesh_files: list[Path]) -> None
```

**Explanation:** Like `MeshBasedPoseEstimator.load_meshes`, and also run a first estimate and
track, since the first TensorRT inferences are slow.

**Parameters:**
- `mesh_files`: `list[Path]` — Mesh files in meters, each holding a single mesh.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.track_pose`, `self.estimate_pose`, `self.select_mesh`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.object_pose_estimator.MeshBasedPoseEstimator.load_meshes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.object_pose_estimator.MeshBasedPoseEstimator.load_meshes`
- Test references: `test/robokudo_test/test_foundation_pose_estimator.py:97 (plate)`

#### `FoundationPoseEstimator.select_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L122-L123`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L122-L123) (2 LOC)

```python
def select_mesh(self, *, mesh_file: Path) -> None
```

**Explanation (Inherited from `robokudo.annotators.object_pose_estimator.MeshBasedPoseEstimator.select_mesh`):** Use a mesh for the following pose estimates and tracks.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `mesh_file`: `Path` — Mesh file in meters, holding a single mesh.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.foundation_pose.set_mesh`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.object_pose_estimator.MeshBasedPoseEstimator.select_mesh`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:112 (FoundationPoseEstimator.load_meshes)`
- Test references: `test/robokudo_test/test_foundation_pose_estimator.py:98 (plate)`

#### `FoundationPoseEstimator.estimate_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L125-L136`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L125-L136) (12 LOC)

```python
def estimate_pose(self, *, object_observation: ObjectObservation) -> Pose | None
```

**Explanation (Inherited from `robokudo.annotators.object_pose_estimator.ObjectPoseEstimator.estimate_pose`):** Estimate the pose of an object without prior knowledge.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `object_observation`: `ObjectObservation` — The object to estimate the pose of.

**Returns:** `Pose | None` — The pose of the object, or `None` if the observation holds no depth measurement of the object.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `self.foundation_pose.estimate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `robokudo.annotators.object_pose_estimator.ObjectPoseEstimator.estimate_pose`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:116 (FoundationPoseEstimator.load_meshes)`
- Test references: `test/robokudo_test/test_foundation_pose_estimator.py:111 (test_plate_is_posed_on_the_plane_at_its_mask)`, `test/robokudo_test/test_foundation_pose_estimator.py:126 (test_tracking_an_unmoved_plate_keeps_its_position)`

#### `FoundationPoseEstimator.track_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L138-L150`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L138-L150) (13 LOC)

```python
def track_pose(self, *, object_observation: ObjectObservation, previous_pose: Pose) -> Pose
```

**Explanation (Inherited from `robokudo.annotators.object_pose_estimator.ObjectPoseEstimator.track_pose`):** Refine a known pose of an object to an observation of the object that moved a
little since.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `object_observation`: `ObjectObservation` — The object to track.
- `previous_pose`: `Pose` — The pose of the object before it moved.

**Returns:** `Pose` — The refined pose of the object.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `self.foundation_pose.track`, `previous_pose.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.object_pose_estimator.ObjectPoseEstimator.track_pose`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:118 (FoundationPoseEstimator.load_meshes)`
- Test references: `test/robokudo_test/test_foundation_pose_estimator.py:128 (test_tracking_an_unmoved_plate_keeps_its_position)`

#### `FoundationPoseEstimator.warm_up_object_observation`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/foundation_pose_estimator.py:L153-L180`](../../../../../../robokudo/src/robokudo/annotators/foundation_pose_estimator.py#L153-L180) (28 LOC)

```python
@classproperty
def warm_up_object_observation(cls) -> ObjectObservation
```

**Explanation:** Class property constructing a deterministic synthetic `ObjectObservation` consisting of a black 640x480 RGB image, a constant 0.5 m float32 depth plane, a centered 500 px focal-length `PinholeCameraModel`, and an 80x80 central boolean object mask. Used during `FoundationPoseEstimator` startup to warm up TensorRT/CUDA engines before real sensor frames arrive.

**Contract (Docstring):** A square object in the center of a black VGA image of a plane half a meter away.

**Returns:** `ObjectObservation`

**Implementation Details:**
- Key calls: `ObjectObservation`, `ColorAndDepthFrame`, `numpy.zeros`, `numpy.full`, `PinholeCameraModel`, `Point2`, `float`, `CameraResolution`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:115 (FoundationPoseEstimator.load_meshes)`
- Test references: `test/robokudo_test/test_foundation_pose_estimator.py:49 (PlateOnPlane)`
