[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.pipeline.gltf_loader`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py) (401 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GLTFLoader` (a `Step` subclass) and `NodeProcessingResult` to import GLTF/GLB assets via `trimesh.load` into a `World`. It groups descendant scene-graph nodes by base name, fuses their meshes into `Body` collision/visual shapes, merges duplicate base names, and wires the kinematic hierarchy with `FixedConnection` edges.

## Contents

- **Classes:** [`NodeProcessingResult`](#class-nodeprocessingresult) (0 methods), [`GLTFLoader`](#class-gltfloader) (15 methods)

## Classes

### Class `NodeProcessingResult`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L20-L34`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L20-L34) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Result of processing a single node in the scene graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The Body object created from the node's geometry. |
| `visited_nodes` | `set[str]` | *(required)* | Set of node names that were visited during processing. |
| `children_to_visit` | `set[str]` | *(required)* | Set of child node names that need to be processed next. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GLTFLoader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L38-L401`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L38-L401) | **Bases:** `Step` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 15 test

Load GLTF/GLB files into a World.

Parses GLTF/GLB files and creates Body objects with FixedConnection relationships
matching the scene hierarchy. Supports FreeCAD exports by fusing similarly named
meshes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_path` | `str` | *(required)* | Path to the GLTF/GLB file. |
| `max_grouping_iterations` | `int` | `10000` | Maximum iterations for grouping similar meshes. |
| `scene` | `trimesh.Scene \| None` | `field(default=None, init=False)` | The loaded trimesh Scene. |

#### `GLTFLoader._get_root_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L62-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L62-L75) (14 LOC)

```python
def _get_root_node(self) -> str
```

**Explanation:** Identify the primary root node of the scene graph.

**Returns:** `str` — Returns `root_children[0]`.

**Implementation Details:**
- Key calls: `len`, `RootNodeNotFoundError`, `list`, `self.scene.graph.transforms.children.get`
- Raises: `RootNodeNotFoundError` (If the scene has no root or multiple candidates.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:221 (GLTFLoader._build_world_from_elements)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:339 (GLTFLoader._create_world_objects)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:397 (GLTFLoader._apply)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:202 (TestGLTFLoader.test_get_root_node_single)`, `test/semantic_digital_twin_test/test_gltf_loader.py:220 (TestGLTFLoader.test_get_root_node_multiple_fails)`

#### `GLTFLoader._get_relative_transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L77-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L77-L90) (14 LOC)

```python
def _get_relative_transform(self, parent_node: str, child_node: str) -> HomogeneousTransformationMatrix
```

**Explanation:** Determine the transformation from a parent node to its child.

**Parameters:**
- `parent_node`: `str`
- `child_node`: `str`

**Returns:** `HomogeneousTransformationMatrix` — Returns `HomogeneousTransformationMatrix(parent_T_child)`.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `np.linalg.inv`, `self.scene.graph.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:201 (GLTFLoader._add_child_connection)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:329 (TestGLTFLoader.test_get_relative_transform)`

#### `GLTFLoader._trimesh_to_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L92-L113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L92-L113) (22 LOC)

```python
def _trimesh_to_body(self, mesh: trimesh.Trimesh, name: str) -> Body
```

**Explanation:** Create a Body representation from a trimesh object.

**Parameters:**
- `mesh`: `trimesh.Trimesh`
- `name`: `str`

**Returns:** `Body` — Returns `body`.

**Implementation Details:**
- Key calls: `Body`, `PrefixedName`, `ShapeCollection`, `Mesh.from_trimesh`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:273 (GLTFLoader._process_node)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:141 (TestGLTFLoader.test_trimesh_to_body)`, `test/semantic_digital_twin_test/test_gltf_loader.py:228 (TestGLTFLoader.test_build_world_single_body)`, `test/semantic_digital_twin_test/test_gltf_loader.py:254 (TestGLTFLoader.test_build_world_with_connections)`, `test/semantic_digital_twin_test/test_gltf_loader.py:255 (TestGLTFLoader.test_build_world_with_connections)`

#### `GLTFLoader._extract_base_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L115-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L115-L120) (6 LOC)

```python
def _extract_base_name(self, node_name: str) -> str
```

**Explanation:** Determine the base name of a node by removing suffixes.

**Parameters:**
- `node_name`: `str`

**Returns:** `str` — Returns `match.group(1) if match else node_name`.

**Implementation Details:**
- Key calls: `match.group`, `re.match`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:133 (GLTFLoader._collect_matching_children)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:143 (GLTFLoader._grouping_similar_meshes)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:272 (GLTFLoader._process_node)`

#### `GLTFLoader._collect_matching_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L122-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L122-L137) (16 LOC)

```python
def _collect_matching_children(self, node: str, base_name: str, object_nodes: set[str]) -> tuple[set[str], set[str]]
```

**Explanation:** Find child nodes sharing the same base name.

**Parameters:**
- `node`: `str`
- `base_name`: `str`
- `object_nodes`: `set[str]`

**Returns:** `tuple[set[str], set[str]]` — Returns `(matching, non_matching)`.

