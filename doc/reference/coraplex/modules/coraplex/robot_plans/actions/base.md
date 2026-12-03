[Master Index](../../../../../README.md) / [Package Guide (`coraplex`)](../../../../README.md)

# Module `coraplex.robot_plans.actions.base`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py) (340 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 6 classes, 0 top-level functions, 21 total functions/methods (21 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract action hierarchy that bridges high-level CRAM robot plans with `cramph` statechart composite nodes and GiskardPy motion tasks. `Action` subclasses `CoraplexTickedNode` and `CompositeNode`, requiring `RobotAccess`, exposing `designator_parameter` and `rebound_to(world=...)` for trial cloning, managing per-action `temporary_collision_rules` across `on_start`/`on_end`/`on_reset`/`cleanup`, applying `PlanRewriting.configure` during `expand()`, and offering `keep_base_still()` for non-full-body mobile bases. Concrete execution patterns are provided by `GoalAction` (single child goal with trinary observation artifacts) and `ActionOfSteps` subclasses `SequentialAction`, `ParallelAction`, and `TryAllAction`.

> **Module docstring:** The base classes of robot plan actions: actions that pursue a goal and actions composed
of steps run in sequence, in parallel or tried in turn.

## Contents

- **Classes:** [`Action`](#class-action) (15 methods), [`GoalAction`](#class-goalaction) (3 methods), [`ActionOfSteps`](#class-actionofsteps) (2 methods), [`SequentialAction`](#class-sequentialaction) (0 methods), [`ParallelAction`](#class-parallelaction) (1 methods), [`TryAllAction`](#class-tryallaction) (0 methods)

## Classes

### Class `Action`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L47-L226`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L47-L226) | **Bases:** `CoraplexTickedNode`, `CompositeNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 49 prod, 30 test

Something a robot does, described by the parameters it is given and run as a node of
a statechart.

It ends itself once it did what it does, so an action can be a step of another one.
What it does takes one of a few shapes: a `GoalAction` reaches a single goal,
while a `SequentialAction`, `ParallelAction` or `TryAllAction`
is the control structure node of the steps it creates.

A parameter may also be given as an underspecified statement of its value, such as
`a(...)`, which is grounded when the action runs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `temporary_collision_rules` | `list[CollisionRule]` | `field(default_factory=list, init=False, repr=False, metadata=JSONMetadata(serialize=True).as_dict())` | The collision rules in force while this action runs, next to the temporary rules of everything else running at the same time, as created by `create_temporary_collision_rules` when the action is expanded.  They belong to the action rather than to a node beside each of its steps, so they also hold between two steps. Sent along with the action, because a receiver does not expand it again. |

#### `Action.context_extensions_required_to_expand`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L78-L81`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L78-L81) (4 LOC)

```python
@classproperty
def context_extensions_required_to_expand(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().context_extensions_required_to_expand + (RobotAccess,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads only while it expands; a statechart expands such a node only in a context that holds them all, and compiles it without them once it is expanded.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.context_extensions_required_to_expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.context_extensions_required_to_expand`

#### `Action.designator_parameter`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L84-L95`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L84-L95) (12 LOC)

```python
@property
def designator_parameter(self) -> dict[str, Any]
```

**Explanation:** Read-only property returning `{discovered.public_name: getattr(self, discovered.field.name) for discovered in DataclassOnlyIntrospector().discover(owner_cls=type(self)) if discovered.field.init and discovered.f`.

**Returns:** `dict[str, Any]` — Every parameter this action was given, by the name it was given under: the public fields a caller sets that the subclasses of `Action` declare.

**Implementation Details:**
- Key calls: `getattr`, `DataclassOnlyIntrospector().discover`, `DataclassOnlyIntrospector`, `type`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:112 (Action.rebound_to)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:360 (test_a_parallel_action_takes_no_minimum_of_successes)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:505 (test_action_parameters_leave_out_statechart_machinery)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:523 (test_a_keyword_only_field_is_a_parameter)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:529 (test_the_name_of_an_action_is_not_a_parameter)`, `test/coraplex_test/test_designator/test_parameter_mixins.py:205 (test_pick_up_action_takes_its_grasp_and_arm)`

#### `Action.rebound_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L97-L114`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L97-L114) (18 LOC)

```python
def rebound_to(self, *, world: World) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the new action refers to, such as a copy of the one this action refers to.

**Returns:** `Self` — A new action with the parameters of this one, referring to `world`. The actions among those parameters are built anew the same way, since each of them becomes a node of the statechart the new action runs in.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `isinstance`, `value.rebound_to`, `world.rebind_world_entities`, `self.designator_parameter.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/underspecified.py:342 (SubtreeRebuild._rebuild_anew)`, `coraplex/src/coraplex/plans/underspecified.py:354 (SubtreeRebuild._rebuild_statement)`

#### `Action.robot`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L117-L121`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L117-L121) (5 LOC)

```python
@property
def robot(self) -> AbstractRobot
```

**Explanation:** Returns the `AbstractRobot` instance performing this action by querying `self.context.require_extension(extension_type=RobotAccess).robot`. This is the standard way every `coraplex` action and external custom action subclass (such as `Sage10kOpenDoor.create_steps` in `experiments/src/experiments/sage_10k/sage10k_actions.py`) accesses robot kinematics, arms, cameras, and base properties without passing the robot explicitly as an action parameter.

**Returns:** `AbstractRobot` — The robot performing this action.

**Implementation Details:**
- Key calls: `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 43, dynamic: 7, tests: 14)
- Cross-package callers: `experiments/src/experiments/sage_10k/sage10k_actions.py:49 (Sage10kOpenDoor.create_steps)`
- Intra-package callers: `coraplex/src/coraplex/griplink_grippers.py:34 (DriveGriplinkGrippersThroughTheirActionServers.is_applicable)`, `coraplex/src/coraplex/robot_plans/actions/base.py:154 (Action.keep_base_still)`, `coraplex/src/coraplex/robot_plans/actions/composite/carrying.py:47 (CarryAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:89 (FullBodyControlledAction.controlled_root)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:91 (FullBodyControlledAction.controlled_root)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:471 (PouringAction._effective_pour_side)` (+37 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1159 (test_gcs_navigation_needs_a_floor_below_the_robot)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1198 (ElevatorOperator.on_model_change)`, `test/coraplex_test/test_plan/test_plan_transformations.py:215 (MoveGrippersBeforeTorsoMotion.nodes_to_insert)`, `test/coraplex_test/test_plan/test_plan_transformations.py:214 (MoveGrippersBeforeTorsoMotion.nodes_to_insert)`, `test/coraplex_test/test_plan/test_plan_transformations.py:248 (ParkArmsBeforeTorsoMotion.nodes_to_insert)` (+9 more)

#### `Action.controlled_root`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L124-L131`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L124-L131) (8 LOC)

```python
@property
def controlled_root(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.context.require_extension(extension_type=RobotAccess).controlled_root`.

**Returns:** `KinematicStructureEntity` — The topmost entity this action's motions may move the robot relative to, which its Cartesian goals are expressed in.

**Implementation Details:**
- Key calls: `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.FullBodyControlledAction.controlled_root`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:205 (FollowToolCenterPointPathAction._waypoint_goal)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:237 (MoveManipulatorAction.create_goal)`, `coraplex/src/coraplex/robot_plans/mixins.py:591 (MovesToolCenterPoint.tool_center_point_goal)`

#### `Action.enclosing_action_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L134-L143`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L134-L143) (10 LOC)

```python
@classmethod
def enclosing_action_of(cls, *, node: StatechartNode) -> Action | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of a plan.

**Returns:** `Action | None` — The action nearest above `node` in the plan tree, `node` itself if it is an action; None if no action holds it.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:114 (FailureDiagnosis.describe_run)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:176 (RecoveryByRootCause.recover)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:240 (causing_actions)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:285 (test_a_stalled_reach_is_blamed_on_the_navigation_that_placed_the_base)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:644 (test_a_place_depends_on_the_pick_up_that_attached_its_object)`

#### `Action.keep_base_still`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L145-L165`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L145-L165) (21 LOC)

```python
def keep_base_still(self) -> list[MotionStatechartNode]
```

**Explanation:** A goal relative to the robot is bound when it starts, so a base that moves
afterwards, which collision avoidance does to buy clearance, carries the goal
away from its target.

**Returns:** `list[MotionStatechartNode]` — The task holding the robot's base where it stands, empty when the robot has no mobile base or may move its whole body.

**Implementation Details:**
- Key calls: `HoldPose`, `KinematicChain`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:110 (LookAtAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:196 (FollowToolCenterPointPathAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:244 (MoveManipulatorAction.create_goal)`, `coraplex/src/coraplex/robot_plans/mixins.py:607 (MovesToolCenterPoint.tool_center_point_goal)`

#### `Action.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L167-L177`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L167-L177) (11 LOC)

```python
def expand(self) -> None
```

**Explanation:** Creates what this action does below it, once the
`coraplex.plans.plan_transformation.PlanRewriting` of `context`,
if any, configured this action.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.temporary_collision_rules`
- Key calls: `self._create_children`, `self.create_temporary_collision_rules`, `rewriting.configure`, `self.context.get_extension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `Action.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L179-L186`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L179-L186) (8 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — New collision rules to keep in force while this action runs, none by default. New ones for each action, because rules are taken out of force by identity, so an action inside another one with equal rules takes out only its own.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction.create_temporary_collision_rules`, `coraplex.robot_plans.actions.composite.tool_based.PouringAction.create_temporary_collision_rules`, `coraplex.robot_plans.actions.core.container.MovesContainerByItsHandle.create_temporary_collision_rules`, `coraplex.robot_plans.actions.core.pick_up.ReachAction.create_temporary_collision_rules`, `coraplex.robot_plans.actions.core.pick_up.PickUpAction.create_temporary_collision_rules`, `coraplex.robot_plans.actions.core.pick_up.GraspingAction.create_temporary_collision_rules`, `coraplex.robot_plans.actions.core.pick_up.FixateObjectAction.create_temporary_collision_rules`, `coraplex.robot_plans.actions.core.placing.PlaceAction.create_temporary_collision_rules` (+1 more)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:176 (Action.expand)`

#### `Action.on_start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L188-L193`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L188-L193) (6 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.context.world.collision_manager.put_temporary_rules_in_force`, `super().on_start`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.on_start`
- Overridden by: `coraplex.robot_plans.actions.core.placing.PlaceAction.on_start`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/placing.py:157 (PlaceAction.on_start)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:1052 (TurnToAGoalSetOnStart.on_start)`

#### `Action.on_end`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L195-L197`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L195-L197) (3 LOC)

```python
def on_end(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_end`):** Triggered when the node transitions from RUNNING or PAUSED into any terminal
state. Read `life_cycle_state` for the outcome.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().on_end`, `super`, `self._take_temporary_collision_rules_out_of_force`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_end) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_end`

#### `Action.on_reset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L199-L201`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L199-L201) (3 LOC)

```python
def on_reset(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_reset`):** Triggered when the node transitions from any state to NOT_STARTED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().on_reset`, `super`, `self._take_temporary_collision_rules_out_of_force`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_reset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_reset`

#### `Action.cleanup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L203-L209`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L203-L209) (7 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Takes `temporary_collision_rules` out of force, so a run that stopped
while this action ran leaves none of them behind.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().cleanup`, `super`, `self._take_temporary_collision_rules_out_of_force`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.cleanup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.cleanup`

#### `Action._take_temporary_collision_rules_out_of_force`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L211-L219`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L211-L219) (9 LOC)

```python
def _take_temporary_collision_rules_out_of_force(self) -> None
```

**Explanation:** Takes `temporary_collision_rules` out of force, which skips those that are
not in force, so a reset that ends no run changes nothing.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.world.collision_manager.take_temporary_rules_out_of_force`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:196 (Action.on_end)`, `coraplex/src/coraplex/robot_plans/actions/base.py:200 (Action.on_reset)`, `coraplex/src/coraplex/robot_plans/actions/base.py:208 (Action.cleanup)`

#### `Action._create_children`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L222-L226`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L222-L226) (5 LOC)

```python
@abstractmethod
def _create_children(self) -> None
```

**Explanation:** Puts the nodes doing what this action does below it, in the shape of its kind of
action.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.base.GoalAction._create_children`, `coraplex.robot_plans.actions.base.ActionOfSteps._create_children`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:177 (Action.expand)`

### Class `GoalAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L230-L273`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L230-L273) | **Bases:** `Action`, `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 4 test

An action reaching a single goal, the node `create_goal` creates, which stays
a node of its own below the action.

The action reaches its goal once that node did, and declares itself failed as soon
as the node failed. A goal whose owner decides its success, such as a single task,
is ended by the action once it observes True.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal` | `StatechartNode \| None` | `expanded_child_field(default=None)` | The child reaching the goal of this action, None until the action was expanded. |

#### `GoalAction.create_goal`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L246-L250`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L246-L250) (5 LOC)

