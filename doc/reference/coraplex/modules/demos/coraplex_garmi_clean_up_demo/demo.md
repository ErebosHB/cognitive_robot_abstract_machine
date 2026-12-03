[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_garmi_clean_up_demo.demo`

- **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py) (648 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 7 classes, 1 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Bimanual GARMI clean-up demonstration (`GarmiCleanUpDemonstration`) in the `iai_garmi_apartment` MuJoCo scene that puts a milk carton from the kitchen counter into a drawer and closes it. Supports both fixed grasps (`GraspSelection.GIVEN`) and concurrent dual-arm EQL grounding (`GraspSelection.BY_CLOSENESS`), coordinating `PickUpAction`, `GraspingAction`, `ArticulateGraspedMechanism`, `FixateObjectAction`, `StartedWhenTrue`, `DistanceMonitor`, and `UpdateTemporaryCollisionRules` across `Parallel` and `Sequence` blocks.

> **Module docstring:** GARMI puts a milk carton from the kitchen counter into a drawer.

GARMI picks up the milk from the front with its right arm, grasps the drawer's handle
with its left while the right arm parks, opens the drawer while the right arm lays the
milk into it from above and withdraws straight up out of it, and closes the drawer again
while the right arm parks. Running with `coraplex.plans.executors.RealRobotPlanExecutor`
drives the actual robot and takes the world from the running world server, merging the
apartment into it unless the server holds it already. The default runs the whole plan in
simulation against a world built from the apartment's MuJoCo scene and GARMI's URDF, so
nothing on the network is needed.

With `GraspSelection.BY_CLOSENESS`, the grasp on the handle and the grasp on the
milk are left to be chosen while the plan runs, both in one parallel, so they are
grounded together.

Needs the `iai_garmi_apartment` and `garmi_description` packages built in the
workspace, since the scene and the robot description are read from their share
directories.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`SceneFile`](#class-scenefile) (0 methods), [`SceneBody`](#class-scenebody) (0 methods), [`HandDistance`](#class-handdistance) (0 methods), [`ScenePlacement`](#class-sceneplacement) (2 methods), [`ScenePose`](#class-scenepose) (0 methods), [`GraspSelection`](#class-graspselection) (0 methods), [`GarmiCleanUpDemonstration`](#class-garmicleanupdemonstration) (9 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L628-L644`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L628-L644) (17 LOC)

```python
def main(executor_type: type[PlanExecutor]=KinematicallySimulatedPlanExecutor, grasp_selection: GraspSelection=GraspSelection.GIVEN) -> None
```

**Explanation:** Entry point for the GARMI clean-up demo, constructing `GarmiCleanUpDemonstration` with `used_robot=Garmi`, `collision_avoidance=True`, and the requested `executor_type` and `grasp_selection`, then calling `.run()`.

**Contract (Docstring):** Run the demonstration.

**Parameters:**
- `executor_type`: `type[PlanExecutor]` = `KinematicallySimulatedPlanExecutor` — The executor running the plan, which decides whether it drives the real robot or simulates it.
- `grasp_selection`: `GraspSelection` = `GraspSelection.GIVEN` — How the grasps on the milk and the handle come about.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GarmiCleanUpDemonstration(used_robot=Garmi, executor_type=executor_type, collision_avoidance=True, grasp_selection=grasp`, `GarmiCleanUpDemonstration`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:648 (<module>)`

## Classes

### Class `SceneFile`

**Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L91-L104`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L91-L104) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The files the demonstration builds its scene from, as `package://` URIs.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SceneBody`

**Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L107-L126`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L107-L126) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

The bodies of the scene the demonstration acts on.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HandDistance`

**Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L132-L158`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L132-L158) | **Bases:** `float`, `Enum` | **Class references:** 4 prod, 0 test

Distances, in meters, the hands keep to what they work on.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ScenePlacement`

**Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L162-L201`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L162-L201) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 5 prod, 0 test

A position and an orientation, given as a heading about the vertical and a tilt.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* |  |
| `y` | `float` | *(required)* |  |
| `z` | `float` | *(required)* |  |
| `yaw` | `float` | `0.0` | The heading about the vertical, in radian. |
| `pitch` | `float` | `0.0` | The tilt about the y-axis, in radian. |

#### `ScenePlacement.transform`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L181-L187`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L181-L187) (7 LOC)

```python
@property
def transform(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Read-only property returning `HomogeneousTransformationMatrix.from_xyz_rpy(self.x, self.y, self.z, pitch=self.pitch, yaw=self.yaw)`.

**Returns:** `HomogeneousTransformationMatrix` — The placement as a transform.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:298 (GarmiCleanUpDemonstration.robot_specification)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:326 (GarmiCleanUpDemonstration.populate_scene)`

#### `ScenePlacement.pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L189-L201`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L189-L201) (13 LOC)

```python
def pose(self, *, reference_frame: KinematicStructureEntity) -> Pose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reference_frame`: `KinematicStructureEntity` — The frame the placement is given in.

