[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.monitors.feature_monitors`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py) (185 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 5 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FeatureFunctionMonitor` and its concrete geometric relation observers (`HeightMonitor`, `PerpendicularMonitor`, `DistanceMonitor`, `AngleMonitor`), transforming controlled tip features and reference root features into the chain root frame to monitor z-height, orthogonality, planar distance, or inter-vector angle bounds.

> **Module docstring:** Monitors that observe a geometric relation between a feature on the tip of a kinematic
chain and one on its root, such as a height, a distance or an angle.

## Contents

- **Classes:** [`FeatureFunctionMonitor`](#class-featurefunctionmonitor) (1 methods), [`HeightMonitor`](#class-heightmonitor) (1 methods), [`PerpendicularMonitor`](#class-perpendicularmonitor) (1 methods), [`DistanceMonitor`](#class-distancemonitor) (1 methods), [`AngleMonitor`](#class-anglemonitor) (1 methods)

## Classes

### Class `FeatureFunctionMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L34-L80`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L34-L80) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `HasKinematicChainParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 2 test

Base for monitors that compare a controlled feature, attached to the tip of
`kinematic_chain`, with a reference feature attached to its root, expressed in
the frame of the root.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_feature` | `Point3 \| Vector3` | `field(init=False)` | Reference feature, typically the target for `controlled_feature`. |
| `controlled_feature` | `Point3 \| Vector3` | `field(init=False)` | Controlled feature, typically moved towards `reference_feature`. |

#### `FeatureFunctionMonitor.build_artifacts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L53-L80`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L53-L80) (28 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Transforms `self.reference_feature` into `kinematic_chain.root` and `self.controlled_feature` into `kinematic_chain.tip`, multiplies the tip feature by the symbolic forward kinematics `root_T_tip`, stores the resulting root-frame point/vector attributes (`root_P_*` or `root_V_*`) on `self` for subclasses, and returns empty `NodeArtifacts`.

**Contract (Docstring):** Transform the controlled and reference features into the root link frame and
store them on the node for use by subclasses.

**Returns:** `NodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Mutates state: `self.root_P_controlled_feature`, `self.root_P_reference_feature`, `self.root_V_controlled_feature`, `self.root_V_reference_feature`
- Key calls: `NodeArtifacts`, `isinstance`, `self.context.world.compose_forward_kinematics_expression`, `self.context.world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
- Overridden by: `giskardpy.motion_statechart.monitors.feature_monitors.HeightMonitor.build_artifacts`, `giskardpy.motion_statechart.monitors.feature_monitors.PerpendicularMonitor.build_artifacts`, `giskardpy.motion_statechart.monitors.feature_monitors.DistanceMonitor.build_artifacts`, `giskardpy.motion_statechart.monitors.feature_monitors.AngleMonitor.build_artifacts`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:99 (HeightMonitor.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:126 (PerpendicularMonitor.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:149 (DistanceMonitor.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:177 (AngleMonitor.build_artifacts)`

### Class `HeightMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L84-L108`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L84-L108) | **Bases:** `FeatureFunctionMonitor`, `HasTipPointParameter`, `HasReferencePointParameter`, `HasLowerLimitParameter`, `HasUpperLimitParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 11 test

Observes `True` while the height difference between the controlled and reference
point along the root z-axis is within `[lower_limit, upper_limit]`.

#### `HeightMonitor.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L96-L108`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L96-L108) (13 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`):** Transform the controlled and reference features into the root link frame and
store them on the node for use by subclasses.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Returns `artifacts`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.controlled_feature`, `self.reference_feature`
- Key calls: `sm.logic_and`, `Vector3.Z`, `super().build_artifacts`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts, cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `PerpendicularMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L112-L130`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L112-L130) | **Bases:** `FeatureFunctionMonitor`, `HasTipNormalParameter`, `HasReferenceNormalParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 9 test

Observes `True` while the controlled normal is perpendicular to the reference
normal within `threshold`, which bounds the dot product of the two normals.

#### `PerpendicularMonitor.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L123-L130`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L123-L130) (8 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`):** Transform the controlled and reference features into the root link frame and
store them on the node for use by subclasses.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Returns `artifacts`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.controlled_feature`, `self.reference_feature`
- Key calls: `sm.abs`, `super().build_artifacts`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts, cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `DistanceMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L134-L158`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L134-L158) | **Bases:** `FeatureFunctionMonitor`, `HasTipPointParameter`, `HasReferencePointParameter`, `HasLowerLimitParameter`, `HasUpperLimitParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 11 test

Observes `True` while the planar distance (ignoring the z-axis) between the
controlled and reference point is within `[lower_limit, upper_limit]`.

#### `DistanceMonitor.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L146-L158`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L146-L158) (13 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`):** Transform the controlled and reference features into the root link frame and
store them on the node for use by subclasses.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Returns `artifacts`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.controlled_feature`, `self.reference_feature`
- Key calls: `sm.logic_and`, `root_V_diff.norm`, `super().build_artifacts`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts, cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `AngleMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L162-L185`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L162-L185) | **Bases:** `FeatureFunctionMonitor`, `HasTipVectorParameter`, `HasReferenceVectorParameter`, `HasLowerAngleParameter`, `HasUpperAngleParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 11 test

Observes `True` while the angle between the controlled and reference vector is
within `[lower_angle, upper_angle]`.

#### `AngleMonitor.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py:L174-L185`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/feature_monitors.py#L174-L185) (12 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`):** Transform the controlled and reference features into the root link frame and
store them on the node for use by subclasses.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — Returns `artifacts`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.controlled_feature`, `self.reference_feature`
- Key calls: `sm.logic_and`, `self.root_V_reference_feature.angle_between`, `super().build_artifacts`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts, cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.monitors.feature_monitors.FeatureFunctionMonitor.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
