[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.sage_10k.sage10k_actions`

- **Source:** [`experiments/src/experiments/sage_10k/sage10k_actions.py`](../../../../../../experiments/src/experiments/sage_10k/sage10k_actions.py) (99 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `Sage10kOpenDoor`, a `coraplex` `SequentialAction` extending standard container manipulation for Sage10k scenes. Builds a connected-component `PlanarGraphOfBoundingBoxes` free-space map around a door handle, constrains an underspecified `MoveToReach` EQL `StatementNode` to that navigable region, and sequences it with `OpenAction.from_handle`.

> **Module docstring:** Actions the Sage10k demonstrations need on top of those coraplex provides.

## Contents

- **Classes:** [`Sage10kOpenDoor`](#class-sage10kopendoor) (1 methods)

## Classes

### Class `Sage10kOpenDoor`

**Source:** [`experiments/src/experiments/sage_10k/sage10k_actions.py:L27-L99`](../../../../../../experiments/src/experiments/sage_10k/sage10k_actions.py#L27-L99) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 10 prod, 2 test

Open a door.

This action creates a Graph of Convex Sets (GCS) navigation map at the door handle.
Using this GCS, an underspecified move to reach plan is sequenced with an opening
action.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `door` | `Door` | *(required)* |  |

#### `Sage10kOpenDoor.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/sage10k_actions.py:L38-L99`](../../../../../../experiments/src/experiments/sage_10k/sage10k_actions.py#L38-L99) (62 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Overrides `SequentialAction.create_steps` to expand door opening into `[reach_action, open_action]` for `self.door`. Builds a `PlanarGraphOfBoundingBoxes.navigation_map_at_target` at `self.door.handle.root`, computes a local `pre_grasp_pose` 5 cm in front of the handle collision AABB (`x = min_p.x - 0.05`, centered in `y` and `z`), and restricts the GCS graph to the `rustworkx.node_connected_component` containing `Point2.from_pose(pre_grasp_pose)`. Constructs an underspecified `a(MoveToReach)` EQL match with free `(x, y, yaw)` base offset and `variable(Arm, self.world.semantic_annotations)`, constrains `target_pose_offset_robot.position` via `gcs.constrain_to_free_space(...)` (appending the returned condition directly to `reach_query._where_conditions_` to avoid double-registering on the underlying `Entity`), wraps it in a `StatementNode`, and follows it with `OpenAction.from_handle(handle=self.door.handle, arm=arm)`.

**Contract (Docstring):** Build the steps for reaching the handle and opening the door.

A navigation map is created around the door handle and used to constrain an
underspecified reach action, which is sequenced with an opening action.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `OpenAction.from_handle`, `StatementNode`, `reach_query._where_conditions_.append`, `gcs.constrain_to_free_space`, `a(MoveToReach)`, `a`, `a(Pose2D)`, `a(Point2)`, `variable`, `gcs.create_subgraph` (+6 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
