[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.collision_checking.pybullet_collision_detector`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py) (524 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 14 top-level functions, 23 total functions/methods (23 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BulletCollisionDetector` backed by `betterpybullet`, including content-addressed collision-shape caching (`_geometry_cache_key`), quantized mesh hashing (`trimesh_quantized_hash`), atomic convex-decomposition OBJ caching (`convert_to_decomposed_obj_and_save_in_tmp`), and batched filtered closest-point queries.

> **Module docstring:** Collision detection with Bullet, including the conversion of shapes into Bullet
collision objects.

## Contents

- **Top-Level Functions:** [`_geometry_cache_key`](#_geometry_cache_key), [`trimesh_quantized_hash`](#trimesh_quantized_hash), [`create_cube_shape`](#create_cube_shape), [`create_cylinder_shape`](#create_cylinder_shape), [`create_sphere_shape`](#create_sphere_shape), [`create_shape_from_geometry`](#create_shape_from_geometry), [`create_shape_from_body`](#create_shape_from_body), [`create_compound_shape`](#create_compound_shape), [`load_convex_mesh_shape`](#load_convex_mesh_shape), [`clear_cache`](#clear_cache), [`convert_to_decomposed_obj_and_save_in_tmp`](#convert_to_decomposed_obj_and_save_in_tmp), [`convert_to_obj_and_save_in_tmp`](#convert_to_obj_and_save_in_tmp), [`save_in_cache`](#save_in_cache), [`create_object`](#create_object)
- **Classes:** [`BulletMeshFileFormat`](#class-bulletmeshfileformat) (0 methods), [`BulletCollisionDetector`](#class-bulletcollisiondetector) (8 methods)

## Top-Level Functions

### `_geometry_cache_key`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L73-L106`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L73-L106) (34 LOC)

```python
def _geometry_cache_key(geometry: Shape) -> Any
```

**Explanation:** Builds a hashable, content-based tuple key for a `Box`, `Sphere`, `Cylinder`, or `Mesh` using only plain dataclass fields (dimensions, filename, rounded scale, and rounded `file_T_mesh`) without touching `Mesh.mesh` so cache hits never trigger lazy mesh loading. Raises `NotImplementedError` for unsupported `Shape` subclasses.

**Contract (Docstring):** Builds a cheap, content-based cache key for a geometry's collision shape.

Only touches plain dataclass fields, never the lazily-loaded `Mesh.mesh`
property, so looking up the key never forces the expensive mesh load the cache is
meant to avoid.

**Parameters:**
- `geometry`: `Shape` — the geometry to build a cache key for.

**Returns:** `Any` — a hashable key identifying the shape that would be built for this geometry.

**Implementation Details:**
- Key calls: `round`, `tuple`, `np.round(geometry.file_T_mesh.to_np(), 6).flatten`, `np.round`, `geometry.file_T_mesh.to_np`, `NotImplementedError`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:199 (create_shape_from_geometry)`

### `trimesh_quantized_hash`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L109-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L109-L133) (25 LOC)

```python
def trimesh_quantized_hash(mesh: trimesh.Trimesh, decimals: int=6, digest_size: int=16) -> str
```

**Explanation:** Computes a `blake2b` hex digest over a `trimesh.Trimesh`'s vertex coordinates rounded to `decimals` (default `6`) together with vertex/face shapes, dtypes, and raw byte buffers. Provides a deterministic cache key tolerant to tiny floating-point noise while remaining sensitive to vertex/face ordering.

**Contract (Docstring):** Hash tolerant to tiny float differences by rounding vertices.

Still order-sensitive (vertex/face order changes -> different hash).

**Parameters:**
- `mesh`: `trimesh.Trimesh`
- `decimals`: `int` = `6`
- `digest_size`: `int` = `16`

**Returns:** `str`

**Implementation Details:**
- Key calls: `h.hexdigest`, `h.update`, `f.tobytes`, `str(f.dtype).encode`, `str`, `str(f.shape).encode`, `vq.tobytes`, `str(vq.dtype).encode`, `str(vq.shape).encode`, `np.ascontiguousarray` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:343 (convert_to_decomposed_obj_and_save_in_tmp)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:363 (convert_to_obj_and_save_in_tmp)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:270 (test_a_decomposition_appears_in_the_cache_only_once_it_is_finished)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:318 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:335 (test_a_cached_decomposition_is_not_taken_for_a_copy_of_the_mesh)`

### `create_cube_shape`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L136-L149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L136-L149) (14 LOC)

```python
def create_cube_shape(extents: tuple[float, float, float]) -> bullet.BoxShape
```

**Explanation:** Creates a bullet box shape.

**Parameters:**
- `extents`: `tuple[float, float, float]` — the extents of the box along x, y and z axis respectively.

**Returns:** `bullet.BoxShape` — the bullet box shape.

**Implementation Details:**
- Key calls: `type`, `bullet.BoxShape`, `bullet.Vector3`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:206 (create_shape_from_geometry)`

### `create_cylinder_shape`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L152-L173`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L152-L173) (22 LOC)

```python
def create_cylinder_shape(diameter: float, height: float) -> bullet.CylinderShape
```

**Explanation:** Creates a bullet cylinder shape.

> **Note:** we are using an obj, because the cylinder primitive of bullet produces wrong contact points sometimes.
          The obj is scaled by 0.996 because it is slightly too large. The number was determined by comparing results
          to fcl.

**Parameters:**
- `diameter`: `float` — the diameter of the cylinder.
- `height`: `float` — the height of the cylinder.

**Returns:** `bullet.CylinderShape` — the bullet cylinder shape.

**Implementation Details:**
- Key calls: `bullet.load_convex_shape`, `bullet.Vector3`, `os.path.join`, `Path`, `files`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:214 (create_shape_from_geometry)`

### `create_sphere_shape`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L176-L185`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L176-L185) (10 LOC)

```python
def create_sphere_shape(diameter: float) -> bullet.SphereShape
```

**Explanation:** Creates a bullet sphere shape.

**Parameters:**
- `diameter`: `float` — the diameter of the sphere.

**Returns:** `bullet.SphereShape` — the bullet sphere shape.

**Implementation Details:**
- Key calls: `bullet.SphereShape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:211 (create_shape_from_geometry)`

### `create_shape_from_geometry`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L188-L230`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L188-L230) (43 LOC)

```python
def create_shape_from_geometry(geometry: Shape, mesh_decomposer: MeshDecomposer | None=None) -> bullet.CollisionShape
```

**Explanation:** Converts a `Shape` (`Box`, `Sphere`, `Cylinder`, or `Mesh`) into a `bullet.CollisionShape`, consulting and populating the module-level `_shape_cache` keyed by `_geometry_cache_key(geometry)`. For `Mesh`, delegates to `load_convex_mesh_shape` with `single_shape=False` and the optional `mesh_decomposer`.

**Contract (Docstring):** Creates a bullet collision shape from a geometry.

**Parameters:**
- `geometry`: `Shape` — the geometry to create a collision shape from.
- `mesh_decomposer`: `MeshDecomposer | None` = `None` — optional decomposer used for non-convex meshes.

**Returns:** `bullet.CollisionShape` — the bullet collision shape.

**Implementation Details:**
- Key calls: `create_cube_shape`, `create_sphere_shape`, `create_cylinder_shape`, `load_convex_mesh_shape`, `NotImplementedError`, `_shape_cache.get`, `_geometry_cache_key`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:246 (create_shape_from_body)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:192 (test_create_shape_from_geometry_reuses_shape_for_repeated_geometry)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:308 (test_mesh_in_a_file_bullet_cannot_read_collides_like_the_same_mesh_in_obj)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:372 (test_a_mesh_turned_within_its_file_collides_like_its_turned_vertices)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:374 (test_a_mesh_turned_within_its_file_collides_like_its_turned_vertices)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:377 (test_a_mesh_turned_within_its_file_collides_like_its_turned_vertices)` (+1 more)

### `create_shape_from_body`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L233-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L233-L252) (20 LOC)

```python
def create_shape_from_body(body: Body, mesh_decomposer: MeshDecomposer | None=None) -> bullet.CollisionObject
```

**Explanation:** Creates a bullet collision object from a body.

**Parameters:**
- `body`: `Body` — the body to create a collision object from.
- `mesh_decomposer`: `MeshDecomposer | None` = `None` — optional decomposer forwarded to non-convex mesh handling.

**Returns:** `bullet.CollisionObject` — the bullet collision object.

**Implementation Details:**
- Key calls: `create_object`, `bullet.Transform.identity`, `create_compound_shape`, `enumerate`, `create_shape_from_geometry`, `bullet.Transform.from_np`, `geometry.origin.to_np`, `shapes.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:478 (BulletCollisionDetector.add_body)`

### `create_compound_shape`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L255-L267`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L255-L267) (13 LOC)

