[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.composite.tool_based`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py) (621 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 6 classes, 0 top-level functions, 27 total functions/methods (27 active, 0 test-only, 0 unreferenced)

## Overview

Implements full-body tool-manipulation composite actions (`FullBodyControlledAction`, `ToolMotionAction`, `MixingAction`, `CuttingAction`, `WipingAction`, and `PouringAction`). `ToolMotionAction` samples local `ToolPath` curves into world-frame waypoints executed via GiskardPy's `CartesianPositionTrajectory` alongside tool-specific `AlignPlanes` constraints, while `WipingAction` wraps execution in a `TryAllAction` with a `Stalled` fallback check near the final waypoint and `PouringAction` computes rim-aligned pre-pour and tilted pouring TCP poses from container bounding boxes.

> **Module docstring:** Actions that use a held tool on something: mixing, cutting, wiping and pouring.

## Contents

- **Classes:** [`FullBodyControlledAction`](#class-fullbodycontrolledaction) (1 methods), [`ToolMotionAction`](#class-toolmotionaction) (8 methods), [`MixingAction`](#class-mixingaction) (3 methods), [`CuttingAction`](#class-cuttingaction) (3 methods), [`WipingAction`](#class-wipingaction) (5 methods), [`PouringAction`](#class-pouringaction) (7 methods)

## Classes

### Class `FullBodyControlledAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L76-L91`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L76-L91) | **Bases:** `Action`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 0 test

An action that controls the robot's full body, so the base can support the arm
motion.

#### `FullBodyControlledAction.controlled_root`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L83-L91`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L83-L91) (9 LOC)

```python
@property
def controlled_root(self) -> KinematicStructureEntity
```

**Explanation:** Computes and returns the `controlled_root` value via `isinstance`.

**Returns:** `KinematicStructureEntity` — The world root for a robot with a mobile base, since driving the base while manipulating moves the robot relative to the world; the robot's own root otherwise.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.controlled_root`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:184 (ToolMotionAction._tool_path_steps)`, `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:70 (KeepTheTorsoUprightWhileUsingATool.nodes_to_insert)`

### Class `ToolMotionAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L95-L202`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L95-L202) | **Bases:** `FullBodyControlledAction`, `MovesToolCenterPoint`, `ActionOfSteps`, `HasArmParameter`, `HasToolParameter`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 8 prod, 0 test

An action that moves a tool held by `arm` along a sampled tool path while
keeping the tool aligned with its target.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pointer_stride` | `int` | `1` | Keep every Nth sampled waypoint for execution. |
| `maximum_skip_ahead` | `int` | `2` | How many waypoints ahead the tool may already be heading for, so a path is followed as a continuous stroke rather than stopping at every point. |

#### `ToolMotionAction._build_tool_path`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L120-L123`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L120-L123) (4 LOC)

```python
@abstractmethod
def _build_tool_path(self) -> ToolPath
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `ToolPath` — The tool path of this action in its local frame.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.MixingAction._build_tool_path`, `coraplex.robot_plans.actions.composite.tool_based.CuttingAction._build_tool_path`, `coraplex.robot_plans.actions.composite.tool_based.WipingAction._build_tool_path`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:143 (ToolMotionAction._waypoints)`

#### `ToolMotionAction._path_frame`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L126-L129`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L126-L129) (4 LOC)

```python
@abstractmethod
def _path_frame(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `HomogeneousTransformationMatrix` — The frame the tool path is expressed in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.MixingAction._path_frame`, `coraplex.robot_plans.actions.composite.tool_based.CuttingAction._path_frame`, `coraplex.robot_plans.actions.composite.tool_based.WipingAction._path_frame`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:143 (ToolMotionAction._waypoints)`

#### `ToolMotionAction._alignment_target`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L133-L136`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L133-L136) (4 LOC)

