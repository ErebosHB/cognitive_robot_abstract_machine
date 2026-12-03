[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.core.placing`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/placing.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py) (172 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PlaceAction`, which sets a held `graspable` down at `goal_pose` regardless of how it was originally grasped. Using `HasVariablePoses`, it allocates symbolic `pre_grasp`, `grasp`, and `retreat` variable poses at expansion time and populates them dynamically in `on_start()` by measuring the actual live grasp via `end_effector.body_T_grasp`, then executes transport-to-retreat, descent-to-grasp, parallel gripper opening with TCP hold, `MoveBranch` detachment back to `world.root`, and retraction to `pre_grasp`.

> **Module docstring:** The action that puts down what an arm holds.

## Contents

- **Classes:** [`PlaceAction`](#class-placeaction) (5 methods)

## Classes

### Class `PlaceAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/placing.py:L41-L172`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py#L41-L172) | **Bases:** `MovesToolCenterPoint`, `OperatesGripper`, `ReattachesBranches`, `HasVariablePoses`, `SequentialAction`, `HasArmParameter`, `HasGraspableParameter`, `HasGoalPoseParameter`, `HasGraspApproach`, `HasPlacingCruiseLinearVelocityParameter`, `HasTransportCruiseLinearVelocityParameter`, `HasMaxReleaseOpeningVelocityParameter`, `HasRetractCruiseLinearVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 19 prod, 45 test

Puts down `graspable`, which `arm` holds, so that it ends up at
`goal_pose` however it is held.

The grasp is measured when the place starts, so the place can be planned before the
object is picked up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_tool_goals` | `GraspPoseSequence \| None` | `field(default=None, init=False, repr=False, metadata=JSONMetadata(serialize=True).as_dict())` | The tool frame goals releasing the object, set to the release of the grasp measured when this place starts.  Sent along with the place, because a receiver does not expand it again. |

#### `PlaceAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/placing.py:L77-L83`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py#L77-L83) (7 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the gripper of `arm` to touch the surroundings of the object, which it is around from setting it down until it has retracted, the moment the object is put back under the world included.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `PlaceAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/placing.py:L85-L133`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py#L85-L133) (49 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Allocates symbolic `pre_grasp`, `grasp`, and `retreat` variable poses in `self.goal_pose.reference_frame` (later populated in `on_start` from the live measured grasp) and returns the five-step release sequence. The sequence carries the held object above the target (`retreat`), lowers it (`grasp`), opens the gripper in `Parallel` with holding the TCP at `grasp`, detaches `graspable.root` back to `self.world.root` via `reattach`, and retracts the empty gripper along the reverse approach vector to `pre_grasp`.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Mutates state: `self._tool_goals`
- Key calls: `self.tool_center_point_goal`, `Parallel`, `self.gripper_goal_type.create_gripper_goal`, `self.arm.end_effector.default_configuration`, `self.reattach`, `GraspPoseSequence`, `self.create_variable_pose`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `PlaceAction.variable_poses`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/placing.py:L136-L137`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py#L136-L137) (2 LOC)

```python
@property
def variable_poses(self) -> list[Pose]
```

**Explanation:** Read-only property returning `self._tool_goals.poses`.

**Returns:** `list[Pose]` — The poses of this action made by `create_variable_pose`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.mixins.HasVariablePoses.variable_poses) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.mixins.HasVariablePoses.variable_poses`

#### `PlaceAction.compute_world_access`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/placing.py:L139-L149`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py#L139-L149) (11 LOC)

```python
def compute_world_access(self) -> WorldAccess
```

**Explanation:** Differs from `cramph.node.StatechartNode.compute_world_access` in also
reading where `graspable` is attached, since the grasp it releases is
measured there when it starts.

**Returns:** `WorldAccess` — What this built node changes and reads in the world: here, the degrees of freedom its observation reads.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().compute_world_access().union_with`, `super().compute_world_access`, `super`, `WorldAccess`, `frozenset`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.compute_world_access) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.compute_world_access`

#### `PlaceAction.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/placing.py:L151-L172`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/placing.py#L151-L172) (22 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Differs from `coraplex.robot_plans.actions.base.Action.on_start` in also
setting `_tool_goals` to the release of the grasp `arm` has on
`graspable` now.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `zip`, `self.set_variable_pose`, `self.grasp_pose_sequence`, `grasp.moved_to`, `GraspCandidate`, `end_effector.body_T_grasp`, `super().on_start`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.on_start, cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `coraplex.robot_plans.actions.base.Action.on_start`, `cramph.node.StatechartNode.on_start`
- Test references: `test/coraplex_test/test_placing.py:73 (_start)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:1052 (TurnToAGoalSetOnStart.on_start)`
