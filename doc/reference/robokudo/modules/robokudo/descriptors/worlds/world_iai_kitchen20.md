[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.worlds.world_iai_kitchen20`

- **Source:** [`robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py) (65 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Predefined `BaseWorldDescriptor` for the IAI Kitchen 2020 environment. Populates a `semantic_digital_twin` world with a box `cereal` object, an STL-mesh `milk` carton (`package://iai_objects/objects/milk.stl`), and a `kitchen_island` semantic `Region`.

> **Module docstring:** World descriptor `world_iai_kitchen20`: a cereal box and a milk carton on the kitchen
island of the IAI kitchen.

## Contents

- **Classes:** [`WorldDescriptor`](#class-worlddescriptor) (1 methods)

## Classes

### Class `WorldDescriptor`

**Source:** [`robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py:L16-L65`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py#L16-L65) | **Bases:** `BaseWorldDescriptor` | **Class references:** 0 prod, 0 test

A cereal box and a milk carton on the kitchen island region of the IAI kitchen.

#### `WorldDescriptor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py:L21-L65`](../../../../../../../robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py#L21-L65) (45 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes the IAI Kitchen 20 world descriptor by resolving `package://iai_objects/objects/milk.stl` via `PackageUriResolver` and calling `build_objects` and `build_regions` to add a `cereal` box, a `milk` mesh body, and a `kitchen_island` semantic region relative to `self.world.root`.

**Contract (Docstring):** Place the cereal box, the milk carton and the kitchen island region in the
world.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.build_regions`, `self.build_objects`, `RegionSpec`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `ObjectSpec`, `Path`, `PackageUriResolver().resolve`, `PackageUriResolver`, `super().__init__` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.world_descriptor.BaseWorldDescriptor.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.world_descriptor.BaseWorldDescriptor.__init__`
