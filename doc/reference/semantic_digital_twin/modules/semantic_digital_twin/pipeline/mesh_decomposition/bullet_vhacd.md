[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.pipeline.mesh_decomposition.bullet_vhacd`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py) (139 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BulletVHACDMeshDecomposer`, a `MeshDecomposer` backend wrapping `pybullet.vhacd`. It exports meshes to temporary `.obj` files, invokes Bullet's V-HACD with configurable concavity/resolution/downsampling parameters, and splits the output `.obj` into convex `Mesh` parts via `_load_convex_parts`.

## Contents

- **Classes:** [`BulletVHACDMeshDecomposer`](#class-bulletvhacdmeshdecomposer) (3 methods)

## Classes

### Class `BulletVHACDMeshDecomposer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py:L16-L139`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py#L16-L139) | **Bases:** `MeshDecomposer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Decompose meshes using Voxelized Hierarchical Approximate Convex Decomposition via
the Bullet binding (`giskardpy_bullet_bindings.vhacd`).

Any parameter left at `-1` is forwarded as-is and tells V-HACD to use its internal
default for that parameter.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `concavity` | `float` | `-1` | Maximum concavity of each generated convex hull. |
| `alpha` | `float` | `-1` | Bias toward symmetry-plane clipping during decomposition. |
| `beta` | `float` | `-1` | Bias toward revolution-axis clipping during decomposition. |
| `gamma` | `float` | `-1` | Maximum allowed concavity during the merge step. |
| `min_volume_per_convex_hull` | `float` | `-1` | Minimum volume to add vertices to a convex hull. |
| `resolution` | `int` | `-1` | Voxel grid resolution used to represent the mesh during processing. |
| `max_vertices_per_convex_hull` | `int` | `-1` | Maximum number of vertices allowed per generated convex hull. |
| `depth` | `int` | `-1` | Maximum recursion depth of the decomposition. |
| `plane_downsampling` | `int` | `-1` | Granularity of the search for the best clipping plane. |
| `convex_hull_downsampling` | `int` | `-1` | Precision of the convex-hull generation during clipping plane search. |
| `pca` | `int` | `-1` | Whether to enable Principal Component Analysis preprocessing (1) or not (0). |
| `mode` | `int` | `-1` | Decomposition mode: 0 = voxel-based, 1 = tetrahedron-based. |
| `convex_hull_approximation` | `int` | `-1` | Whether to approximate the generated convex hulls (1) or not (0). |
| `log_path` | `str` | `'/tmp/vhacd.log'` | Path to a file where V-HACD writes its log output. |

#### `BulletVHACDMeshDecomposer.apply_to_mesh`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py:L95-L102`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py#L95-L102) (8 LOC)

```python
def apply_to_mesh(self, mesh: Mesh) -> list[Mesh]
```

**Explanation:** Decompose the mesh and return the resulting convex parts as `Mesh` objects.

**Parameters:**
- `mesh`: `Mesh`

**Returns:** `list[Mesh]` — Returns `self._load_convex_parts(output_path, origin=mesh.origin)`.

**Implementation Details:**
- Key calls: `tempfile.TemporaryDirectory`, `os.path.join`, `self.apply_to_mesh_and_save`, `self._load_convex_parts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:256 (DecomposerWatchingTheCache.apply_to_mesh_and_save)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:280 (test_a_decomposition_appears_in_the_cache_only_once_it_is_finished)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:327 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:375 (ConvexHullDecomposer.apply_to_mesh_and_save)`

#### `BulletVHACDMeshDecomposer.apply_to_mesh_and_save`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py:L104-L131`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py#L104-L131) (28 LOC)

```python
def apply_to_mesh_and_save(self, mesh: Mesh, output_path: str) -> str
```

**Explanation:** Runs PyBullet's V-HACD convex decomposition on `mesh` and writes the resulting multi-hull `.obj` file directly to `output_path`. Inside a temporary directory it exports `mesh.mesh` to `input.obj` using `trimesh.exchange.obj.export_obj`, invokes `bullet.vhacd` with all configured concavity, resolution, downsampling, and hull parameters, and returns `output_path`.

**Contract (Docstring):** Decompose the mesh and write the resulting multi-hull .obj directly to
`output_path`.

**Parameters:**
- `mesh`: `Mesh`
- `output_path`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `tempfile.TemporaryDirectory`, `os.path.join`, `open`, `f.write`, `trimesh.exchange.obj.export_obj`, `bullet.vhacd`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh_and_save`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py:101 (BulletVHACDMeshDecomposer.apply_to_mesh)`

#### `BulletVHACDMeshDecomposer._load_convex_parts`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py:L134-L139`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py#L134-L139) (6 LOC)

```python
@staticmethod
def _load_convex_parts(path: str, origin) -> list[Mesh]
```

**Explanation:** Loads a decomposed multi-hull `.obj` file from `path` using `trimesh.load(..., process=False)` and splits it into individual sub-meshes (`only_watertight=False`). Each split `Trimesh` component is wrapped as a `semantic_digital_twin` `Mesh` via `Mesh.from_trimesh` preserving the original `origin` transform.

**Parameters:**
- `path`: `str`
- `origin`

**Returns:** `list[Mesh]`

**Implementation Details:**
- Key calls: `Mesh.from_trimesh`, `loaded.split`, `trimesh.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/bullet_vhacd.py:102 (BulletVHACDMeshDecomposer.apply_to_mesh)`