```python
def create_compound_shape(shapes_poses: list[tuple[bullet.Transform, bullet.CollisionShape]]=None) -> bullet.CompoundShape
```

**Explanation:** Creates a bullet compound shape.

**Parameters:**
- `shapes_poses`: `list[tuple[bullet.Transform, bullet.CollisionShape]]` = `None` — the shapes and their poses.

**Returns:** `bullet.CompoundShape` — the bullet compound shape.

**Implementation Details:**
- Key calls: `out.add_child`, `bullet.CompoundShape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:251 (create_shape_from_body)`

### `load_convex_mesh_shape`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L270-L301`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L270-L301) (32 LOC)

```python
def load_convex_mesh_shape(mesh: Mesh, single_shape: bool, scale: Scale, mesh_decomposer: MeshDecomposer | None=None) -> bullet.ConvexShape
```

**Explanation:** Loads a `bullet.ConvexShape` from `mesh`: decomposes non-convex meshes into cached convex OBJ hulls via `convert_to_decomposed_obj_and_save_in_tmp` when `mesh_decomposer` is provided (resetting scale to unit), loads directly from `mesh.local_file` if `file_T_mesh` is identity and the extension is Bullet-supported, or exports a temporary OBJ via `convert_to_obj_and_save_in_tmp` before calling `bullet.load_convex_shape`.

