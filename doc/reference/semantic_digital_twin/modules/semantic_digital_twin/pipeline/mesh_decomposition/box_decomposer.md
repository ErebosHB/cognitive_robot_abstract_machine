[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.pipeline.mesh_decomposition.box_decomposer`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py) (666 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 10 top-level functions, 20 total functions/methods (20 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BoxDecomposer` along with voxel-grid helpers (`FrozenIndexBox`, `FrozenBox`, `clean_occupancy`, `detect_planar_boards`, `deduplicate_index_boxes`, `greedy_merge_boxes`). It voxelizes meshes via `trimesh`, fills cavities/cracks, extracts thin planar board structures first, and greedily merges residual voxels into axis-aligned `Box` collision primitives.

## Contents

- **Top-Level Functions:** [`greedy_merge_boxes`](#greedy_merge_boxes), [`_find_extent`](#_find_extent), [`clean_occupancy`](#clean_occupancy), [`detect_planar_boards`](#detect_planar_boards), [`_detect_boards_along_axis`](#_detect_boards_along_axis), [`_get_slab`](#_get_slab), [`_calculate_fill_ratio`](#_calculate_fill_ratio), [`deduplicate_index_boxes`](#deduplicate_index_boxes), [`_is_redundant_thicker_box`](#_is_redundant_thicker_box), [`subtract_index_boxes_from_occupancy`](#subtract_index_boxes_from_occupancy)
- **Classes:** [`FrozenBox`](#class-frozenbox) (0 methods), [`FrozenIndexBox`](#class-frozenindexbox) (8 methods), [`BoxDecomposer`](#class-boxdecomposer) (2 methods)

## Top-Level Functions

### `greedy_merge_boxes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L194-L230`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L194-L230) (37 LOC)

```python
def greedy_merge_boxes(occupancy: np.ndarray, pitch: float, origin: np.ndarray) -> list[FrozenBox]
```

**Explanation:** Partitions a 3D boolean `occupancy` voxel grid into a set of non-overlapping `FrozenBox` primitives via greedy axis-aligned box growing. Iterating over voxels in `(z, y, x)` order, each occupied voxel is expanded sequentially along X, Y, and Z using `_find_extent` to find the maximal solid cuboid starting at `(x, y, z)`, which is then cleared from a working copy of `occupancy` and converted to world coordinates using `pitch` and `origin`.

**Contract (Docstring):** Greedily merge occupied voxels into boxes.

**Parameters:**
- `occupancy`: `np.ndarray` — The 3D occupancy grid.
- `pitch`: `float` — The size of one voxel.
- `origin`: `np.ndarray` — The 3D origin of the occupancy grid.

**Returns:** `list[FrozenBox]` — A list of FrozenBoxes.

**Implementation Details:**
- Key calls: `range`, `_find_extent`, `FrozenIndexBox`, `boxes.append`, `index_box.to_frozen_box`, `occupancy.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:637 (BoxDecomposer.apply_to_mesh)`

### `_find_extent`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L233-L269`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L233-L269) (37 LOC)

```python
def _find_extent(occupancy: np.ndarray, x: int, y: int, z: int, axis: int, x_limit: int=-1, y_limit: int=-1) -> int
```

**Explanation:** Computes the maximal exclusive end index along a specified `axis` (`0`, `1`, or `2`) for which all voxels in `occupancy` remain occupied starting from `(x, y, z)`. Along axis `0` it scans a 1D run; along axis `1` it checks full X-rows up to `x_limit`; along axis `2` it checks full XY-slabs bounded by `x_limit` and `y_limit`. Used by `greedy_merge_boxes` to grow maximal solid voxel cuboids.

**Contract (Docstring):** Find the extent of a box along a given axis in the occupancy grid.

**Parameters:**
- `occupancy`: `np.ndarray` — The 3D occupancy grid.
- `x`: `int` — The start x-coordinate.
- `y`: `int` — The start y-coordinate.
- `z`: `int` — The start z-coordinate.
- `axis`: `int` — The axis along which to find the extent.
- `x_limit`: `int` = `-1` — The maximum x-coordinate (exclusive) to consider.
- `y_limit`: `int` = `-1` — The maximum y-coordinate (exclusive) to consider.

**Returns:** `int` — The end index (exclusive) along the axis.

**Implementation Details:**
- Key calls: `occupancy[x:x_limit, y1, z].all`, `occupancy[x:x_limit, y:y_limit, z1].all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:219 (greedy_merge_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:218 (greedy_merge_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:217 (greedy_merge_boxes)`

### `clean_occupancy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L272-L305`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L272-L305) (34 LOC)

```python
def clean_occupancy(occupancy: np.ndarray, fill_thin_holes: bool=True) -> np.ndarray
```

**Explanation:** Preprocesses a 3D boolean `occupancy` grid by filling enclosed interior cavities with `scipy.ndimage.binary_fill_holes`. When `fill_thin_holes` is enabled, it additionally labels 6-connected empty components (`connectivity=1`) and fills any empty region whose bounding box spans at most 1 voxel along any axis (`dx <= 1 or dy <= 1 or dz <= 1`), closing thin surface cracks before planar board extraction.

**Contract (Docstring):** Clean the occupancy grid by filling holes.

**Parameters:**
- `occupancy`: `np.ndarray` — The 3D occupancy grid.
- `fill_thin_holes`: `bool` = `True` — Whether to fill 1-voxel thin holes.

**Returns:** `np.ndarray` — The cleaned occupancy grid.

**Implementation Details:**
- Key calls: `cleaned_occupancy.astype`, `enumerate`, `ndimage.find_objects`, `ndimage.label`, `ndimage.generate_binary_structure`, `ndimage.binary_fill_holes`, `occupancy.copy().astype`, `occupancy.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:615 (BoxDecomposer.apply_to_mesh)`

### `detect_planar_boards`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L308-L336`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L308-L336) (29 LOC)

```python
def detect_planar_boards(occupancy: np.ndarray, max_thickness_voxels: int=2, min_span_voxels: int=3, min_fill_ratio: float=0.75) -> list[FrozenIndexBox]
```

**Explanation:** Scans a 3D `occupancy` grid along all three cardinal axes (`0`, `1`, `2`) to collect candidate `FrozenIndexBox` regions representing thin planar boards. For each axis it delegates to `_detect_boards_along_axis` with `max_thickness_voxels`, `min_span_voxels`, and `min_fill_ratio`, concatenating all detected board candidates for subsequent deduplication.

**Contract (Docstring):** Detect planar board-like structures in the occupancy grid.

**Parameters:**
- `occupancy`: `np.ndarray` — The 3D occupancy grid.
- `max_thickness_voxels`: `int` = `2` — Maximum thickness of the board in voxels.
- `min_span_voxels`: `int` = `3` — Minimum span of the board in other dimensions.
- `min_fill_ratio`: `float` = `0.75` — Minimum ratio of occupied voxels to bounding box area.

**Returns:** `list[FrozenIndexBox]` — A list of candidate IndexBoxes.

**Implementation Details:**
- Key calls: `range`, `candidates.extend`, `_detect_boards_along_axis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:620 (BoxDecomposer.apply_to_mesh)`

### `_detect_boards_along_axis`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L339-L409`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L339-L409) (71 LOC)

```python
def _detect_boards_along_axis(occupancy: np.ndarray, axis: int, max_thickness_voxels: int, min_span_voxels: int, min_fill_ratio: float) -> list[FrozenIndexBox]
```

**Explanation:** Detects thin planar board candidates whose thickness lies along `axis` by sliding slabs of thickness `1..max_thickness_voxels` across `occupancy`. Each non-empty slab is projected onto the two orthogonal dimensions (`slab.any(axis=axis)`), partitioned into 2D connected components with `ndimage.label`, and filtered by `min_span_voxels` on both planar extents and `min_fill_ratio` via `_calculate_fill_ratio`. Qualifying components are returned as `FrozenIndexBox` instances via `FrozenIndexBox.create_from_axis_info`.

**Contract (Docstring):** Detect board-like structures along a specific axis.

**Parameters:**
- `occupancy`: `np.ndarray` — The 3D occupancy grid.
- `axis`: `int` — The axis (0, 1, or 2) along which boards are thin.
- `max_thickness_voxels`: `int` — Maximum thickness of the board in voxels.
- `min_span_voxels`: `int` — Minimum span of the board in other dimensions.
- `min_fill_ratio`: `float` — Minimum ratio of occupied voxels to bounding box area.

**Returns:** `list[FrozenIndexBox]` — A list of candidate IndexBoxes.

**Implementation Details:**
- Key calls: `range`, `_get_slab`, `slab.any`, `ndimage.label`, `np.where`, `int`, `other_indices[0].min`, `other_indices[0].max`, `other_indices[1].min`, `other_indices[1].max` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:327 (detect_planar_boards)`

### `_get_slab`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L412-L429`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L412-L429) (18 LOC)

```python
def _get_slab(occupancy: np.ndarray, axis: int, start: int, stop: int) -> np.ndarray
```

**Explanation:** Extract a slab from the occupancy grid along the given axis.

A slab is a 2D slice along the given axis.

**Parameters:**
- `occupancy`: `np.ndarray` — The 3D occupancy grid.
- `axis`: `int` — The axis along which to extract the slab.
- `start`: `int` — The start index.
- `stop`: `int` — The end index.

**Returns:** `np.ndarray` — The extracted slab.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:365 (_detect_boards_along_axis)`

### `_calculate_fill_ratio`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L432-L441`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L432-L441) (10 LOC)

```python
def _calculate_fill_ratio(mask2d: np.ndarray) -> float
```

**Explanation:** Calculate the fill ratio of a 2D mask.

**Parameters:**
- `mask2d`: `np.ndarray` — The 2D mask to check.

**Returns:** `float` — The ratio of filled voxels.

**Implementation Details:**
- Key calls: `float`, `mask2d.mean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:392 (_detect_boards_along_axis)`

### `deduplicate_index_boxes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L444-L499`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L444-L499) (56 LOC)

```python
def deduplicate_index_boxes(candidates: list[FrozenIndexBox], overlap_ratio_threshold: float=0.8) -> list[FrozenIndexBox]
```

**Explanation:** Filters overlapping `FrozenIndexBox` board candidates so that large, thin planar boards take precedence over smaller or thicker redundant detections. Candidates are sorted by descending `planar_area_vox`, ascending `thickness_vox`, and descending `volume_vox`, then greedily kept unless a previously kept box covers at least `overlap_ratio_threshold` of the candidate's volume or `_is_redundant_thicker_box` flags the candidate as a thicker duplicate.

**Contract (Docstring):** Deduplicate IndexBox candidates.

Prefer board candidates with:
1) larger planar area
2) thinner thickness
3) then larger volume

