[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.object_pose_estimator`

- **Source:** [`robokudo/src/robokudo/annotators/object_pose_estimator.py`](../../../../../../robokudo/src/robokudo/annotators/object_pose_estimator.py) (76 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract pose estimation contracts `ObjectPoseEstimator` (`estimate_pose`, `track_pose`) and `MeshBasedPoseEstimator` (`load_meshes`, `select_mesh`). Decouples `FoundationPoseAnnotator` from concrete TensorRT/GPU inference backends.

> **Module docstring:** Models that estimate and track object poses, with or without the mesh of the object.

## Contents

- **Classes:** [`ObjectPoseEstimator`](#class-objectposeestimator) (2 methods), [`MeshBasedPoseEstimator`](#class-meshbasedposeestimator) (2 methods)

## Classes

### Class `ObjectPoseEstimator`

**Source:** [`robokudo/src/robokudo/annotators/object_pose_estimator.py:L24-L50`](../../../../../../robokudo/src/robokudo/annotators/object_pose_estimator.py#L24-L50) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 4 test

Estimates and tracks the pose of an object in the camera frame.

#### `ObjectPoseEstimator.estimate_pose`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_pose_estimator.py:L30-L37`](../../../../../../robokudo/src/robokudo/annotators/object_pose_estimator.py#L30-L37) (8 LOC)

```python
@abstractmethod
def estimate_pose(self, *, object_observation: ObjectObservation) -> Pose | None
```

**Explanation:** Estimate the pose of an object without prior knowledge.

**Parameters:**
- `object_observation`: `ObjectObservation` — The object to estimate the pose of.

**Returns:** `Pose | None` — The pose of the object, or `None` if the observation holds no depth measurement of the object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `robokudo.annotators.foundation_pose_estimator.FoundationPoseEstimator.estimate_pose`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1013 (FoundationPoseAnnotator.object_pose)`
- Test references: `test/robokudo_test/test_foundation_pose.py:146 (test_mesh_based_pose_estimator_has_to_load_and_select_meshes)`

#### `ObjectPoseEstimator.track_pose`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_pose_estimator.py:L40-L50`](../../../../../../robokudo/src/robokudo/annotators/object_pose_estimator.py#L40-L50) (11 LOC)

```python
@abstractmethod
def track_pose(self, *, object_observation: ObjectObservation, previous_pose: Pose) -> Pose
```

**Explanation:** Refine a known pose of an object to an observation of the object that moved a
little since.

**Parameters:**
- `object_observation`: `ObjectObservation` — The object to track.
- `previous_pose`: `Pose` — The pose of the object before it moved.

**Returns:** `Pose` — The refined pose of the object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `robokudo.annotators.foundation_pose_estimator.FoundationPoseEstimator.track_pose`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1003 (FoundationPoseAnnotator.object_pose)`
- Test references: `test/robokudo_test/test_foundation_pose.py:147 (test_mesh_based_pose_estimator_has_to_load_and_select_meshes)`

### Class `MeshBasedPoseEstimator`

**Source:** [`robokudo/src/robokudo/annotators/object_pose_estimator.py:L54-L76`](../../../../../../robokudo/src/robokudo/annotators/object_pose_estimator.py#L54-L76) | **Bases:** `ObjectPoseEstimator`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 8 test

An object pose estimator that needs the mesh of the object.

Estimates and tracks refer to the selected mesh, whose frame is the frame of the
object.

#### `MeshBasedPoseEstimator.load_meshes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_pose_estimator.py:L63-L68`](../../../../../../robokudo/src/robokudo/annotators/object_pose_estimator.py#L63-L68) (6 LOC)

```python
@abstractmethod
def load_meshes(self, *, mesh_files: list[Path]) -> None
```

**Explanation:** Load meshes so that selecting any of them with `select_mesh` is immediate.

**Parameters:**
- `mesh_files`: `list[Path]` — Mesh files in meters, each holding a single mesh.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `robokudo.annotators.foundation_pose_estimator.FoundationPoseEstimator.load_meshes`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:839 (FoundationPoseAnnotator.__post_init__)`
- Test references: `test/robokudo_test/test_foundation_pose.py:140 (test_pose_estimator_can_exist_without_meshes)`, `test/robokudo_test/test_foundation_pose.py:148 (test_mesh_based_pose_estimator_has_to_load_and_select_meshes)`

#### `MeshBasedPoseEstimator.select_mesh`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_pose_estimator.py:L71-L76`](../../../../../../robokudo/src/robokudo/annotators/object_pose_estimator.py#L71-L76) (6 LOC)

```python
@abstractmethod
def select_mesh(self, *, mesh_file: Path) -> None
```

**Explanation:** Use a mesh for the following pose estimates and tracks.

**Parameters:**
- `mesh_file`: `Path` — Mesh file in meters, holding a single mesh.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `robokudo.annotators.foundation_pose_estimator.FoundationPoseEstimator.select_mesh`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:999 (FoundationPoseAnnotator.object_pose)`
- Test references: `test/robokudo_test/test_foundation_pose.py:141 (test_pose_estimator_can_exist_without_meshes)`, `test/robokudo_test/test_foundation_pose.py:149 (test_mesh_based_pose_estimator_has_to_load_and_select_meshes)`
