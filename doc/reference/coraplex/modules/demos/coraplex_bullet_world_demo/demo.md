[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_bullet_world_demo.demo`

- **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py) (407 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 4 classes, 1 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

End-to-end PR2 table-setting demonstration (`BulletWorldDemonstration`) in the IAI apartment built on `RobotDemonstration`. It spawns milk and a bowl on the counter and a spoon inside a closed drawer, invokes `WorldReasoner`, attaches `OpenDrawerBeforeMoveAndPickUp` in `PlanRewriting`, executes three underspecified `TransportAction.from_graspable_by_closest_grasps` steps in sequence, and optionally records grasp/pick-up/placing/containment events via `Segmind`.

> **Module docstring:** The PR2 lays a place setting: it carries the milk, a bowl and a spoon onto the table.

Runs in simulation against the apartment, so nothing on the network is needed. The
scaffolding in `coraplex.demonstrations` owns the ROS session and publishes the
world to Rviz, so the run can be watched while it happens.

Every transport leaves the grasp and the standing pose open: each pair is tried out
before it is executed, and the first that succeeds is taken. The bowl shows why, as only
some of the grasps around its rim can be reached from where the robot may stand.

While the plan runs, SegMind segments it into the grasps, pick-ups, placings and
containments of the place setting, and reports them once the plan is done.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`SceneFile`](#class-scenefile) (1 methods), [`ApartmentBody`](#class-apartmentbody) (0 methods), [`PlaceSettingObject`](#class-placesettingobject) (3 methods), [`BulletWorldDemonstration`](#class-bulletworlddemonstration) (8 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L381-L403`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L381-L403) (23 LOC)

```python
def main(executor_type: type[PlanExecutor]=KinematicallySimulatedPlanExecutor, collision_avoidance: bool=True, event_segmentation: bool=True, debug: bool=False) -> None
```

**Explanation:** Entry point for the PR2 apartment table-setting demo, instantiating `BulletWorldDemonstration` with `used_robot=PR2` and forwarding `executor_type`, `collision_avoidance`, `event_segmentation`, and `debug` flags before invoking `.run()`.

**Contract (Docstring):** Run the demonstration.

**Parameters:**
- `executor_type`: `type[PlanExecutor]` = `KinematicallySimulatedPlanExecutor` — The executor running the plan, which decides whether it drives the real robot or simulates it.
- `collision_avoidance`: `bool` = `True` — Whether the statechart avoids collisions.
- `event_segmentation`: `bool` = `True` — Whether SegMind segments the run into events.
- `debug`: `bool` = `False` — Whether to run in debug mode, publishing every copy of the world a candidate is tried in.

**Returns:** `None`

**Implementation Details:**
- Key calls: `BulletWorldDemonstration(used_robot=PR2, executor_type=executor_type, collision_avoidance=collision_avoidance, event_seg`, `BulletWorldDemonstration`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:407 (<module>)`

## Classes

### Class `SceneFile`

**Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L75-L97`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L75-L97) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

The files the demonstration builds its scene from, under the coraplex resources or
in a ROS package.

#### `SceneFile.path`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L87-L97`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L87-L97) (11 LOC)

```python
@property
def path(self) -> str
```

**Explanation:** Read-only property returning `CompositePathResolver(resolvers=[SearchPathFileResolver(root_directories=[resources]), PackageUriResolver()]).resolve(self.value)`.

**Returns:** `str` — Where the file is read from.

**Implementation Details:**
- Key calls: `CompositePathResolver(resolvers=[SearchPathFileResolver(root_directories=[resources]), PackageUriResolver()]).resolve`, `CompositePathResolver`, `SearchPathFileResolver`, `PackageUriResolver`, `os.path.join`, `os.path.dirname`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:177 (PlaceSettingObject.spawn)`

### Class `ApartmentBody`

**Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L100-L110`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L100-L110) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The apartment's own bodies the demonstration acts on.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PlaceSettingObject`

**Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L114-L215`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L114-L215) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

One object of the place setting: what it is, where it starts, and where it is laid.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation_type` | `type[HasRootKinematicStructureEntity]` | *(required)* | What the object is.  Its body is named after it, so the plan can ask for it by type. |
| `mesh` | `SceneFile` | *(required)* | The mesh the object is shaped by. |
| `start` | `HomogeneousTransformationMatrix` | *(required)* | Where the object stands before the plan begins, in `starts_on`'s frame. |
| `along_table` | `float` | *(required)* | Where along the table the object is laid, in meters. |
| `height` | `float` | *(required)* | How high the object's origin is laid so that it rests on the table surface (z=0.723). |
| `starts_on` | `ApartmentBody \| None` | `None` | The apartment body the object starts on.  `None` starts it at the world root. |
| `across_table` | `float` | `3.3` | Where the object is laid across the table, along the axis the robot faces.  Shared by the setting unless an object needs to sit nearer the robot's side than the rest of it. |
| `facing_yaw` | `float` | `1.57` | Which way the object faces once it has been laid down. |

#### `PlaceSettingObject.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L167-L186`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L167-L186) (20 LOC)

```python
def spawn(self, *, world: World) -> None
```

**Explanation:** Put the object where it starts and name it among the world's annotations.

**Parameters:**
- `world`: `World` — The world to spawn into.

**Returns:** `None`

**Implementation Details:**
- Key calls: `SemanticAnnotationWithRootSpecification(name=name, semantic_annotation_type=self.semantic_annotation_type, root_specific`, `SemanticAnnotationWithRootSpecification`, `BodySpecification.mesh`, `world.get_body_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_bullet_world_demo/demo.py:312 (BulletWorldDemonstration.populate_scene)`

#### `PlaceSettingObject.annotation_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L188-L202`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L188-L202) (15 LOC)

```python
def annotation_in(self, *, world: World) -> HasRootKinematicStructureEntity
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the object was spawned into.

**Returns:** `HasRootKinematicStructureEntity` — The annotation naming the object, as the plan refers to it.

**Implementation Details:**
- Key calls: `next`, `an(entity(variable(self.semantic_annotation_type, domain=world.semantic_annotations))).evaluate`, `an`, `entity`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:370 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:364 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:358 (BulletWorldDemonstration.build_statechart)`

#### `PlaceSettingObject.target_location`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L204-L215`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L204-L215) (12 LOC)

```python
def target_location(self, *, world: World) -> Pose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the table stands in.

**Returns:** `Pose` — Where on the table the object is laid.

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:371 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:365 (BulletWorldDemonstration.build_statechart)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:359 (BulletWorldDemonstration.build_statechart)`

### Class `BulletWorldDemonstration`

**Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L222-L378`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L222-L378) | **Bases:** `RobotDemonstration` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The PR2 transports the milk, a bowl and a spoon onto the table in the apartment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node_name` | `str` | `'bullet_world_demo_node'` |  |
| `robot_start` | `HomogeneousTransformationMatrix` | `field(default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(1.1, 2.5, 0))` | Where the PR2 stands before the plan begins: far enough from the counter that its parked grippers clear the cabinets, and not so far that the torso meets the doors behind it. |
| `milk` | `PlaceSettingObject` | `field(default_factory=lambda: PlaceSettingObject(semantic_annotation_type=Milk, mesh=SceneFile.MILK, start=HomogeneousTransformationMatrix.from_xyz_rpy(2.37, 2, 1.0345), along_table=4.8, height=0.81))` | The milk, which starts on the counter. |
| `bowl` | `PlaceSettingObject` | `field(default_factory=lambda: PlaceSettingObject(semantic_annotation_type=Bowl, mesh=SceneFile.BOWL, start=HomogeneousTransformationMatrix.from_xyz_rpy(2.4, 2.2, 0.98), along_table=5.0, height=0.76))` | The bowl, which starts on the counter. |
| `spoon` | `PlaceSettingObject` | `field(default_factory=lambda: PlaceSettingObject(semantic_annotation_type=Spoon, mesh=SceneFile.SPOON, start=HomogeneousTransformationMatrix.from_xyz_rpy(-0.05, -0.05, -0.01), along_table=5.2, height=0.73, across_table=3.25, starts_on=ApartmentBody.SPOON_DRAWER))` | The spoon, which starts inside the drawer it is fetched from. |

#### `BulletWorldDemonstration.place_setting`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L282-L287`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L282-L287) (6 LOC)

```python
@property
def place_setting(self) -> tuple[PlaceSettingObject, ...]
```

**Explanation:** Read-only property returning `(self.milk, self.bowl, self.spoon)`.

