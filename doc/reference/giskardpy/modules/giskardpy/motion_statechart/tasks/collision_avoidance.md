[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.collision_avoidance`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py) (740 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 13 classes, 1 top-level functions, 32 total functions/methods (32 active, 0 test-only, 0 unreferenced)

## Overview

Implements whole-body self-collision and environment collision avoidance as motion statechart tasks (`ExternalCollisionAvoidance`, `SelfCollisionAvoidance`, `_ExternalCollisionAvoidanceTask`, `_SelfCollisionAvoidanceTask`, violation cancellation nodes, `BufferZoneScaling`/`LinearBufferZoneScaling`, `UpdateTemporaryCollisionRules`, and `SetInitialTemporaryCollisionRules`). Converts closest-point contact symbols from `semantic_digital_twin` collision variable managers into dynamic-weight inequality constraints (`_weight_while_close`) that zero out when bodies are far apart and abort with `CollisionViolatedError` on penetration.

> **Module docstring:** Motion statechart tasks that keep a robot clear of collisions with itself and its
environment, and the nodes that update the collision rules they follow.

## Contents

- **Top-Level Functions:** [`_single_robot_of_world`](#_single_robot_of_world)
- **Classes:** [`_CollisionAvoidanceTask`](#class-_collisionavoidancetask) (3 methods), [`_CancelBecauseCollisionViolated`](#class-_cancelbecausecollisionviolated) (4 methods), [`CollisionAvoidance`](#class-collisionavoidance) (4 methods), [`BufferZoneScaling`](#class-bufferzonescaling) (2 methods), [`LinearBufferZoneScaling`](#class-linearbufferzonescaling) (1 methods), [`_ExternalCollisionAvoidanceTask`](#class-_externalcollisionavoidancetask) (4 methods), [`_CancelBecauseExternalCollisionViolated`](#class-_cancelbecauseexternalcollisionviolated) (0 methods), [`ExternalCollisionAvoidance`](#class-externalcollisionavoidance) (2 methods), [`UpdateTemporaryCollisionRules`](#class-updatetemporarycollisionrules) (4 methods), [`SetInitialTemporaryCollisionRules`](#class-setinitialtemporarycollisionrules) (2 methods), [`_SelfCollisionAvoidanceTask`](#class-_selfcollisionavoidancetask) (3 methods), [`_CancelBecauseSelfCollisionViolated`](#class-_cancelbecauseselfcollisionviolated) (0 methods), [`SelfCollisionAvoidance`](#class-selfcollisionavoidance) (2 methods)

## Top-Level Functions

### `_single_robot_of_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L177-L191`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L177-L191) (15 LOC)

```python
def _single_robot_of_world(node: CompositeNode) -> AbstractRobot
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `CompositeNode` — The collision avoidance goal that was given no robot.

**Returns:** `AbstractRobot` — The only robot in the world of `node`.

**Implementation Details:**
- Key calls: `len`, `UnexpectedWorldEntityCountError`, `node.world.get_semantic_annotations_by_type`
- Raises: `UnexpectedWorldEntityCountError` (If that world holds no robot or several.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:257 (CollisionAvoidance.expand)`

## Classes

### Class `_CollisionAvoidanceTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L66-L127`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L66-L127) | **Bases:** `Task`, `HasCruiseVelocityParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 2 test

Avoids collisions of `robot` with one inequality constraint per collision it
avoids.

A constraint only weighs anything while collision data was computed for its
collision, so the controller leaves out every collision that is not close.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot` | `AbstractRobot` | *(required)* | The robot whose collisions are avoided. |
| `collision_variable_manager` | `BaseCollisionVariableManager \| None` | `field(default=None, init=False, repr=False)` | The collision variable manager of the context this node is built in, which holds the data of `avoided_contacts`. |
| `avoided_contacts` | `list[AvoidedContact]` | `field(default_factory=list, init=False, repr=False)` | One avoided contact per constraint, in order. |

#### `_CollisionAvoidanceTask.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L96-L97`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L96-L97) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (MotionControlContext,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `_CollisionAvoidanceTask._weight_while_close`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L100-L111`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L100-L111) (12 LOC)

```python
@staticmethod
def _weight_while_close(*, contact_normal: Vector3) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `contact_normal`: `Vector3` — The contact normal of one avoided collision, zero while no collision data was computed for it.

**Returns:** `Scalar` — The collision avoidance weight while there is collision data, zero otherwise.

**Implementation Details:**
- Key calls: `sm.if_eq_zero`, `contact_normal.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:419 (_ExternalCollisionAvoidanceTask.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:699 (_SelfCollisionAvoidanceTask.build_artifacts)`

#### `_CollisionAvoidanceTask._none_violated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L113-L127`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L113-L127) (15 LOC)

```python
def _none_violated(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — An expression that is True while the distance of no avoided contact is below its violated distance.

**Implementation Details:**
- Key calls: `sm.logic_all`, `manager.get_contact_distance_symbol`, `manager.get_violated_distance_symbol`, `Scalar.const_true`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:425 (_ExternalCollisionAvoidanceTask.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:705 (_SelfCollisionAvoidanceTask.build_artifacts)`

### Class `_CancelBecauseCollisionViolated`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L131-L174`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L131-L174) | **Bases:** `CancelStatechart` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 2 test

Cancels the motion when one of the collision avoidance tasks it watches is violated,
raising an exception detailing the violated collisions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tasks` | `list[_CollisionAvoidanceTask]` | *(required)* | The list of collision avoidance tasks to check for collisions. |
| `exception` | `Exception` | `field(init=False, default=Exception)` | Set to init=False, because this class creates its own exception. |

#### `_CancelBecauseCollisionViolated.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L148-L149`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L148-L149) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (MotionControlContext,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `_CancelBecauseCollisionViolated.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L151-L153`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L151-L153) (3 LOC)

```python
def build(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build`):** Called when the statechart compiles this node, and again every time the
kinematic structure of the world changes, so that expressions reading the
structure follow it. Anything registered in `context` belongs in
`set_up`.
> **Warning:** Don't create other nodes within this function.
> **Warning:** An override must return `super().build()`, otherwise
    `set_up` and `build_artifacts` never run.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Mutates state: `self.start_condition`
- Key calls: `NodeArtifacts`, `self.create_violation_condition`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build`

#### `_CancelBecauseCollisionViolated.create_violation_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L155-L162`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L155-L162) (8 LOC)

```python
def create_violation_condition(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — An expression that is True as soon as one of `tasks` observes a violated collision. Without tasks there is nothing to violate, so it stays False.

**Implementation Details:**
- Key calls: `sm.logic_or`, `len`, `Scalar.const_false`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:152 (_CancelBecauseCollisionViolated.build)`

#### `_CancelBecauseCollisionViolated.create_exception`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L164-L174`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L164-L174) (11 LOC)

```python
def create_exception(self) -> CollisionViolatedError
```

**Explanation:** Implementation defined in source.

**Returns:** `CollisionViolatedError` — The exception that cancels the statechart.

**Implementation Details:**
- Key calls: `CollisionViolatedError`, `task.collision_variable_manager.violated_collisions`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CancelStatechart.create_exception) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CancelStatechart.create_exception`

### Class `CollisionAvoidance`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L195-L261`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L195-L261) | **Bases:** `GiskardTickedNode`, `EndedByOwner`, `CompositeNode`, `HasCruiseVelocityParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 0 test

Avoids collisions of the robot with one task, and cancels the motion once one of
them is violated.

> **Note:** Its children are left out of drawings. Set
    `cramph.plotters.plot_specs.NodePlotSpec.collapse_children` of
    `plot_specifications` to False to draw them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plot_specifications` | `NodePlotSpec` | `plot_specification_field(NodePlotSpec.create_collapsed_composite_node_style)` | How this node is drawn: collapsed, so its children are left out. |
| `robot` | `AbstractRobot \| None` | `None` | The robot for which the collision avoidance goal is defined; `None` for the only robot of the world it runs in. |
| `cancel_if_collision_violated` | `bool` | `True` | If True, the motion will be canceled if a collision is violated. |

#### `CollisionAvoidance.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L226-L231`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L226-L231) (6 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (MotionControlContext,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The extensions of the base, and the motion control context the avoidance constraints are built in.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `CollisionAvoidance._create_task`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L234-L237`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L234-L237) (4 LOC)

```python
@abstractmethod
def _create_task(self) -> _CollisionAvoidanceTask
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `_CollisionAvoidanceTask` — A new task avoiding the collisions of `robot`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.collision_avoidance.ExternalCollisionAvoidance._create_task`, `giskardpy.motion_statechart.tasks.collision_avoidance.SelfCollisionAvoidance._create_task`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:258 (CollisionAvoidance.expand)`

#### `CollisionAvoidance._create_cancel_node`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L240-L246`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L240-L246) (7 LOC)

```python
@abstractmethod
def _create_cancel_node(self, *, task: _CollisionAvoidanceTask) -> _CancelBecauseCollisionViolated
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `task`: `_CollisionAvoidanceTask` — The task whose violated collisions cancel the motion.

**Returns:** `_CancelBecauseCollisionViolated` — A new node cancelling the motion once `task` is violated.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.collision_avoidance.ExternalCollisionAvoidance._create_cancel_node`, `giskardpy.motion_statechart.tasks.collision_avoidance.SelfCollisionAvoidance._create_cancel_node`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:261 (CollisionAvoidance.expand)`

#### `CollisionAvoidance.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L248-L261`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L248-L261) (14 LOC)

```python
def expand(self) -> None
```

**Explanation:** Add the task avoiding the collisions of `robot`, and the node cancelling
the motion once one is violated.

The task decides which collisions it avoids when it is built, in the context
that runs it.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.robot`
- Key calls: `self._add_child_to_statechart`, `self._create_cancel_node`, `self._create_task`, `_single_robot_of_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

### Class `BufferZoneScaling`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L268-L313`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L268-L313) | **Bases:** `HasGoalPointParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 0 test

Scales the configured buffer zone distance of each external contact by a factor that
depends on the translational distance between the contact's closest point on the
robot and `goal_point`, bounded by `minimum_scale_factor` and
`maximum_scale_factor`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_scale_factor` | `float` | `0.01` | The smallest factor the configured buffer zone distance is scaled by. |
| `maximum_scale_factor` | `float` | `1.0` | The largest factor the configured buffer zone distance is scaled by. |

