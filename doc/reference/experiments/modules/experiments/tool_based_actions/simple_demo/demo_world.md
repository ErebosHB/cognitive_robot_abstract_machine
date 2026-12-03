[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.tool_based_actions.simple_demo.demo_world`

- **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py) (108 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Shared scene constants (`TARGET_POSITION_XYZ`, `BASE_POSITION_XYZ`, tool mount transforms `CUT_MOUNT`/`MIX_MOUNT`/`POUR_MOUNT`/`WIPE_MOUNT`, RGBA colors) and geometry helpers (`parse_object`, `attach_sponge`) reused across all four PR2 tool-based action demos.

> **Module docstring:** Shared world and tool setup for the tool-based action demos (cutting, pouring, mixing,
wiping).

## Contents

- **Top-Level Functions:** [`parse_object`](#parse_object), [`attach_sponge`](#attach_sponge)

## Top-Level Functions

### `parse_object`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py:L69-L81`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py#L69-L81) (13 LOC)

```python
def parse_object(stl_file_name: str, color: Color | None=None) -> World
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stl_file_name`: `str` — Name of the mesh file in the `iai_objects` package.
- `color`: `Color | None` = `None` — Color to dye the mesh's visual shapes with. Keeps the mesh's own appearance if None.

**Returns:** `World` — A world containing the mesh.

**Implementation Details:**
- Key calls: `object_world.root.visual.dye_shapes`, `STLParser(f'package://iai_objects/objects/{stl_file_name}').create_world`, `STLParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:48 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:60 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:43 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:53 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:44 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:57 (main)`

### `attach_sponge`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py:L84-L108`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_world.py#L84-L108) (25 LOC)

```python
def attach_sponge(world: World, arm: Arm) -> Body
```

**Explanation:** Creates a 5 cm cube `Body` named `'sponge'` with yellow `SPONGE_COLOR` visual geometry and attaches it rigidly via `FixedConnection` (offset by `WIPE_MOUNT`) to `arm.end_effector.tool_frame` inside `world.modify_world()`, returning the new `Body`.

**Contract (Docstring):** Attach a primitive box sponge to the arm's tool frame.

**Parameters:**
- `world`: `World`
- `arm`: `Arm`

**Returns:** `Body` — The sponge body inside `world`.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_kinematic_structure_entity`, `world.add_connection`, `FixedConnection`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Body`, `PrefixedName`, `ShapeCollection`, `Box`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py:39 (main)`
