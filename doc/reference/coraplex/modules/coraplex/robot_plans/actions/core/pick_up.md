[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.core.pick_up`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py) (329 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 4 classes, 0 top-level functions, 12 total functions/methods (11 active, 1 test-only, 0 unreferenced)

## Overview

Implements core object acquisition and holding actions: `ReachAction`, `GraspingAction`, `PickUpAction`, and `FixateObjectAction`. `ReachAction` moves an arm's TCP from a pre-grasp (or retreat) pose onto the grasp pose while optionally opening the gripper at the pre-pose; `GraspingAction` sequences `ReachAction` with a `Parallel` closing step that holds the TCP at the grasp while closing fingers; `PickUpAction` wraps `GraspingAction`, reattaches the grasped body under `tool_frame`, and lifts to the retreat pose (plus a `from_above` helper); and `FixateObjectAction` pins a gripper at its current pose with `WEIGHT_ABOVE_COLLISION_AVOIDANCE` until stopped by its owner.

> **Module docstring:** Actions that take hold of an object: reaching for it, grasping it, picking it up and
holding it in place.

## Contents

- **Classes:** [`ReachAction`](#class-reachaction) (2 methods), [`PickUpAction`](#class-pickupaction) (4 methods), [`GraspingAction`](#class-graspingaction) (3 methods), [`FixateObjectAction`](#class-fixateobjectaction) (3 methods)

## Classes

### Class `ReachAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L53-L116`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L53-L116) | **Bases:** `MovesToolCenterPoint`, `OperatesGripper`, `SequentialAction`, `HasGraspCandidateParameter`, `HasArmParameter`, `HasGraspApproach`, `HasPreApproachCruiseLinearVelocityParameter`, `HasFinalApproachCruiseLinearVelocityParameter`, `HasGraspDetectionThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 43 test

Let the robot reach a specific pose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reverse_reach_order` | `bool` | `False` | Whether to come down onto the grasp from the retreat pose above it, as a release does, instead of from the pre-grasp pose. |
| `open_gripper_at_pre_pose` | `bool` | `False` | Whether to open the gripper once the pre-pose is reached, used by `PickUpAction` to open before its slower final approach. |

#### `ReachAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L80-L85`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L80-L85) (6 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the gripper to touch the surroundings of the grasp it comes down onto.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `ReachAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L87-L116`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L87-L116) (30 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Expands `ReachAction` into sequential TCP and gripper steps computed from `self.grasp_pose_sequence(...)`. It chooses `poses.retreat` when `self.reverse_reach_order` is `True` or `poses.pre_grasp` otherwise, moves the TCP there at `pre_approach_cruise_linear_velocity`, optionally appends a `GripperState.OPEN` goal when `open_gripper_at_pre_pose` is enabled, and finishes with a final approach `CartesianPose` to `poses.grasp` at `final_approach_cruise_linear_velocity`.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `children.append`, `self.tool_center_point_goal`, `self.gripper_goal_type.create_gripper_goal`, `self.arm.end_effector.default_configuration`, `self.grasp_pose_sequence`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `PickUpAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L120-L206`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L120-L206) | **Bases:** `MovesToolCenterPoint`, `ReattachesBranches`, `SequentialAction`, `HasGraspCandidateParameter`, `HasArmParameter`, `HasGraspApproach`, `HasPreApproachCruiseLinearVelocityParameter`, `HasFinalApproachCruiseLinearVelocityParameter`, `HasMaxGraspClosingVelocityParameter`, `HasLiftCruiseLinearVelocityParameter`, `HasObjectFrictionParameter`, `HasGraspDetectionThresholdParameter`, `HasTolerateFingerStallParameter`, `HasFingerStallMinimumTimeParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 33 prod, 50 test

Let the robot pick up an object: take hold of it and lift it clear of its support.

#### `PickUpAction.from_above`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L141-L155`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L141-L155) (15 LOC)

```python
@classmethod
def from_above(cls, *, graspable: IsGraspable, arm: Arm) -> PickUpAction
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The annotation of an object standing upright.
- `arm`: `Arm` — The arm that picks it up.

**Returns:** `PickUpAction` — The pick-up that comes down onto the origin of `graspable` along its z-axis.

**Implementation Details:**
- Key calls: `cls`, `GraspCandidate`, `Pose`, `RotationMatrix.from_rpy`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/coraplex_test/test_bowl_and_cup.py:208 (pick_ups_from_above)`, `test/coraplex_test/test_bowl_and_cup.py:207 (pick_ups_from_above)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2131 (test_a_pick_up_from_above_comes_down_onto_the_objects_origin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2218 (test_a_cup_picked_up_earlier_in_the_plan_ends_upright)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2329 (test_a_cup_picked_up_by_a_statement_ends_upright)` (+2 more)

#### `PickUpAction._grasp_steps`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L157-L183`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L157-L183) (27 LOC)

```python
def _grasp_steps(self) -> list[StatechartNode]
```

**Explanation:** Constructs the pre-lift portion of a pick-up: a `GraspingAction` forwarding all approach, velocity, stall-tolerance, detection, and pose-threshold parameters, followed by any world-model `MoveBranch` node returned by `self.reattach(branch_root=self.grasp_candidate.graspable.root, new_parent=self.arm.end_effector.tool_frame)`. Putting the grasped object under the tool frame makes kinematic simulation carry it with the arm, while `LetContactCarryTheBodies` suppresses the reattachment in physics simulation.

**Contract (Docstring):** A pick-up is a grasp the world is then told about: the object hangs off the tool
frame afterwards, which is what makes it move with the arm.

**Returns:** `list[StatechartNode]` — The steps taking `grasp_candidate`, without lifting the object.

**Implementation Details:**
- Key calls: `GraspingAction`, `self.reattach`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:200 (PickUpAction.create_steps)`

#### `PickUpAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L185-L191`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L185-L191) (7 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the gripper to touch the surroundings of its object, which it is around from reaching for it until it has lifted it clear, the moment the object is put under it included.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `PickUpAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L193-L206`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L193-L206) (14 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `self._grasp_steps`, `self.tool_center_point_goal`, `self.grasp_pose_sequence`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `GraspingAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L210-L284`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L210-L284) | **Bases:** `MovesToolCenterPoint`, `OperatesGripper`, `SequentialAction`, `HasGraspCandidateParameter`, `HasArmParameter`, `HasGraspApproach`, `HasPreApproachCruiseLinearVelocityParameter`, `HasFinalApproachCruiseLinearVelocityParameter`, `HasMaxGraspClosingVelocityParameter`, `HasLiftCruiseLinearVelocityParameter`, `HasObjectFrictionParameter`, `HasGraspDetectionThresholdParameter`, `HasTolerateFingerStallParameter`, `HasFingerStallMinimumTimeParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 17 prod, 31 test

Let the robot take hold of an object: reach onto a grasp and close on it.

What a pick-up does before it lifts, and the whole of it when the object is meant to
stay where it is -- a handle being pulled, say.

#### `GraspingAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L233-L238`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L233-L238) (6 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the gripper to touch the surroundings of the grasp it reaches and closes on.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `GraspingAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L240-L264`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L240-L264) (25 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Expands `GraspingAction` into two sequential steps: a `ReachAction` with `open_gripper_at_pre_pose=True` (propagating all clearance, velocity, and threshold settings) followed by `self.closing_step(...)`. The closing step wraps `self.gripper_goal_type.create_gripper_goal(...)` (for `GripperState.CLOSE` with optional `max_grasp_closing_velocity` and finger-stall parameters) in a `Parallel` alongside a TCP pose hold at `poses.grasp` so the gripper stays steady while closing.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `ReachAction`, `self.closing_step`, `self.gripper_goal_type.create_gripper_goal`, `self.arm.end_effector.default_configuration`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `GraspingAction.closing_step`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L266-L284`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L266-L284) (19 LOC)

```python
def closing_step(self, *, closing_goal: StatechartNode) -> Parallel
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `closing_goal`: `StatechartNode` — A new node closing the gripper on the object.

**Returns:** `Parallel` — A new step running `closing_goal` while the gripper is kept at the grasp, whatever else moves the robot meanwhile.

**Implementation Details:**
- Key calls: `Parallel`, `self.tool_center_point_goal`, `self.grasp_pose_sequence`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:254 (GraspingAction.create_steps)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:503 (CloseFingersToObjectWidth.apply)`

### Class `FixateObjectAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L288-L329`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L288-L329) | **Bases:** `ParallelAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 6 test

Keeps what a gripper holds exactly where it is, by keeping the gripper where it is
when the action starts, whether the object hangs off the gripper or not, such as the
handle of a drawer the gripper holds open.

Like the task it holds, it leaves its end to its owner: beside other nodes in a
parallel it keeps the object in place for as long as the parallel runs, while a
sequence ends it as soon as the gripper holds still.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | The gripper that holds the object. |

#### `FixateObjectAction.inherent_success_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L305-L311`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L305-L311) (7 LOC)

```python
@property
def inherent_success_condition(self) -> Scalar
```

**Explanation:** Differs from :attr:`~coraplex.robot_plans.actions.base.ParallelAction.inherent_s
uccess_condition` in never ending the action itself, because ending it lets the
object go.

**Returns:** `Scalar` — Returns `Scalar.const_false()`.

**Implementation Details:**
- Key calls: `Scalar.const_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_success_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ParallelAction.inherent_success_condition`, `cramph.node.StatechartNode.inherent_success_condition`, `cramph.node.EndedByOwner.inherent_success_condition`

#### `FixateObjectAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L313-L317`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L313-L317) (5 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the gripper to touch the object it is around.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `FixateObjectAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:L319-L329`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/pick_up.py#L319-L329) (11 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `CartesianPose`, `KinematicChain`, `Pose`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
