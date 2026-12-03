[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.worlds.world_semdt_raytracer_tabletop`

- **Source:** [`robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py) (196 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Synthetic ray-tracing `BaseWorldDescriptor` constructing a rich tabletop perception scene containing a `table`, `table_surface_region`, `box_red`, `box_blue`, textured STL meshes for `jeroen_cup` and `milk`, and a configured multi-modality `Camera`.

> **Module docstring:** World descriptor `world_semdt_raytracer_tabletop`: a table with boxes, a cup and a
milk carton, rendered by the semantic digital twin ray tracer.

## Contents

- **Classes:** [`WorldDescriptor`](#class-worlddescriptor) (1 methods)

## Classes

### Class `WorldDescriptor`

**Source:** [`robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:L34-L196`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py#L34-L196) | **Bases:** `BaseWorldDescriptor` | **Class references:** 0 prod, 0 test

A compact tabletop world for SemDT RayTracer-based camera simulation.

#### `WorldDescriptor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:L39-L196`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py#L39-L196) (158 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Builds the synthetic tabletop benchmark scene in `self.world`, creating a `table`, `table_surface_region`, `box_red`, `box_blue`, STL mesh bodies for `jeroen_cup` and `milk` inside `self.world.modify_world()`, and a multi-modality ray-tracing camera overlooking the table.

**Contract (Docstring):** Place the table, its surface region, a red and a blue box, a cup and a milk
carton on it and the camera optical frame in the world.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.build_camera`, `CameraPlacement`, `Camera`, `Body`, `PinholeCameraModel.from_field_of_view`, `CameraResolution`, `FieldOfView`, `CameraRange`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `PrefixedName` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.world_descriptor.BaseWorldDescriptor.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.world_descriptor.BaseWorldDescriptor.__init__`
