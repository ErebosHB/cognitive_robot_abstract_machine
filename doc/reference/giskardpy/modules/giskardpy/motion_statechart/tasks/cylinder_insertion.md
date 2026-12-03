[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.cylinder_insertion`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py) (272 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides `StayOnLineTask` (keeping a tool point on a 3D line segment) and the multi-stage composite goal `InsertCylinder`, which expands into five coordinated child tasks (`ReachPoint` above hole, `AngleGoal` tilt, `StayOnLineTask`, downward insertion `ReachPoint`, and final `AlignPlanes` straightening) wired via symbolic start and success conditions.

> **Module docstring:** Tasks that insert a cylinder held by the robot into a hole.

## Contents

- **Classes:** [`StayOnLineTask`](#class-stayonlinetask) (1 methods), [`InsertCylinder`](#class-insertcylinder) (2 methods)

## Classes

### Class `StayOnLineTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:L38-L93`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py#L38-L93) | **Bases:** `ConvergingTask`, `HasKinematicChainParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 3 test

Keeps a point on the tip on the line segment between two points, with an error in
meters.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_P_tool` | `Point3` | *(required)* | The controlled point. |
| `root_P_start` | `Point3` | *(required)* | Start of the line segment. |
| `root_P_end` | `Point3` | *(required)* | End of the line segment. |

#### `StayOnLineTask.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:L63-L93`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py#L63-L93) (31 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Computes symbolic tip tool position `root_P_tool`, evaluates `distance_to_line_segment` against the root-transformed segment `[root_P_start, root_P_end]` to obtain the closest point `root_P_on_line`, adds point-goal constraints pulling `root_P_tool` toward `root_P_on_line`, and sets `artifacts.error = distance_to_line`.

**Contract (Docstring):** Build motion constraints that pull the controlled point onto the line segment.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance between the controlled point and the line segment.

**Implementation Details:**
- Key calls: `artifacts.geometry.add_point_goal_constraints`, `MotionNodeArtifacts`, `root_P_tool.distance_to_line_segment`, `self.context.world.transform`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `InsertCylinder`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:L100-L272`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py#L100-L272) | **Bases:** `GiskardTickedNode`, `EndedByOwner`, `CompositeNode`, `HasTipLinkParameter`, `HasHolePointParameter`, `HasHoleNormalParameter`, `HasWeightParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 8 test

Inserts a grasped cylinder into a hole.

1. Reach a point above the hole while slightly tilted.
2. Move the cylinder down into the hole, staying on the line through the hole.
3. Straighten the cylinder so it is aligned with the hole axis.

Observes True once the cylinder is straightened.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_P_tool` | `Point3` | *(required)* | The point of the cylinder that leads the insertion. |
| `tip_V_axis` | `Vector3` | *(required)* | Insertion axis of the cylinder. |
| `pre_grasp_height` | `float` | `0.2` | Distance above the hole along `hole_normal` at which the insertion starts, in m. |
| `tilt` | `float` | `np.pi / 10` | Angle in rad by which the cylinder is tilted during the approach. |
| `tilt_threshold` | `float` | `0.01` | How far from `tilt` the cylinder still counts as tilted, in rad. |
| `approach_cruise_velocity` | `float` | `0.2` | Sets how fast the point above the hole is approached, in m/s; not strictly enforced. |
| `insertion_cruise_velocity` | `float` | `0.1` | Sets how fast the hole is approached, in m/s; not strictly enforced. |
| `straightening_cruise_velocity` | `float` | `0.05` | Sets how fast the cylinder is straightened, in rad/s; not strictly enforced. |
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Above collision avoidance by default. |
| `reach_top` | `ReachPoint` | `expanded_child_field()` | Moves the leading point above the hole. |
| `tilt_task` | `AngleGoal` | `expanded_child_field()` | Holds the cylinder tilted until it reached the hole. |
| `stay_on_line` | `StayOnLineTask` | `expanded_child_field()` | Keeps the leading point on the line between the hole and the point above it. |
| `insert_task` | `ReachPoint` | `expanded_child_field()` | Moves the leading point into the hole. |
| `tilt_straight_task` | `AlignPlanes` | `expanded_child_field()` | Aligns the cylinder with the hole axis. |

#### `InsertCylinder.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:L190-L266`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py#L190-L266) (77 LOC)

```python
def expand(self) -> None
```

**Explanation:** Transforms `hole_normal` and `hole_point` into the world root, computes `root_P_top` at `pre_grasp_height` above the hole, creates and adds the five child tasks (`reach_top`, `tilt_task`, `stay_on_line`, `insert_task`, `tilt_straight_task`), and wires their symbolic transition conditions so insertion starts only once above-hole-and-tilted and straightening starts once the hole bottom is reached.

**Contract (Docstring):** Create the tasks that reach a point above `hole_point` with the cylinder
tilted, lower it along `hole_normal` into the hole, and straighten it once
it reaches the bottom.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.insert_task`, `self.reach_top`, `self.stay_on_line`, `self.tilt_straight_task`, `self.tilt_task`
- Key calls: `logic_and`, `self._add_children_to_statechart`, `AlignPlanes`, `KinematicChain`, `ReachPoint`, `StayOnLineTask`, `AngleGoal`, `self.context.world.transform`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `InsertCylinder.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:L268-L272`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py#L268-L272) (5 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Observe what straightening the cylinder observes.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
