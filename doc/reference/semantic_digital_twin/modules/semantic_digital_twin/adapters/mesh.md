[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.mesh`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py) (78 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 8 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides `MeshParser` and format-specific subclasses (`STLParser`, `OBJParser`, `DAEParser`, `PLYParser`, `OFFParser`, etc.) that wrap a standalone 3D mesh file into a single-body `World`; actively used cross-package by `coraplex` and `experiments`.

## Contents

- **Classes:** [`MeshParser`](#class-meshparser) (1 methods), [`STLParser`](#class-stlparser) (0 methods), [`OBJParser`](#class-objparser) (0 methods), [`DAEParser`](#class-daeparser) (0 methods), [`PLYParser`](#class-plyparser) (0 methods), [`OFFParser`](#class-offparser) (0 methods), [`GLBParser`](#class-glbparser) (0 methods), [`XYZParser`](#class-xyzparser) (0 methods)

## Classes

### Class `MeshParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L14-L43`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L14-L43) | **Bases:** `WorldSource` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 0 test

Adapter for mesh files.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_path` | `str` | *(required)* | The path to the mesh file. |

#### `MeshParser.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L24-L43`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L24-L43) (20 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Constructs a single-body `World` wrapping the mesh file at `self.file_path`. It creates a `Mesh` shape at the identity origin, assigns it to both `collision` and `visual` `ShapeCollection`s of a `Body` named after the file's basename, and adds the body inside `world.modify_world()`. Actively called across `coraplex` and `experiments` for quick object loading.

**Inherited Contract (`semantic_digital_twin.world_source.WorldSource.create_world`):** Create the world this source describes.

Every call creates a new world, so no two results share a world entity
identifier.

**Returns:** `World` — A world holding a single body shaped by the mesh.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_kinematic_structure_entity`, `World`, `Body`, `PrefixedName`, `ShapeCollection`, `Mesh`, `HomogeneousTransformationMatrix`, `os.path.basename`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 0, tests: 15)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Overridden by: `semantic_digital_twin.adapters.fbx.FBXParser.create_world`
- Cross-package callers: `coraplex/src/coraplex/testing.py:108 (setup_world)`, `coraplex/src/coraplex/testing.py:109 (setup_world)`, `experiments/src/experiments/querying.py:155 (build_executor)`, `experiments/src/experiments/querying.py:156 (build_executor)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py:76 (parse_object)`
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:33 (load_non_convex_mesh)`
- Test references: `test/conftest.py:684 (_apartment_world_setup)`, `test/conftest.py:685 (_apartment_world_setup)`, `test/conftest.py:688 (_apartment_world_setup)`, `test/conftest.py:918 (_simple_apartment_setup)`, `test/coraplex_test/test_bowl_grasping.py:60 (bowl)` (+10 more)

### Class `STLParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L47-L48`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L47-L48) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 24 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OBJParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L52-L53`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L52-L53) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DAEParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L57-L58`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L57-L58) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PLYParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L62-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L62-L63) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OFFParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L67-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L67-L68) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GLBParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L72-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L72-L73) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `XYZParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py:L77-L78`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mesh.py#L77-L78) | **Bases:** `MeshParser` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*
