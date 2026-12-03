[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.core.container`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py) (192 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 3 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements container articulation actions built around `MovesContainerByItsHandle` and its concrete subclasses `OpenAction` and `CloseAction`. Every container action grasps the handle via `GraspingAction`, actuates the parent `ActiveConnection1DOF` joint with GiskardPy's `ArticulateGraspedMechanism` (to its upper limit for opening or `closed_joint_position` for closing), opens the gripper, and retracts along the approach vector past the mechanism child's bounding box while temporarily allowing end-effector collisions. `MovesContainerByItsHandle.from_handle` exposes a cross-package EQL query factory that lazily ranks handle grasps by closeness to the robot's standing pose at grounding time.

> **Module docstring:** The actions that open and close a container by moving its handle.

## Contents

- **Classes:** [`MovesContainerByItsHandle`](#class-movescontainerbyitshandle) (6 methods), [`OpenAction`](#class-openaction) (1 methods), [`CloseAction`](#class-closeaction) (1 methods)

## Classes

### Class `MovesContainerByItsHandle`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L49-L155`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L49-L155) | **Bases:** `MovesToolCenterPoint`, `OperatesGripper`, `SequentialAction`, `HasGraspCandidateParameter`, `HasArmParameter`, `HasApproachClearanceParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 0 test

An action that takes hold of a container's handle by `grasp_candidate`, moves
the container with it, lets go and clears the handle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `release_clearance` | `float` | `0.05` | How far in meters the gripper backs off once it has let go, past where it leaves the bounding box of the body `mechanism` moves. |

#### `MovesContainerByItsHandle.from_handle`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L70-L92`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L70-L92) (23 LOC)

```python
@classmethod
def from_handle(cls, *, handle: Handle, arm: Arm) -> Match
```

**Explanation:** Classmethod EQL query factory that returns an underspecified `Match` for this container action (`OpenAction` or `CloseAction`) targeting `handle` with `arm`. It binds a deferred `Pose2D` `variable` referencing `arm._robot.root` so that `GraspsByCloseness` evaluates and orders all candidate grasps on `handle` by proximity to wherever the robot stands at grounding time; called cross-package by `Sage10kOpenDoor.create_steps` in `experiments`.

**Parameters:**
- `handle`: `Handle` — The handle of the container.
- `arm`: `Arm` — The arm that takes hold of the handle.

**Returns:** `Match` — This action on `handle`, with the grasp left open among the grasps the handle offers, the closest to where the robot stands when it is grounded first.

**Implementation Details:**
- Key calls: `a(cls)`, `a`, `variable_from`, `GraspsByCloseness`, `variable`, `Pose2D`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/sage_10k/sage10k_actions.py:97 (Sage10kOpenDoor.create_steps)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:237 (transport_plan)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:738 (test_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:777 (test_close)`, `test/coraplex_test/test_transporting.py:909 (test_an_opening_of_a_handle_is_grounded_by_every_grasp_the_handle_offers)`, `test/coraplex_test/test_transporting.py:930 (test_an_opening_of_a_handle_first_tries_the_grasp_facing_the_robot)`

#### `MovesContainerByItsHandle._create_mechanism_goal`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L95-L98`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L95-L98) (4 LOC)

```python
@abstractmethod
def _create_mechanism_goal(self) -> MotionStatechartNode
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `MotionStatechartNode` — A new goal moving the container while its handle is held.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.core.container.OpenAction._create_mechanism_goal`, `coraplex.robot_plans.actions.core.container.CloseAction._create_mechanism_goal`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/container.py:144 (MovesContainerByItsHandle.create_steps)`

#### `MovesContainerByItsHandle.mechanism`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L101-L107`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L101-L107) (7 LOC)

```python
@property
def mechanism(self) -> ActiveConnection1DOF
```

**Explanation:** The connection the container moves along while its handle is held.

**Returns:** `ActiveConnection1DOF` — Returns `self.grasp_candidate.graspable.root.get_first_parent_connection_of_type(ActiveConnection1DOF)`.

**Implementation Details:**
- Key calls: `self.grasp_candidate.graspable.root.get_first_parent_connection_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/container.py:121 (MovesContainerByItsHandle.back_off_pose)`, `coraplex/src/coraplex/robot_plans/actions/core/container.py:171 (OpenAction._create_mechanism_goal)`

#### `MovesContainerByItsHandle.back_off_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L109-L127`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L109-L127) (19 LOC)

```python
def back_off_pose(self, *, grasp_pose: Pose, end_effector: EndEffector) -> Pose
```

**Explanation:** The tool frame goal that clears the released handle and the container, back
along the way the gripper came in, so an open gripper still straddling the
handle is drawn off it rather than across it.

**Parameters:**
- `grasp_pose`: `Pose` — The grasp frame the handle was held by.
- `end_effector`: `EndEffector` — The end effector that held it.

**Returns:** `Pose` — The pose the tool frame backs off to, in `grasp_pose`'s frame.

**Implementation Details:**
- Key calls: `HasGraspApproach.pre_grasp_pose`, `HasGraspApproach.distance_to_boundary`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/container.py:149 (MovesContainerByItsHandle.create_steps)`
- Test references: `test/coraplex_test/test_container_actions.py:94 (test_gripper_backs_off_the_handle_after_letting_go)`, `test/coraplex_test/test_container_actions.py:115 (test_back_off_pose_clears_the_grasp_by_the_release_clearance)`, `test/coraplex_test/test_container_actions.py:152 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`

#### `MovesContainerByItsHandle.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L129-L134`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L129-L134) (6 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the gripper on the handle to touch its surroundings, from taking hold of the handle until it has backed off it.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `MovesContainerByItsHandle.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L136-L155`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L136-L155) (20 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `GraspingAction`, `self._create_mechanism_goal`, `self.gripper_goal_type.create_gripper_goal`, `end_effector.default_configuration`, `self.tool_center_point_goal`, `self.back_off_pose`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `OpenAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L162-L172`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L162-L172) | **Bases:** `MovesContainerByItsHandle` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 20 test

Opens a container like object, driving its mechanism to its upper limit.

#### `OpenAction._create_mechanism_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L167-L172`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L167-L172) (6 LOC)

```python
def _create_mechanism_goal(self) -> MotionStatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `MotionStatechartNode` — A new goal moving the container while its handle is held.

**Implementation Details:**
- Key calls: `ArticulateGraspedMechanism`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.core.container.MovesContainerByItsHandle._create_mechanism_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.core.container.MovesContainerByItsHandle._create_mechanism_goal`

### Class `CloseAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L176-L192`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L176-L192) | **Bases:** `MovesContainerByItsHandle` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 12 test

Closes a container like object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `closed_joint_position` | `float` | `0.01` | The joint position, in meters or radians, the container's mechanism is driven to, or its lower limit if that lies above. |

#### `CloseAction._create_mechanism_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/container.py:L187-L192`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/container.py#L187-L192) (6 LOC)

```python
def _create_mechanism_goal(self) -> MotionStatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `MotionStatechartNode` — A new goal moving the container while its handle is held.

**Implementation Details:**
- Key calls: `ArticulateGraspedMechanism`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.core.container.MovesContainerByItsHandle._create_mechanism_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.core.container.MovesContainerByItsHandle._create_mechanism_goal`