#### `BufferZoneScaling.unbounded_scale_factor`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L287-L292`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L287-L292) (6 LOC)

```python
@abstractmethod
def unbounded_scale_factor(self, *, goal_distance: Scalar) -> Scalar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `goal_distance`: `Scalar` — The translational distance between a contact point and `goal_point`, in meters.

**Returns:** `Scalar` — The scale factor before it is bounded.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.collision_avoidance.LinearBufferZoneScaling.unbounded_scale_factor`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:310 (BufferZoneScaling.scale_factor)`

#### `BufferZoneScaling.scale_factor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L294-L313`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L294-L313) (20 LOC)

```python
def scale_factor(self, *, world: World, root_P_contact_point: Point3) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world `goal_point` is in.
- `root_P_contact_point`: `Point3` — The closest point of one contact on the robot, relative to the root of `world`.

**Returns:** `Scalar` — The factor the configured buffer zone distance of that contact is scaled by.

**Implementation Details:**
- Key calls: `sm.limit`, `self.unbounded_scale_factor`, `root_P_goal.euclidean_distance`, `world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:444 (_ExternalCollisionAvoidanceTask._buffer_distance)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1130 (_scale_factor_at_root)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1286 (test_each_external_contact_is_scaled_by_its_own_distance_to_the_goal)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1383 (test_scaled_buffer_zone_lets_the_bot_come_closer_to_an_obstacle_at_its_goal)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:341 (test_buffer_zone_scaling_sent_to_the_server_shrinks_the_buffer_zone_near_the_goal)`

