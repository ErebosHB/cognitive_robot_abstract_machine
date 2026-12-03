[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.procthor.procthor_pipelines`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py) (144 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides post-processing helper functions (`drawer_from_body_in_world`, `door_from_body_in_world`, `dresser_from_body_in_world`) that convert raw ProcTHOR furniture bodies into articulated semantic drawers, doors, handles, and dressers.

> **Module docstring:** Building the drawers, doors and dressers of ProcTHOR houses from their bodies.

## Contents

- **Top-Level Functions:** [`drawer_from_body_in_world`](#drawer_from_body_in_world), [`door_from_body_in_world`](#door_from_body_in_world), [`dresser_from_body_in_world`](#dresser_from_body_in_world)

## Top-Level Functions

### `drawer_from_body_in_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:L36-L64`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py#L36-L64) (29 LOC)

```python
def drawer_from_body_in_world(drawer_body: Body, world: World) -> Drawer
```

**Explanation:** Builds a semantic `Drawer` with a synthetic `Handle` from an existing `drawer_body` in `world`. It uses `drawer_body.collision.scale` for the drawer dimensions, places a `Scale(0.05, 0.02, 0.1)` handle on the front face (`x = drawer_scale.x / 2`, rolled 90 degrees), and adds the handle as a part of the drawer.

**Contract (Docstring):** Create a DrawerFactory from a drawer body.

This function assumes that the drawer body has a bounding box that can be used to
determine its scale and that a handle can be created with a standard size.

**Parameters:**
- `drawer_body`: `Body`
- `world`: `World`

**Returns:** `Drawer`

**Implementation Details:**
- Key calls: `world.modify_world`, `Drawer.create_with_new_body_in_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Handle.create_with_new_body_in_world`, `Scale`, `drawer.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:138 (dresser_from_body_in_world)`
- Test references: `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:168 (PipelineTestCase.test_drawer_from_body)`

### `door_from_body_in_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:L67-L113`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py#L67-L113) (47 LOC)

```python
def door_from_body_in_world(door_body: Body, world: World) -> Door
```

**Explanation:** Builds an articulated semantic `Door` with a sampled `Handle` from an existing `door_body` in `world`. It samples a right-center handle position on the door's `yz` extent, creates the `Door` and `Handle` bodies inside `world.modify_world()`, attaches the handle, and mounts the door on a Z-axis revolute `ScrewAxisConnection`.

**Contract (Docstring):** Create a DoorFactory from a door body.

This function assumes that the door body has a bounding box that can be used to
determine its scale and that a handle can be created with a standard size.

**Parameters:**
- `door_body`: `Body`
- `world`: `World`

**Returns:** `Door`

**Implementation Details:**
- Key calls: `door.mount_on_movable_joint`, `ScrewAxisConnectionSpecification`, `ScrewAxisConnection.create_revolute_screw_axis`, `Vector3.Z`, `world.modify_world`, `Door.create_with_new_body_in_world`, `Handle.create_with_new_body_in_world`, `Scale`, `door.add`, `HomogeneousTransformationMatrix.from_xyz_rpy` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:141 (dresser_from_body_in_world)`
- Test references: `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:177 (PipelineTestCase.test_door_from_body)`

### `dresser_from_body_in_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:L116-L144`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py#L116-L144) (29 LOC)

```python
def dresser_from_body_in_world(dresser: Body, world: World) -> Dresser
```

**Explanation:** Replaces a ProcTHOR `dresser` `Body` in `world` with a semantic `Dresser` hierarchy inside `world.modify_world()`. It inspects child entities matching `_drawer_` or `_door_` name regexes, converts each via `drawer_from_body_in_world` or `door_from_body_in_world`, and attaches them as parts of the dresser.

**Contract (Docstring):** Replace a dresser body with a DresserFactory.

This function identifies drawers and doors in the dresser based on naming
conventions and creates corresponding factories for them. It assumes that drawer
bodies have names containing '_drawer_' and door bodies have names containing
'_door_'.

**Parameters:**
- `dresser`: `Body`
- `world`: `World`

**Returns:** `Dresser`

**Implementation Details:**
- Key calls: `world.modify_world`, `Dresser.create_with_new_body_in_world`, `dresser._world.compute_child_kinematic_structure_entities`, `bool`, `drawer_pattern.fullmatch`, `drawer_from_body_in_world`, `dresser.add`, `door_pattern.fullmatch`, `door_from_body_in_world`, `re.compile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:96 (replace_dresser_meshes_with_factories)`
- Test references: `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:136 (PipelineTestCase.test_body_replace)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:159 (PipelineTestCase.test_dresser_from_body)`