```python
@abstractmethod
def create_goal(self) -> StatechartNode
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StatechartNode` — A new node reaching the goal of this action. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.core.navigation.NavigateAction.create_goal`, `coraplex.robot_plans.actions.core.robot_body.SetGripperAction.create_goal`, `coraplex.robot_plans.actions.core.robot_body.MoveFingersToWidthAction.create_goal`, `coraplex.robot_plans.actions.core.robot_body.MoveManipulatorAction.create_goal`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:257 (GoalAction._create_children)`

#### `GoalAction._create_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L252-L259`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L252-L259) (8 LOC)

```python
def _create_children(self) -> None
```

**Explanation:** Puts the goal below this action and ends it once it is at its goal, unless it
decides its own success.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.goal`
- Key calls: `self._succeed_at_its_goal`, `self._add_child_to_statechart`, `self.create_goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action._create_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action._create_children`

#### `GoalAction.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L261-L273`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L261-L273) (13 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Report how the goal ended, or nothing while it has not.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `Scalar.const_true`, `Scalar.const_false`, `Scalar.const_trinary_unknown`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `ActionOfSteps`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L277-L302`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L277-L302) | **Bases:** `Action`, `ControlStructureNode`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 0 test

An action that is the control structure node of its own steps, the nodes
`create_steps` creates, so the steps are its children and the control
structure node it also is decides how they run and when they are done.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False, repr=False)` | The steps of this action, which `create_steps` creates when the action is expanded, and which plan transformations may add to. |

#### `ActionOfSteps.create_steps`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L291-L295`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L291-L295) (5 LOC)