**Returns:** `tuple[PlaceSettingObject, ...]` — The objects carried onto the table, in the order they are carried. They are laid 20 cm apart, so placing one keeps the gripper clear of the last.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:311 (BulletWorldDemonstration.populate_scene)`, `coraplex/demos/coraplex_bullet_world_demo/demo.py:334 (BulletWorldDemonstration.segment_events)`

#### `BulletWorldDemonstration.scene_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L289-L293`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L289-L293) (5 LOC)

```python
def scene_specification(self) -> WorldSpecification
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldSpecification` — The apartment.

**Implementation Details:**
- Key calls: `WorldSpecification.from_urdf`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.scene_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.scene_specification`

#### `BulletWorldDemonstration.robot_specification`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L295-L301`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L295-L301) (7 LOC)

```python
def robot_specification(self) -> RobotSpecification
```

**Explanation (Inherited from `coraplex.demonstrations.RobotDemonstration.robot_specification`):** How a simulated run puts `used_robot` into the scene. A real run takes the
robot from the controller instead.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `RobotSpecification` — The PR2, placed at `robot_start` through its odom.

**Implementation Details:**
- Key calls: `RobotSpecification`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.robot_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.robot_specification`

#### `BulletWorldDemonstration.is_scene_populated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L303-L304`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L303-L304) (2 LOC)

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

#### `BulletWorldDemonstration.populate_scene`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L306-L315`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L306-L315) (10 LOC)

```python
def populate_scene(self, *, world: World) -> None
```

**Explanation:** Put the place setting where it starts out, and let the world reasoner annotate
the apartment's furniture, including the drawer the spoon lies in.

**Parameters:**
- `world`: `World` — The scene, which holds no robot yet.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `WorldReasoner(world).reason`, `WorldReasoner`, `placed_object.spawn`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.populate_scene) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.populate_scene`

#### `BulletWorldDemonstration.build_context_extensions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L317-L324`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L317-L324) (8 LOC)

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

**Returns:** `list[ContextExtension]` — Returns `[RobotAccess(robot=world.get_semantic_annotations_by_type(self.used_robot)[0]), StatementGrounding(), PlanRewriting(transformations=[OpenDrawerBeforeMoveAndPickUp()])]`.

**Implementation Details:**
- Key calls: `RobotAccess`, `world.get_semantic_annotations_by_type`, `StatementGrounding`, `PlanRewriting`, `OpenDrawerBeforeMoveAndPickUp`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_context_extensions`

#### `BulletWorldDemonstration.segment_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L326-L342`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L326-L342) (17 LOC)

```python
def segment_events(self, *, world: World) -> AbstractContextManager
```

**Explanation:** Detect the place setting being grasped, picked up, placed and contained.

**Parameters:**
- `world`: `World` — The world the plan is performed in.

**Returns:** `AbstractContextManager` — A context manager that segments the events while it is entered.

**Implementation Details:**
- Key calls: `Segmind.create_for_semantic_annotation_types`, `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.segment_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.segment_events`

#### `BulletWorldDemonstration.build_statechart`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/demos/coraplex_bullet_world_demo/demo.py:L344-L378`](../../../../../../coraplex/demos/coraplex_bullet_world_demo/demo.py#L344-L378) (35 LOC)

```python
def build_statechart(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Builds the PR2 table-setting `Statechart` inside `context` as a `Sequence` starting with `ParkArmsAction` and `MoveTorsoAction(TorsoState.HIGH)` followed by three underspecified `TransportAction.from_graspable_by_closest_grasps` steps for `self.milk`, `self.bowl`, and `self.spoon` using `robot.left_arm`. Each object annotation is looked up via EQL in `context.world`, and the spoon's closed drawer is opened automatically by `OpenDrawerBeforeMoveAndPickUp`.

**Contract (Docstring):** Carry each object to its place on the table.

**Parameters:**
- `context`: `StatechartContext`

**Returns:** `Statechart`

**Implementation Details:**
- Key calls: `statechart.add_node`, `Sequence`, `ParkArmsAction`, `MoveTorsoAction`, `TransportAction.from_graspable_by_closest_grasps`, `self.milk.annotation_in`, `self.milk.target_location`, `self.bowl.annotation_in`, `self.bowl.target_location`, `self.spoon.annotation_in` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.demonstrations.RobotDemonstration.build_statechart) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.demonstrations.RobotDemonstration.build_statechart`