```python
@property
@abstractmethod
def _alignment_target(self) -> Body | Pose | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Body | Pose | None` — The target the tool is aligned with during the motion.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.MixingAction._alignment_target`, `coraplex.robot_plans.actions.composite.tool_based.CuttingAction._alignment_target`, `coraplex.robot_plans.actions.composite.tool_based.WipingAction._alignment_target`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:159 (ToolMotionAction._alignment_pairs)`

#### `ToolMotionAction._waypoints`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L139-L151`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L139-L151) (13 LOC)

```python
@cached_property
def _waypoints(self) -> list[Point3]
```

**Explanation:** Cached property returning `waypoints`.

**Returns:** `list[Point3]` — The sampled waypoints of the tool path in the world frame.

**Implementation Details:**
- Key calls: `MissingWaypoints`, `Point3`, `max`, `int`, `self._build_tool_path().sample`, `self._build_tool_path`, `self._path_frame`
- Raises: `MissingWaypoints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:197 (ToolMotionAction._tool_path_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:410 (WipingAction.create_steps)`
- Test references: `test/coraplex_test/test_tool_based_actions.py:411 (test_a_wipe_counts_as_done_once_the_tool_reached_its_final_waypoint)`

#### `ToolMotionAction._alignment_pairs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L154-L162`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L154-L162) (9 LOC)

```python
@property
def _alignment_pairs(self) -> list[AlignmentPair]
```

**Explanation:** Computes and returns the `_alignment_pairs` value via `self.tool.tool_alignment`.

**Returns:** `list[AlignmentPair]` — The normal pairs that keep the tool aligned with its target during the motion, or an empty list if there is no alignment target.

**Implementation Details:**
- Key calls: `self.tool.tool_alignment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:193 (ToolMotionAction._tool_path_steps)`

#### `ToolMotionAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L164-L169`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L164-L169) (6 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the manipulator holding the tool to touch what the tool works on, for the whole stroke.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `ToolMotionAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L171-L176`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L171-L176) (6 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — The nodes moving the tool along the sampled waypoints while keeping it aligned with its target, see `_tool_path_steps`.

**Implementation Details:**
- Key calls: `self._tool_path_steps`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.WipingAction.create_steps`

#### `ToolMotionAction._tool_path_steps`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L178-L202`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L178-L202) (25 LOC)

```python
def _tool_path_steps(self) -> list[StatechartNode]
```

**Explanation:** Builds the concurrent GiskardPy motion nodes that execute a tool stroke from `self.controlled_root` to `self.tool.get_tool_frame()`. It creates an `AlignPlanes` task for every `AlignmentPair` returned by `self._alignment_pairs` alongside a `CartesianPositionTrajectory` over `self._waypoints` configured with `self.maximum_skip_ahead`, `self.position_threshold`, and `WEIGHT_BELOW_COLLISION_AVOIDANCE`, returning `[trajectory, *alignments]`.

**Returns:** `list[StatechartNode]` — The nodes following the sampled waypoints with the tool together, holding every alignment the tool asks for while it moves, to be run side by side.

**Implementation Details:**
- Key calls: `CartesianPositionTrajectory`, `KinematicChain`, `float`, `AlignPlanes`, `self.tool.get_tool_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:176 (ToolMotionAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:400 (WipingAction.create_steps)`

### Class `MixingAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L206-L237`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L206-L237) | **Bases:** `ToolMotionAction`, `ParallelAction` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 11 test

Mix the contents of a container with a tool.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container` | `Body` | *(required)* | The container (e.g., a bowl) whose contents are mixed. |
| `mix_duration` | `float` | `0.0` | Total mixing time in seconds for a continuous stir loop.  If not positive, a short spiral pattern is used instead. |

#### `MixingAction._build_tool_path`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L223-L230`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L223-L230) (8 LOC)

```python
def _build_tool_path(self) -> ToolPath
```

**Explanation:** Implementation defined in source.

**Returns:** `ToolPath` — The tool path of this action in its local frame.

**Implementation Details:**
- Key calls: `build_container_path`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._build_tool_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._build_tool_path`

#### `MixingAction._path_frame`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L232-L233`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L232-L233) (2 LOC)

