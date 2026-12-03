[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.composite.transporting`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py) (409 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 5 classes, 0 top-level functions, 11 total functions/methods (10 active, 1 test-only, 0 unreferenced)

## Overview

Implements high-level mobile manipulation composite actions (`TransportAction`, `PickAndPlaceAction`, `MoveAndPlaceAction`, `MoveAndPickUpAction`, and `MoveAndOpenAction`) that combine base navigation, arm parking, facing/looking, grasping/picking, upright carrying, placing, and container opening. Its classmethod factories (`from_standing_position`, `from_graspable_by_closest_grasps`, `from_handle_by_closest_grasps`) are among the most heavily used cross-package APIs in `coraplex`, powering both concrete plans (`experiments/sage_10k`) and EQL-grounded plans (`experiments/querying.py`) over `ReachabilityLocation` and `GraspsByCloseness`.

> **Module docstring:** Actions that take an object or open a container from where the robot stands.

## Contents

- **Classes:** [`TransportAction`](#class-transportaction) (2 methods), [`PickAndPlaceAction`](#class-pickandplaceaction) (1 methods), [`MoveAndPlaceAction`](#class-moveandplaceaction) (2 methods), [`MoveAndPickUpAction`](#class-moveandpickupaction) (3 methods), [`MoveAndOpenAction`](#class-moveandopenaction) (3 methods)

## Classes

### Class `TransportAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L44-L120`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L44-L120) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 8 prod, 27 test

Picks an object up with one step and puts it down with another.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pick_up` | `MoveAndPickUpAction` | *(required)* | The step that picks the object up. |
| `place` | `MoveAndPlaceAction` | *(required)* | The step that puts down what `pick_up` picked up. |

#### `TransportAction.from_graspable_by_closest_grasps`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L60-L111`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L60-L111) (52 LOC)

```python
@classmethod
def from_graspable_by_closest_grasps(cls, *, graspable: IsGraspable, goal_pose: Pose, arm: Arm, context: StatechartContext, number_of_grasps: int=GraspsByCloseness.number_of_grasps) -> Self
```

**Explanation:** High-level classmethod factory that constructs a `TransportAction` whose `pick_up` and `place` steps are underspecified EQL queries grounded lazily at execution time. It builds `pick_up` via `MoveAndPickUpAction.from_graspable_by_closest_grasps` and `place` via `a(MoveAndPlaceAction)` whose `CarryAction` samples `NavigateAction.planar_goal_pose` from a `ReachabilityLocation` around `goal_pose`; actively called cross-package by `experiments/src/experiments/querying.py` (`build_plan`).

**Contract (Docstring):** A transport that takes `graspable` to `goal_pose`, standing wherever each step
can be carried out from and taking the object by the grasps closest to the robot
there.

**Parameters:**
- `graspable`: `IsGraspable` — The object to transport.
- `goal_pose`: `Pose` — Where to put the object down.
- `arm`: `Arm` — The arm that carries the object.
- `context`: `StatechartContext` — The context of the plan the steps run in, whose robot performs them.
- `number_of_grasps`: `int` = `GraspsByCloseness.number_of_grasps` — How many of the object's grasps closest to a standing pose are tried from there.

**Returns:** `Self` — The transport, standing near the object to pick it up and near the target to place it.

**Implementation Details:**
- Key calls: `cls`, `MoveAndPickUpAction.from_graspable_by_closest_grasps`, `a(MoveAndPlaceAction)`, `a`, `a(CarryAction)`, `a(NavigateAction)`, `variable`, `ReachabilityLocation`, `a(FaceAndLookAtAction)`, `a(FaceAtAction)` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 3, dynamic: 0, tests: 12)
- Cross-package callers: `experiments/src/experiments/querying.py:253 (build_plan)`, `experiments/src/experiments/querying.py:245 (build_plan)`, `experiments/src/experiments/querying.py:235 (build_plan)`
- Intra-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:369 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:363 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:357 (BulletWorldDemonstration.build_statechart)`
- Test references: `test/coraplex_test/test_bowl_grasping.py:159 (test_transporting_a_bowl_grasps_it_at_its_rim)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:813 (test_transport)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:864 (test_transport_open_container)`, `test/coraplex_test/test_memory_leak.py:73 (test_ref_chain_after_copy_with_execute_complex_plan)`, `test/coraplex_test/test_orm/test_ormatic_designator.py:164 (test_a_plan_whose_transport_still_holds_queries_cannot_be_stored)` (+7 more)

#### `TransportAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L113-L120`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L113-L120) (8 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `ParkArmsAction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `PickAndPlaceAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L124-L144`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L124-L144) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 6 test

