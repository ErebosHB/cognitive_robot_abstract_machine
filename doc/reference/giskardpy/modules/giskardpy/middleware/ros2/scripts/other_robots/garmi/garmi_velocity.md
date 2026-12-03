[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.other_robots.garmi.garmi_velocity`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py) (85 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 1 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Closed-loop ROS 2 velocity controller launcher for the real GARMI robot, introducing `GarmiGiskard` (which raises omnidirectional base velocity DOF weights to `0.02` after world setup so Giskard prefers arm motion over driving) running at 40 Hz with `prediction_horizon=20` and optional `--interactive-marker` support.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`GarmiGiskard`](#class-garmigiskard) (1 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:L52-L81`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py#L52-L81) (30 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for closed-loop GARMI velocity control: parses `--interactive-marker`, initializes the `giskard` background node, constructs `GarmiGiskard` with `GarmiVelocityInterface` at 40 Hz (`prediction_horizon=20`), optionally starts background interactive markers, and runs `giskard.live()`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `giskard.live`, `InteractiveMarkerNode.start_in_background_thread`, `GarmiGiskard`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `GarmiVelocityInterface`, `GiskardServerConfig`, `QPControllerConfig`, `background_node.init_node`, `parser.parse_known_args` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:85 (<module>)`

## Classes

### Class `GarmiGiskard`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:L24-L49`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py#L24-L49) | **Bases:** `Giskard` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Giskard for GARMI, with the velocity of its base weighted by
`base_velocity_weight`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_velocity_weight` | `float` | `field(kw_only=True, default=0.02)` | Objective weight of the velocity of the base's degrees of freedom, ten times the default every other degree of freedom gets, so Giskard prefers moving the arms over driving. |

#### `GarmiGiskard.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:L37-L49`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py#L37-L49) (13 LOC)

```python
def setup(self) -> None
```

**Explanation:** Does what `Giskard.setup` does, then weights the base, whose degrees of
freedom exist only once the world is built.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.qp_controller_config.set_dof_weight`, `self.world.get_connections_by_type`, `super().setup`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.giskard.Giskard.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.middleware.ros2.giskard.Giskard.setup`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_garmi_configs.py:28 (test_garmi_giskard_weights_the_velocity_of_its_base)`
