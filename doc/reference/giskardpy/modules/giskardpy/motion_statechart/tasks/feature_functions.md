[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.feature_functions`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py) (385 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 6 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FeatureFunctionGoal` and its concrete geometric relation tasks (`AlignPerpendicular`, `HeightGoal`, `DistanceGoal`, `ReachPoint`, `AngleGoal`), transforming tip-attached controlled features and root-attached reference features into the root frame, registering red/green debug expressions, and adding equality or bounded inequality QP constraints.

> **Module docstring:** Tasks that control a geometric relation between a feature on the tip of a kinematic
chain and one on its root, such as a height, a distance or an angle.

## Contents

- **Classes:** [`FeatureFunctionGoal`](#class-featurefunctiongoal) (3 methods), [`AlignPerpendicular`](#class-alignperpendicular) (2 methods), [`HeightGoal`](#class-heightgoal) (2 methods), [`DistanceGoal`](#class-distancegoal) (2 methods), [`ReachPoint`](#class-reachpoint) (2 methods), [`AngleGoal`](#class-anglegoal) (2 methods)

## Classes

### Class `FeatureFunctionGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L40-L155`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L40-L155) | **Bases:** `ConvergingTask`, `HasKinematicChainParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 3 test

Base for feature tasks operating on geometric features.

`controlled_feature` is fixed on the tip of `kinematic_chain` and
`reference_feature` on its root. Both are transformed into a common frame, and
debug visualizations are registered for them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `controlled_feature` | `Point3 \| Vector3` | `field(init=False)` | The geometric feature (point or vector) that is being controlled, expressed in the tip link frame. |
| `reference_feature` | `Point3 \| Vector3` | `field(init=False)` | The geometric feature (point or vector) that serves as reference, expressed in the root link frame. |

#### `FeatureFunctionGoal.get_controlled_and_reference_features`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L62-L71`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L62-L71) (10 LOC)

```python
@abstractmethod
def get_controlled_and_reference_features(self) -> tuple[Point3 | Vector3, Point3 | Vector3]
```

**Explanation:** Return the controlled and reference features.

**Returns:** `tuple[Point3 | Vector3, Point3 | Vector3]` — Tuple (controlled_feature, reference_feature), each a Point3 or Vector3.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.feature_functions.AlignPerpendicular.get_controlled_and_reference_features`, `giskardpy.motion_statechart.tasks.feature_functions.HeightGoal.get_controlled_and_reference_features`, `giskardpy.motion_statechart.tasks.feature_functions.DistanceGoal.get_controlled_and_reference_features`, `giskardpy.motion_statechart.tasks.feature_functions.ReachPoint.get_controlled_and_reference_features`, `giskardpy.motion_statechart.tasks.feature_functions.AngleGoal.get_controlled_and_reference_features`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:79 (FeatureFunctionGoal.build)`

#### `FeatureFunctionGoal.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L73-L140`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L73-L140) (68 LOC)

```python
def build(self) -> MotionNodeArtifacts
```

**Explanation:** Calls `get_controlled_and_reference_features()`, transforms the reference feature into `kinematic_chain.root` and the controlled feature into `kinematic_chain.tip`, maps the tip feature through symbolic `root_T_tip`, builds red/green `DebugExpression` markers (anchoring vectors at their visualization frame or tip), invokes `super().build()`, and appends those debug expressions to the returned artifacts.

**Contract (Docstring):** Differs from the inherited `build` in also expressing both features relative
to the root of `kinematic_chain` and drawing them as debug expressions.

**Returns:** `MotionNodeArtifacts`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.root_P_controlled_feature`, `self.root_P_reference_feature`, `self.root_V_controlled_feature`, `self.root_V_reference_feature`
- Key calls: `artifacts.debug_expressions.extend`, `super().build`, `super`, `isinstance`, `feature_debug_expressions.append`, `DebugExpression`, `Color.from_rgba`, `self._vector_to_draw`, `self.context.world.compose_forward_kinematics_expression`, `self.context.world.transform` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.ConvergingTask.build, cramph.node.StatechartNode.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build`, `cramph.node.StatechartNode.build`

#### `FeatureFunctionGoal._vector_to_draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L142-L155`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L142-L155) (14 LOC)

```python
def _vector_to_draw(self, *, root_V_feature: Vector3, feature: Vector3) -> Vector3
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root_V_feature`: `Vector3` — `feature` expressed in the root of `kinematic_chain`.
- `feature`: `Vector3` — The vector feature as the task was given it.

**Returns:** `Vector3` — A copy of `root_V_feature` drawn from the visualisation frame of `feature`, or from the tip of `kinematic_chain` if it has none.

**Implementation Details:**
- Key calls: `Vector3.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:108 (FeatureFunctionGoal.build)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:130 (FeatureFunctionGoal.build)`

### Class `AlignPerpendicular`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L159-L194`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L159-L194) | **Bases:** `FeatureFunctionGoal`, `HasTipNormalParameter`, `HasReferenceNormalParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 17 test

Align two normal vectors to be perpendicular.

The goal drives the dot product of `tip_normal` and `reference_normal`
to zero, and its error is the absolute dot product.

#### `AlignPerpendicular.get_controlled_and_reference_features`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L172-L173`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L172-L173) (2 LOC)

```python
def get_controlled_and_reference_features(self)
```

**Explanation (Inherited from `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`):** Return the controlled and reference features.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** Tuple (controlled_feature, reference_feature), each a Point3 or Vector3.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`

#### `AlignPerpendicular.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L175-L194`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L175-L194) (20 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Build a constraint that drives the two normals perpendicular.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is how far the dot product of the two normals is from zero.

**Implementation Details:**
- Key calls: `sm.abs`, `artifacts.constraints.add_equality_constraint`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `HeightGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L198-L242`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L198-L242) | **Bases:** `FeatureFunctionGoal`, `HasTipPointParameter`, `HasReferencePointParameter`, `HasLowerLimitParameter`, `HasUpperLimitParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 17 test

Moves `tip_point` to be the specified distance away from
`reference_point` along the z-axis of the map frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `0.0` | How far outside the limits still counts as achieved. |

#### `HeightGoal.get_controlled_and_reference_features`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L216-L217`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L216-L217) (2 LOC)

```python
def get_controlled_and_reference_features(self)
```

**Explanation (Inherited from `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`):** Return the controlled and reference features.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** Tuple (controlled_feature, reference_feature), each a Point3 or Vector3.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`

#### `HeightGoal.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L219-L242`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L219-L242) (24 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Build a constraint that keeps the height difference within the limits.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is how far the height difference lies outside the limits.

**Implementation Details:**
- Key calls: `sm.max`, `artifacts.constraints.add_inequality_constraint`, `Vector3.Z`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `DistanceGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L246-L302`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L246-L302) | **Bases:** `FeatureFunctionGoal`, `HasTipPointParameter`, `HasReferencePointParameter`, `HasLowerLimitParameter`, `HasUpperLimitParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 18 test

Moves `tip_point` to be the specified distance away from
`reference_point` measured in the x-y-plane of the map frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `0.0` | How far outside the limits still counts as achieved. |

#### `DistanceGoal.get_controlled_and_reference_features`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L264-L265`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L264-L265) (2 LOC)

```python
def get_controlled_and_reference_features(self)
```

**Explanation (Inherited from `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`):** Return the controlled and reference features.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** Tuple (controlled_feature, reference_feature), each a Point3 or Vector3.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`

#### `DistanceGoal.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L267-L302`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L267-L302) (36 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Computes the planar x-y distance `expr = norm([dx, dy, 0])` between controlled and reference points, adds an inequality constraint keeping `expr` within `[lower_limit, upper_limit]`, adds three auxiliary zero-bound stability constraints on `root_V_diff[0..2]`, and sets `artifacts.error = max(lower_limit - expr, expr - upper_limit)`.

**Contract (Docstring):** Build a constraint that keeps the planar distance within the limits.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is how far the planar distance lies outside the limits.

**Implementation Details:**
- Key calls: `sm.max`, `enumerate`, `artifacts.constraints.add_inequality_constraint`, `root_V_diff.norm`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `ReachPoint`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L306-L337`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L306-L337) | **Bases:** `FeatureFunctionGoal`, `HasTipPointParameter`, `HasReferencePointParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 9 test

Drives a controlled point on the tip onto a reference point, with an error in
meters.

#### `ReachPoint.get_controlled_and_reference_features`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L317-L318`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L317-L318) (2 LOC)

