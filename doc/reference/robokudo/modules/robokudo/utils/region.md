[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.region`

- **Source:** [`robokudo/src/robokudo/utils/region.py`](../../../../../../robokudo/src/robokudo/utils/region.py) (129 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 5 top-level functions, 5 total functions/methods (4 active, 0 test-only, 1 unreferenced)

## Overview

Provides `semantic_digital_twin` `Region` spatial helpers for RoboKudo: world-frame and camera-frame Open3D OBB extraction (`_box_obb_from_shape`, `region_obb`, `region_obb_in_camera_coordinates`), `region_pose_annotation`, and optional ROS `MarkerArray` visualization (`region_marker_array`).

> **Module docstring:** SDT Region helpers for RoboKudo.

This module provides utilities to:
- Normalize region naming
- Compute region poses and OBBs
- Convert regions to annotations/markers

## Contents

- **Top-Level Functions:** [`_box_obb_from_shape`](#_box_obb_from_shape), [`region_obb`](#region_obb), [`region_obb_in_camera_coordinates`](#region_obb_in_camera_coordinates), [`region_pose_annotation`](#region_pose_annotation), [`region_marker_array`](#region_marker_array)

## Top-Level Functions

### `_box_obb_from_shape`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/region.py:L25-L51`](../../../../../../robokudo/src/robokudo/utils/region.py#L25-L51) (27 LOC)

```python
def _box_obb_from_shape(box: Box, world_T_region: HomogeneousTransformationMatrix) -> o3d.geometry.OrientedBoundingBox
```

**Explanation:** Constructs an Open3D `OrientedBoundingBox` in world coordinates for a single `semantic_digital_twin` `Box` geometry inside a `Region`. Composes `world_T_region @ box.origin`, extracts the 3D center, 3x3 rotation matrix, and `(scale.x, scale.y, scale.z)` extents as float column vectors, and returns the resulting `OrientedBoundingBox`.

**Contract (Docstring):** Build an OBB for a single SDT Box shape.

**Parameters:**
- `box`: `Box`
- `world_T_region`: `HomogeneousTransformationMatrix`

**Returns:** `o3d.geometry.OrientedBoundingBox`

**Implementation Details:**
- Key calls: `o3d.geometry.OrientedBoundingBox`, `np.array([box.scale.x, box.scale.y, box.scale.z], dtype=float).reshape(3, 1).astype`, `np.array([box.scale.x, box.scale.y, box.scale.z], dtype=float).reshape`, `np.array`, `world_T_box.rotation_matrix.to_np().astype`, `world_T_box.rotation_matrix.to_np`, `center_np.reshape(3, 1).astype`, `center_np.reshape`, `world_T_box.position.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/region.py:69 (region_obb)`

### `region_obb`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/region.py:L54-L83`](../../../../../../robokudo/src/robokudo/utils/region.py#L54-L83) (30 LOC)

```python
def region_obb(region: Region, world: World | None=None) -> o3d.geometry.OrientedBoundingBox
```

**Explanation:** Computes a world-frame Open3D `OrientedBoundingBox` enclosing a `semantic_digital_twin` `Region`. Takes a fast exact path via `_box_obb_from_shape` when `region.area` consists of a single `Box`; otherwise copies `region.area.combined_mesh` (raising `ValueError` if empty), transforms its vertices by `region.global_transform`, and fits a tight OBB via `OrientedBoundingBox.create_from_points`.

**Contract (Docstring):** Return an OBB for the region in world coordinates.

Strategy:
- If a single Box shape exists, build directly from its scale and pose.
- Otherwise, fall back to combined mesh or bounding boxes.

**Parameters:**
- `region`: `Region`
- `world`: `World | None` = `None`

**Returns:** `o3d.geometry.OrientedBoundingBox`

**Implementation Details:**
- Key calls: `o3d.geometry.OrientedBoundingBox.create_from_points`, `o3d.utility.Vector3dVector`, `mesh.apply_transform`, `world_T_region.to_np`, `mesh.copy`, `ValueError`, `len`, `isinstance`, `_box_obb_from_shape`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/region.py:94 (region_obb_in_camera_coordinates)`
- Test references: `test/robokudo_test/test_utils_region.py:51 (TestUtilsRegion.test_region_obb)`

### `region_obb_in_camera_coordinates`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/region.py:L86-L103`](../../../../../../robokudo/src/robokudo/utils/region.py#L86-L103) (18 LOC)

```python
def region_obb_in_camera_coordinates(world: World, region: Region, world_T_camera: np.ndarray | HomogeneousTransformationMatrix) -> o3d.geometry.OrientedBoundingBox
```

**Explanation:** Transform region OBB to camera frame using world_to_camera matrix.

**Parameters:**
- `world`: `World`
- `region`: `Region`
- `world_T_camera`: `np.ndarray | HomogeneousTransformationMatrix`

**Returns:** `o3d.geometry.OrientedBoundingBox` — Returns `obb`.

**Implementation Details:**
- Key calls: `obb.translate`, `obb.rotate`, `isinstance`, `world_T_camera.rotation_matrix.to_np`, `world_T_camera.position.to_np`, `region_obb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/location.py:109 (LocationAnnotator.add_location_in_object_hypotheses)`, `robokudo/src/robokudo/annotators/region_filter.py:142 (RegionFilter.compute)`, `robokudo/src/robokudo/annotators/world_visualizer.py:113 (WorldVisualizer.compute)`
- Test references: `test/robokudo_test/test_utils_region.py:68 (TestUtilsRegion.test_region_obb_in_camera_coordinates)`

### `region_pose_annotation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/region.py:L106-L114`](../../../../../../robokudo/src/robokudo/utils/region.py#L106-L114) (9 LOC)

```python
def region_pose_annotation(region: Region) -> robokudo.types.annotation.PoseAnnotation
```

**Explanation:** Create a PoseAnnotation from the region's global pose.

**Parameters:**
- `region`: `Region`

**Returns:** `robokudo.types.annotation.PoseAnnotation` — Returns `pose`.

**Implementation Details:**
- Key calls: `T.quaternion.to_np().tolist`, `T.quaternion.to_np`, `T.position.to_np().tolist`, `T.position.to_np`, `robokudo.types.annotation.PoseAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/region_filter.py:145 (RegionFilter.compute)`
- Test references: `test/robokudo_test/test_utils_region.py:78 (TestUtilsRegion.test_region_pose_annotation)`

### `region_marker_array`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/region.py:L117-L129`](../../../../../../robokudo/src/robokudo/utils/region.py#L117-L129) (13 LOC)

```python
def region_marker_array(regions: Iterable[Region], highlighted: Iterable[str] | None=None, highlight_color: tuple[float, float, float]=(0.0, 1.0, 0.0), default_color: tuple[float, float, float]=(0.0, 0.0, 0.7))
```

**Explanation:** Optional helper for visualization markers.

This can replace BaseSemanticMap.publish_visualization_markers.

**Parameters:**
- `regions`: `Iterable[Region]`
- `highlighted`: `Iterable[str] | None` = `None`
- `highlight_color`: `tuple[float, float, float]` = `(0.0, 1.0, 0.0)`
- `default_color`: `tuple[float, float, float]` = `(0.0, 0.0, 0.7)`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