**Contract (Docstring):** Loads a convex mesh shape from a mesh.

**Parameters:**
- `mesh`: `Mesh` — the mesh to load the convex shape from.
- `single_shape`: `bool` — whether to load the mesh as a single shape.
- `scale`: `Scale` — the scale of the mesh.
- `mesh_decomposer`: `MeshDecomposer | None` = `None` — optional decomposer used for non-convex meshes.

**Returns:** `bullet.ConvexShape` — the bullet convex shape.

**Implementation Details:**
- Key calls: `bullet.load_convex_shape`, `bullet.Vector3`, `convert_to_decomposed_obj_and_save_in_tmp`, `Scale`, `np.allclose`, `mesh.file_T_mesh.to_np`, `np.eye`, `mesh.local_file.suffix.removeprefix('.').lower`, `mesh.local_file.suffix.removeprefix`, `str` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:219 (create_shape_from_geometry)`

### `clear_cache`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L304-L311`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L304-L311) (8 LOC)

```python
def clear_cache(cache_dir: Path=CACHE_DIR)
```

**Explanation:** Clears the convex decomposition cache.

**Parameters:**
- `cache_dir`: `Path` = `CACHE_DIR` — the cache directory to clear.

**Implementation Details:**
- Key calls: `cache_dir.iterdir`, `file.unlink`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:38 (run)`, `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:72 (main)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:53 (clean_cache)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:55 (clean_cache)`

### `convert_to_decomposed_obj_and_save_in_tmp`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L314-L345`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L314-L345) (32 LOC)

```python
def convert_to_decomposed_obj_and_save_in_tmp(mesh: Mesh, mesh_decomposer: MeshDecomposer | None=None, cache_dir: Path=CACHE_DIR, log_path: Path=LOG_DIR) -> str
```

**Explanation:** Exports `mesh.mesh` to an OBJ file in `cache_dir` named by `trimesh_quantized_hash` via atomic `save_in_cache`, running `mesh_decomposer.apply_to_mesh_and_save` when the mesh is non-convex and a decomposer is supplied. Atomic file creation ensures concurrent processes never read partially written decompositions.

**Contract (Docstring):** Converts a mesh to a convex decomposition and saves it in a cache file.

The cache file appears only once it is complete, so a process that finds it never
reads a decomposition that is still being written.

**Parameters:**
- `mesh`: `Mesh` — the mesh to convert.
- `mesh_decomposer`: `MeshDecomposer | None` = `None` — optional decomposer used for non-convex meshes.
- `cache_dir`: `Path` = `CACHE_DIR` — the cache directory to save the convex decomposition in.
- `log_path`: `Path` = `LOG_DIR` — the path to the log file.

**Returns:** `str` — the path to the convex decomposition file.

**Implementation Details:**
- Key calls: `save_in_cache`, `str`, `trimesh_quantized_hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 9)
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:40 (run)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:286 (load_convex_mesh_shape)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:108 (test_convert_non_convex_mesh_decomposes)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:126 (test_convert_convex_mesh_saves_directly)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:142 (test_convert_caching_behavior)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:149 (test_convert_caching_behavior)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:163 (test_generated_obj_is_loadable)` (+4 more)

#### `convert_to_decomposed_obj_and_save_in_tmp.<locals>.write`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L334-L340`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L334-L340) (7 LOC)

