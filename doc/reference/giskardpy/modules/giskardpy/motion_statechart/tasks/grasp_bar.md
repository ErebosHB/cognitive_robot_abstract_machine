[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.grasp_bar`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py) (110 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GraspBar`, a `ConvergingTask` that aligns a tip grasp axis with a cylindrical bar's axis while constraining the tip position only to the nearest point along the finite bar segment (`bar_center +/- bar_length / 2`), leaving position along the bar and roll around it free.

> **Module docstring:** A task that grasps a bar anywhere along its length.

## Contents

- **Classes:** [`GraspBar`](#class-graspbar) (1 methods)

## Classes

### Class `GraspBar`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py:L20-L110`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py#L20-L110) | **Bases:** `ConvergingTask`, `HasKinematicChainParameter`, `HasCruiseLinearVelocityParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 8 test

Like a CartesianPose but with more freedom: the tip link is allowed to be at any
point along the bar axis within `bar_center +/- bar_length / 2`. Its error is the
distance to the bar, in meters.

It aligns `tip_grasp_axis` with `bar_axis` while allowing rotation around it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_grasp_axis` | `Vector3` | *(required)* | Axis of the tip link that will be aligned with the bar axis. |
| `bar_center` | `Point3` | *(required)* | Center of the bar to be grasped. |
| `bar_axis` | `Vector3` | *(required)* | Alignment of the bar to be grasped. |
| `bar_length` | `float` | *(required)* | Length of the bar to be grasped. |
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Priority weight relative to other tasks. |

#### `GraspBar.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py:L59-L110`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py#L59-L110) (52 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Normalizes `tip_grasp_axis` and `bar_axis`, adds vector-goal constraints aligning the tip grasp axis with the bar axis (leaving roll free), computes the nearest point on the line segment `bar_center +/- bar_axis * bar_length / 2` to `root_P_tip`, adds point-goal constraints toward that nearest point, and sets `artifacts.error = distance`.

**Contract (Docstring):** Build motion constraints that pull the tip onto the bar.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance between the tip and the bar segment.

**Implementation Details:**
- Key calls: `artifacts.geometry.add_point_goal_constraints`, `root_P_tip.distance_to_line_segment`, `artifacts.geometry.add_vector_goal_constraints`, `self.context.world.compose_forward_kinematics_expression`, `root_V_bar_axis.scale`, `self.context.world.transform`, `tip_V_tip_grasp_axis.scale`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