This avoids keeping a too-thick candidate when a thinner candidate covers
the same board.

**Parameters:**
- `candidates`: `list[FrozenIndexBox]` — A list of candidate IndexBoxes.
- `overlap_ratio_threshold`: `float` = `0.8` — The threshold for overlapping boxes to be considered duplicates.

**Returns:** `list[FrozenIndexBox]` — A list of deduplicated IndexBoxes.

**Implementation Details:**
- Key calls: `candidate.volume_vox`, `candidate.intersection_volume_vox`, `_is_redundant_thicker_box`, `kept_boxes.append`, `sorted`, `box.planar_area_vox`, `box.thickness_vox`, `box.volume_vox`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:626 (BoxDecomposer.apply_to_mesh)`

### `_is_redundant_thicker_box`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L502-L530`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L502-L530) (29 LOC)

```python
def _is_redundant_thicker_box(candidate: FrozenIndexBox, previous: FrozenIndexBox, intersection_volume: int) -> bool
```

**Explanation:** Determines whether a `candidate` board box is a redundant thicker version of an already kept `previous` box. It returns `True` when both share the same `thin_axis()`, have planar areas within 90% of each other, the candidate is at least as thick as `previous`, and `intersection_volume` covers at least 60% of the smaller box's voxel volume.

**Contract (Docstring):** Check if the candidate is a redundant thicker box compared to a previous one.

