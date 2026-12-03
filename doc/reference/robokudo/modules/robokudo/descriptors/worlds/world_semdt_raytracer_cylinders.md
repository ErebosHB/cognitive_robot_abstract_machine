[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.worlds.world_semdt_raytracer_cylinders`

- **Source:** [`robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py) (137 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Synthetic ray-tracing `BaseWorldDescriptor` constructing a tabletop scene with a `table`, a `table_surface_region`, a red cylinder (`cylinder_red`), a blue cylinder (`cylinder_blue`), and an attached multi-modality RGB-D/segmentation `Camera`.

> **Module docstring:** World descriptor `world_semdt_raytracer_cylinders`: a table with a red and a blue
cylinder, rendered by the semantic digital twin ray tracer.

## Contents

- **Classes:** [`WorldDescriptor`](#class-worlddescriptor) (1 methods)

## Classes

### Class `WorldDescriptor`

**Source:** [`robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py:L30-L137`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py#L30-L137) | **Bases:** `BaseWorldDescriptor` | **Class references:** 0 prod, 5 test

A compact tabletop world for SemDT RayTracer with cylindrical target objects.

#### `WorldDescriptor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py:L35-L137`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py#L35-L137) (103 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Builds the synthetic cylinder tabletop scene in `self.world`, placing a `table`, a `table_surface_region` parented to the table, red and blue cylinders (`cylinder_red`, `cylinder_blue`) resting on the table surface, and a `COLOR`/`DEPTH`/`SEGMENTATION` camera mounted at `(-1.20, 0.40, 1.05)` aimed at the tabletop.

**Contract (Docstring):** Place the table, its surface region, a red and a blue cylinder on it and the
camera optical frame in the world.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.build_camera`, `CameraPlacement`, `Camera`, `Body`, `PinholeCameraModel.from_field_of_view`, `CameraResolution`, `FieldOfView`, `CameraRange`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `PrefixedName` (+8 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.world_descriptor.BaseWorldDescriptor.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.world_descriptor.BaseWorldDescriptor.__init__`