**Returns:** `Pose` — The placement as a pose in `reference_frame`.

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:375 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:470 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:386 (GarmiCleanUpDemonstration.build_statechart)`

### Class `ScenePose`

**Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L204-L241`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L204-L241) | **Bases:** `Enum` | **Class references:** 5 prod, 0 test

Where GARMI and the milk start, and where they go.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspSelection`

**Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L247-L262`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L247-L262) | **Bases:** `Enum` | **Class references:** 4 prod, 0 test

How the grasps on the milk and on the drawer's handle come about.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GarmiCleanUpDemonstration`

**Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L269-L625`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L269-L625) | **Bases:** `RobotDemonstration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

GARMI puts a milk carton from the kitchen counter into a drawer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node_name` | `str` | `'garmi_clean_up_demo_node'` |  |
| `grasp_selection` | `GraspSelection` | `GraspSelection.GIVEN` | How the grasps on the milk and on the drawer's handle come about. |

#### `GarmiCleanUpDemonstration.scene_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L281-L290`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L281-L290) (10 LOC)

```python
def scene_specification(self) -> WorldSpecification
```

**Explanation:** The apartment's MuJoCo scene.

The scene keeps its collision geometry in a file that is not loaded, so every
geom has to stand in for it.

**Returns:** `WorldSpecification` — The map this demonstration acts in, without any robot, see `build_scene`.

**Implementation Details:**
- Key calls: `WorldSpecification.from_mjcf`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.scene_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.scene_specification`

#### `GarmiCleanUpDemonstration.robot_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L292-L299`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L292-L299) (8 LOC)

```python
def robot_specification(self) -> RobotSpecification
```

**Explanation:** GARMI at its start.

**Returns:** `RobotSpecification` — The robot to put into the scene, with where it starts and how fast its drive is.

**Implementation Details:**
- Key calls: `RobotSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.robot_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.robot_specification`

#### `GarmiCleanUpDemonstration.is_scene_populated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L301-L304`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L301-L304) (4 LOC)

```python
def is_scene_populated(self, *, world: World) -> bool
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.is_scene_populated`):** Whether `world` already holds the scene, for instance because the controller
serving it was given the scene by an earlier run, in which case a real run does
not merge it in a second time.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world the controller serves.

**Returns:** `bool` — Whether `world` holds the scene already.

**Implementation Details:**
- Key calls: `world.is_kinematic_structure_entity_in_world_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.is_scene_populated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.is_scene_populated`

#### `GarmiCleanUpDemonstration.populate_scene`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L306-L329`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L306-L329) (24 LOC)

```python
def populate_scene(self, *, world: World) -> None
```

**Explanation:** Annotate the apartment's furniture, then add the milk.

The furniture is annotated first, so the reasoner describes the apartment the
plan navigates rather than the objects the plan already knows.

