[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.pipeline.mesh_decomposition.vhacd`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py) (154 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `VHACDMeshDecomposer` (a `MeshDecomposer` backed by `trimesh.Trimesh.convex_decomposition`) and its `FillMode` enum. When V-HACD returns no parts on flat zero-volume geometry, it validates vertex rank >= 2 (raising `MeshWithoutConvexPartsError` otherwise) and falls back to the mesh's single `convex_hull`.

## Contents

- **Classes:** [`FillMode`](#class-fillmode) (0 methods), [`VHACDMeshDecomposer`](#class-vhacdmeshdecomposer) (2 methods)

## Classes

### Class `FillMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py:L14-L35`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py#L14-L35) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The Fill Mode determines how V-HACD "solidifies" your mesh before it starts breaking it into convex pieces.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VHACDMeshDecomposer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py:L39-L154`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py#L39-L154) | **Bases:** `MeshDecomposer` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 7 test

Decompose meshes using Voxelized Hierarchical Approximate Convex Decomposition.
Read more about it here: https://pypi.org/project/vhacdx/

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_convex_hulls` | `int` | `64` | The maximum number of separate convex pieces the algorithm is allowed to generate.  Originally referenced as maxConvexHulls. |
| `resolution` | `int` | `400000` | The number of "voxels" (3D pixels) used to represent the shape during processing;  higher values capture finer details but take longer to compute. |
| `minimum_volume_percent_error_allowed` | `float` | `1.0` | The threshold for how much the final decomposition can vary in volume from the original shape before the algorithm stops refining.      Originally referenced as minimumVolumePercentErrorAllowed. |
| `max_recursion_depth` | `int` | `10` | How many times the algorithm can split a shape into smaller sub-parts to find a better fit.  Originally referenced as maxRecursionDepth. |
| `shrink_wrap` | `bool` | `True` | When enabled, the algorithm "shrinks" the convex hulls to better wrap around the surface of the original mesh.  Originally referenced as shrinkWrap. |
| `fill_mode` | `FillMode` | `FillMode.FLOOD` | Determines how the inside of the mesh is identified; "flood" fills the interior starting from the outside  (useful for solid objects).  Originally referenced as fillMode. |
| `max_vertices_per_convex_hull` | `int` | `64` | The maximum number of points allowed for each individual convex hull generated.  Originally referenced as maxNumVerticesPerCH. |
| `asynchronous` | `bool` | `True` | If true, the decomposition runs in a separate thread, preventing the main program from freezing during calculation.  Originally referenced as asyncACD. |
| `min_edge_length` | `int` | `2` | The minimum size an edge must be to be considered during the simplification process.  Originally referenced as minEdgeLength. |
| `find_best_plane` | `bool` | `False` | Tells the algorithm to search for the mathematically optimal plane when splitting a shape into two parts.  Originally referenced as findBestPlane. |

#### `VHACDMeshDecomposer.apply_to_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py:L115-L149`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py#L115-L149) (35 LOC)

```python
def apply_to_mesh(self, mesh: Mesh) -> list[Mesh]
```

**Explanation:** Decomposes `mesh` into convex `Mesh` parts by calling `trimesh.Trimesh.convex_decomposition` with all configured V-HACD parameters (`max_convex_hulls`, `resolution`, `fill_mode`, `shrink_wrap`, etc.). If V-HACD produces no parts (for example on flat zero-volume geometry), it verifies that at least four vertices have matrix rank >= 2 (raising `MeshWithoutConvexPartsError` if degenerate) and falls back to `[trimesh_mesh.convex_hull]`, wrapping every part via `Mesh.from_trimesh` with `mesh.origin`.

**Contract (Docstring):** `MeshDecomposer.apply_to_mesh`, where a mesh in which V-HACD finds no convex
parts, such as a flat one without volume, has its convex hull as its only part.

**Parameters:**
- `mesh`: `Mesh`

**Returns:** `list[Mesh]`

**Implementation Details:**
- Key calls: `Mesh.from_trimesh`, `len`, `np.linalg.matrix_rank`, `vertices.mean`, `MeshWithoutConvexPartsError`, `trimesh_mesh.convex_decomposition`
- Raises: `MeshWithoutConvexPartsError` (If V-HACD finds no convex parts and the mesh's vertices span no plane.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Overrides: `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py:152 (VHACDMeshDecomposer.apply_to_mesh_and_save)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:256 (DecomposerWatchingTheCache.apply_to_mesh_and_save)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:280 (test_a_decomposition_appears_in_the_cache_only_once_it_is_finished)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:327 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:375 (ConvexHullDecomposer.apply_to_mesh_and_save)`, `test/semantic_digital_twin_test/test_pipeline/test_mesh_decomposer.py:74 (test_vhacd_decomposes_flat_mesh_into_its_convex_hull)` (+1 more)

#### `VHACDMeshDecomposer.apply_to_mesh_and_save`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py:L151-L154`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/vhacd.py#L151-L154) (4 LOC)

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
- Key calls: `trimesh.Scene([p.mesh for p in parts]).export`, `trimesh.Scene`, `self.apply_to_mesh`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh_and_save) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh_and_save`