**Parameters:**
- `candidate`: `FrozenIndexBox` — The candidate box to check.
- `previous`: `FrozenIndexBox` — A previously kept box.
- `intersection_volume`: `int` — The volume of intersection between the two boxes.

**Returns:** `bool` — True if the candidate is redundant and thicker.

**Implementation Details:**
- Key calls: `candidate.thickness_vox`, `previous.thickness_vox`, `min`, `candidate.volume_vox`, `previous.volume_vox`, `max`, `previous.planar_area_vox`, `candidate.planar_area_vox`, `candidate.thin_axis`, `previous.thin_axis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:492 (deduplicate_index_boxes)`

### `subtract_index_boxes_from_occupancy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L533-L546`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L533-L546) (14 LOC)

```python
def subtract_index_boxes_from_occupancy(occupancy: np.ndarray, boxes: list[FrozenIndexBox]) -> np.ndarray
```

**Explanation:** Subtract boxes from the occupancy grid.

**Parameters:**
- `occupancy`: `np.ndarray` — The 3D occupancy grid.
- `boxes`: `list[FrozenIndexBox]` — A list of IndexBoxes to subtract.

**Returns:** `np.ndarray` — The occupancy grid with the boxes removed.

**Implementation Details:**
- Key calls: `occupancy.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:634 (BoxDecomposer.apply_to_mesh)`

## Classes

### Class `FrozenBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L15-L44`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L15-L44) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 4 prod, 0 test

A frozen non-oriented box optimized for the BoxDecomposer.

