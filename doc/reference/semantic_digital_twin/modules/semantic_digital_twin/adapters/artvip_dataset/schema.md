[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.artvip_dataset.schema`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/schema.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/schema.py) (60 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ArtVipCategory` and `ArtVipObject` dataclasses describing articulated object categories and metadata records in the ArtVIP dataset.

> **Module docstring:** The articulated objects of the ArtVIP dataset: their categories and how each is
described.

## Contents

- **Classes:** [`ArtVipCategory`](#class-artvipcategory) (0 methods), [`ArtVipObject`](#class-artvipobject) (0 methods)

## Classes

### Class `ArtVipCategory`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/schema.py:L14-L28`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/schema.py#L14-L28) | **Bases:** `StrEnum` | **Class references:** 9 prod, 11 test

Top-level asset category of the ArtVIP dataset :cite:t:`jin2026artvip`, and the
folder name each category's objects are stored under.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ArtVipObject`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/schema.py:L32-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/schema.py#L32-L60) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

An ArtVIP object parsed into a `semantic_digital_twin.world.World` by
`semantic_digital_twin.adapters.artvip_dataset.loader.ArtVipDatasetLoader`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | One Body per rigid link the object's USD physics joints connect.  A link with a `pxr.UsdPhysics.RevoluteJoint`/`pxr.UsdPhysics.PrismaticJoint` to its parent is connected by a `semantic_digital_twin.world_description.connections.ScrewAxisConnection` with the matching revolute or prismatic screw axis and the joint's own authored limits and axis; every other link (including a link joined by a `pxr.UsdPhysics.FixedJoint`) is connected by a `semantic_digital_twin.world_description.connections.FixedConnection`. |
| `category` | `ArtVipCategory` | *(required)* | The object's category. |
| `name` | `str` | *(required)* | The object's folder name, e.g. `"EKET_Cabinet_with_door_brown_walnut_effect_35x35x35cm"`. |

*No methods defined directly on this class (pure data/enum/marker class).*