```python
def _path_frame(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Implementation defined in source.

**Returns:** `HomogeneousTransformationMatrix` — The frame the tool path is expressed in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._path_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._path_frame`

#### `MixingAction._alignment_target`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L236-L237`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L236-L237) (2 LOC)

```python
@property
def _alignment_target(self) -> Body | Pose | None
```

**Explanation:** Read-only property returning `self.container`.

**Returns:** `Body | Pose | None` — The target the tool is aligned with during the motion.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._alignment_target) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._alignment_target`

### Class `CuttingAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L241-L290`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L241-L290) | **Bases:** `ToolMotionAction`, `ParallelAction` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 6 test

Cut a food object with a tool.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_to_cut` | `Body` | *(required)* | The object to cut. |
| `technique` | `CuttingTechnique` | `CuttingTechnique.SAW` | The cutting technique to use. |
| `slice_thickness` | `float \| None` | `None` | Target slice thickness in meters, controlling the spacing between cut anchors.  Derived from `number_of_cuts_on_local_x_axis` and the object size if None. |
| `number_of_cuts_on_local_x_axis` | `int \| None` | `None` | Number of cut passes along the object's local X axis.  Derived from `slice_thickness` and the object size if None. |
| `slicing_priority` | `SlicingPriority` | `SlicingPriority.THICKNESS` | Parameter that is kept when `slice_thickness` and `number_of_cuts_on_local_x_axis` do not both fit the object. |

#### `CuttingAction._build_tool_path`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L276-L283`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L276-L283) (8 LOC)

```python
def _build_tool_path(self) -> ToolPath
```

**Explanation:** Implementation defined in source.

**Returns:** `ToolPath` — The tool path of this action in its local frame.

**Implementation Details:**
- Key calls: `build_cutting_path`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._build_tool_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._build_tool_path`

#### `CuttingAction._path_frame`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L285-L286`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L285-L286) (2 LOC)

```python
def _path_frame(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Implementation defined in source.

**Returns:** `HomogeneousTransformationMatrix` — The frame the tool path is expressed in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._path_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._path_frame`

#### `CuttingAction._alignment_target`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L289-L290`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L289-L290) (2 LOC)

```python
@property
def _alignment_target(self) -> Body | Pose | None
```

**Explanation:** Read-only property returning `self.object_to_cut`.

**Returns:** `Body | Pose | None` — The target the tool is aligned with during the motion.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._alignment_target) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._alignment_target`

### Class `WipingAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L294-L414`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L294-L414) | **Bases:** `ToolMotionAction`, `TryAllAction` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 11 test

Wipe a surface or a patch around a target pose with a tool.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `surface` | `Body \| None` | `None` | The surface body to wipe.  If None, `target_pose` is used instead. |
| `target_pose` | `Pose \| None` | `None` | Center pose of the wiping patch.  Only used if `surface` is None. |
| `technique` | `WipingTechnique` | `WipingTechnique.WIPE` | The wiping technique to use. |
| `length` | `float` | `0.2` | Sweep length in meters for the spreading motion. |
| `cycles` | `float` | `1.0` | Number of sweep cycles for the spreading motion. |
| `final_waypoint_threshold` | `float` | `0.08` | Accept a stalled motion as successful if the tool ended up within this distance in meters of the final waypoint. |
| `stall_timeout` | `timedelta` | `timedelta(seconds=2)` | How long the tool may make no progress along its path before the wipe is checked for having reached the final waypoint.  > **Note:** Has to be shorter than the stall timeout of the executor, which otherwise     aborts the plan first. |

#### `WipingAction.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L343-L349`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L343-L349) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `WipingTargetMissing`, `super().__post_init__`, `super`
- Raises: `WipingTargetMissing` (If neither a surface nor a target pose is given.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__post_init__`, `cramph.composites.ControlStructureNode.__post_init__`

#### `WipingAction._build_tool_path`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L351-L378`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L351-L378) (28 LOC)

