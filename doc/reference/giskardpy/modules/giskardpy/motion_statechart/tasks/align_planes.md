[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.align_planes`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py) (180 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `AlignPlanes` (a `ConvergingTask` that rotates a tip link's normal vector onto a reference normal vector using slerped vector goal constraints) and `KeepHeldBodyUpright`, which binds the held object's pose in the end effector's tool frame on `on_start` via `ForwardKinematicsBinding` so the grasped object stays vertically aligned with `root_link`'s z-axis.

> **Module docstring:** Tasks turning a plane of a link onto a goal plane.

## Contents

- **Classes:** [`AlignPlanes`](#class-alignplanes) (2 methods), [`KeepHeldBodyUpright`](#class-keepheldbodyupright) (3 methods)

## Classes

### Class `AlignPlanes`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:L33-L107`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py#L33-L107) | **Bases:** `ConvergingTask`, `HasKinematicChainParameter`, `HasTipNormalParameter`, `HasReferenceNormalParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 11 prod, 27 test

Will orient the plane fixed on the tip of `kinematic_chain` to align with the
plane fixed on its root, with an error in radians.

The planes are represented by their normal vectors, `tip_normal` and
`reference_normal`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Above collision avoidance by default. |

#### `AlignPlanes.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:L53-L98`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py#L53-L98) (46 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Transforms and normalizes `tip_normal` (via `express_tip_normal_in_tip`) and `reference_normal`, maps the tip normal into `kinematic_chain.root` through symbolic forward kinematics `root_R_tip`, registers red/blue RViz debug arrows drawn at the tip, adds vector-alignment equality constraints via `add_vector_goal_constraints`, and sets `artifacts.error` to the inter-normal angle.

**Contract (Docstring):** Build motion constraints that rotate the tip plane onto the goal plane.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the angle between the two plane normals.

**Implementation Details:**
- Key calls: `root_V_tip_normal.angle_between`, `artifacts.geometry.add_vector_goal_constraints`, `artifacts.debug_expressions.append`, `DebugExpression`, `Color.from_rgba`, `Vector3.from_iterable`, `root_V_tip_normal.scale`, `self.context.world.compose_forward_kinematics_expression`, `root_V_root_normal.scale`, `self.context.world.transform` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `AlignPlanes.express_tip_normal_in_tip`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:L100-L107`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py#L100-L107) (8 LOC)

```python
def express_tip_normal_in_tip(self) -> Vector3
```

**Explanation:** Implementation defined in source.

**Returns:** `Vector3` — The normal of the tip plane, expressed in the tip of `kinematic_chain`.

**Implementation Details:**
- Key calls: `self.context.world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.align_planes.KeepHeldBodyUpright.express_tip_normal_in_tip`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:61 (AlignPlanes.build_artifacts)`

### Class `KeepHeldBodyUpright`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:L114-L180`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py#L114-L180) | **Bases:** `AlignPlanes`, `HasRootLinkParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 10 test

Turns the body an end effector holds when this task starts until its z-axis points
along the z-axis of `root_link`.

An end effector with no body below its tool frame, as when contact alone carries the
body, keeps the direction in its tool frame that points up when this task starts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The end effector holding the body. |
| `kinematic_chain` | `KinematicChain` | `field(init=False)` | The chain from `root_link` to the tool frame of `end_effector`. |
| `reference_normal` | `Vector3` | `field(init=False)` | The z-axis of `root_link`. |
| `tip_normal` | `Vector3` | `field(init=False)` | The z-axis of the held body, before its pose in the tool frame is applied. |
| `_tool_T_held_body` | `ForwardKinematicsBinding` | `field(init=False, repr=False)` | The pose of the held body in the tool frame, bound when this task starts. |

#### `KeepHeldBodyUpright.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:L148-L162`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py#L148-L162) (15 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Expresses the plane to align over the pose this task binds when it starts.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._tool_T_held_body`, `self.kinematic_chain`, `self.reference_normal`, `self.tip_normal`
- Key calls: `Vector3.Z`, `self._tool_T_held_body.bind`, `ForwardKinematicsBinding`, `PrefixedName`, `str`, `KinematicChain`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `KeepHeldBodyUpright.express_tip_normal_in_tip`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:L164-L169`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py#L164-L169) (6 LOC)

```python
def express_tip_normal_in_tip(self) -> Vector3
```

**Explanation:** Unlike `AlignPlanes.express_tip_normal_in_tip`, applies the pose of the
held body in the tool frame, bound when this task starts.

**Returns:** `Vector3` — The normal of the tip plane, expressed in the tip of `kinematic_chain`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.align_planes.AlignPlanes.express_tip_normal_in_tip) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.align_planes.AlignPlanes.express_tip_normal_in_tip`

#### `KeepHeldBodyUpright.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:L171-L180`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py#L171-L180) (10 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Binds the pose of the body held now, or of `root_link` if none is.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._tool_T_held_body.change_tip`, `super().on_start`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`
