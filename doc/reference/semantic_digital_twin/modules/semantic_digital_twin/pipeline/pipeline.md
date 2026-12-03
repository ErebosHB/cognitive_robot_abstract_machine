[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.pipeline.pipeline`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py) (183 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines the core world-transformation pipeline abstractions: `Step` (wrapping `_apply` in `world.modify_world()`), `Pipeline` (sequentially chaining steps), `BodyFilter`, `CenterLocalGeometryAndPreserveWorldPose` (re-centering mesh vertices while preserving world poses), and `BodyFactoryReplace` (swapping matching bodies with semantic annotation branches).

## Contents

- **Classes:** [`Step`](#class-step) (2 methods), [`Pipeline`](#class-pipeline) (1 methods), [`BodyFilter`](#class-bodyfilter) (1 methods), [`CenterLocalGeometryAndPreserveWorldPose`](#class-centerlocalgeometryandpreserveworldpose) (1 methods), [`BodyFactoryReplace`](#class-bodyfactoryreplace) (1 methods)

## Classes

### Class `Step`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L24-L38`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L24-L38) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 1 test

A Step is a transformation that takes a World as input and produces a modified World
as output.

Steps are intended to be used in a Pipeline, where the output World of one Step is
passed as the input World to the next Step.

#### `Step._apply`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L34-L34`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L34-L34) (1 LOC)

```python
@abstractmethod
def _apply(self, world: World) -> World
```

**Explanation:** Abstract hook implemented by concrete `Step` subclasses to perform their transformation on `world` and return the resulting `World`. It is invoked exclusively inside `Step.apply`, which wraps execution in a `world.modify_world()` context.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.pipeline.gltf_loader.GLTFLoader._apply`, `semantic_digital_twin.pipeline.mesh_decomposition.base.MeshDecomposer._apply`, `semantic_digital_twin.pipeline.part_finding.FindParts._apply`, `semantic_digital_twin.pipeline.part_finding.SplitPartFromShape._apply`, `semantic_digital_twin.pipeline.pipeline.BodyFilter._apply`, `semantic_digital_twin.pipeline.pipeline.CenterLocalGeometryAndPreserveWorldPose._apply`, `semantic_digital_twin.pipeline.pipeline.BodyFactoryReplace._apply`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:38 (Step.apply)`

#### `Step.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L36-L38`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L36-L38) (3 LOC)

```python
def apply(self, world: World) -> World
```

**Explanation:** Executes this pipeline step against `world` inside a `with world.modify_world():` transaction block, delegating the actual mutation to `_apply(world)` and returning the updated `World`.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `world.modify_world`, `self._apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:57 (Pipeline.apply)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:37 (TestGLTFLoader.test_invalid_file_path)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:356 (test_the_pipeline_step_gives_every_mug_its_handle)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:196 (test_applying_the_split_again_leaves_the_world_as_it_is)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:199 (test_applying_the_split_again_leaves_the_world_as_it_is)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:434 (test_splitting_before_decomposing_decomposes_each_piece)`

### Class `Pipeline`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L42-L58`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L42-L58) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 11 test

A Pipeline is a sequence of Steps that are applied to a World in order.

Each Step takes the World as input and produces a modified World as output. The
output World of one Step is passed as the input World to the next Step.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `steps` | `list[Step]` | *(required)* | The list of Steps to be applied in the Pipeline. |

#### `Pipeline.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L55-L58`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L55-L58) (4 LOC)

```python
def apply(self, world: World) -> World
```

**Explanation:** Sequentially executes every `Step` in `self.steps` on `world`, threading the returned `World` from each `step.apply(world)` into the next step and returning the final transformed `World`.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `step.apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:100 (replace_dresser_meshes_with_factories)`, `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:120 (parse_fbx_file_to_world_mapping_daos)`
- Test references: `test/semantic_digital_twin_test/test_pipeline/test_mesh_decomposer.py:40 (test_coacd)`, `test/semantic_digital_twin_test/test_pipeline/test_mesh_decomposer.py:50 (test_vhacd)`, `test/semantic_digital_twin_test/test_pipeline/test_mesh_decomposer.py:61 (test_box_decomposer)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:67 (PipelineTestCase.test_pipeline_and_step)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:78 (PipelineTestCase.test_body_filter)` (+3 more)

### Class `BodyFilter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L62-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L62-L73) | **Bases:** `Step` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Filters bodies in the world based on a given condition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `Callable[[Body], bool]` | *(required)* |  |

#### `BodyFilter._apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L69-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L69-L73) (5 LOC)

```python
def _apply(self, world: World) -> World
```

**Explanation:** Pipeline step implementation that iterates over `world.bodies` and removes every body for which `self.condition(body)` evaluates to `False` via `world.remove_kinematic_structure_entity(body)`.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `self.condition`, `world.remove_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.pipeline.Step._apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.pipeline.Step._apply`

### Class `CenterLocalGeometryAndPreserveWorldPose`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L77-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L77-L139) | **Bases:** `Step` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Adjusts the vertices of the collision meshes of each body in the world so that the
origin is at the center of the mesh, and then updates the parent connection of the
body to preserve the original world pose.

An example where this is useful is when parsing FBX files where all bodies in the
resulting world have an origin at (0, 0, 0), even through the collision meshes are
not centered around that point.

#### `CenterLocalGeometryAndPreserveWorldPose._apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L88-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L88-L139) (52 LOC)

```python
def _apply(self, world: World) -> World
```

**Explanation:** Pipeline step that re-centers every mesh-bearing body's local collision vertices around their axis-aligned bounding-box midpoint while keeping all global world poses invariant. Traversing `world.bodies_topologically_sorted`, it shifts each `Mesh`'s vertices by `-center`, post-multiplies the body's `parent_connection` transform by `old_origin_T_new_origin`, and pre-multiplies every direct child's `parent_connection` transform by `old_origin_T_new_origin.inverse()`.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `isinstance`, `vertices.append`, `mesh.vertices.copy`, `len`, `logging.warning`, `np.vstack`, `all_vertices.min`, `all_vertices.max`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.pipeline.Step._apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.pipeline.Step._apply`

### Class `BodyFactoryReplace`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L143-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L143-L183) | **Bases:** `Step` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Replace bodies in the world that match a given condition with new structures created
by a factory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation_creator` | `Callable[[Body, World], HasRootKinematicStructureEntity]` | *(required)* | A callable that takes a Body, and creates a new semantic annotation (including a new body) for it, and adds them to the world. |
| `body_condition` | `Callable[[Body], bool]` | `lambda x: bool(re.compile('^dresser_\\d+.*$').fullmatch(x.name.name))` | Condition to filter bodies that should be replaced.  Defaults to matching bodies containing "dresser_" followed by digits in their name. |

#### `BodyFactoryReplace._apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:L164-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py#L164-L183) (20 LOC)

```python
def _apply(self, world: World) -> World
```

**Explanation:** Pipeline step that replaces every body matching `self.body_condition(body)` with a newly synthesized semantic-annotation kinematic branch produced by `self.annotation_creator(body, world)`. For each matched body, it extracts the new branch into a temporary world via `world.move_branch_to_new_world`, removes the original body and its descendants, and merges the replacement branch back under `parent_connection.copy_with_new_child(new_world.root)` (or returns `new_world` directly when replacing the world root).

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `self.annotation_creator`, `world.move_branch_to_new_world`, `world.get_kinematic_structure_entities_of_branch`, `world.remove_kinematic_structure_entity`, `world.merge_world`, `parent_connection.copy_with_new_child`, `self.body_condition`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.pipeline.Step._apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.pipeline.Step._apply`