```python
def write(unfinished_file_name: str) -> None
```

**Explanation:** Inner callback passed to `save_in_cache` that exports `trimesh_obj` as OBJ text to `unfinished_file_name` and, if non-convex with an active `mesh_decomposer`, invokes `mesh_decomposer.apply_to_mesh_and_save` under `suppress_stdout_stderr()`.

**Parameters:**
- `unfinished_file_name`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `suppress_stdout_stderr`, `mesh_decomposer.apply_to_mesh_and_save`, `Path(unfinished_file_name).write_text`, `Path`, `trimesh.exchange.obj.export_obj`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `convert_to_decomposed_obj_and_save_in_tmp` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `convert_to_obj_and_save_in_tmp`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L348-L368`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L348-L368) (21 LOC)

```python
def convert_to_obj_and_save_in_tmp(mesh: Mesh, cache_dir: Path=CACHE_DIR) -> str
```

**Explanation:** Saves the geometry of a mesh, in its own frame and before its scale is applied, as
an .obj file in the cache, for a mesh whose file Bullet cannot read as it is.

The file is named apart from the mesh's convex decomposition, so neither is read in
place of the other.

**Parameters:**
- `mesh`: `Mesh` — the mesh to convert.
- `cache_dir`: `Path` = `CACHE_DIR` — the cache directory to save the .obj file in.

**Returns:** `str` — the path to the .obj file.

**Implementation Details:**
- Key calls: `save_in_cache`, `str`, `trimesh_quantized_hash`, `Path(unfinished_file_name).write_text`, `Path`, `trimesh.exchange.obj.export_obj`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:296 (load_convex_mesh_shape)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:320 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:342 (test_a_cached_decomposition_is_not_taken_for_a_copy_of_the_mesh)`

### `save_in_cache`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L371-L394`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L371-L394) (24 LOC)

```python
def save_in_cache(obj_file_name: str, write: Callable[[str], None]) -> str
```

**Explanation:** Writes a cache file unless it is cached already.

The cache file appears only once it is complete, so a process that finds it never
reads a file that is still being written.

**Parameters:**
- `obj_file_name`: `str` — the cache file.
- `write`: `Callable[[str], None]` — writes the file's content to the path it is given.

**Returns:** `str` — the cache file.

**Implementation Details:**
- Key calls: `os.replace`, `logging.info`, `write`, `tempfile.NamedTemporaryFile`, `os.path.dirname`, `Path(obj_file_name).parent.mkdir`, `Path`, `os.path.exists`, `logging.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:342 (convert_to_decomposed_obj_and_save_in_tmp)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:361 (convert_to_obj_and_save_in_tmp)`

### `create_object`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L397-L416`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L397-L416) (20 LOC)

```python
def create_object(name: UUID, shape: bullet.CollisionShape, transform: bullet.Transform | None=None) -> bullet.CollisionObject
```

**Explanation:** Creates a bullet collision object.

**Parameters:**
- `name`: `UUID` — the name of the collision object.
- `shape`: `bullet.CollisionShape` — the collision shape of the collision object.
- `transform`: `bullet.Transform | None` = `None` — the transform of the collision object.

**Returns:** `bullet.CollisionObject` — the bullet collision object.

**Implementation Details:**
- Key calls: `bullet.CollisionObject`, `bullet.Transform.identity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:252 (create_shape_from_body)`

## Classes

### Class `BulletMeshFileFormat`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L50-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L50-L57) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

A mesh file format Bullet loads.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BulletCollisionDetector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L420-L524`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L420-L524) | **Bases:** `CollisionDetector` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 7 test

Collision detector based on the giskard wrapper for bullet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kineverse_world` | `bullet.KineverseWorld` | `field(default_factory=bullet.KineverseWorld, init=False)` | Reference to the bullet world. |
| `body_to_bullet_object` | `dict[Body, bullet.CollisionObject]` | `field(default_factory=dict, init=False)` | Maps semdt world bodies to their bullet collision objects. |
| `_ordered_bullet_objects` | `list[bullet.CollisionObject]` | `field(default_factory=list, init=False)` | The bullet collision objects in the order they are added to the world.  This is only a cache for performance reasons. |
| `mesh_decomposer` | `MeshDecomposer \| None` | `field(default_factory=VHACDMeshDecomposer)` | Decomposer used to split non-convex meshes into convex parts before handing them to Bullet.  Defaults to VHACD; pass `None` to skip decomposition. |

#### `BulletCollisionDetector.sync_world_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L456-L464`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L456-L464) (9 LOC)

