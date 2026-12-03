[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.pipeline.mesh_decomposition.coacd`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py) (187 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `COACDMeshDecomposer` and its configuration enums for CoACD convex mesh decomposition. It converts `Mesh` geometry to `coacd.Mesh`, invokes `coacd.run_coacd` with MCTS search, concavity threshold, decimation, and extrusion settings, and wraps the resulting hulls back into `Mesh` shapes.

## Contents

- **Classes:** [`ApproximationMode`](#class-approximationmode) (0 methods), [`PreprocessingMode`](#class-preprocessingmode) (0 methods), [`COACDMeshDecomposer`](#class-coacdmeshdecomposer) (2 methods)

## Classes

### Class `ApproximationMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py:L12-L18`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py#L12-L18) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Approximation shape type

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PreprocessingMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py:L21-L39`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py#L21-L39) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Manifold preprocessing mode

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `COACDMeshDecomposer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py:L43-L187`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py#L43-L187) | **Bases:** `MeshDecomposer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

COACDMeshDecomposer is a class for decomposing complex 3D meshes into simpler convex components
using the COACD (Convex Optimization for Approximate Convex Decomposition) algorithm. It is
designed to preprocess, analyze, and process 3D meshes with a focus on efficiency and scalability
in fields such as robotics, gaming, and simulation.

Check https://github.com/SarahWeiii/CoACD for further details.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `0.05` | Determines how much the decomposed parts can deviate from the original shape.  A lower value leads to more pieces and higher precision, while a higher value allows for a  "looser," simpler approximation. |
| `max_convex_hull` | `int \| None` | `None` | Limits the total number of convex pieces generated.  If set to None, the algorithm will keep creating pieces until the threshold is met. Works only when merge is enabled (may introduce convex hull with a concavity larger than the threshold) |
| `preprocess_mode` | `PreprocessingMode` | `PreprocessingMode.AUTO` | Determines if the mesh is cleaned before processing. |
| `preprocess_resolution` | `int` | `50` | The grid size used during the initial cleanup phase.  Low values are fast but might "melt" away small features of  your model before the main decomposition even starts. Range: 20 - 100 |
| `resolution` | `int` | `2000` | Defines the sampling density of the input mesh.  Think of it like the "DPI" of a printer; a higher resolution captures  finer details of the surface but increases the time it takes to calculate the decomposition. Range: 1 000 - 10 000 |
| `search_nodes` | `int` | `20` | Max number of child nodes in the monte carlo tree search (10 - 40). |
| `search_iterations` | `int` | `150` | Number of search iterations in the monte carlo tree search (60 - 2000). |
| `search_depth` | `int` | `3` | Maximum search depth in the monte carlo tree search (2 - 7). |
| `pca` | `bool` | `False` | Enable PCA pre-processing. Stands for Principal Component Analysis.  If enabled, it uses the orientation of the object’s volume to align the decomposition cuts.  It’s great for long, thin objects but can sometimes ignore local symmetry. |
| `merge` | `bool` | `True` | Enable merge postprocessing. After splitting the mesh,  the algorithm checks if any adjacent pieces are "convex enough" to be joined back together.  This helps keep the final count of pieces low without sacrificing much accuracy. |
| `max_convex_hull_vertices` | `int \| None` | `None` | Maximum vertex value for each convex hull, only when decimate is enabled. Limits how many "corners" (vertices) each individual convex piece can have.  This is vital for physics engines (like Bullet or PhysX) which often have a hard limit (e.g., 32 or 64 vertices) for real-time performance. |
| `extrude_margin` | `float \| None` | `None` | Extrude margin, only when extrude is enabled. Adds a small "padding" or thickness to the generated pieces.  Useful if you're experiencing "tunneling"  in physics simulations where objects pass through each other. |
| `approximation_mode` | `ApproximationMode` | `ApproximationMode.BOX` | Defines the shape of the primitives used during the search phase. |
| `seed` | `int` | `field(default_factory=lambda: np.random.randint(2 ** 32))` | Random seed used for sampling. |

#### `COACDMeshDecomposer.apply_to_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py:L145-L182`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py#L145-L182) (38 LOC)

```python
def apply_to_mesh(self, mesh: Mesh) -> list[Mesh]
```

**Explanation:** Decomposes `mesh` into convex `Mesh` parts using the CoACD library (`coacd.run_coacd`). It converts `mesh.mesh` vertices and faces into a `coacd.Mesh`, forwards all configured MCTS search, concavity `threshold`, `preprocess_mode`, `approximation_mode`, decimation, extrusion, and `seed` parameters (mapping `None` `max_convex_hull` to `-1`), and wraps each returned `(vertices, faces)` tuple back into a `Mesh` sharing `mesh.origin`.

**Contract (Docstring):** Apply the COACD mesh decomposition to a given mesh.
Returns a list of TriangleMesh objects representing the decomposed convex parts.

**Parameters:**
- `mesh`: `Mesh`

**Returns:** `list[Mesh]`

**Implementation Details:**
- Key calls: `new_geometry.append`, `Mesh.from_trimesh`, `trimesh.Trimesh`, `coacd.run_coacd`, `str`, `coacd.Mesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer.apply_to_mesh`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py:185 (COACDMeshDecomposer.apply_to_mesh_and_save)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:256 (DecomposerWatchingTheCache.apply_to_mesh_and_save)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:280 (test_a_decomposition_appears_in_the_cache_only_once_it_is_finished)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:327 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:375 (ConvexHullDecomposer.apply_to_mesh_and_save)`

#### `COACDMeshDecomposer.apply_to_mesh_and_save`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py:L184-L187`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/coacd.py#L184-L187) (4 LOC)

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