```python
@abstractmethod
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.composite.carrying.CarryAction.create_steps`, `coraplex.robot_plans.actions.composite.facing.FaceAndLookAtAction.create_steps`, `coraplex.robot_plans.actions.composite.searching.LookAtAndDetectAction.create_steps`, `coraplex.robot_plans.actions.composite.searching.SearchAction.create_steps`, `coraplex.robot_plans.actions.composite.tool_based.ToolMotionAction.create_steps`, `coraplex.robot_plans.actions.composite.tool_based.WipingAction.create_steps`, `coraplex.robot_plans.actions.composite.tool_based.PouringAction.create_steps`, `coraplex.robot_plans.actions.composite.transporting.TransportAction.create_steps` (+20 more)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:301 (ActionOfSteps._create_children)`

#### `ActionOfSteps._create_children`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L297-L302`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L297-L302) (6 LOC)

```python
def _create_children(self) -> None
```

**Explanation:** Puts the steps below this action and lets the control structure node wire them.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.nodes`
- Key calls: `self.adopt_handed_children`, `self._as_node`, `self.create_steps`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action._create_children) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action._create_children`

### Class `SequentialAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L306-L309`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L306-L309) | **Bases:** `ActionOfSteps`, `Sequence`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 31 prod, 10 test

An action running its steps one after another, done once the last one succeeded.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ParallelAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L313-L332`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L313-L332) | **Bases:** `ActionOfSteps`, `Parallel`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 13 prod, 4 test

An action running its steps side by side, done once all of them are at their goals
together.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_success` | `int \| None` | `field(default=None, init=False, repr=False)` | None, so every step has to be at its goal; how many have to be is up to the action, not a parameter it is described by. |

#### `ParallelAction.inherent_success_condition`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L326-L332`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L326-L332) (7 LOC)

```python
@property
def inherent_success_condition(self) -> Scalar
```

**Explanation:** Differs from `cramph.node.EndedByOwner.inherent_success_condition` of a
parallel in ending the action once it observes True, so it can be a step of
another one.

**Returns:** `Scalar` — The expression by which this node succeeds whatever is written as its `success_condition`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.inherent_success_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.inherent_success_condition`, `cramph.node.EndedByOwner.inherent_success_condition`
- Overridden by: `coraplex.robot_plans.actions.core.pick_up.FixateObjectAction.inherent_success_condition`

### Class `TryAllAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/base.py:L336-L340`](../../../../../../../coraplex/src/coraplex/robot_plans/actions/base.py#L336-L340) | **Bases:** `ActionOfSteps`, `TryAll`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 2 test

An action running its steps side by side as alternatives, done once one of them
succeeded.

*No methods defined directly on this class (pure data/enum/marker class).*
