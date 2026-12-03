[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_tracy_montessori_demo.rviz_demo`

- **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py) (68 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Kinematic RViz runner (`RvizRunner`) for the Tracy Montessori shape-sorting demo. Builds Tracy's world locally, attaches event-driven `TFPublisher` and `VizMarkerPublisher` to a ROS 2 node, and executes `ShapeSortingPlan` using `KinematicallySimulatedPlanExecutor`.

> **Module docstring:** The montessori demo drawn in RViz, with Tracy moved kinematically rather than simulated.
Run it from this folder::

    python rviz_demo.py

Watch it with a `MarkerArray` display on `/semworld/viz_marker`, whose durability has
to be set to transient local for the markers to arrive.

Neither publisher is driven by a ROS timer: each one publishes from a callback the world
itself calls when its model or its state changes, so the node needs nothing spinning it.

## Contents

- **Classes:** [`RvizRunner`](#class-rvizrunner) (1 methods)

## Classes

### Class `RvizRunner`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:L32-L64`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py#L32-L64) | **Bases:** `DemoRunner` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Draws the scene in RViz and carries the sorting plan out kinematically.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_name` | `str` | `'tracy_montessori_demo_rviz'` | The name of the ROS node the scene is published through. |

#### `RvizRunner.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:L42-L64`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py#L42-L64) (23 LOC)

```python
def run(self) -> None
```

**Explanation:** Entry point for the kinematic RViz Tracy Montessori demo: builds the scene world, initializes a ROS 2 node with event-driven `TFPublisher` and `VizMarkerPublisher`, triggers an initial `world.notify_state_change()`, and compiles, executes, and closes `ShapeSortingPlan` with `KinematicallySimulatedPlanExecutor`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `executor.close`, `executor.execute`, `executor.compile`, `ShapeSortingPlan(scene=self.scene).build`, `ShapeSortingPlan`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `world.notify_state_change`, `VizMarkerPublisher` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:68 (<module>)`