### Class `LinearBufferZoneScaling`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L317-L330`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L317-L330) | **Bases:** `BufferZoneScaling` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 6 test

Scales the buffer zones in proportion to the goal distance, reaching
`maximum_scale_factor` at `full_scale_goal_distance`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `full_scale_goal_distance` | `float` | *(required)* | The goal distance in meters from which on the buffer zones are scaled by `maximum_scale_factor`. |

#### `LinearBufferZoneScaling.unbounded_scale_factor`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L329-L330`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L329-L330) (2 LOC)

```python
def unbounded_scale_factor(self, *, goal_distance: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `goal_distance`: `Scalar` — The translational distance between a contact point and `goal_point`, in meters.

**Returns:** `Scalar` — The scale factor before it is bounded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.collision_avoidance.BufferZoneScaling.unbounded_scale_factor) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.collision_avoidance.BufferZoneScaling.unbounded_scale_factor`

### Class `_ExternalCollisionAvoidanceTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L337-L448`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L337-L448) | **Bases:** `_CollisionAvoidanceTask` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 5 test

Avoids external collisions between every collision group of `robot` and the
objects in the environment closest to it.

For every avoided contact, moves `root_T_group @ group_P_contact` in the direction
of its contact normal until the distance is larger than its buffer zone. Its
observation turns false once a distance drops below its violated distance.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_variable_manager` | `ExternalCollisionVariableManager \| None` | `field(default=None, init=False, repr=False)` |  |
| `avoided_contacts` | `list[AvoidedExternalContact]` | `field(default_factory=list, init=False, repr=False)` |  |
| `buffer_zone_scaling` | `BufferZoneScaling \| None` | `None` | How the buffer zone distance of each external contact is scaled by the distance of its closest point on the robot to a goal, never below its violated distance; `None` keeps the configured buffer zone distances. |

#### `_ExternalCollisionAvoidanceTask.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L362-L377`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L362-L377) (16 LOC)

```python
def build(self) -> NodeArtifacts
```

**Explanation:** Registers every collision group of `robot` that avoids external collisions
with the external collision variable manager of `context`, which this node
reads from then on.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.avoided_contacts`, `self.collision_variable_manager`
- Key calls: `super().build`, `super`, `self._groups_avoiding_external_collisions`, `self.collision_variable_manager.register_group_of_body`, `self.avoided_contacts.extend`, `self.collision_variable_manager.avoided_contacts_of`, `self.context.require_extension(extension_type=MotionControlContext).get_or_create_external_collision_manager`, `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.build`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:617 (test_cancel_node_without_tasks_never_starts)`

#### `_ExternalCollisionAvoidanceTask._groups_avoiding_external_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L379-L392`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L379-L392) (14 LOC)

```python
def _groups_avoiding_external_collisions(self) -> list[CollisionGroup]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionGroup]` — The collision groups rooted in `robot` that hold a body avoiding at least one external collision, each once.

**Implementation Details:**
- Key calls: `self.context.world.collision_manager.get_max_avoided_bodies`, `self.collision_variable_manager.get_collision_group`, `groups.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:372 (_ExternalCollisionAvoidanceTask.build)`

#### `_ExternalCollisionAvoidanceTask.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L394-L426`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L394-L426) (33 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** For each registered `AvoidedExternalContact`, computes the symbolic contact point `root_P_point_on_group` and normal `root_V_contact_normal`, adds a half-space inequality constraint pushing `root_V_contact_normal @ root_P_point_on_group` outward whenever distance is below `_buffer_distance(...)` (optionally scaled by `buffer_zone_scaling` and weighted via `_weight_while_close`), and sets `artifacts.observation = self._none_violated()`.

**Inherited Contract (`giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