Picks an object up with one step and puts it down with another, without moving the
base of the robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pick_up` | `PickUpAction` | *(required)* | The step that picks the object up. |
| `place` | `PlaceAction` | *(required)* | The step that puts down what `pick_up` picked up. |

#### `PickAndPlaceAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L140-L144`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L140-L144) (5 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `MoveAndPlaceAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L148-L202`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L148-L202) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 9 prod, 16 test

Carries the object upright to where the robot stands, faces the target and places
the object there.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `carry` | `CarryAction` | *(required)* | The step carrying the object to where the robot stands while placing. |
| `face_and_look_at` | `FaceAndLookAtAction` | *(required)* | The turn towards the target and the look at it. |
| `place` | `PlaceAction` | *(required)* | The step that puts the object down. |

#### `MoveAndPlaceAction.from_standing_position`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L170-L195`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L170-L195) (26 LOC)

```python
@classmethod
def from_standing_position(cls, *, standing_position: Pose2D, graspable: IsGraspable, goal_pose: Pose, arm: Arm) -> Self
```

**Explanation:** Convenience classmethod factory that builds a fully concrete `MoveAndPlaceAction` from an explicit `standing_position`, `graspable`, `goal_pose`, and `arm`. It wires a `CarryAction` (driving to `standing_position` while holding `arm` upright), a `FaceAndLookAtAction` aimed at `goal_pose`, and a `PlaceAction`; heavily invoked cross-package across `experiments/src/experiments/sage_10k/demos.py`.

**Parameters:**
- `standing_position`: `Pose2D` — Where the robot stands while placing.
- `graspable`: `IsGraspable` — The object to put down.
- `goal_pose`: `Pose` — Where to put the object down.
- `arm`: `Arm` — The arm that holds the object.

**Returns:** `Self` — The step placing the object from `standing_position`.