> **Important:**

    Use this only in the context of the BoxDecomposer.
    If you want Boxes for other purposes than this decomposition,
    use the `semantic_digital_twin.world_description.geometry.Box` class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* | X position. |
| `y` | `float` | *(required)* | Y position. |
| `z` | `float` | *(required)* | Z position. |
| `scale` | `Scale` | *(required)* | The size of the box. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FrozenIndexBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L48-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L48-L191) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 12 prod, 0 test

A box defined by voxel indices.

> **Important:**

    Use this only in the context of the BoxDecomposer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x0` | `int` | *(required)* | The start index along the x-axis. |
| `x1` | `int` | *(required)* | The end index along the x-axis. |
| `y0` | `int` | *(required)* | The start index along the y-axis. |
| `y1` | `int` | *(required)* | The end index along the y-axis. |
| `z0` | `int` | *(required)* | The start index along the z-axis. |
| `z1` | `int` | *(required)* | The end index along the z-axis. |

#### `FrozenIndexBox.dims`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L87-L93`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L87-L93) (7 LOC)

```python
def dims(self) -> tuple[int, int, int]
```

**Explanation:** Calculate the dimensions of the box in voxels.

**Returns:** `tuple[int, int, int]` — The dimensions along each axis.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:101 (FrozenIndexBox.volume_vox)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:110 (FrozenIndexBox.thin_axis)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:119 (FrozenIndexBox.thickness_vox)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:128 (FrozenIndexBox.planar_area_vox)`

#### `FrozenIndexBox.volume_vox`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L95-L102`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L95-L102) (8 LOC)

```python
def volume_vox(self) -> int
```

**Explanation:** Calculate the volume of the box in voxels.

**Returns:** `int` — The volume.

**Implementation Details:**
- Key calls: `max`, `self.dims`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:527 (_is_redundant_thicker_box)`

#### `FrozenIndexBox.thin_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L104-L111`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L104-L111) (8 LOC)

```python
def thin_axis(self) -> int
```

**Explanation:** Identify the axis with the smallest dimension.

**Returns:** `int` — The index of the thinnest axis.

**Implementation Details:**
- Key calls: `int`, `np.argmin`, `self.dims`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:515 (_is_redundant_thicker_box)`

#### `FrozenIndexBox.thickness_vox`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L113-L120`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L113-L120) (8 LOC)

```python
def thickness_vox(self) -> int
```

**Explanation:** Calculate the thickness of the box in voxels.

**Returns:** `int` — The smallest dimension.

**Implementation Details:**
- Key calls: `int`, `min`, `self.dims`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:525 (_is_redundant_thicker_box)`

#### `FrozenIndexBox.planar_area_vox`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L122-L129`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L122-L129) (8 LOC)

```python
def planar_area_vox(self) -> int
```

**Explanation:** Calculate the area of the largest face in voxels.

**Returns:** `int` — The planar area.

**Implementation Details:**
- Key calls: `int`, `sorted`, `self.dims`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:516 (_is_redundant_thicker_box)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:517 (_is_redundant_thicker_box)`

#### `FrozenIndexBox.to_frozen_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L131-L148`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L131-L148) (18 LOC)

```python
def to_frozen_box(self, pitch: float, origin: np.ndarray) -> FrozenBox
```

**Explanation:** Convert the index-based box to a metric frozen box.

**Parameters:**
- `pitch`: `float` — The size of one voxel.
- `origin`: `np.ndarray` — The origin of the voxel grid.

**Returns:** `FrozenBox` — The converted box.

**Implementation Details:**
- Key calls: `FrozenBox`, `float`, `Scale`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:226 (greedy_merge_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:631 (BoxDecomposer.apply_to_mesh)`

#### `FrozenIndexBox.intersection_volume_vox`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L150-L161`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L150-L161) (12 LOC)

```python
def intersection_volume_vox(self, other: FrozenIndexBox) -> int
```

**Explanation:** Calculate the intersection volume of this index-based box with another index
based box in voxels.

**Parameters:**
- `other`: `FrozenIndexBox` — The second box.

**Returns:** `int` — The intersection volume.

**Implementation Details:**
- Key calls: `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:483 (deduplicate_index_boxes)`

#### `FrozenIndexBox.create_from_axis_info`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L164-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L164-L191) (28 LOC)

```python
@classmethod
def create_from_axis_info(cls, axis: int, start: int, stop: int, dim1_min: int, dim1_max: int, dim2_min: int, dim2_max: int) -> FrozenIndexBox
```