**Parameters:**
- `world`: `World` — The scene, which holds no robot yet.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Milk.get_annotation_specification(SceneBody.MILK.value, BodySpecification.mesh(SceneBody.MILK.value, SceneFile.MILK, par`, `Milk.get_annotation_specification`, `BodySpecification.mesh`, `Connection6DoFSpecification`, `world.modify_world`, `world.add_semantic_annotations`, `world_reasoner.infer_semantic_annotations`, `WorldReasoner`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.populate_scene) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.populate_scene`

#### `GarmiCleanUpDemonstration.build_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L331-L336`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L331-L336) (6 LOC)

```python
def build_context_extensions(self, *, world: World) -> list[ContextExtension]
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.build_context_extensions`):** Build what the plan's nodes read from their context, at least the
`coraplex.plans.context_extensions.RobotAccess` of the robot resolved in
`world`, and the `coraplex.plans.plan_transformation.PlanRewriting`
if the plan is to be rewritten.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World`

**Returns:** `list[ContextExtension]` — Returns `[RobotAccess(robot=world.get_semantic_annotations_by_type(self.used_robot)[0])]`.

**Implementation Details:**
- Key calls: `RobotAccess`, `world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_context_extensions`

#### `GarmiCleanUpDemonstration.build_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L338-L480`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L338-L480) (143 LOC)

```python
def build_statechart(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Builds the full dual-arm GARMI clean-up `Statechart` for putting the milk carton into `drawer_2`. It parks both arms, drives to `GARMI_AT_DRAWER`, runs `_take_hold_of_the_milk_and_the_handle`, coordinates opening the drawer with the left arm while laying the milk in with the right arm (`_lay_the_milk_into_the_drawer`) and holding the open drawer with `StartedWhenTrue(JointPositionReached, FixateObjectAction)`, closes the drawer while parking the right arm, backs off the handle, and returns to `GARMI_AT_COUNTER`.

**Contract (Docstring):** Pick up the milk with the right arm and grasp the drawer's handle with the left,
open the drawer while the right arm lays the milk into it from above, then close
the drawer while the right arm parks.

**Parameters:**
- `context`: `StatechartContext`

**Returns:** `Statechart`

**Implementation Details:**
- Key calls: `statechart.add_node`, `Sequence`, `ParkArmsAction`, `NavigateAction`, `Pose2D.from_pose`, `ScenePose.GARMI_AT_DRAWER.value.pose`, `self._take_hold_of_the_milk_and_the_handle`, `Parallel`, `ArticulateGraspedMechanism`, `SetGripperAction` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_statechart`

#### `GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L482-L553`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L482-L553) (72 LOC)

```python
def _take_hold_of_the_milk_and_the_handle(self, *, milk_grasp: GraspCandidate, handle_grasp: GraspCandidate, left_arm: Arm, right_arm: Arm) -> list[StatechartNode]
```

**Explanation:** Constructs the statechart steps that acquire the milk with `right_arm` and the drawer handle with `left_arm`, attaching a `StartedWhenTrue(DistanceMonitor, UpdateTemporaryCollisionRules)` guard that enables left-hand collisions only within `HANDLE_CONTACT` (0.2 m). Under `GraspSelection.GIVEN` it sequences `PickUpAction` before a `Parallel` handle grasp and right-arm park; under `GraspSelection.BY_CLOSENESS` it places both underspecified `a(GraspingAction)` and `a(PickUpAction)` statements inside one `Parallel` so `UnderspecifiedChildChooser` grounds both grasps jointly.

**Parameters:**
- `milk_grasp`: `GraspCandidate` — The grasp on the milk, if `grasp_selection` gives it.
- `handle_grasp`: `GraspCandidate` — The grasp on the handle, if `grasp_selection` gives it.
- `left_arm`: `Arm` — The arm that grasps the handle.
- `right_arm`: `Arm` — The arm that picks up the milk.

**Returns:** `list[StatechartNode]` — The steps after which the right hand holds the milk, the right arm is parked and the left hand holds the handle: for given grasps, the pick-up first and then the grasp on the handle while the right arm parks; for grasps chosen by closeness, the two in one parallel.

**Implementation Details:**
- Key calls: `Parallel`, `a(GraspingAction)`, `a`, `self._grasps_by_closeness`, `Sequence`, `a(PickUpAction)`, `ParkArmsAction`, `PickUpAction`, `GraspingAction`, `StartedWhenTrue` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:391 (GarmiCleanUpDemonstration.build_statechart)`

#### `GarmiCleanUpDemonstration._grasps_by_closeness`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L556-L574`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L556-L574) (19 LOC)

```python
@staticmethod
def _grasps_by_closeness(*, graspable: IsGraspable, arm: Arm) -> Match
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object to grasp.
- `arm`: `Arm` — The arm that grasps it.

**Returns:** `Match` — The grasps `graspable` offers, the closest to where the robot stands when they are grounded first.

**Implementation Details:**
- Key calls: `variable_from`, `GraspsByCloseness`, `variable`, `Pose2D`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:542 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:534 (GarmiCleanUpDemonstration._take_hold_of_the_milk_and_the_handle)`

#### `GarmiCleanUpDemonstration._lay_the_milk_into_the_drawer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:L576-L625`](../../../../../../coraplex/demos/coraplex_garmi_clean_up_demo/demo.py#L576-L625) (50 LOC)

```python
def _lay_the_milk_into_the_drawer(self, *, milk: Milk, milk_grasp: GraspCandidate, milk_in_drawer: Pose, storage_drawer: KinematicStructureEntity, right_arm: Arm) -> list[StatechartNode]
```

**Explanation:** Builds the right-arm placement sequence that lowers the milk into the open drawer with `PlaceAction` (using `retreat_distance=MILK_ABOVE_DRAWER_BEFORE_PLACING`) and re-parents `milk.root` under `storage_drawer` via `MoveBranch` so the milk rides with the closing drawer. Under `GraspSelection.GIVEN`, it also computes an explicit vertical withdrawal pose `RETRACT_ABOVE_PLACE` above the placed grasp and appends `MoveManipulatorAction(..., allow_gripper_collision=False)`.

**Parameters:**
- `milk`: `Milk` — The milk the right hand holds.
- `milk_grasp`: `GraspCandidate` — The grasp on the milk, if `grasp_selection` gives it.
- `milk_in_drawer`: `Pose` — Where the milk is laid down.
- `storage_drawer`: `KinematicStructureEntity` — The drawer the milk is laid into.
- `right_arm`: `Arm` — The arm that holds the milk.

**Returns:** `list[StatechartNode]` — The steps laying the milk down, hanging it off the drawer and, for a given grasp, withdrawing the right hand straight up out of the drawer.

**Implementation Details:**
- Key calls: `MoveManipulatorAction`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `right_hand.tool_frame_goal_for_grasp`, `milk_grasp.moved_to`, `PlaceAction`, `MoveBranch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:417 (GarmiCleanUpDemonstration.build_statechart)`
