[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.fbx`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py) (240 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FBXParser`, `FBXGlobalSettings`, and `CoordinateAxis` to load Autodesk FBX scene hierarchies, transform mesh vertices from FBX coordinate axes (centimeters) into Semantic Digital Twin's meter-scale frame, and construct a `World` of `Body` and `FixedConnection` entities.

## Contents

- **Classes:** [`CoordinateAxis`](#class-coordinateaxis) (2 methods), [`FBXGlobalSettings`](#class-fbxglobalsettings) (2 methods), [`FBXParser`](#class-fbxparser) (2 methods)

## Classes

### Class `CoordinateAxis`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L26-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L26-L60) | **Bases:** `Enum` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 3 test

Enum for coordinate axes with direction.

The value is a tuple of (axis_index, sign), where axis_index is 0 for X, 1 for Y,
and 2 for Z, and sign is 1 for positive direction and -1 for negative direction.

#### `CoordinateAxis.from_fbx`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L42-L51`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L42-L51) (10 LOC)

```python
@classmethod
def from_fbx(cls, axis_value: int, sign: int) -> CoordinateAxis
```

**Explanation:** Map FBX axis index + sign into a CoordinateAxis enum.

**Parameters:**
- `axis_value`: `int`
- `sign`: `int`

**Returns:** `CoordinateAxis` — Returns `member`.

**Implementation Details:**
- Key calls: `UnsupportedFBXAxis`
- Raises: `UnsupportedFBXAxis` (If the index and sign name no axis.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:96 (FBXGlobalSettings.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:101 (FBXGlobalSettings.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:106 (FBXGlobalSettings.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_fbx.py:12 (test_axis_from_fbx_settings)`, `test/semantic_digital_twin_test/test_adapters/test_fbx.py:18 (test_axis_that_does_not_exist_is_rejected)`

#### `CoordinateAxis.to_vector`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L53-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L53-L60) (8 LOC)

```python
def to_vector(self) -> np.ndarray
```

**Explanation:** Convert the CoordinateAxis to a 3D unit vector.

**Returns:** `np.ndarray` — Returns `v`.

**Implementation Details:**
- Key calls: `float`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:116 (FBXGlobalSettings.get_semantic_digital_twin_T_fbx)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:117 (FBXGlobalSettings.get_semantic_digital_twin_T_fbx)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:118 (FBXGlobalSettings.get_semantic_digital_twin_T_fbx)`

### Class `FBXGlobalSettings`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L64-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L64-L125) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Class to handle FBX global settings, particularly the coordinate system.

This class extracts the up, front, and coordinate axes from the FBX file and
provides a method to get the transformation matrix from FBX to Semantic Digital Twin
coordinate system.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fbx_loader` | `fbxloader.FBXLoader` | *(required)* | The FBXLoader instance containing the loaded FBX file. |
| `up_axis` | `CoordinateAxis` | `field(init=False)` | The up axis of the FBX file. |
| `front_axis` | `CoordinateAxis` | `field(init=False)` | The front axis of the FBX file. |
| `coord_axis` | `CoordinateAxis` | `field(init=False)` | The final, third axis of the FBX file, called the coordinate axis. |

#### `FBXGlobalSettings.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L93-L109`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L93-L109) (17 LOC)

```python
def __post_init__(self)
```

**Explanation:** Extracts the FBX coordinate system definition from `self.fbx_loader.fbxtree['GlobalSettings']` during dataclass initialization. It converts the `UpAxis`, `FrontAxis`, and `CoordAxis` integer values and their corresponding sign fields into `CoordinateAxis` instances stored on `up_axis`, `front_axis`, and `coord_axis` for computing the FBX-to-SDT coordinate transform.

**Implementation Details:**
- Mutates state: `self.coord_axis`, `self.front_axis`, `self.up_axis`
- Key calls: `CoordinateAxis.from_fbx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FBXGlobalSettings.get_semantic_digital_twin_T_fbx`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L111-L125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L111-L125) (15 LOC)

```python
def get_semantic_digital_twin_T_fbx(self) -> np.ndarray
```

**Explanation:** Get the transformation matrix from FBX to Semantic Digital Twin coordinate
system.

**Returns:** `np.ndarray` — Returns `M`.

**Implementation Details:**
- Key calls: `np.eye`, `np.column_stack`, `self.up_axis.to_vector`, `self.coord_axis.to_vector`, `self.front_axis.to_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:177 (FBXParser.create_world)`

### Class `FBXParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L129-L240`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L129-L240) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 9 test

Adapter for FBX files.

#### `FBXParser.transform_vertices`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L135-L168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L135-L168) (34 LOC)

```python
@staticmethod
def transform_vertices(fbx_vertices: np.ndarray, semantic_digital_twin_T_fbx: np.ndarray) -> np.ndarray
```

**Explanation:** Transforms an `(N, 3)` array of FBX mesh vertices into the Semantic Digital Twin coordinate frame using a `4x4` `semantic_digital_twin_T_fbx` matrix. It validates both input array shapes (raising `UnexpectedArrayShape` on mismatch), appends a homogeneous column of ones, right-multiplies by `np.linalg.inv(semantic_digital_twin_T_fbx)`, and returns the resulting `(N, 3)` Cartesian coordinates.

**Contract (Docstring):** Transform vertices from FBX coordinate system to Semantic Digital Twin
coordinate system.

**Parameters:**
- `fbx_vertices`: `np.ndarray`
- `semantic_digital_twin_T_fbx`: `np.ndarray`

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.linalg.inv`, `np.hstack`, `np.ones`, `UnexpectedArrayShape`, `list`
- Raises: `UnexpectedArrayShape` (If the vertices are not an (N, 3) array or the transformation is not a 4x4 matrix.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:192 (FBXParser.create_world)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_fbx.py:24 (test_vertices_that_are_not_three_dimensional_are_rejected)`, `test/semantic_digital_twin_test/test_adapters/test_fbx.py:31 (test_transformation_that_is_not_homogeneous_is_rejected)`

#### `FBXParser.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:L170-L240`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py#L170-L240) (71 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Loads an FBX file via `fbxloader.FBXLoader` and builds a `World` containing one `Body` per `Object3D` node inside a `world.modify_world()` block. For each `Object3D`, it extracts its null-terminated model name, transforms every child `FBXMesh`'s vertices via `transform_vertices` scaled from centimeters to meters (`/ 100`), attaches the resulting `trimesh.Trimesh` shapes as both collision and visual geometry, and then connects each non-root body to its parent `Body` with a `FixedConnection` using `obj.matrix`.

**Returns:** `World` — A world holding one body for every object in the FBX file.

**Implementation Details:**
- Key calls: `world.modify_world`, `fbx.objects.items`, `type`, `fbx.fbxtree['Objects']['Model'][obj_id]['attrName'].split`, `isinstance`, `self.transform_vertices`, `Mesh.from_trimesh`, `HomogeneousTransformationMatrix`, `trimesh.Trimesh`, `meshes.append` (+14 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Overrides: `semantic_digital_twin.adapters.mesh.MeshParser.create_world`, `semantic_digital_twin.world_source.WorldSource.create_world`
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:119 (parse_fbx_file_to_world_mapping_daos)`
- Test references: `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:83 (PipelineTestCase.test_center_local_geometry_and_preserve_world_pose)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:120 (PipelineTestCase.test_body_replace)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:155 (PipelineTestCase.test_dresser_from_body)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:164 (PipelineTestCase.test_drawer_from_body)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:173 (PipelineTestCase.test_door_from_body)`