**Returns:** `MotionNodeArtifacts` — One inequality constraint per avoided contact that keeps its distance above its buffer zone distance, scaled by `buffer_zone_scaling`, and an observation that is True while no contact is violated.

**Implementation Details:**
- Key calls: `self._none_violated`, `self.context.world.compose_forward_kinematics_expression`, `manager.get_group_a_P_point_on_a_symbol`, `manager.get_root_V_contact_normal_symbol`, `artifacts.constraints.add_inequality_constraint`, `self._buffer_distance`, `manager.get_contact_distance_symbol`, `float`, `self._weight_while_close`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `_ExternalCollisionAvoidanceTask._buffer_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L428-L448`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L428-L448) (21 LOC)

```python
def _buffer_distance(self, *, contact: AvoidedExternalContact, root_P_point_on_group: Point3) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `contact`: `AvoidedExternalContact` — One avoided contact of this task.
- `root_P_point_on_group`: `Point3` — The closest point of `contact` on the robot, relative to the root of the world.

**Returns:** `Scalar` — The buffer zone distance `contact` is kept outside of, scaled by `buffer_zone_scaling`.

**Implementation Details:**
- Key calls: `sm.max`, `self.buffer_zone_scaling.scale_factor`, `manager.get_violated_distance_symbol`, `manager.get_buffer_distance_symbol`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:414 (_ExternalCollisionAvoidanceTask.build_artifacts)`