**Implementation Details:**
- Key calls: `self.scene.graph.transforms.children.get`, `self._extract_base_name`, `matching.add`, `non_matching.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:152 (GLTFLoader._grouping_similar_meshes)`

#### `GLTFLoader._grouping_similar_meshes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L139-L165`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L139-L165) (27 LOC)

```python
def _grouping_similar_meshes(self, base_node: str) -> tuple[set[str], set[str]]
```

**Explanation:** Traverses the GLTF scene graph starting from `base_node` to group descendant mesh nodes that share the same extracted base name into a single object cluster. It iteratively pops nodes from a search stack up to `self.max_grouping_iterations`, delegating to `_collect_matching_children` to partition children into matching nodes (added to `object_nodes` and searched further) and non-matching nodes (collected into `new_object_nodes` as separate child objects). If the iteration budget is exhausted before the stack empties, a warning is logged and the accumulated node sets are returned.

**Contract (Docstring):** Identify related mesh nodes based on their naming patterns.

**Parameters:**
- `base_node`: `str`

**Returns:** `tuple[set[str], set[str]]`

**Implementation Details:**
- Key calls: `range`, `to_search.pop`, `self._collect_matching_children`, `object_nodes.update`, `to_search.extend`, `new_object_nodes.update`, `logging.warning`, `set`, `self._extract_base_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:263 (GLTFLoader._process_node)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:300 (TestGLTFLoader.test_grouping_similar_meshes_basic)`

#### `GLTFLoader._fusion_meshes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L167-L184`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L167-L184) (18 LOC)

```python
def _fusion_meshes(self, object_nodes: set[str]) -> trimesh.Trimesh
```

**Explanation:** Combine several geometry nodes into one unified mesh.

**Parameters:**
- `object_nodes`: `set[str]`

**Returns:** `trimesh.Trimesh`

**Implementation Details:**
- Key calls: `trimesh.Trimesh`, `trimesh.util.concatenate`, `self.scene.graph.get`, `self.scene.geometry.get`, `geometry.copy`, `mesh.apply_transform`, `meshes.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:264 (GLTFLoader._process_node)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:161 (TestGLTFLoader.test_fusion_meshes_single)`, `test/semantic_digital_twin_test/test_gltf_loader.py:186 (TestGLTFLoader.test_fusion_meshes_multiple)`

#### `GLTFLoader._add_child_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L186-L208`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L186-L208) (23 LOC)

```python
def _add_child_connection(self, world: World, parent_node: str, child_node: str, world_elements: dict[str, Body]) -> None
```

**Explanation:** Establish a fixed relationship between two bodies in the world.

**Parameters:**
- `world`: `World`
- `parent_node`: `str`
- `child_node`: `str`
- `world_elements`: `dict[str, Body]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_connection`, `FixedConnection`, `PrefixedName`, `self._get_relative_transform`, `world.add_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:247 (GLTFLoader._build_world_from_elements)`

#### `GLTFLoader._build_world_from_elements`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L210-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L210-L249) (40 LOC)

```python
def _build_world_from_elements(self, world_elements: dict[str, Body], connection: dict[str, list[str]], world: World) -> World
```

**Explanation:** Assembles the kinematic tree inside `world` from the parsed `world_elements` body map and `connection` adjacency list. It resolves the scene root via `_get_root_node` (raising `RootNodeNotFoundError` if absent), adds the root body to `world`, and links it to an existing `world.root` using a `FixedConnection` parameterized by the GLTF scene graph transform. Finally, it traverses the `connection` map to attach all child bodies via `_add_child_connection`.

**Contract (Docstring):** Construct the world hierarchy from parsed bodies and connections.

