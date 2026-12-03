[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.core.misc`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py) (220 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides perception and reach-positioning core actions: `DetectAction` and `MoveToReach`. `DetectAction` validates target parameters, builds a `PerceptionQuery` (defaulting to a 3 m box around `self.robot.root`), and delegates to a `PerceptionTask` answered by its configured `PerceptionSource` (`WORLD_MODEL` by default, reconfigurable to `ROBOKUDO` via `DetectWithRoboKudo`). `MoveToReach` computes a 2D standing pose offset from a grasp frame with an optional `hip_rotation` yaw and executes a `NavigateAction` followed by `MoveManipulatorAction`.

> **Module docstring:** Actions that detect objects around the robot and bring it within reach of a target.

## Contents

- **Classes:** [`DetectAction`](#class-detectaction) (4 methods), [`MoveToReach`](#class-movetoreach) (2 methods)

## Classes

### Class `DetectAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L39-L148`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L39-L148) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 13 prod, 33 test

Detects an object and writes the pose it is seen at into the world.

The action fails if no such object is seen.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `technique` | `DetectionTechnique` | *(required)* | The technique that should be used for detection. |
| `state` | `DetectionState \| None` | `None` | The state of the detection, e.g Start Stop for continues perception. |
| `object_sem_annotation` | `type[SemanticAnnotation]` | `None` | The type of the object that should be detected, only considered if technique is equal to Type.  > **Note:** Defaults to `None`; kept as `Type[...]` (not `Optional`) because     ormatic cannot map `Optional[Type]` and would otherwise drop this column. |
| `detection_box` | `VolumetricBoundingBox \| None` | `None` | The box in which the object should be detected, None for the box around the robot's base that `default_detection_distance` spans. |
| `trust_detected_orientation` | `bool` | `True` | Whether to trust the perception source's detected orientation.  When False, only the detected position corrects the object's pose in the world; its existing orientation is kept. See `coraplex.perception.PerceptionQuery.trust_detected_orientation`. |
| `accept_first_if_multiple` | `bool` | `False` | Whether several candidates may be resolved by taking the first one.  When False, several candidates raise `coraplex.exceptions.UnidentifiedDetections` instead of being chosen between. |
| `perception_source` | `PerceptionSource` | `field(default=PerceptionSource.WORLD_MODEL, init=False)` | What answers the detection. |

#### `DetectAction.default_detection_distance`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L96-L101`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L96-L101) (6 LOC)

```python
@classproperty
def default_detection_distance(cls) -> float
```

**Explanation:** Class-level property returning `3.0`.

**Returns:** `float` — How far from the robot's base, horizontally in every direction and upwards, an object is detected when no `detection_box` is given.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:139 (DetectAction._box_around_robot)`
- Test references: `test/coraplex_test/test_perception.py:1190 (test_a_detection_without_a_box_looks_as_far_to_every_side_of_the_robot)`

#### `DetectAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L103-L110`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L103-L110) (8 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `PerceptionTask`, `self._build_query`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `DetectAction._build_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L112-L132`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L112-L132) (21 LOC)

```python
def _build_query(self) -> PerceptionQuery
```

**Explanation:** Build the perception query from this action's parameters.

**Returns:** `PerceptionQuery` — The perception query that the detection motion answers.

**Implementation Details:**
- Key calls: `PerceptionQuery`, `self._box_around_robot`, `DetectionTargetMissing`
- Raises: `DetectionTargetMissing` (If neither an object type nor a box is given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:106 (DetectAction.create_steps)`

#### `DetectAction._box_around_robot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L134-L148`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L134-L148) (15 LOC)

```python
def _box_around_robot(self) -> VolumetricBoundingBox
```

**Explanation:** Implementation defined in source.

**Returns:** `VolumetricBoundingBox` — The box reaching `default_detection_distance` from the robot's base horizontally in every direction and upwards from it.

**Implementation Details:**
- Key calls: `VolumetricBoundingBox`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:125 (DetectAction._build_query)`

### Class `MoveToReach`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L152-L220`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L152-L220) | **Bases:** `MovesToolCenterPoint`, `SequentialAction`, `HasArmParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 10 test

Let the robot move to a position facing the target and reach with the end effector of
`arm`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_pose_offset_robot` | `Pose2D` | *(required)* | The pose where the robot should stand with regard to the end effector target pose.  2D since z-axis is not relevant. |
| `hip_rotation` | `float` | *(required)* | Additional yaw applied to the orientation facing the target directly. |
| `reference_T_grasp` | `Pose` | *(required)* | The grasp frame the end effector is to reach. |

#### `MoveToReach.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L179-L191`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L179-L191) (13 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `NavigateAction`, `MoveManipulatorAction`, `self.arm.end_effector.tool_frame_goal_for_grasp`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `MoveToReach.standing_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/misc.py:L194-L220`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/misc.py#L194-L220) (27 LOC)

```python
@property
def standing_pose(self) -> Pose2D
```

**Explanation:** Calculates the world-frame 2D base standing pose from which the robot should reach `self.reference_T_grasp`. It builds a horizontal direction vector pointing from `target_pose_offset_robot` back toward the target, constructs a rotation matrix aligning the robot's x-axis with that direction and world z-axis plus `self.hip_rotation` yaw, composes `reference_T_target @ target_T_robot`, transforms the pose into `self.world.root`, and projects it via `Pose2D.from_pose`.

**Contract (Docstring):** Calculates the pose where the robot should stand to reach the target.

**Returns:** `Pose2D` — The calculated standing pose on the floor.

**Implementation Details:**
- Key calls: `Pose2D.from_pose`, `self.world.transform`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3`, `RotationMatrix.from_vectors`, `RotationMatrix.from_rpy`, `Vector3.Z`, `target_V_robot.scale`, `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:181 (MoveToReach.create_steps)`