### Class `_CancelBecauseExternalCollisionViolated`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L452-L460`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L452-L460) | **Bases:** `_CancelBecauseCollisionViolated` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 4 test

Cancels the motion when an external collision is violated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tasks` | `list[_ExternalCollisionAvoidanceTask]` | *(required)* | The external collision avoidance tasks to check for collisions. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExternalCollisionAvoidance`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L464-L489`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L464-L489) | **Bases:** `CollisionAvoidance` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 30 test

Avoids external collisions of every collision group of the robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `buffer_zone_scaling` | `BufferZoneScaling \| None` | `None` | How the buffer zone distance of each external contact is scaled by the distance of its closest point on the robot to a goal, never below its violated distance; `None` keeps the configured buffer zone distances. |

#### `ExternalCollisionAvoidance._create_task`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L476-L482`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L476-L482) (7 LOC)

```python
def _create_task(self) -> _ExternalCollisionAvoidanceTask
```

**Explanation:** Implementation defined in source.

**Returns:** `_ExternalCollisionAvoidanceTask` — A new task avoiding the collisions of `robot`.

**Implementation Details:**
- Key calls: `_ExternalCollisionAvoidanceTask`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_task) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_task`

#### `ExternalCollisionAvoidance._create_cancel_node`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L484-L489`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L484-L489) (6 LOC)

```python
def _create_cancel_node(self, *, task: _ExternalCollisionAvoidanceTask) -> _CancelBecauseExternalCollisionViolated
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `task`: `_ExternalCollisionAvoidanceTask` — The task whose violated collisions cancel the motion.

**Returns:** `_CancelBecauseExternalCollisionViolated` — A new node cancelling the motion once `task` is violated.

**Implementation Details:**
- Key calls: `_CancelBecauseExternalCollisionViolated`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_cancel_node) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_cancel_node`

### Class `UpdateTemporaryCollisionRules`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L496-L538`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L496-L538) | **Bases:** `MotionStatechartNode`, `EndedByOwner` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 8 prod, 38 test

Keeps temporary collision rules in force while it runs, next to the temporary rules
of every other node running at the same time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `temporary_rules` | `list[CollisionRule]` | *(required)* | The rules in force while this node runs. |

#### `UpdateTemporaryCollisionRules.for_end_effector`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L508-L518`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L508-L518) (11 LOC)

```python
@classmethod
def for_end_effector(cls, *, end_effector: EndEffector) -> UpdateTemporaryCollisionRules
```

**Explanation:** Factory classmethod returning an `UpdateTemporaryCollisionRules` node configured with `[AllowCollisionForEndEffector(end_effector=end_effector)]` so an end effector and its grasped object may touch the environment while running. Heavily used cross-package by `coraplex` demos (`GarmiCleanUpDemonstration`) and inside `ArticulateGraspedMechanism`.