```python
def get_controlled_and_reference_features(self) -> tuple[Point3, Point3]
```

**Explanation (Inherited from `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`):** Return the controlled and reference features.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[Point3, Point3]` — Tuple (controlled_feature, reference_feature), each a Point3 or Vector3.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`

#### `ReachPoint.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L320-L337`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L320-L337) (18 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Build a constraint that moves the controlled point onto the reference point.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance between the two points.

**Implementation Details:**
- Key calls: `self.root_P_controlled_feature.euclidean_distance`, `artifacts.geometry.add_point_goal_constraints`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `AngleGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L341-L385`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L341-L385) | **Bases:** `FeatureFunctionGoal`, `HasTipVectorParameter`, `HasReferenceVectorParameter`, `HasLowerAngleParameter`, `HasUpperAngleParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 16 test

Controls the angle between `tip_vector` and `reference_vector` to be
between `lower_angle` and `upper_angle`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `0.0` | How far outside the limits still counts as achieved. |

#### `AngleGoal.get_controlled_and_reference_features`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L359-L360`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L359-L360) (2 LOC)

```python
def get_controlled_and_reference_features(self)
```

**Explanation (Inherited from `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`):** Return the controlled and reference features.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** Tuple (controlled_feature, reference_feature), each a Point3 or Vector3.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.get_controlled_and_reference_features`

#### `AngleGoal.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:L362-L385`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py#L362-L385) (24 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Build a constraint that keeps the angle between the vectors within the limits.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is how far the angle lies outside the limits.

**Implementation Details:**
- Key calls: `sm.max`, `artifacts.constraints.add_inequality_constraint`, `self.root_V_reference_feature.angle_between`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