```python
def _build_tool_path(self) -> ToolPath
```

**Explanation:** Generates the local `ToolPath` for wiping either a physical `Body` or an open patch centered at `self.target_pose`. When `self.surface` is provided it delegates to `build_surface_path(self.surface, technique=self.technique)`; otherwise it returns a single 2.0 s `ToolPathSegment` using `planar_sweep_x` (with `self.length` and `max(1.0, self.cycles)`) for `WipingTechnique.SPREAD` or `planar_spiral_xy` (`r0=0.00`, `r1=0.12`, 2.5 cycles) for other techniques.

**Returns:** `ToolPath` — The tool path of this action in its local frame.

**Implementation Details:**
- Key calls: `ToolPath`, `ToolPathSegment`, `planar_spiral_xy`, `planar_sweep_x`, `float`, `max`, `build_surface_path`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._build_tool_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._build_tool_path`

#### `WipingAction._path_frame`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L380-L385`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L380-L385) (6 LOC)

```python
def _path_frame(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Implementation defined in source.

**Returns:** `HomogeneousTransformationMatrix` — The frame the tool path is expressed in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._path_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._path_frame`

#### `WipingAction._alignment_target`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L388-L391`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L388-L391) (4 LOC)

```python
@property
def _alignment_target(self) -> Body | Pose | None
```

**Explanation:** Implementation defined in source.

**Returns:** `Body | Pose | None` — The target the tool is aligned with during the motion.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._alignment_target) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction._alignment_target`

#### `WipingAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L393-L414`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L393-L414) (22 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — The goal moving the tool along the sampled waypoints, and as an alternative to it, the tool having reached the final waypoint once that motion stalled, since the last stretch of a wipe often stalls against the surface.

**Implementation Details:**
- Key calls: `PausedUntilTrue`, `Stalled`, `PositionReached`, `KinematicChain`, `Parallel`, `self._tool_path_steps`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction.create_steps`, `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `PouringAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L418-L621`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L418-L621) | **Bases:** `FullBodyControlledAction`, `MovesToolCenterPoint`, `SequentialAction`, `HasArmParameter` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 8 test

Pour from a held source container into a target container by tilting the source next
to the target's rim.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_container` | `Body` | *(required)* | The container that is poured into. |
| `source_container` | `Tool` | *(required)* | The container held by `arm` that is poured from. |
| `tilt_angle` | `float` | `1.85` | Tilt angle in radians applied to the source container while pouring. |
| `pour_side` | `PouringSide \| None` | `None` | Robot-relative side of the target container to pour from.  Defaults to the side of the pouring arm, so one-arm robots can still use either side's pouring geometry. |
| `pour_side_offset` | `float` | `0.0` | Extra lateral offset in meters of the pour point from the target container's center. |
| `pour_approach_offset` | `float` | `0.0` | Extra offset in meters away from the target container along the approach direction. |
| `pour_height` | `float` | `0.13` | TCP height in meters above the target container for the pre-pour pose. |

#### `PouringAction._effective_pour_side`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L464-L473`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L464-L473) (10 LOC)

```python
def _effective_pour_side(self) -> PouringSide
```

**Explanation:** Implementation defined in source.

**Returns:** `PouringSide` — The requested pour side, or the side of the pouring arm if none was requested.