**Parameters:**
- `end_effector`: `EndEffector` — The end effector that may touch its surroundings.

**Returns:** `UpdateTemporaryCollisionRules` — A node that lets this end effector, together with whatever it holds, collide with the environment.

**Implementation Details:**
- Key calls: `cls`, `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:450 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:435 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:515 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py:106 (ArticulateGraspedMechanism.expand)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1868 (test_end_effector_rules_free_only_that_end_effector)`

#### `UpdateTemporaryCollisionRules.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L520-L523`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L520-L523) (4 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `sm.Scalar.const_true`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `UpdateTemporaryCollisionRules.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L525-L533`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L525-L533) (9 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.world.collision_manager.put_temporary_rules_in_force`
- Raises: `TemporaryCollisionRulesDependOnOrder` (If it would matter whether `temporary_rules` or the temporary rules already in force are applied first.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `UpdateTemporaryCollisionRules.on_end`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L535-L538`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L535-L538) (4 LOC)

```python
def on_end(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_end`):** Triggered when the node transitions from RUNNING or PAUSED into any terminal
state. Read `life_cycle_state` for the outcome.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.world.collision_manager.take_temporary_rules_out_of_force`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_end) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_end`

### Class `SetInitialTemporaryCollisionRules`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L542-L577`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L542-L577) | **Bases:** `MotionStatechartNode`, `SucceedsOnObservingTrue` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 3 test

Updates the temporary collision rules for the robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `temporary_rules` | `list[CollisionRule]` | *(required)* |  |
| `collision_matrix` | `CollisionMatrix` | `field(init=False)` |  |
| `set_on_build` | `bool` | `True` | Whether to set the collision matrix on build. |

#### `SetInitialTemporaryCollisionRules.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L554-L574`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L554-L574) (21 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Mutates state: `self.collision_matrix`
- Key calls: `sm.Scalar.const_true`, `self.context.world.collision_manager.clear_temporary_rules`, `self.context.world.collision_manager.extend_temporary_rule`, `self.context.world.collision_manager.update_collision_matrix`, `list`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `SetInitialTemporaryCollisionRules.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L576-L577`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L576-L577) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.world.collision_manager.set_collision_matrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

### Class `_SelfCollisionAvoidanceTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L584-L706`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L584-L706) | **Bases:** `_CollisionAvoidanceTask` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 4 test

Avoids self collisions between every checked combination of two collision groups of
`robot`.

For every combination, moves `group_a_P_point_on_a @ group_b_P_point_on_b` of each
of its closest contacts in the direction of the contact's normal until the distance
is larger than its buffer zone, see
`semantic_digital_twin.collision_checking.collision_variable_managers.SelfCollisionVariableManager.avoided_contacts_of`.
Its observation turns false once a distance drops below its violated distance.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collision_variable_manager` | `SelfCollisionVariableManager \| None` | `field(default=None, init=False, repr=False)` |  |
| `avoided_contacts` | `list[AvoidedSelfContact]` | `field(default_factory=list, init=False, repr=False)` |  |
| `checked_combinations` | `list[CollisionGroupCombination]` | `field(default_factory=list, init=False, repr=False)` | Every combination of collision groups this task avoids contacts of, in order. |

#### `_SelfCollisionAvoidanceTask.create_self_collision_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L611-L627`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L611-L627) (17 LOC)

```python
def create_self_collision_matrix(self) -> CollisionMatrix
```

**Explanation:** Creates a collision matrix that contains all body combinations except those that
are always filtered.

We need this because we don't know how the collision matrix might change during
the motion

**Returns:** `CollisionMatrix` — Returns `collision_matrix`.

**Implementation Details:**
- Key calls: `ignore_collision_rule.apply_to_collision_matrix`, `avoid_self_collisions.apply_to_collision_matrix`, `avoid_self_collisions.update`, `AvoidSelfCollisions`, `CollisionMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:638 (_SelfCollisionAvoidanceTask.build)`

#### `_SelfCollisionAvoidanceTask.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L629-L670`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L629-L670) (42 LOC)

```python
def build(self) -> NodeArtifacts
```

**Explanation:** Acquires or creates the shared `SelfCollisionVariableManager` from `MotionControlContext`, constructs the filtered self-collision matrix via `create_self_collision_matrix()`, iterates over all unordered pairs of robot collision groups checked by that matrix, registers each pair with the manager, populates `self.avoided_contacts`, and delegates to `super().build()`.

**Contract (Docstring):** Registers every combination of collision groups of `robot` that the self
collision matrix checks with the self collision variable manager of
`context`, which this node reads from then on.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.avoided_contacts`, `self.checked_combinations`, `self.collision_variable_manager`
- Key calls: `super().build`, `super`, `self.collision_variable_manager.avoided_contacts_of`, `combinations`, `collision_matrix.is_collision_groups_combination_checked`, `self.collision_variable_manager.register_groups_of_body_combination`, `self.checked_combinations.append`, `self.collision_variable_manager.body_pair_to_group_pair`, `self.create_self_collision_matrix`, `self.context.require_extension(extension_type=MotionControlContext).get_or_create_self_collision_manager` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.build`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:617 (test_cancel_node_without_tasks_never_starts)`