**Parameters:**
- `world_elements`: `dict[str, Body]`
- `connection`: `dict[str, list[str]]`
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `to_add_nodes.pop`, `connection.get`, `to_add_nodes.append`, `self._add_child_connection`, `self.scene.graph.get`, `FixedConnection`, `HomogeneousTransformationMatrix`, `PrefixedName`, `world.add_connection`, `world.add_kinematic_structure_entity` (+4 more)
- Raises: `RootNodeNotFoundError` (If the scene root is missing from elements.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:375 (GLTFLoader._create_world_objects)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:240 (TestGLTFLoader.test_build_world_single_body)`, `test/semantic_digital_twin_test/test_gltf_loader.py:270 (TestGLTFLoader.test_build_world_with_connections)`

#### `GLTFLoader._create_empty_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L251-L255`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L251-L255) (5 LOC)

```python
def _create_empty_body(self, name: str) -> Body
```

**Explanation:** Generate a body instance without any geometry.

**Parameters:**
- `name`: `str`

**Returns:** `Body` — Returns `Body(name=PrefixedName(name))`.

**Implementation Details:**
- Key calls: `Body`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:302 (GLTFLoader._process_root_node)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:398 (GLTFLoader._apply)`

#### `GLTFLoader._process_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L257-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L257-L288) (32 LOC)

```python
def _process_node(self, node: str, body_parent: str, visited_nodes: set[str]) -> tuple[NodeProcessingResult | None, set[tuple[str, str]]]
```

**Explanation:** Converts a single GLTF scene graph `node` into a `Body` when its grouped mesh cluster contains geometry. It groups related descendant nodes via `_grouping_similar_meshes` and merges their geometry via `_fusion_meshes`; if the fused mesh has vertices, it builds a `Body` with `_trimesh_to_body`, packages a `NodeProcessingResult`, and schedules remaining children under `node` and non-matching unvisited children under `body_parent`. If the node has no vertices, it returns `None` and forwards unvisited raw children directly to `body_parent`.

**Contract (Docstring):** Analyze a scene node and convert it to a body if it contains geometry.

**Parameters:**
- `node`: `str`
- `body_parent`: `str`
- `visited_nodes`: `set[str]`

**Returns:** `tuple[NodeProcessingResult | None, set[tuple[str, str]]]`

**Implementation Details:**
- Key calls: `len`, `self._extract_base_name`, `self._trimesh_to_body`, `NodeProcessingResult`, `remaining_children.difference`, `self.scene.graph.transforms.children.get`, `self._fusion_meshes`, `self._grouping_similar_meshes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:296 (GLTFLoader._process_root_node)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:357 (GLTFLoader._create_world_objects)`

#### `GLTFLoader._process_root_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L290-L304`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L290-L304) (15 LOC)

```python
def _process_root_node(self, root: str) -> tuple[Body, set[str], set[tuple[str, str]]]
```

**Explanation:** Initial processing of the scene's root node.

**Parameters:**
- `root`: `str`

**Returns:** `tuple[Body, set[str], set[tuple[str, str]]]`

**Implementation Details:**
- Key calls: `self.scene.graph.transforms.children.get`, `self._create_empty_body`, `len`, `self._process_node`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:346 (GLTFLoader._create_world_objects)`

#### `GLTFLoader._add_body_to_world_elements`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L306-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L306-L333) (28 LOC)

```python
def _add_body_to_world_elements(self, world_elements: dict[str, Body], base_name_to_node: dict[str, str], node: str, body: Body) -> None
```

**Explanation:** Registers a newly created `body` in `world_elements` keyed by its scene `node`, merging duplicate bodies that share the same `base_name`. If `base_name_to_node` already tracks an existing node for that name, it concatenates the new `visual.shapes` and `collision.shapes` onto the existing `Body` as fresh `ShapeCollection` instances and aliases `world_elements[node]` to that merged body for downstream connection wiring; otherwise it stores the new entry directly.

**Contract (Docstring):** Integrate a body into the element collection, merging if necessary.

**Parameters:**
- `world_elements`: `dict[str, Body]`
- `base_name_to_node`: `dict[str, str]`
- `node`: `str`
- `body`: `Body`

**Returns:** `None`

**Implementation Details:**
- Key calls: `list`, `ShapeCollection`, `base_name_to_node.get`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:363 (GLTFLoader._create_world_objects)`

#### `GLTFLoader._create_world_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L335-L375`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L335-L375) (41 LOC)

```python
def _create_world_objects(self, world: World) -> World
```

**Explanation:** Drives the full scene-graph traversal to convert a loaded `trimesh.Scene` into `World` bodies and parent-child relationships. It initializes the root via `_process_root_node` and then iteratively pops `(node, body_parent)` pairs, skipping already visited nodes and invoking `_process_node` on each unvisited node. Nodes yielding geometry are merged into `world_elements` via `_add_body_to_world_elements` and recorded in `connection`, while empty transform nodes pass their children through before `_build_world_from_elements` finalizes the `World`.

**Contract (Docstring):** Traverse the scene graph and populate the world with objects.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `self._build_world_from_elements`, `to_visit_new_node.pop`, `self._process_node`, `self._add_body_to_world_elements`, `visited_nodes.update`, `connection.setdefault(body_parent, []).append`, `connection.setdefault`, `to_visit_new_node.update`, `visited_nodes.add`, `visited_nodes.union` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:401 (GLTFLoader._apply)`

#### `GLTFLoader._apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py:L377-L401`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/gltf_loader.py#L377-L401) (25 LOC)

```python
def _apply(self, world: World) -> World
```

**Explanation:** Pipeline step implementation that loads a GLTF/GLB asset from `self.file_path` via `trimesh.load` and populates `world` with its kinematic bodies. Load failures are wrapped in a `ValueError`, single `trimesh.Trimesh` loads are wrapped into a `trimesh.Scene` under a `root` node, and geometry-free scenes insert an empty root body via `_create_empty_body`. For scenes with geometry, it delegates full graph conversion to `_create_world_objects`.

**Contract (Docstring):** Execute the loading process from file to world.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Mutates state: `self.scene`
- Key calls: `self._create_world_objects`, `len`, `self._get_root_node`, `world.add_kinematic_structure_entity`, `self._create_empty_body`, `isinstance`, `trimesh.Scene`, `self.scene.add_geometry`, `trimesh.load`, `ValueError` (+1 more)
- Raises: `ValueError` (If the file is inaccessible.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.pipeline.Step._apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.pipeline.Step._apply`