```python
def sync_world_model(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_model`):** Synchronize the collision checker with the current world model.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._ordered_bullet_objects`, `self.body_to_bullet_object`
- Key calls: `list`, `self.body_to_bullet_object.values`, `self.add_body`, `self._world.is_empty`, `self.clear`, `self.reset_cache`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_model`

#### `BulletCollisionDetector.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L466-L468`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L466-L468) (3 LOC)

```python
def clear(self)
```

**Explanation:** Iterates over `self.kineverse_world.collision_objects` and removes every object from the underlying `betterpybullet` collision world.

**Implementation Details:**
- Key calls: `self.kineverse_world.remove_collision_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:458 (BulletCollisionDetector.sync_world_model)`

#### `BulletCollisionDetector.sync_world_state`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L470-L475`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L470-L475) (6 LOC)

```python
def sync_world_state(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_state`):** Synchronize the collision checker with the current world state.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `len`, `bullet.batch_set_transforms`, `self.get_all_collision_fks`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_state) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.sync_world_state`

#### `BulletCollisionDetector.add_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L477-L480`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L477-L480) (4 LOC)

```python
def add_body(self, body: Body)
```

**Explanation:** Builds a Bullet collision object for `body` via `create_shape_from_body` (passing `self.mesh_decomposer`), inserts it into `self.kineverse_world`, and records the mapping in `self.body_to_bullet_object`.

**Parameters:**
- `body`: `Body`

**Implementation Details:**
- Key calls: `self.kineverse_world.add_collision_object`, `create_shape_from_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 15)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:463 (BulletCollisionDetector.sync_world_model)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:582 (TestRealWorldUpdatesDuringAMotion.test_a_model_modification_terminates_the_motion_before_it_is_applied)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:40 (PipelineTestCase.setUpClass)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:39 (PipelineTestCase.setUpClass)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:362 (test_a_reloaded_world_keeps_the_ones_listening_to_it)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1363 (test_state_changed_inside_a_model_change_arrives_with_the_model)` (+10 more)

#### `BulletCollisionDetector.reset_cache`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L482-L483`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L482-L483) (2 LOC)

```python
def reset_cache(self)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.reset_cache`):** Reset any caches the collision checker may have.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `clear_memoization_cache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.reset_cache`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:457 (BulletCollisionDetector.sync_world_model)`

#### `BulletCollisionDetector.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L485-L486`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L485-L486) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes `BulletCollisionDetector` by object identity (`hash(id(self))`) so detector instances can participate in hashable caches.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.__hash__`

#### `BulletCollisionDetector.collision_matrix_to_bullet_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L489-L498`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L489-L498) (10 LOC)

```python
@memoize
def collision_matrix_to_bullet_query(self, collision_matrix: CollisionMatrix) -> dict[tuple[bullet.CollisionObject, bullet.CollisionObject], float] | None
```

**Explanation:** Translates `collision_matrix.collision_checks` into a dictionary mapping `(bullet_obj_a, bullet_obj_b)` pairs (via `self.body_to_bullet_object`) to their distance threshold for `betterpybullet`'s batch query API.

**Parameters:**
- `collision_matrix`: `CollisionMatrix`

**Returns:** `dict[tuple[bullet.CollisionObject, bullet.CollisionObject], float] | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:504 (BulletCollisionDetector.check_collisions)`

#### `BulletCollisionDetector.check_collisions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:L500-L524`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py#L500-L524) (25 LOC)

```python
def check_collisions(self, collision_matrix: CollisionMatrix) -> CollisionCheckingResult
```

**Explanation:** Converts `collision_matrix` into a Bullet query map, executes `self.kineverse_world.get_closest_filtered_map_batch(query)`, and wraps each returned `bullet.Collision` into a `ClosestPoints` record by resolving `obj_a.name` and `obj_b.name` back to `World` entities via `get_kinematic_structure_entity_by_id`.

**Inherited Contract (`semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.check_collisions`):** Computes the collisions for all checks in the collision matrix.

If collision_matrix is None, checks all collisions.

**Parameters:**
- `collision_matrix`: `CollisionMatrix`

**Returns:** `CollisionCheckingResult` — A list of detected collisions.

**Implementation Details:**
- Key calls: `CollisionCheckingResult`, `ClosestPoints`, `self._world.get_kinematic_structure_entity_by_id`, `self.kineverse_world.get_closest_filtered_map_batch`, `self.collision_matrix_to_bullet_query`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.check_collisions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.collision_checking.collision_detector.CollisionDetector.check_collisions`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:121 (test_all_collisions)`
