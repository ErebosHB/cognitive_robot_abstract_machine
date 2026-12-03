[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.sage_10k_dataset.utils`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py) (60 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides `Sage10kActionableScenes` and `create_hsrb_in_world` to spawn an omni-drive HSRB robot into a SAGE-10k `World` for demos and experiments.

## Contents

- **Top-Level Functions:** [`create_hsrb_in_world`](#create_hsrb_in_world)
- **Classes:** [`Sage10kActionableScenes`](#class-sage10kactionablescenes) (0 methods)

## Top-Level Functions

### `create_hsrb_in_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:L36-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py#L36-L60) (25 LOC)

```python
def create_hsrb_in_world(world: World)
```

**Explanation:** Loads the HSRB robot URDF from `coraplex/resources/robots/hsrb.urdf` via `URDFParser.from_file`, attaches an `odom_combined` localization body connected to the robot root by an `OmniDrive`, merges it into `world`, and returns the `HSRB.from_world(world)` semantic robot view.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Key calls: `HSRB.from_world`, `world.merge_world`, `world_with_hsrb.modify_world`, `Body`, `PrefixedName`, `world_with_hsrb.add_kinematic_structure_entity`, `OmniDrive.create_with_dofs`, `world_with_hsrb.add_connection`, `hsrb_parser.create_world`, `URDFParser.from_file` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/sage_10k/demos.py:80 (Sage10kAbstractDemoHSRB.create_world)`

## Classes

### Class `Sage10kActionableScenes`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:L20-L33`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py#L20-L33) | **Bases:** `StrEnum` | **Class references:** 15 prod, 2 test

A collection of Sage10k scenes that can be used for demonstration purposes.

*No methods defined directly on this class (pure data/enum/marker class).*