#### `_SelfCollisionAvoidanceTask.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L672-L706`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L672-L706) (35 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** For every `AvoidedSelfContact`, computes relative forward kinematics `group_b_T_group_a`, forms the vector from point on B to point on A in group B's frame, projects it onto `group_b_V_contact_normal`, adds a lower-bounded inequality constraint enforcing buffer clearance with `_weight_while_close`, and sets `artifacts.observation = self._none_violated()`.

**Inherited Contract (`giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

**Returns:** `MotionNodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `self._none_violated`, `self.context.world.compose_forward_kinematics_expression`, `manager.get_group_a_P_point_on_a_symbol`, `manager.get_group_b_P_point_on_b_symbol`, `manager.get_group_b_V_contact_normal_symbol`, `artifacts.constraints.add_inequality_constraint`, `manager.get_buffer_distance_symbol`, `manager.get_contact_distance_symbol`, `float`, `self._weight_while_close` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `_CancelBecauseSelfCollisionViolated`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L710-L718`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L710-L718) | **Bases:** `_CancelBecauseCollisionViolated` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 5 test

Cancels the motion when a self collision is violated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tasks` | `list[_SelfCollisionAvoidanceTask]` | *(required)* | The self collision avoidance tasks to check for collisions. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SelfCollisionAvoidance`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L722-L740`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L722-L740) | **Bases:** `CollisionAvoidance` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 29 test

Avoids self collisions between every checked combination of collision groups of the
robot.

#### `SelfCollisionAvoidance._create_task`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L728-L733`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L728-L733) (6 LOC)

```python
def _create_task(self) -> _SelfCollisionAvoidanceTask
```

**Explanation:** Implementation defined in source.

**Returns:** `_SelfCollisionAvoidanceTask` — A new task avoiding the collisions of `robot`.

**Implementation Details:**
- Key calls: `_SelfCollisionAvoidanceTask`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_task) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_task`

#### `SelfCollisionAvoidance._create_cancel_node`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:L735-L740`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py#L735-L740) (6 LOC)

```python
def _create_cancel_node(self, *, task: _SelfCollisionAvoidanceTask) -> _CancelBecauseSelfCollisionViolated
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `task`: `_SelfCollisionAvoidanceTask` — The task whose violated collisions cancel the motion.

**Returns:** `_CancelBecauseSelfCollisionViolated` — A new node cancelling the motion once `task` is violated.

**Implementation Details:**
- Key calls: `_CancelBecauseSelfCollisionViolated`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_cancel_node) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.collision_avoidance.CollisionAvoidance._create_cancel_node`