**Explanation:** Factory classmethod that constructs a `FrozenIndexBox` by mapping a thin-axis slice (`start`, `stop`) and two planar bounding intervals (`dim1_min..dim1_max`, `dim2_min..dim2_max`) into `(x0, x1, y0, y1, z0, z1)` grid coordinates. Depending on whether `axis` is `0`, `1`, or `2`, it places `(start, stop)` into the X, Y, or Z slot respectively, enabling axis-agnostic board detection in `_detect_boards_along_axis`.

**Contract (Docstring):** Create an IndexBox based on axis and coordinates.

**Parameters:**
- `axis`: `int` — The thin axis of the box.
- `start`: `int` — The start index of the thin axis.
- `stop`: `int` — The end index of the thin axis.
- `dim1_min`: `int` — The start index of the first planar dimension.
- `dim1_max`: `int` — The end index of the first planar dimension.
- `dim2_min`: `int` — The start index of the second planar dimension.
- `dim2_max`: `int` — The end index of the second planar dimension.

**Returns:** `FrozenIndexBox` — The created box.

**Implementation Details:**
- Key calls: `FrozenIndexBox`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:398 (_detect_boards_along_axis)`

### Class `BoxDecomposer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L550-L666`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L550-L666) | **Bases:** `MeshDecomposer` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

Decompose a mesh into boxes using voxelization.

This is very efficient and works well for blocky furniture. Blocky furniture is
furniture that has many box-shaped parts, e.g. IKEA shelves.

This works poorly for non-blocky furniture.

A board in this context is something like a board (the supporting surfaces that hold
books) in a bookshelf.

The algorithm works by first voxelizing the mesh and removing thin voxel cracks.
Next, it detects planar boards and then for each axis (X, Y, Z):

Extract thin slabs (1–N voxels thick) Deduplicate boards Remove overlapping
duplicates, preferring thinner boards. Merge leftovers

The results are that large planar structures (shelves, walls) become clean single
boxes, while smaller details are handled separately.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `voxel_size` | `float` | `0.02` | Voxel size in mesh units. |
| `fill_thin_holes` | `bool` | `True` | Whether to fill 1-voxel cracks/voids or not. |
| `max_thickness_vox` | `int` | `2` | Maximum board thickness in voxels. |
| `min_span_vox` | `int` | `3` | Threshold for keeping boards. |
| `min_fill_ratio` | `float` | `0.75` | Minimum ratio of occupied voxels to bounding box area. |
| `overlap_threshold` | `float` | `0.8` | Overlap threshold at which two boards are merged into one. |

#### `BoxDecomposer.apply_to_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L602-L654`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L602-L654) (53 LOC)

```python
def apply_to_mesh(self, mesh: Mesh) -> list[Box]
```

**Explanation:** Decomposes a `Mesh` into a list of axis-aligned `Box` collision primitives in the mesh's `reference_frame`. It voxelizes and fills `mesh.mesh` at `self.voxel_size`, cleans cavities with `clean_occupancy`, extracts and deduplicates planar boards via `detect_planar_boards` and `deduplicate_index_boxes`, subtracts those boards from the occupancy grid, and covers remaining voxels with `greedy_merge_boxes` before converting all `FrozenBox` results into `Box` shapes.

**Contract (Docstring):** Decompose a mesh into boxes.

**Parameters:**
- `mesh`: `Mesh` — The mesh to decompose.

**Returns:** `list[Box]` — A list of Box objects.

**Implementation Details:**
- Key calls: `Box`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `greedy_merge_boxes`, `subtract_index_boxes_from_occupancy`, `box.to_frozen_box`, `deduplicate_index_boxes`, `detect_planar_boards`, `clean_occupancy`, `np.asarray`, `voxelized.matrix.astype` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:657 (BoxDecomposer.apply_to_mesh_and_save)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:256 (DecomposerWatchingTheCache.apply_to_mesh_and_save)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:280 (test_a_decomposition_appears_in_the_cache_only_once_it_is_finished)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:327 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:375 (ConvexHullDecomposer.apply_to_mesh_and_save)`

#### `BoxDecomposer.apply_to_mesh_and_save`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:L656-L666`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py#L656-L666) (11 LOC)

```python
def apply_to_mesh_and_save(self, mesh: Mesh, output_path: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh_and_save`):** Apply the mesh decomposition to a given mesh and write the decomposed result
directly to `output_path` (an .obj file).

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `mesh`: `Mesh`
- `output_path`: `str`

**Returns:** `str` — Returns `output_path`.

**Implementation Details:**
- Key calls: `trimesh.Scene(trimesh_boxes).export`, `trimesh.Scene`, `trimesh.creation.box`, `box_mesh.apply_transform`, `box.origin.to_np`, `trimesh_boxes.append`, `self.apply_to_mesh`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh_and_save) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh_and_save`
