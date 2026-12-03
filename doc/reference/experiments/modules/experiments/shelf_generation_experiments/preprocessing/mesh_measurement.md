[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.shelf_generation_experiments.preprocessing.mesh_measurement`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py) (158 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Measures cached Sage10k PLY meshes lazily via `trimesh` (`MeshMeasurements`, `CorrectedPosition`) to convert raw dataset local origins into true horizontal bounding-box centers rotated by object yaw, and to obtain shelf base/top z-extents with memoization across shared `source_id` assets.

## Contents

- **Classes:** [`CorrectedPosition`](#class-correctedposition) (0 methods), [`MeshMeasurements`](#class-meshmeasurements) (5 methods)

## Classes

### Class `CorrectedPosition`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:L15-L30`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py#L15-L30) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 0 test

An object's horizontal position after the mesh-centring correction, with the
provenance of that position.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `Point2` | *(required)* | The object's position in world coordinates. |
| `is_mesh_corrected` | `bool` | *(required)* | Whether `position` is the mesh's measured bounding-box centre rather than the dataset's unmodified recorded position. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MeshMeasurements`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:L34-L158`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py#L34-L158) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 21 test

Measures cached meshes, so an object's recorded position can be corrected onto its
mesh's true horizontal centre and a shelf's real base and top can be located.

A sage10k object's recorded position is its mesh's local origin, which the dataset
does not guarantee to be that mesh's centre -- much as a room's recorded position is
its lower-left corner.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source_id_to_path` | `dict[str, Path]` | *(required)* | Maps a mesh's source id to the cached scene directory holding it, as returned by `experiments.shelf_generation_experiments.utils.build_source_id_to_path`. |
| `_bounds_by_source_id` | `dict[str, VolumetricBoundingBox \| None]` | `field(default_factory=dict)` | Memoizes each measured mesh, since many objects share one asset.  `None` records that a mesh was not available to measure. |

#### `MeshMeasurements.measured_mesh_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:L60-L64`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py#L60-L64) (5 LOC)

```python
@property
def measured_mesh_count(self) -> int
```

**Explanation:** How many distinct meshes were actually loaded and measured.

**Returns:** `int` — Returns `sum((bounds is not None for bounds in self._bounds_by_source_id.values()))`.

**Implementation Details:**
- Key calls: `sum`, `self._bounds_by_source_id.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1086 (Sage10kPreprocessingRun._process_room_shard)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:370 (test_mesh_is_measured_once_per_source_id)`

#### `MeshMeasurements.corrected_position`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:L66-L98`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py#L66-L98) (33 LOC)

```python
def corrected_position(self, source_id: str, position: Point2, yaw_degrees: float) -> CorrectedPosition
```

**Explanation:** Shifts a raw Sage10k object's world-frame `Point2` `position` onto the true horizontal center of its PLY mesh bounding box. Looks up memoized `bounds(source_id)` (returning the unmodified position with `is_mesh_corrected=False` when uncached), computes the local `(min+max)/2` xy offset, rotates it by `yaw_degrees` into world axes via `HomogeneousTransformationMatrix`, and returns `CorrectedPosition(..., is_mesh_corrected=True)`.

**Contract (Docstring):** Correct *position* onto the true centre of *source_id*'s mesh.

Falls back to *position* unchanged, flagged as uncorrected, when the mesh is not
cached locally, so preprocessing still runs on a partial mesh cache without
silently passing off uncorrected data as corrected.

**Parameters:**
- `source_id`: `str` — Identifies the object's mesh asset.
- `position`: `Point2` — The object's recorded world position.
- `yaw_degrees`: `float` — The object's own yaw, which the mesh-local offset is rotated by to reach world axes.

**Returns:** `CorrectedPosition` — The corrected position and whether the mesh supplied it.

**Implementation Details:**
- Key calls: `CorrectedPosition`, `Point2`, `local_offset.transform`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `math.radians`, `self.bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:140 (PreprocessedObject.from_sage10k_object)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:294 (test_position_is_corrected_to_the_meshs_bounding_box_center)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:332 (test_position_correction_is_rotated_by_the_objects_own_yaw)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:348 (test_position_falls_back_to_the_recorded_one_without_a_cached_mesh)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:366 (test_mesh_is_measured_once_per_source_id)`

#### `MeshMeasurements.bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:L100-L109`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py#L100-L109) (10 LOC)

```python
def bounds(self, source_id: str) -> VolumetricBoundingBox | None
```

**Explanation:** The measurements of *source_id*'s mesh, loading it on first request.

**Parameters:**
- `source_id`: `str` — Identifies the mesh asset to measure.

**Returns:** `VolumetricBoundingBox | None` — The mesh's measurements, or `None` when it is not cached.

**Implementation Details:**
- Key calls: `self._measure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:82 (MeshMeasurements.corrected_position)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:278 (ShelfContents.shelf_bounds)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:540 (ShelfExtractor._object_bottom)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:312 (test_measured_bounds_fields_are_ordinary_floats)`

#### `MeshMeasurements._measure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:L111-L120`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py#L111-L120) (10 LOC)

```python
def _measure(self, source_id: str) -> VolumetricBoundingBox | None
```

**Explanation:** Load *source_id*'s mesh and measure its bounding box.

**Parameters:**
- `source_id`: `str` — Identifies the mesh asset to measure.

**Returns:** `VolumetricBoundingBox | None` — The mesh's measurements, or `None` when it is not cached.

**Implementation Details:**
- Key calls: `MeshMeasurements._load_mesh_bounds`, `self.source_id_to_path.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:108 (MeshMeasurements.bounds)`

#### `MeshMeasurements._load_mesh_bounds`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:L123-L158`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py#L123-L158) (36 LOC)

```python
@staticmethod
def _load_mesh_bounds(source_id: str, scene_directory: Path | None) -> VolumetricBoundingBox | None
```

**Explanation:** Loads `{scene_directory}/objects/{source_id}.ply` using `trimesh.load(..., process=False)` and converts its `mesh.bounds` NumPy scalars explicitly to Python `float`s inside a `VolumetricBoundingBox` (preventing PostgreSQL repr serialization failures on NumPy scalars), returning `None` when `scene_directory` is `None`.

**Contract (Docstring):** Load and measure *source_id*'s mesh from *scene_directory*.

A staticmethod purely for symmetry with the rest of this class's read-only
helpers; it needs no `self`.

**Parameters:**
- `source_id`: `str` — Identifies the mesh asset to measure.
- `scene_directory`: `Path | None` — The cached scene directory holding the mesh, or `None` when it is not cached locally.

**Returns:** `VolumetricBoundingBox | None` — The mesh's measurements, or `None` when it is not cached.

**Implementation Details:**
- Key calls: `VolumetricBoundingBox`, `float`, `HomogeneousTransformationMatrix`, `trimesh.load`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/mesh_measurement.py:118 (MeshMeasurements._measure)`
