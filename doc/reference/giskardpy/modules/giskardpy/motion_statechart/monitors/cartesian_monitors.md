[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.monitors.cartesian_monitors`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py) (274 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 7 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Provides symbolic kinematic goal monitors (`RootRelativeGoalMonitor`, `PoseReached`, `PositionReached`, `OrientationReached`, `PointingAt`, `VectorsAligned`, `DistanceToLine`) that observe `True` once a kinematic chain's tip satisfies Euclidean, rotational, alignment, or line-segment proximity thresholds.

> **Module docstring:** Monitors observing whether the tip of a kinematic chain has reached a goal.

## Contents

- **Classes:** [`RootRelativeGoalMonitor`](#class-rootrelativegoalmonitor) (1 methods), [`PoseReached`](#class-posereached) (2 methods), [`PositionReached`](#class-positionreached) (2 methods), [`OrientationReached`](#class-orientationreached) (2 methods), [`PointingAt`](#class-pointingat) (1 methods), [`VectorsAligned`](#class-vectorsaligned) (1 methods), [`DistanceToLine`](#class-distancetoline) (1 methods)

## Classes

### Class `RootRelativeGoalMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L37-L51`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L37-L51) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `BindsGoalReferenceFrame`, `HasKinematicChainParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 0 test

A monitor observing the tip of `kinematic_chain` against a goal whose frame is
read relative to its root.

#### `RootRelativeGoalMonitor.goal_binding_root`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L50-L51`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L50-L51) (2 LOC)

```python
@property
def goal_binding_root(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.kinematic_chain.root`.

**Returns:** `KinematicStructureEntity` — The frame the pose of `goal_reference_frame` is read relative to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_binding_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_binding_root`

### Class `PoseReached`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L55-L92`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L55-L92) | **Bases:** `RootRelativeGoalMonitor`, `HasGoalPoseParameter`, `HasPositionThresholdParameter`, `HasOrientationThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 8 test

Observes `True` once the tip link has reached `goal_pose` within the
position and orientation thresholds.

#### `PoseReached.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L67-L68`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L67-L68) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_pose.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `PoseReached.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L70-L92`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L70-L92) (23 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Artifacts observing whether the tip is within `position_threshold` of the goal position and within `orientation_threshold` of the goal orientation.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.logic_and`, `sm.abs`, `root_T_current.rotation_matrix.rotational_distance`, `root_T_goal.position.euclidean_distance`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `PositionReached`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L96-L118`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L96-L118) | **Bases:** `RootRelativeGoalMonitor`, `HasGoalPointParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 13 test

Observes `True` once the tip link is within `threshold` meters of
`goal_point`.

#### `PositionReached.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L105-L106`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L105-L106) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_point.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `PositionReached.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L108-L118`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L108-L118) (11 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Artifacts observing whether the tip is within `threshold` of `goal_point`.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `root_P_goal.euclidean_distance`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `OrientationReached`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L122-L144`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L122-L144) | **Bases:** `RootRelativeGoalMonitor`, `HasGoalOrientationParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 8 test

Observes `True` once the orientation of the tip link is within `threshold`
radians of `goal_orientation`.

#### `OrientationReached.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L131-L132`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L131-L132) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_orientation.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `OrientationReached.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L134-L144`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L134-L144) (11 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Artifacts observing whether the tip is turned less than `threshold` away from `goal_orientation`.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.abs`, `root_R_current.rotational_distance`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `PointingAt`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L151-L186`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L151-L186) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `HasKinematicChainParameter`, `HasGoalPointParameter`, `HasPointingAxisParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 8 test

Observes `True` once the pointing axis of the tip link passes within
`threshold` meters of `goal_point`.

#### `PointingAt.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L164-L186`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L164-L186) (23 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Artifacts observing whether the line along `pointing_axis` from the tip passes within `threshold` of `goal_point`.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.abs`, `root_P_goal_point.project_to_line`, `root_T_tip.dot`, `self.context.world.compose_forward_kinematics_expression`, `tip_V_pointing_axis.scale`, `self.context.world.transform`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `VectorsAligned`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L190-L223`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L190-L223) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `HasKinematicChainParameter`, `HasTipNormalParameter`, `HasReferenceNormalParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 9 test

Observes `True` once `tip_normal` is aligned with `reference_normal`
within `threshold` radians.

#### `VectorsAligned.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L203-L223`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L203-L223) (21 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Artifacts observing whether the angle between `tip_normal` and `reference_normal` is below `threshold`.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `root_V_tip_normal.angle_between`, `root_R_tip.dot`, `self.context.world.compose_forward_kinematics_expression`, `root_V_root_normal.scale`, `self.context.world.transform`, `tip_V_tip_normal.scale`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `DistanceToLine`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L227-L274`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L227-L274) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `HasKinematicChainParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 5 test

Observes `True` once the tip link is within `threshold` meters of the line
segment centered at `center_point` along `line_axis`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `center_point` | `Point3` | *(required)* | Center of the line segment. |
| `line_axis` | `Vector3` | *(required)* | Direction of the line segment. |
| `line_length` | `float` | *(required)* | Length of the line segment. |

#### `DistanceToLine.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py:L253-L274`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/cartesian_monitors.py#L253-L274) (22 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Artifacts observing whether the tip is within `threshold` of the line segment of `line_length` centred on `center_point`.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `root_P_current.distance_to_line_segment`, `self.context.world.transform`, `root_V_line_axis.scale`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