**Implementation Details:**
- Key calls: `cls`, `CarryAction`, `NavigateAction`, `FaceAndLookAtAction`, `FaceAtAction`, `LookAtAction`, `PlaceAction`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/sage_10k/demos.py:258 (Sage10kGymDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:405 (Sage10kCraftsmanLobbyDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:558 (Sage10kVaporwave.plan)`, `experiments/src/experiments/sage_10k/demos.py:697 (Sage10kSouthwesternStoreDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:821 (Sage10kBrutalistStoreDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:929 (Sage10kAmericanBuffetDemo.plan)`
- Test references: `test/coraplex_test/test_orm/test_ormatic_designator.py:125 (complex_plan)`, `test/coraplex_test/test_transporting.py:857 (test_a_move_and_place_from_a_standing_position_places_with_the_given_arm)`, `test/coraplex_test/test_transporting.py:1015 (_placing_the_held_milk)`

#### `MoveAndPlaceAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L197-L202`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L197-L202) (6 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `MoveAndPickUpAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L206-L310`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L206-L310) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 19 prod, 27 test

Navigates to where the robot stands, faces the object and picks it up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `navigate` | `NavigateAction` | *(required)* | The step to where the robot stands while picking up. |
| `face_and_look_at` | `FaceAndLookAtAction` | *(required)* | The turn towards the object and the look at it. |
| `pick_up` | `PickUpAction` | *(required)* | The step that picks the object up. |

#### `MoveAndPickUpAction.from_standing_position`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L227-L257`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L227-L257) (31 LOC)

```python
@classmethod
def from_standing_position(cls, *, standing_position: Pose2D, grasp: GraspCandidate, arm: Arm, approach_clearance: float=HasApproachClearanceParameter.approach_clearance, retreat_distance: float=HasRetreatDistanceParameter.retreat_distance) -> Self
```

**Explanation:** Convenience classmethod factory that builds a fully concrete `MoveAndPickUpAction` from a known `standing_position`, `GraspCandidate`, and `arm` (with optional `approach_clearance` and `retreat_distance`). It constructs `NavigateAction`, `FaceAndLookAtAction` targeting `Pose(reference_frame=grasp.graspable.root)`, and `PickUpAction`; this is the single highest cross-package call site in `coraplex` (9 call sites in `experiments/src/experiments/sage_10k/demos.py`).

**Parameters:**
- `standing_position`: `Pose2D` — Where the robot stands while picking up.
- `grasp`: `GraspCandidate` — The grasp to take hold by, which also names the object.
- `arm`: `Arm` — The arm to pick up with.
- `approach_clearance`: `float` = `HasApproachClearanceParameter.approach_clearance` — How far from the grasp the gripper approaches from.
- `retreat_distance`: `float` = `HasRetreatDistanceParameter.retreat_distance` — How far the gripper retreats with the object.

**Returns:** `Self` — The step picking the object up from `standing_position`.

**Implementation Details:**
- Key calls: `cls`, `NavigateAction`, `FaceAndLookAtAction`, `FaceAtAction`, `LookAtAction`, `PickUpAction`, `Pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 0, tests: 7)
- Cross-package callers: `experiments/src/experiments/sage_10k/demos.py:252 (Sage10kGymDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:322 (Sage10kTVStudioDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:400 (Sage10kCraftsmanLobbyDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:479 (Sage10kTropicalWarehouse.plan)`, `experiments/src/experiments/sage_10k/demos.py:547 (Sage10kVaporwave.plan)`, `experiments/src/experiments/sage_10k/demos.py:636 (Sage10kEclecticResidence.plan)` (+3 more)
- Test references: `test/coraplex_test/test_orm/test_ormatic_designator.py:118 (complex_plan)`, `test/coraplex_test/test_plan/test_plan_transformations.py:947 (test_the_drawer_is_opened_before_a_move_and_pick_up_rather_than_inside_it)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1293 (test_a_move_and_pick_up_of_an_object_in_no_drawer_is_left_alone)`, `test/coraplex_test/test_transporting.py:264 (test_move_and_pick_up_takes_the_grasp_it_was_given)`, `test/coraplex_test/test_transporting.py:289 (test_move_and_pick_up_approaches_with_the_clearances_it_was_given)` (+2 more)

#### `MoveAndPickUpAction.from_graspable_by_closest_grasps`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L260-L303`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L260-L303) (44 LOC)

```python
@classmethod
def from_graspable_by_closest_grasps(cls, *, graspable: IsGraspable, arm: Arm, context: StatechartContext, number_of_grasps: int=GraspsByCloseness.number_of_grasps) -> Match
```

**Explanation:** EQL query factory returning a `Match` for `MoveAndPickUpAction` that leaves both the standing position and grasp choice underspecified. It defines a shared `standing_position` `Pose2D` `variable` sampled from `ReachabilityLocation` around `graspable.root` and binds `PickUpAction.grasp_candidate` via `variable_from(GraspsByCloseness(..., standing_position=standing_position, number_of_grasps=number_of_grasps))` so grasps closest to each candidate standing pose are tried first.

**Contract (Docstring):** A pick-up of `graspable`, standing wherever it can be reached from and taking it
by the grasps closest to the robot there, the closest first.

**Parameters:**
- `graspable`: `IsGraspable` — The object to pick up.
- `arm`: `Arm` — The arm to pick up with.
- `context`: `StatechartContext` — The context of the plan the steps run in, whose robot performs them.
- `number_of_grasps`: `int` = `GraspsByCloseness.number_of_grasps` — How many of the object's grasps closest to a standing pose are tried from there.

**Returns:** `Match` — The pick-up, with the standing pose and the grasp left open.

**Implementation Details:**
- Key calls: `a(cls)`, `a`, `a(NavigateAction)`, `a(FaceAndLookAtAction)`, `a(FaceAtAction)`, `a(LookAtAction)`, `a(PickUpAction)`, `variable_from`, `GraspsByCloseness`, `variable` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:85 (TransportAction.from_graspable_by_closest_grasps)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:1201 (test_the_drawer_is_opened_once_in_front_of_a_move_and_pick_up_still_to_be_grounded)`, `test/coraplex_test/test_transporting.py:586 (test_a_pick_up_of_a_graspable_tries_each_standing_pose_with_its_closest_grasps)`, `test/coraplex_test/test_transporting.py:612 (test_a_pick_up_of_a_graspable_tries_as_many_closest_grasps_as_asked_for)`, `test/coraplex_test/test_transporting.py:640 (test_a_pick_up_of_a_graspable_tries_the_grasps_from_each_standing_pose_closest_first)`

#### `MoveAndPickUpAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L305-L310`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L305-L310) (6 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `MoveAndOpenAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L314-L409`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L314-L409) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 17 test

Navigates to where the robot stands, faces the handle and opens its container.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `navigate` | `NavigateAction` | *(required)* | The step to where the robot stands while opening. |
| `face_and_look_at` | `FaceAndLookAtAction` | *(required)* | The turn towards the handle and the look at it. |
| `open_container` | `OpenAction` | *(required)* | The step that opens the container. |

#### `MoveAndOpenAction.from_standing_position`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L335-L352`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L335-L352) (18 LOC)

```python
@classmethod
def from_standing_position(cls, *, standing_position: Pose2D, grasp: GraspCandidate, arm: Arm) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `standing_position`: `Pose2D` — Where the robot stands while opening.
- `grasp`: `GraspCandidate` — The grasp to take the handle by, which also names the handle.
- `arm`: `Arm` — The arm to open with.

**Returns:** `Self` — The step opening the container from `standing_position`.

**Implementation Details:**
- Key calls: `cls`, `NavigateAction`, `FaceAndLookAtAction`, `FaceAtAction`, `LookAtAction`, `OpenAction`, `Pose`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/coraplex_test/test_transporting.py:818 (test_a_move_and_open_faces_the_handle_where_it_is_when_it_opens_the_container)`, `test/coraplex_test/test_transporting.py:885 (test_a_move_and_open_from_a_standing_position_opens_the_given_handle)`

#### `MoveAndOpenAction.from_handle_by_closest_grasps`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L355-L402`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L355-L402) (48 LOC)

```python
@classmethod
def from_handle_by_closest_grasps(cls, *, handle: Handle, arm: Arm, context: StatechartContext, number_of_grasps: int=GraspsByCloseness.number_of_grasps) -> Match
```

**Explanation:** EQL query factory returning a `Match` for `MoveAndOpenAction` that jointly grounds a standing pose and a handle grasp for opening a container. It samples `standing_position` from `ReachabilityLocation` with `reach_fraction=ReachFraction.ACCESSING` (standing back further so doors/drawers can swing or pull out) and ranks `OpenAction.grasp_candidate` via `GraspsByCloseness`; used internally by `DrawerOpening.opening_nodes` plan transformations.

**Contract (Docstring):** An opening of the container `handle` belongs to, standing wherever the handle
can be worked from and taking it by the grasps closest to the robot there, the
closest first.

**Parameters:**
- `handle`: `Handle` — The handle of the container to open.
- `arm`: `Arm` — The arm to open with.
- `context`: `StatechartContext` — The context of the plan the steps run in, whose robot performs them.
- `number_of_grasps`: `int` = `GraspsByCloseness.number_of_grasps` — How many of the handle's grasps closest to a standing pose are tried from there.

**Returns:** `Match` — The opening, with the standing pose and the grasp left open.

**Implementation Details:**
- Key calls: `a(cls)`, `a`, `a(NavigateAction)`, `a(FaceAndLookAtAction)`, `a(FaceAtAction)`, `a(LookAtAction)`, `a(OpenAction)`, `variable_from`, `GraspsByCloseness`, `variable` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:203 (DrawerOpening.opening_nodes)`
- Test references: `test/coraplex_test/test_transporting.py:961 (test_a_move_and_open_tries_the_grasps_from_each_standing_pose_closest_first)`

#### `MoveAndOpenAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:L404-L409`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/transporting.py#L404-L409) (6 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