**Implementation Details:**
- Key calls: `self.robot.get_right_arm_if_specified`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:535 (PouringAction._pour_poses)`
- Test references: `test/coraplex_test/test_tool_based_actions.py:284 (test_pouring_pours_to_the_side_of_its_arm_unless_told_otherwise)`

#### `PouringAction._mouth_height_above_tool_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L475-L497`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L475-L497) (23 LOC)

```python
def _mouth_height_above_tool_frame(self) -> float
```

**Explanation:** Implementation defined in source.

**Returns:** `float` — Height in meters of the source container's opening above the arm's tool frame, measured along the tool frame's z axis.

**Implementation Details:**
- Key calls: `float`, `np.array`, `self.source_container.root.visual.as_bounding_box_collection_in_frame(self.source_container.root).bounding_box`, `self.source_container.root.visual.as_bounding_box_collection_in_frame`, `self.world.compute_forward_kinematics_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:547 (PouringAction._pour_poses)`

#### `PouringAction._approach_direction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L499-L528`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L499-L528) (30 LOC)

```python
def _approach_direction(self, *, target_pose: Pose, robot_pose: Pose) -> tuple[float, float]
```

**Explanation:** Computes the normalized horizontal XY unit vector from `robot_pose` toward `target_pose` (defaulting to `(1.0, 0.0)` when nearly coincident), then snaps it to whichever of the target container's four local horizontal axes (`±x`, `±y` rotated by `target_pose.quaternion`) maximizes the dot product. Snapping to a container face normal ensures the robot approaches flat sides rather than pouring over a rectangular container's corner.

**Parameters:**
- `target_pose`: `Pose`
- `robot_pose`: `Pose`

**Returns:** `tuple[float, float]` — The XY unit vector from the robot toward the target container, snapped to the target's nearest local axis so the pour never aims at a corner.

**Implementation Details:**
- Key calls: `float`, `math.hypot`, `int`, `np.argmax`, `np.dot`, `np.array`, `target_rotation.apply`, `Rotation.from_quat`, `target_pose.quaternion.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:539 (PouringAction._pour_poses)`

#### `PouringAction._pour_poses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L530-L581`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L530-L581) (52 LOC)

```python
def _pour_poses(self) -> tuple[Pose, Pose]
```

**Explanation:** Computes the world-frame `(pre_pour_pose, pour_pose)` pair positioned beside the target container's rim on `_effective_pour_side()`. It projects the lateral offset from `pour_side_offset` plus `sin(tilt_angle) * max(_mouth_height_above_tool_frame(), 0.0)` along the robot-right axis so the source mouth clears and aligns over the target center during tilting, computes `yaw_to_target` (flipping by `pi` for `PouringSide.LEFT`), and applies a signed y-axis rotation by `tilt_angle` to produce `pour_pose`.

**Returns:** `tuple[Pose, Pose]` — The pre-pour pose next to the target container's rim and the tilted pouring pose.

**Implementation Details:**
- Key calls: `self._pose_from_rotation`, `Rotation.from_euler`, `math.atan2`, `float`, `math.sin`, `max`, `self._mouth_height_above_tool_frame`, `self._approach_direction`, `self._effective_pour_side`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:617 (PouringAction.create_steps)`
- Test references: `test/coraplex_test/test_tool_based_actions.py:227 (test_pouring_action_poses_tilt_and_mirror)`, `test/coraplex_test/test_tool_based_actions.py:247 (test_pouring_action_poses_tilt_and_mirror)`, `test/coraplex_test/test_tool_based_actions.py:320 (test_pouring_action_pour_point_lands_on_target_container_center)`

#### `PouringAction._pose_from_rotation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L583-L603`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L583-L603) (21 LOC)

```python
def _pose_from_rotation(self, *, x: float, y: float, z: float, rotation: Rotation) -> Pose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `x`: `float` — X position of the pose in the world frame.
- `y`: `float` — Y position of the pose in the world frame.
- `z`: `float` — Z position of the pose in the world frame.
- `rotation`: `Rotation` — Orientation of the pose.

**Returns:** `Pose` — The pose in the world frame.

**Implementation Details:**
- Key calls: `Pose.from_xyz_quaternion`, `rotation.as_quat`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:575 (PouringAction._pour_poses)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:578 (PouringAction._pour_poses)`

#### `PouringAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L605-L610`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L605-L610) (6 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the manipulator holding the source container to touch the rim it pours over.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `PouringAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:L612-L621`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py#L612-L621) (10 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — The goals moving the source container to the pre-pour pose and then tilting it into the pouring pose.

**Implementation Details:**
- Key calls: `self.tool_center_point_goal`, `self._pour_poses`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
