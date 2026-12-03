[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.pointing`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py) (145 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines gaze/aiming tasks `Pointing` (aligning `pointing_axis` directly toward `goal_point` in the tip frame) and `PointingCone` (projecting `pointing_axis` onto a cone of half-angle `cone_theta` around the goal ray so the axis is unconstrained once inside the tolerance cone).

> **Module docstring:** Tasks that point an axis of a link at a goal point.

## Contents

- **Classes:** [`Pointing`](#class-pointing) (2 methods), [`PointingCone`](#class-pointingcone) (2 methods)

## Classes

### Class `Pointing`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:L24-L77`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py#L24-L77) | **Bases:** `CartesianTask`, `HasGoalPointParameter`, `HasPointingAxisParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 20 test

Will orient `pointing_axis` at `goal_point`, with an error in radians.

#### `Pointing.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:L35-L36`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py#L35-L36) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_point.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `Pointing.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:L38-L77`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py#L38-L77) (40 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Computes the unit direction from tip position to `root_P_goal_point`, transforms it into the tip frame (`tip_V_goal_axis`), adds vector-goal constraints aligning `tip_V_goal_axis` with `tip_V_pointing_axis`, registers tip-anchored debug arrows, and sets `artifacts.error` to the angle between `root_V_pointing_axis` and `root_V_goal_axis`.

**Contract (Docstring):** Build motion constraints that swing the pointing axis onto `goal_point`.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the angle between the pointing axis and the goal direction.

**Implementation Details:**
- Key calls: `root_V_pointing_axis.angle_between`, `self.add_goal_and_current_debug_expressions`, `artifacts.geometry.add_vector_goal_constraints`, `tip_V_goal_axis.scale`, `root_T_tip.inverse`, `root_V_goal_axis.scale`, `self.context.world.compose_forward_kinematics_expression`, `tip_V_pointing_axis.scale`, `self.context.world.transform`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `PointingCone`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:L81-L145`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py#L81-L145) | **Bases:** `CartesianTask`, `HasGoalPointParameter`, `HasPointingAxisParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 12 test

Will orient `pointing_axis` at `goal_point` with a cone-shaped tolerance
region, with an error in radians.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cone_theta` | `float` | `0.0` | Slack cone region in radians. |

#### `PointingCone.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:L98-L99`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py#L98-L99) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_point.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `PointingCone.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:L101-L145`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py#L101-L145) (45 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Projects `root_V_pointing_axis` onto the cone of half-angle `self.cone_theta` around `root_V_goal_axis` via `project_to_cone`, adds vector-goal constraints driving the pointing axis toward the projected target vector, attaches debug arrows, and sets `artifacts.error` to the remaining angular distance outside the cone.

**Contract (Docstring):** Build motion constraints that swing the pointing axis into the goal cone.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the angle between the pointing axis and the nearest direction inside the cone.

**Implementation Details:**
- Key calls: `root_V_pointing_axis.angle_between`, `self.add_goal_and_current_debug_expressions`, `artifacts.geometry.add_vector_goal_constraints`, `root_V_pointing_axis.project_to_cone`, `root_T_tip.dot`, `root_V_goal_axis.scale`, `self.context.world.compose_forward_kinematics_expression`, `tip_V_pointing_axis.scale`, `self.context.world.transform`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
