[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.kinematic_chain`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/kinematic_chain.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/kinematic_chain.py) (34 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the lightweight `KinematicChain` dataclass pairing a `root` and `tip` `KinematicStructureEntity` to represent a path through the kinematic graph.

> **Module docstring:** Chains through the kinematic structure of a world.

## Contents

- **Classes:** [`KinematicChain`](#class-kinematicchain) (0 methods)

## Classes

### Class `KinematicChain`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/kinematic_chain.py:L17-L34`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/kinematic_chain.py#L17-L34) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

The chain of connections in the kinematic structure of a world that leads from
`root` to `tip`.

> **Note:** `root` need not be an ancestor of `tip`, as with the handle a
    gripper holds and the gripper's tool frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `KinematicStructureEntity` | *(required)* | The start of the chain, which the pose of `tip` is expressed relative to. |
| `tip` | `KinematicStructureEntity` | *(required)* | The end of the chain. |

*No methods defined directly on this class (pure data/enum/marker class).*
