[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.pipeline.mesh_decomposition.base`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py) (87 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract `MeshDecomposer` `Step` base class for convex mesh decomposition pipelines. Subclasses implement `apply_to_mesh` and `apply_to_mesh_and_save`, while the base class provides `apply_to_shape`, `apply_to_body` (replacing a body's `collision` shapes from its `visual` meshes), and `_apply` across all bodies in a `World`.

## Contents

- **Classes:** [`MeshDecomposer`](#class-meshdecomposer) (5 methods)

## Classes

### Class `MeshDecomposer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:L19-L87`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py#L19-L87) | **Bases:** `Step`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 22 prod, 5 test

MeshDecomposer is an abstract base class for decomposing complex 3D meshes into
simpler convex components.

It provides methods to apply the decomposition to meshes, shapes, bodies, and entire
worlds. Subclasses should implement the `apply_to_mesh` method to define the
specific decomposition algorithm. 3D meshes are represented using the `trimesh`
library, and the decomposed parts are returned as a list of `TriangleMesh` objects.

#### `MeshDecomposer.apply_to_mesh`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:L31-L37`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py#L31-L37) (7 LOC)

```python
@abstractmethod
def apply_to_mesh(self, mesh: Mesh) -> list[Shape]
```

**Explanation:** Apply the mesh decomposition to a given mesh.

Returns a list of TriangleMesh objects representing the decomposed convex parts.

**Parameters:**
- `mesh`: `Mesh`

**Returns:** `list[Shape]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Overridden by: `semantic_digital_twin.pipeline.mesh_decomposition.box_decomposer.BoxDecomposer.apply_to_mesh`, `semantic_digital_twin.pipeline.mesh_decomposition.bullet_vhacd.BulletVHACDMeshDecomposer.apply_to_mesh`, `semantic_digital_twin.pipeline.mesh_decomposition.coacd.COACDMeshDecomposer.apply_to_mesh`, `semantic_digital_twin.pipeline.mesh_decomposition.vhacd.VHACDMeshDecomposer.apply_to_mesh`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:56 (MeshDecomposer.apply_to_shape)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:256 (DecomposerWatchingTheCache.apply_to_mesh_and_save)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:280 (test_a_decomposition_appears_in_the_cache_only_once_it_is_finished)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:327 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:375 (ConvexHullDecomposer.apply_to_mesh_and_save)`

#### `MeshDecomposer.apply_to_mesh_and_save`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:L40-L45`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py#L40-L45) (6 LOC)

```python
@abstractmethod
def apply_to_mesh_and_save(self, mesh: Mesh, output_path: str) -> str
```

**Explanation:** Apply the mesh decomposition to a given mesh and write the decomposed result
directly to `output_path` (an .obj file).

**Parameters:**
- `mesh`: `Mesh`
- `output_path`: `str`

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.pipeline.mesh_decomposition.box_decomposer.BoxDecomposer.apply_to_mesh_and_save`, `semantic_digital_twin.pipeline.mesh_decomposition.bullet_vhacd.BulletVHACDMeshDecomposer.apply_to_mesh_and_save`, `semantic_digital_twin.pipeline.mesh_decomposition.coacd.COACDMeshDecomposer.apply_to_mesh_and_save`, `semantic_digital_twin.pipeline.mesh_decomposition.vhacd.VHACDMeshDecomposer.apply_to_mesh_and_save`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:340 (convert_to_decomposed_obj_and_save_in_tmp.write)`

#### `MeshDecomposer.apply_to_shape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:L47-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py#L47-L60) (14 LOC)

```python
def apply_to_shape(self, shape: Shape) -> list[Mesh]
```

**Explanation:** Apply the mesh decomposition to a given shape.

If the shape is a Mesh, it will be decomposed into multiple TriangleMesh
objects. Otherwise, the shape will be returned as is in a list.

**Parameters:**
- `shape`: `Shape`

**Returns:** `list[Mesh]` — Returns `new_geometry`.

**Implementation Details:**
- Key calls: `isinstance`, `self.apply_to_mesh`, `new_geometry.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:264 (PartSplitter._decomposed)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:71 (MeshDecomposer.apply_to_body)`

#### `MeshDecomposer.apply_to_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:L62-L75`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py#L62-L75) (14 LOC)

```python
def apply_to_body(self, body: Body) -> Body
```

**Explanation:** Apply the mesh decomposition to all shapes in a given body.

The body's collision shapes will be replaced with the decomposed shapes. Returns
the modified body.

**Parameters:**
- `body`: `Body`

**Returns:** `Body` — Returns `body`.

**Implementation Details:**
- Key calls: `ShapeCollection`, `self.apply_to_shape`, `new_geometry.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:85 (MeshDecomposer._apply)`

#### `MeshDecomposer._apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py:L77-L87`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/base.py#L77-L87) (11 LOC)

```python
def _apply(self, world: World) -> World
```

**Explanation:** Apply the mesh decomposition to all bodies in a given world.

Each body's collision shapes will be replaced with the decomposed shapes.
Returns the modified world.

**Parameters:**
- `world`: `World`

**Returns:** `World` — Returns `world`.

**Implementation Details:**
- Key calls: `self.apply_to_body`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.pipeline.Step._apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.pipeline.Step._apply`
