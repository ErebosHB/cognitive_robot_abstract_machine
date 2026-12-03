[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.sage_10k.demos`

- **Source:** [`experiments/src/experiments/sage_10k/demos.py`](../../../../../../experiments/src/experiments/sage_10k/demos.py) (1010 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 10 classes, 0 top-level functions, 65 total functions/methods (65 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Sage10kAbstractDemoHSRB` base class and nine concrete HSRB mobile-manipulation demonstration scenarios spanning the `Sage10kActionableScenes` dataset (`Sage10kGymDemo`, `Sage10kTVStudioDemo`, `Sage10kCraftsmanLobbyDemo`, `Sage10kTropicalWarehouse`, `Sage10kVaporwave`, `Sage10kEclecticResidence`, `Sage10kSouthwesternStoreDemo`, `Sage10kBrutalistStoreDemo`, `Sage10kAmericanBuffetDemo`). Each scenario specifies a scene URL, starting pose, EQL queries over `NaturalLanguageWithTypeDescription`, `RoomWithWallsAndDoors`, `DoorWithType`, and `SupportedBy` to locate entrances and manipulands, and a `cramph` `Sequence` plan combining `Sage10kOpenDoor`, `NavigateAction`, `ParkArmsAction`, `MoveAndPickUpAction`, and `MoveAndPlaceAction` grounded with `ProbabilisticBackend`.

> **Module docstring:** Demonstrations of the HSRB acting in the scenes of the Sage10k dataset.

## Contents

- **Classes:** [`Sage10kAbstractDemoHSRB`](#class-sage10kabstractdemohsrb) (9 methods), [`Sage10kGymDemo`](#class-sage10kgymdemo) (7 methods), [`Sage10kTVStudioDemo`](#class-sage10ktvstudiodemo) (3 methods), [`Sage10kCraftsmanLobbyDemo`](#class-sage10kcraftsmanlobbydemo) (4 methods), [`Sage10kTropicalWarehouse`](#class-sage10ktropicalwarehouse) (4 methods), [`Sage10kVaporwave`](#class-sage10kvaporwave) (4 methods), [`Sage10kEclecticResidence`](#class-sage10keclecticresidence) (4 methods), [`Sage10kSouthwesternStoreDemo`](#class-sage10ksouthwesternstoredemo) (8 methods), [`Sage10kBrutalistStoreDemo`](#class-sage10kbrutaliststoredemo) (7 methods), [`Sage10kAmericanBuffetDemo`](#class-sage10kamericanbuffetdemo) (7 methods)

## Classes

### Class `Sage10kAbstractDemoHSRB`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L53-L159`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L53-L159) | **Decorators:** `@dataclass` | **Class references:** 12 prod, 0 test

Base class for all Sage10k demos with the HSRB robot.

Extend this class to create a new demo.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_url` | `ClassVar[str]` | *(required)* | The URL of the scene to use for the demo. |
| `world` | `Optional[World]` | `field(init=False, default=None)` | The world to execute the demo in.  Only available after calling `create_world()`. |

#### `Sage10kAbstractDemoHSRB.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L72-L81`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L72-L81) (10 LOC)

```python
def create_world(self)
```

**Explanation:** Create the world and the HSRB robot.

Updated self.world `in-place`.

**Implementation Details:**
- Mutates state: `self.world`
- Key calls: `self.preprocess_world`, `create_hsrb_in_world`, `loader.create_scene(scene_url=self.scene_url).create_world`, `loader.create_scene`, `Sage10kDatasetLoader`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py:37 (main)`, `experiments/src/experiments/sage_10k/sage10k_demo.py:45 (run_demo)`

#### `Sage10kAbstractDemoHSRB.preprocess_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L83-L106`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L83-L106) (24 LOC)

```python
def preprocess_world(self)
```

**Explanation:** Preprocess the world before executing the demo `in-place`.

Removes every body associated with a NaturalLanguageWithTypeDescription too
close to the main entrance.

Can only be used after the world has been created.

**Implementation Details:**
- Key calls: `self.remove_rooted_annotations`, `obstacles_of_main_entrance.evaluate`, `an`, `entity(v).where`, `entity`, `compute_euclidean_planar_distance`, `Vector3.Z`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `experiments.sage_10k.demos.Sage10kSouthwesternStoreDemo.preprocess_world`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:81 (Sage10kAbstractDemoHSRB.create_world)`, `experiments/src/experiments/sage_10k/demos.py:772 (Sage10kSouthwesternStoreDemo.preprocess_world)`

#### `Sage10kAbstractDemoHSRB.robot`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L109-L110`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L109-L110) (2 LOC)

```python
@cached_property
def robot(self) -> HSRB
```

**Explanation:** Cached property that retrieves the spawned `HSRB` semantic annotation from `self.world` via `self.world.get_semantic_annotations_by_type(HSRB)[0]`. Requires `create_world()` (which calls `create_hsrb_in_world`) to have run first, and is used across `preprocess_world()`, `arm`, and subclass `plan` definitions to set the robot's initial connection origin and enumerate `self.robot.all_arms`.

**Returns:** `HSRB`

**Implementation Details:**
- Key calls: `self.world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:92 (Sage10kAbstractDemoHSRB.preprocess_world)`, `experiments/src/experiments/sage_10k/demos.py:117 (Sage10kAbstractDemoHSRB.arm)`, `experiments/src/experiments/sage_10k/demos.py:257 (Sage10kGymDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:236 (Sage10kGymDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:703 (Sage10kSouthwesternStoreDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:691 (Sage10kSouthwesternStoreDemo.plan)` (+5 more)

#### `Sage10kAbstractDemoHSRB.arm`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L113-L117`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L113-L117) (5 LOC)

```python
@property
def arm(self) -> Arm
```

**Explanation:** Read-only property returning `self.robot.all_arms[0]`.

**Returns:** `Arm` — The HSRB's only arm.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (16 sites) (cross-pkg: 0, intra-pkg: 16, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:219 (Sage10kGymDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:327 (Sage10kTVStudioDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:403 (Sage10kCraftsmanLobbyDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:411 (Sage10kCraftsmanLobbyDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:482 (Sage10kTropicalWarehouse.plan)`, `experiments/src/experiments/sage_10k/demos.py:486 (Sage10kTropicalWarehouse.plan)` (+10 more)

#### `Sage10kAbstractDemoHSRB.remove_rooted_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L119-L129`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L119-L129) (11 LOC)

```python
def remove_rooted_annotations(self, semantic_annotations: Iterable[HasRootBody])
```

**Explanation:** Remove the given semantic annotations and their root bodies from the world.
Updated self.world `in-place`.

**Parameters:**
- `semantic_annotations`: `Iterable[HasRootBody]` — The semantic annotations to remove.

**Implementation Details:**
- Key calls: `self.world.modify_world`, `self.world.remove_kinematic_structure_entity`, `self.world.remove_semantic_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:106 (Sage10kAbstractDemoHSRB.preprocess_world)`, `experiments/src/experiments/sage_10k/demos.py:786 (Sage10kSouthwesternStoreDemo.preprocess_world)`, `experiments/src/experiments/sage_10k/demos.py:787 (Sage10kSouthwesternStoreDemo.preprocess_world)`

#### `Sage10kAbstractDemoHSRB.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L132-L133`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L132-L133) (2 LOC)

```python
@property
def robot_starting_pose(self) -> Pose
```

**Explanation:** Abstract property contract (raising `NotImplementedError` on the base class) specifying the initial world-frame `Pose` at which the HSRB starts in a Sage10k scene. Read by `preprocess_world()` to update `self.robot.root.parent_connection.origin` before plan execution and overridden by every concrete `Sage10kAbstractDemoHSRB` subclass.

**Returns:** `Pose`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.sage_10k.demos.Sage10kGymDemo.robot_starting_pose`, `experiments.sage_10k.demos.Sage10kTVStudioDemo.robot_starting_pose`, `experiments.sage_10k.demos.Sage10kCraftsmanLobbyDemo.robot_starting_pose`, `experiments.sage_10k.demos.Sage10kTropicalWarehouse.robot_starting_pose`, `experiments.sage_10k.demos.Sage10kVaporwave.robot_starting_pose`, `experiments.sage_10k.demos.Sage10kEclecticResidence.robot_starting_pose`, `experiments.sage_10k.demos.Sage10kSouthwesternStoreDemo.robot_starting_pose`, `experiments.sage_10k.demos.Sage10kBrutalistStoreDemo.robot_starting_pose` (+1 more)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:92 (Sage10kAbstractDemoHSRB.preprocess_world)`

#### `Sage10kAbstractDemoHSRB.main_entrance`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L136-L139`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L136-L139) (4 LOC)

```python
@cached_property
def main_entrance(self) -> DoorWithType
```

**Explanation:** Default `cached_property` resolving a scene's entrance door by querying `self.world.semantic_annotations` with EQL (`an(entity(variable(DoorWithType, self.world.semantic_annotations))).first()`). Used by `preprocess_world()` to strip blocking `NaturalLanguageWithTypeDescription` bodies within 0.9 m of the door and by subclass `plan` methods to instantiate `Sage10kOpenDoor`; scenes with multiple doors override it to filter by room type and `"main"`.

**Returns:** `DoorWithType`

**Implementation Details:**
- Key calls: `an(entity(door_v)).first`, `an`, `entity`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Overridden by: `experiments.sage_10k.demos.Sage10kGymDemo.main_entrance`, `experiments.sage_10k.demos.Sage10kSouthwesternStoreDemo.main_entrance`, `experiments.sage_10k.demos.Sage10kBrutalistStoreDemo.main_entrance`, `experiments.sage_10k.demos.Sage10kAmericanBuffetDemo.main_entrance`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:100 (Sage10kAbstractDemoHSRB.preprocess_world)`, `experiments/src/experiments/sage_10k/demos.py:321 (Sage10kTVStudioDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:399 (Sage10kCraftsmanLobbyDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:485 (Sage10kTropicalWarehouse.plan)`, `experiments/src/experiments/sage_10k/demos.py:553 (Sage10kVaporwave.plan)`, `experiments/src/experiments/sage_10k/demos.py:642 (Sage10kEclecticResidence.plan)`

#### `Sage10kAbstractDemoHSRB.context_extensions`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L142-L152`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L142-L152) (11 LOC)

```python
@cached_property
def context_extensions(self) -> list[ContextExtension]
```

**Explanation:** What the demo's plan reads from its context: the robot of the world, and the
probabilistic backend its statements are grounded with.

**Returns:** `list[ContextExtension]` — Returns `[RobotAccess(robot=self.world.get_semantic_annotations_by_type(AbstractRobot)[0]), StatementGrounding(query_backend=ProbabilisticBackend())]`.

**Implementation Details:**
- Key calls: `RobotAccess`, `self.world.get_semantic_annotations_by_type`, `StatementGrounding`, `ProbabilisticBackend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/sage10k_demo.py:61 (run_demo)`

#### `Sage10kAbstractDemoHSRB.plan`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L155-L159`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L155-L159) (5 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** The plan the robot executes in this demo.

**Returns:** `StatechartNode`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.sage_10k.demos.Sage10kGymDemo.plan`, `experiments.sage_10k.demos.Sage10kTVStudioDemo.plan`, `experiments.sage_10k.demos.Sage10kCraftsmanLobbyDemo.plan`, `experiments.sage_10k.demos.Sage10kTropicalWarehouse.plan`, `experiments.sage_10k.demos.Sage10kVaporwave.plan`, `experiments.sage_10k.demos.Sage10kEclecticResidence.plan`, `experiments.sage_10k.demos.Sage10kSouthwesternStoreDemo.plan`, `experiments.sage_10k.demos.Sage10kBrutalistStoreDemo.plan` (+1 more)
- Intra-package callers: `experiments/src/experiments/sage_10k/sage10k_demo.py:65 (run_demo)`

### Class `Sage10kGymDemo`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L163-L266`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L163-L266) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Collect a bottle from the bench and put it in the bin.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_url` | `ClassVar[str]` | `Sage10kActionableScenes.GYM` |  |

#### `Sage10kGymDemo.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L171-L172`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L171-L172) (2 LOC)

```python
@property
def robot_starting_pose(self) -> Pose
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to return `Pose.from_xyz_rpy(x=3, y=-7, z=0, reference_frame=self.world.root)` outside the entrance of `Sage10kActionableScenes.GYM`. Applied by `preprocess_world()` before executing `Sage10kGymDemo.plan`.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`

#### `Sage10kGymDemo.world_P_object_of_interest`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L175-L176`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L175-L176) (2 LOC)

```python
@property
def world_P_object_of_interest(self) -> Point3
```

**Explanation:** Property returning the approximate world-frame 3D position `Point3(1.03, -0.716, 0.203, reference_frame=self.world.root)` of the target bottle on the gym bench. Consumed by `Sage10kGymDemo.plan` via `self.world.get_bodies_by_global_position(..., 0.1)` to locate the body and resolve its `IsGraspable` semantic annotation.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:223 (Sage10kGymDemo.plan)`

#### `Sage10kGymDemo.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L179-L185`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L179-L185) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=0.94, y=0.2, yaw=-np.pi / 2, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:254 (Sage10kGymDemo.plan)`

#### `Sage10kGymDemo.place_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L188-L191`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L188-L191) (4 LOC)

```python
@property
def place_pose(self) -> Pose
```

**Explanation:** Property returning the world-frame 6DoF placement target `Pose.from_xyz_rpy(-0.15, 4.55, 0.865, yaw=np.pi / 2, reference_frame=self.world.root)` over the gym bin. Passed as `goal_pose` to `MoveAndPlaceAction.from_standing_position` in `Sage10kGymDemo.plan`.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:262 (Sage10kGymDemo.plan)`

#### `Sage10kGymDemo.place_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L194-L200`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L194-L200) (7 LOC)

```python
@property
def place_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to put the object down at `place_pose`.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=-0.12, y=4, yaw=np.pi / 2, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:260 (Sage10kGymDemo.plan)`

#### `Sage10kGymDemo.main_entrance`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L203-L211`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L203-L211) (9 LOC)

```python
@cached_property
def main_entrance(self)
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.main_entrance` as a `cached_property` using two chained EQL queries: first selecting a `RoomWithWallsAndDoors` whose `room_type` contains `"gym"`, then selecting the `DoorWithType` in `gym.doors` whose `type_description` contains `"main"`. Supplies the target door to both `preprocess_world()` and `Sage10kOpenDoor`.

**Implementation Details:**
- Key calls: `an(entity((v := variable_from(gym.doors))).where(contains(v.type_description, 'main'))).first`, `an`, `entity((v := variable_from(gym.doors))).where`, `entity`, `variable_from`, `contains`, `an(entity(room).where(contains(room.room_type, 'gym'))).first`, `entity(room).where`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.main_entrance`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:220 (Sage10kGymDemo.plan)`

#### `Sage10kGymDemo.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L214-L266`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L214-L266) (53 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.plan` to build the gym bottle-collection `Sequence` statechart. Looks up the single body within 0.1 m of `world_P_object_of_interest`, resolves its `IsGraspable` annotation via EQL (`semantic_annotation.root == body`), and sequences `Sage10kOpenDoor(door=self.main_entrance)`, `ParkArmsAction`, three waypoint `NavigateAction` steps (`(2.81, -3.76)`, `(-0.75, -3.33)`, `(0, 0.8)`), `MoveAndPickUpAction.from_standing_position` on the first grasp candidate, another `ParkArmsAction`, and `MoveAndPlaceAction.from_standing_position` to `place_pose`.

**Contract (Docstring):** Opens the main entrance, drives to the bottle, picks it up and places it in the
bin.

**Returns:** `StatechartNode`

**Implementation Details:**
- Key calls: `Sequence`, `ParkArmsAction`, `NavigateAction`, `Pose2D.from_xy_yaw`, `MoveAndPickUpAction.from_standing_position`, `object_of_interest.grasp_candidates`, `MoveAndPlaceAction.from_standing_position`, `an(entity((semantic_annotation := variable(IsGraspable, domain=self.world.semantic_annotations))).where(semantic_annotat`, `an`, `entity((semantic_annotation := variable(IsGraspable, domain=self.world.semantic_annotations))).where` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

### Class `Sage10kTVStudioDemo`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L270-L333`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L270-L333) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Get the book from the table and present it to the audience.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_url` | `ClassVar[str]` | `Sage10kActionableScenes.TV_STUDIO` |  |

#### `Sage10kTVStudioDemo.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L278-L279`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L278-L279) (2 LOC)

```python
@property
def robot_starting_pose(self) -> Pose
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to return `Pose.from_xyz_rpy(x=12.5, y=3, z=0, reference_frame=self.world.root)` in `Sage10kActionableScenes.TV_STUDIO`. Used both by `preprocess_world()` for initial spawning and by `Sage10kTVStudioDemo.plan` (converted to `Pose2D`) as the presentation destination after picking the book.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:330 (Sage10kTVStudioDemo.plan)`

#### `Sage10kTVStudioDemo.book_to_pick`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L282-L313`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L282-L313) (32 LOC)

```python
@property
def book_to_pick(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property running two EQL queries over `NaturalLanguageWithTypeDescription` annotations in the TV studio world. First locates the annotation whose `description` contains `"coffee table"`, then finds annotations whose `type_description` contains `"book"` and satisfy `SupportedBy(supported=v.root, supporting=couch_table.root)`, sorting ascending by the local `closes_to_border` y-coordinate key and returning `.first()` for `Sage10kTVStudioDemo.plan`.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `target.first`, `an`, `entity(v).where(contains(v.type_description, 'book'), SupportedBy(supported=v.root, supporting=couch_table.root)).ordere`, `entity(v).where`, `entity`, `contains`, `SupportedBy`, `closes_to_border`, `variable`, `an(entity(v).where(contains(v.description, 'coffee table'))).first`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:326 (Sage10kTVStudioDemo.plan)`

##### `Sage10kTVStudioDemo.book_to_pick.<locals>.closes_to_border`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L284-L285`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L284-L285) (2 LOC)

```python
@symbolic_function
def closes_to_border(target) -> float
```

**Explanation:** Local `@symbolic_function` defined inside `Sage10kTVStudioDemo.book_to_pick` that transforms `target.global_pose` into `couch_table.root`'s frame via `self.world.transform` and returns its local `y` coordinate. Passed to EQL `.ordered_by(..., descending=False)` so the query selects the book closest to the table edge.

**Parameters:**
- `target`

**Returns:** `float`

**Implementation Details:**
- Key calls: `self.world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `book_to_pick` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kTVStudioDemo.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L316-L333`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L316-L333) (18 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Opens the main entrance, picks up the book and brings it back to
`robot_starting_pose` to present it.

**Returns:** `StatechartNode` — Returns `Sequence(nodes=[open_door, mpa, present_book])`.

**Implementation Details:**
- Key calls: `Sequence`, `NavigateAction`, `Pose2D.from_pose`, `MoveAndPickUpAction.from_standing_position`, `Pose2D.from_xy_yaw`, `self.book_to_pick.grasp_candidates`, `Sage10kOpenDoor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

### Class `Sage10kCraftsmanLobbyDemo`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L337-L414`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L337-L414) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Put something to read next to the clean couch.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_url` | `ClassVar[str]` | `Sage10kActionableScenes.CRAFTSMAN_LOBBY` |  |

#### `Sage10kCraftsmanLobbyDemo.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L345-L346`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L345-L346) (2 LOC)

```python
@property
def robot_starting_pose(self) -> Pose
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to spawn the HSRB at `Pose.from_xyz_rpy(x=14, y=6, z=0, reference_frame=self.world.root)` in `Sage10kActionableScenes.CRAFTSMAN_LOBBY` during `preprocess_world()`.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`

#### `Sage10kCraftsmanLobbyDemo.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L349-L355`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L349-L355) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=6.83, y=5.38, yaw=1.78, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:401 (Sage10kCraftsmanLobbyDemo.plan)`

#### `Sage10kCraftsmanLobbyDemo.book_to_pick`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L358-L389`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L358-L389) (32 LOC)

```python
@property
def book_to_pick(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property querying `NaturalLanguageWithTypeDescription` annotations in the Craftsman Lobby scene with EQL to find the `"coffee table"` annotation and then select the `"book"` annotation satisfying `SupportedBy(supported=v.root, supporting=couch_table.root)` with the minimum local `closes_to_border` y-coordinate. Called by `Sage10kCraftsmanLobbyDemo.plan` for both `MoveAndPickUpAction` and `MoveAndPlaceAction`.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `target.first`, `an`, `entity(v).where(contains(v.type_description, 'book'), SupportedBy(supported=v.root, supporting=couch_table.root)).ordere`, `entity(v).where`, `entity`, `contains`, `SupportedBy`, `closes_to_border`, `variable`, `an(entity(v).where(contains(v.description, 'coffee table'))).first`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:402 (Sage10kCraftsmanLobbyDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:406 (Sage10kCraftsmanLobbyDemo.plan)`

##### `Sage10kCraftsmanLobbyDemo.book_to_pick.<locals>.closes_to_border`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L360-L361`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L360-L361) (2 LOC)

```python
@symbolic_function
def closes_to_border(target) -> float
```

**Explanation:** Local `@symbolic_function` nested in `Sage10kCraftsmanLobbyDemo.book_to_pick` that projects `target.global_pose` into `couch_table.root` via `self.world.transform` and returns its `y` coordinate. Serves as the ascending EQL `.ordered_by(...)` key to prioritize the border-most book on the coffee table.

**Parameters:**
- `target`

**Returns:** `float`

**Implementation Details:**
- Key calls: `self.world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `book_to_pick` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kCraftsmanLobbyDemo.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L392-L414`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L392-L414) (23 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Opens the main entrance, picks the book up and places it next to the couch.

**Returns:** `StatechartNode` — Returns `Sequence(nodes=[open_door, mpu, mpp])`.

**Implementation Details:**
- Key calls: `Sequence`, `MoveAndPlaceAction.from_standing_position`, `Pose2D.from_xy_yaw`, `MoveAndPickUpAction.from_standing_position`, `self.book_to_pick.grasp_candidates`, `Sage10kOpenDoor`, `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

### Class `Sage10kTropicalWarehouse`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L418-L493`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L418-L493) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Fetch me a cup from the warehouse.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_url` | `ClassVar[str]` | `Sage10kActionableScenes.TROPICAL_WAREHOUSE` |  |

#### `Sage10kTropicalWarehouse.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L426-L427`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L426-L427) (2 LOC)

```python
@property
def robot_starting_pose(self) -> Pose
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to return `Pose.from_xyz_rpy(x=14, y=4.5, z=0, reference_frame=self.world.root)` in `Sage10kActionableScenes.TROPICAL_WAREHOUSE`. Used by `preprocess_world()` to place the HSRB and by `Sage10kTropicalWarehouse.plan` as the final return goal (`present`).

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:488 (Sage10kTropicalWarehouse.plan)`

#### `Sage10kTropicalWarehouse.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L430-L436`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L430-L436) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=2.45265, y=7.28, yaw=2.16, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:480 (Sage10kTropicalWarehouse.plan)`

#### `Sage10kTropicalWarehouse.target_to_pick`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L439-L461`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L439-L461) (23 LOC)

```python
@property
def target_to_pick(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property executing an EQL query over `NaturalLanguageWithTypeDescription` annotations filtering for exact `type_description == "cup"`. Ranks candidate cups ascending by Euclidean distance to `(2.19, 7.64, 0.35)` via the local `planar_distance` symbolic function and returns `.first()` for `Sage10kTropicalWarehouse.plan`.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `an(entity(target_v).where(target_v.type_description == 'cup')).ordered_by(variable=target_v, key=lambda x: planar_distan`, `an(entity(target_v).where(target_v.type_description == 'cup')).ordered_by`, `an`, `entity(target_v).where`, `entity`, `planar_distance`, `variable`, `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:481 (Sage10kTropicalWarehouse.plan)`

##### `Sage10kTropicalWarehouse.target_to_pick.<locals>.planar_distance`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L442-L443`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L442-L443) (2 LOC)

```python
@symbolic_function
def planar_distance(point1: Point3, point2: Point3) -> Scalar
```

**Explanation:** Local `@symbolic_function` inside `Sage10kTropicalWarehouse.target_to_pick` evaluating `point1.euclidean_distance(point2)` on `Point3` operands and returning a symbolic `Scalar` (computing full 3D Euclidean distance despite the local name). Used as the ascending `.ordered_by(...)` key to pick the cup nearest `point_guess`.

**Parameters:**
- `point1`: `Point3`
- `point2`: `Point3`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `point1.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `target_to_pick` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kTropicalWarehouse.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L464-L493`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L464-L493) (30 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.plan` to construct a 7-step fetch-and-return `Sequence` in the Tropical Warehouse scene. Sequences `Sage10kOpenDoor(door=self.main_entrance)`, `ParkArmsAction`, a waypoint `NavigateAction` to `(2.86, 5.89)`, `MoveAndPickUpAction.from_standing_position` on `self.target_to_pick.grasp_candidates()[0]`, a second `ParkArmsAction` step, a return waypoint `NavigateAction` through `(2.86, 5.89)`, and a final `NavigateAction` back to `Pose2D.from_pose(self.robot_starting_pose)`.

**Contract (Docstring):** Opens the main entrance, picks up the cup between two drives to the same place
with the arm parked, and brings it back to `robot_starting_pose`.

**Returns:** `StatechartNode`

**Implementation Details:**
- Key calls: `Sequence`, `NavigateAction`, `Pose2D.from_pose`, `ParkArmsAction`, `Sage10kOpenDoor`, `MoveAndPickUpAction.from_standing_position`, `self.target_to_pick.grasp_candidates`, `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

### Class `Sage10kVaporwave`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L497-L569`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L497-L569) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Fetch me a cup from the warehouse.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_url` | `ClassVar[str]` | `Sage10kActionableScenes.VAPORWAVE` |  |

#### `Sage10kVaporwave.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L505-L506`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L505-L506) (2 LOC)

```python
@property
def robot_starting_pose(self) -> Pose
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to position the HSRB at `Pose.from_xyz_rpy(x=4.4, y=10, z=0, reference_frame=self.world.root)` in `Sage10kActionableScenes.VAPORWAVE` during `preprocess_world()`.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`

#### `Sage10kVaporwave.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L509-L515`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L509-L515) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=0.93235, y=4.74108, yaw=2.90782, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:548 (Sage10kVaporwave.plan)`

#### `Sage10kVaporwave.target_to_pick`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L518-L540`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L518-L540) (23 LOC)

```python
@property
def target_to_pick(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property running an EQL query over all `NaturalLanguageWithTypeDescription` annotations in `self.world.semantic_annotations` without type filtering, ordered ascending by Euclidean distance to `(0.468, 4.87, 0.528)` via the local `planar_distance` symbolic function, and returning `.first()`. Supplies the graspable target for `Sage10kVaporwave.plan`.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `an(entity(target_v)).ordered_by(variable=target_v, key=lambda x: planar_distance(x.root.global_pose.position, point_gues`, `an(entity(target_v)).ordered_by`, `an`, `entity`, `planar_distance`, `variable`, `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:549 (Sage10kVaporwave.plan)`, `experiments/src/experiments/sage_10k/demos.py:559 (Sage10kVaporwave.plan)`

##### `Sage10kVaporwave.target_to_pick.<locals>.planar_distance`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L521-L522`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L521-L522) (2 LOC)

```python
@symbolic_function
def planar_distance(point1: Point3, point2: Point3) -> Scalar
```

**Explanation:** Local `@symbolic_function` nested in `Sage10kVaporwave.target_to_pick` computing `point1.euclidean_distance(point2)` as a symbolic `Scalar`. Used inside EQL's `.ordered_by(...)` clause to select the annotation closest to `point_guess`.

**Parameters:**
- `point1`: `Point3`
- `point2`: `Point3`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `point1.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `target_to_pick` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kVaporwave.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L543-L569`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L543-L569) (27 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.plan` to assemble a 5-step pick-and-place `Sequence` in the Vaporwave scene. Chains `Sage10kOpenDoor(door=self.main_entrance)`, `ParkArmsAction`, `MoveAndPickUpAction.from_standing_position` using `self.pickup_navigation_pose` and `self.target_to_pick.grasp_candidates()[0]`, a second `ParkArmsAction`, and `MoveAndPlaceAction.from_standing_position` placing the object at `(0.605, 1.615, 0.66)` from `(0.605, 2.115, yaw=-1.5708)`.

**Contract (Docstring):** Opens the main entrance, picks the target up and places it.

**Returns:** `StatechartNode`

**Implementation Details:**
- Key calls: `Sequence`, `ParkArmsAction`, `MoveAndPlaceAction.from_standing_position`, `Pose2D.from_xy_yaw`, `Pose.from_xyz_rpy`, `Sage10kOpenDoor`, `MoveAndPickUpAction.from_standing_position`, `self.target_to_pick.grasp_candidates`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

### Class `Sage10kEclecticResidence`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L573-L658`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L573-L658) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Fetch me a cup from the warehouse.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_url` | `ClassVar[str]` | `Sage10kActionableScenes.ECLECTIC_RESIDENCE` |  |

#### `Sage10kEclecticResidence.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L581-L584`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L581-L584) (4 LOC)

```python
@property
def robot_starting_pose(self) -> Pose
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to return `Pose.from_xyz_rpy(x=1.5, y=8, z=0, yaw=np.pi / 2, reference_frame=self.world.root)` for `Sage10kActionableScenes.ECLECTIC_RESIDENCE`. Consumed by `preprocess_world()` for initial placement and by `Sage10kEclecticResidence.plan` as the final return waypoint.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:645 (Sage10kEclecticResidence.plan)`

#### `Sage10kEclecticResidence.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L587-L593`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L587-L593) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=2.7337, y=4.60152, yaw=-1.79685, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:637 (Sage10kEclecticResidence.plan)`

#### `Sage10kEclecticResidence.target_to_pick`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L596-L618`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L596-L618) (23 LOC)

```python
@property
def target_to_pick(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property querying all `NaturalLanguageWithTypeDescription` annotations in the Eclectic Residence world via EQL, sorting them ascending by Euclidean distance from `(2.66, 4.35, 0.442)` via local `planar_distance`, and returning `.first()`. Provides the graspable target picked by `Sage10kEclecticResidence.plan`.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `an(entity(target_v)).ordered_by(variable=target_v, key=lambda x: planar_distance(x.root.global_pose.position, point_gues`, `an(entity(target_v)).ordered_by`, `an`, `entity`, `planar_distance`, `variable`, `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:638 (Sage10kEclecticResidence.plan)`

##### `Sage10kEclecticResidence.target_to_pick.<locals>.planar_distance`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L599-L600`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L599-L600) (2 LOC)

```python
@symbolic_function
def planar_distance(point1: Point3, point2: Point3) -> Scalar
```

**Explanation:** Local `@symbolic_function` inside `Sage10kEclecticResidence.target_to_pick` delegating to `point1.euclidean_distance(point2)` and returning a symbolic `Scalar`. Evaluates the sorting metric for EQL `.ordered_by(...)` target selection.

**Parameters:**
- `point1`: `Point3`
- `point2`: `Point3`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `point1.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `target_to_pick` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kEclecticResidence.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L621-L658`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L621-L658) (38 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.plan` to build a 7-step fetch-and-return `Sequence` in the Eclectic Residence scene. Chains `Sage10kOpenDoor(door=self.main_entrance)`, a waypoint `NavigateAction` to `(1.27, 4.45)`, `ParkArmsAction`, `MoveAndPickUpAction.from_standing_position` on `self.target_to_pick`, a second `ParkArmsAction`, a return waypoint `NavigateAction` through `(1.27, 4.45)`, and a final `NavigateAction` back to `Pose2D.from_pose(self.robot_starting_pose)`.

**Contract (Docstring):** Opens the main entrance, picks up the cup between two drives to the same place
with the arm parked, and brings it back to `robot_starting_pose`.

**Returns:** `StatechartNode`

**Implementation Details:**
- Key calls: `Sequence`, `ParkArmsAction`, `NavigateAction`, `Pose2D.from_pose`, `Sage10kOpenDoor`, `MoveAndPickUpAction.from_standing_position`, `self.target_to_pick.grasp_candidates`, `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

### Class `Sage10kSouthwesternStoreDemo`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L662-L787`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L662-L787) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Moves an object from one place to another in the southwestern store scene.

#### `Sage10kSouthwesternStoreDemo.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L670-L711`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L670-L711) (42 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.plan` to build a 9-step relocation `Sequence` in the Southwestern Store scene. Sequences `Sage10kOpenDoor(door=self.main_entrance)`, `ParkArmsAction`, waypoint navigation to `(0.81, 4.81)`, `MoveAndPickUpAction.from_standing_position` on `self.object_of_interest`, `ParkArmsAction`, return waypoint navigation through `(0.81, 4.81)`, `MoveAndPlaceAction.from_standing_position` to `self.place_pose`, a final `ParkArmsAction`, and a closing `NavigateAction` to `(0.48, 4.81)`.

**Contract (Docstring):** Opens the main entrance, moves the object of interest and drives on.

**Returns:** `StatechartNode`

**Implementation Details:**
- Key calls: `Sequence`, `ParkArmsAction`, `NavigateAction`, `Pose2D.from_xy_yaw`, `MoveAndPickUpAction.from_standing_position`, `self.object_of_interest.grasp_candidates`, `MoveAndPlaceAction.from_standing_position`, `Sage10kOpenDoor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

#### `Sage10kSouthwesternStoreDemo.object_of_interest`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L714-L734`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L714-L734) (21 LOC)

```python
@property
def object_of_interest(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property querying `NaturalLanguageWithTypeDescription` annotations via EQL for entities whose `type_description` contains `"toyshelf"` and whose Euclidean distance to `(1.7, 0.49, 1.17)` via local `planar_distance` is `< 0.9`, returning `.first()`. Used by `Sage10kSouthwesternStoreDemo.plan` for both pick-up and placement.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `an(entity(v_final)).where(contains(v_final.type_description, 'toyshelf'), planar_distance(v_final.root.global_pose.posit`, `an(entity(v_final)).where`, `an`, `entity`, `contains`, `planar_distance`, `variable`, `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:698 (Sage10kSouthwesternStoreDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:687 (Sage10kSouthwesternStoreDemo.plan)`

##### `Sage10kSouthwesternStoreDemo.object_of_interest.<locals>.planar_distance`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L716-L717`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L716-L717) (2 LOC)

```python
@symbolic_function
def planar_distance(point1: Point3, point2: Point3) -> Scalar
```

**Explanation:** Local `@symbolic_function` inside `Sage10kSouthwesternStoreDemo.object_of_interest` computing `point1.euclidean_distance(point2)` as a symbolic `Scalar`. Used inside the EQL `.where(...)` predicate to enforce the `< 0.9` proximity radius around `near_pose`.

**Parameters:**
- `point1`: `Point3`
- `point2`: `Point3`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `point1.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `object_of_interest` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kSouthwesternStoreDemo.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L737-L738`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L737-L738) (2 LOC)

```python
@property
def robot_starting_pose(self)
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to return `Pose.from_xyz_rpy(3.8, 6.5)` for `Sage10kActionableScenes.SOUTHWESTERN_STORE`. Applied in `preprocess_world()` during both demo execution and `create_sage10k_scene_in_database.main` database seeding.

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`

#### `Sage10kSouthwesternStoreDemo.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L741-L747`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L741-L747) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=0.63, y=0.7, yaw=np.pi / 2, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:688 (Sage10kSouthwesternStoreDemo.plan)`

#### `Sage10kSouthwesternStoreDemo.place_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L750-L751`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L750-L751) (2 LOC)

```python
@property
def place_pose(self) -> Pose
```

**Explanation:** Property returning `Pose.from_xyz_rpy(4.41, 4.46, z=0.368, reference_frame=self.world.root)` as the world-frame placement target in the Southwestern Store scene, consumed by `MoveAndPlaceAction.from_standing_position` in `Sage10kSouthwesternStoreDemo.plan`.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:701 (Sage10kSouthwesternStoreDemo.plan)`

#### `Sage10kSouthwesternStoreDemo.place_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L754-L758`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L754-L758) (5 LOC)

```python
@property
def place_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to put the object down at `place_pose`.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=3.99, y=4.66, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:699 (Sage10kSouthwesternStoreDemo.plan)`

#### `Sage10kSouthwesternStoreDemo.main_entrance`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L761-L769`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L761-L769) (9 LOC)

```python
@cached_property
def main_entrance(self)
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.main_entrance` as a `cached_property` executing two chained EQL queries: locating the `RoomWithWallsAndDoors` whose `room_type` contains `"toy store"`, then selecting the `DoorWithType` in `store.doors` whose `type_description` contains `"main"`. Consumed by `preprocess_world()` (for entrance-clearance filtering) and `Sage10kSouthwesternStoreDemo.plan`.

**Implementation Details:**
- Key calls: `an(entity((v := variable_from(store.doors))).where(contains(v.type_description, 'main'))).first`, `an`, `entity((v := variable_from(store.doors))).where`, `entity`, `variable_from`, `contains`, `an(entity(room).where(contains(room.room_type, 'toy store'))).first`, `entity(room).where`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.main_entrance`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:675 (Sage10kSouthwesternStoreDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:780 (Sage10kSouthwesternStoreDemo.preprocess_world)`

#### `Sage10kSouthwesternStoreDemo.preprocess_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L771-L787`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L771-L787) (17 LOC)

```python
def preprocess_world(self)
```

**Explanation (Inherited from `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.preprocess_world`):** Preprocess the world before executing the demo `in-place`.

Removes every body associated with a NaturalLanguageWithTypeDescription too
close to the main entrance.

Can only be used after the world has been created.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.remove_rooted_annotations`, `benches.evaluate`, `obstacles_of_main_entrance.evaluate`, `an`, `entity(v).where`, `entity`, `contains`, `compute_euclidean_planar_distance`, `Vector3.Z`, `variable` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.preprocess_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.preprocess_world`

### Class `Sage10kBrutalistStoreDemo`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L791-L898`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L791-L898) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Moves an object from one place to another in the brutalist store scene.

#### `Sage10kBrutalistStoreDemo.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L799-L834`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L799-L834) (36 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.plan` to construct a 7-step relocation `Sequence` in the Brutalist Store scene. Chains `Sage10kOpenDoor(door=self.main_entrance)`, `ParkArmsAction`, waypoint navigation to `(12, 8.13)`, `MoveAndPickUpAction.from_standing_position` on `self.object_of_interest`, `ParkArmsAction`, `MoveAndPlaceAction.from_standing_position` to `self.place_pose`, and a final `NavigateAction` returning to `(12, 8.13)`.

**Contract (Docstring):** Opens the main entrance, moves the object of interest and drives on.

**Returns:** `StatechartNode`

**Implementation Details:**
- Key calls: `Sequence`, `ParkArmsAction`, `NavigateAction`, `Pose2D.from_xy_yaw`, `MoveAndPickUpAction.from_standing_position`, `self.object_of_interest.grasp_candidates`, `MoveAndPlaceAction.from_standing_position`, `Sage10kOpenDoor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

#### `Sage10kBrutalistStoreDemo.object_of_interest`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L837-L857`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L837-L857) (21 LOC)

```python
@property
def object_of_interest(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property querying `NaturalLanguageWithTypeDescription` annotations via EQL for entities whose `type_description` contains `"bottle"` within Euclidean distance `< 0.9` of `(8.28, 0.35, 0.69)` via local `planar_distance`, returning `.first()`. Supplies the target bottle for pick-up and placement in `Sage10kBrutalistStoreDemo.plan`.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `an(entity(v_final)).where(contains(v_final.type_description, 'bottle'), planar_distance(v_final.root.global_pose.positio`, `an(entity(v_final)).where`, `an`, `entity`, `contains`, `planar_distance`, `variable`, `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:822 (Sage10kBrutalistStoreDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:816 (Sage10kBrutalistStoreDemo.plan)`

##### `Sage10kBrutalistStoreDemo.object_of_interest.<locals>.planar_distance`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L839-L840`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L839-L840) (2 LOC)

```python
@symbolic_function
def planar_distance(point1: Point3, point2: Point3) -> Scalar
```

**Explanation:** Local `@symbolic_function` inside `Sage10kBrutalistStoreDemo.object_of_interest` computing `point1.euclidean_distance(point2)` as a symbolic `Scalar`. Evaluates the `< 0.9` proximity filter relative to `near_pose.position` in the EQL `.where(...)` clause.

**Parameters:**
- `point1`: `Point3`
- `point2`: `Point3`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `point1.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `object_of_interest` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kBrutalistStoreDemo.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L860-L861`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L860-L861) (2 LOC)

```python
@property
def robot_starting_pose(self)
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to return `Pose.from_xyz_rpy(18.5, 8)` for `Sage10kActionableScenes.BRUTALIST_STORE`, spawning the HSRB outside the grocery store entrance during `preprocess_world()`.

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`

#### `Sage10kBrutalistStoreDemo.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L864-L870`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L864-L870) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=8.31, y=0.82, yaw=np.pi, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:817 (Sage10kBrutalistStoreDemo.plan)`

#### `Sage10kBrutalistStoreDemo.place_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L873-L876`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L873-L876) (4 LOC)

```python
@property
def place_pose(self) -> Pose
```

**Explanation:** Property returning `Pose.from_xyz_rpy(0.32, 5.81, 0.588, yaw=np.pi / 2, reference_frame=self.world.root)` as the target placement pose in the Brutalist Store scene, supplied as `goal_pose` to `MoveAndPlaceAction.from_standing_position`.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:825 (Sage10kBrutalistStoreDemo.plan)`

#### `Sage10kBrutalistStoreDemo.place_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L879-L885`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L879-L885) (7 LOC)

```python
@property
def place_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to put the object down at `place_pose`.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=0.66, y=5.81, yaw=np.pi / 2, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:823 (Sage10kBrutalistStoreDemo.plan)`

#### `Sage10kBrutalistStoreDemo.main_entrance`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L888-L898`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L888-L898) (11 LOC)

```python
@cached_property
def main_entrance(self)
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.main_entrance` as a `cached_property` querying `RoomWithWallsAndDoors` where `room_type` contains `"grocery_store"`, then selecting the `DoorWithType` in `store.doors` whose `type_description` contains `"main"`. Used by `preprocess_world()` and `Sage10kBrutalistStoreDemo.plan`.

**Implementation Details:**
- Key calls: `an(entity((v := variable_from(store.doors))).where(contains(v.type_description, 'main'))).first`, `an`, `entity((v := variable_from(store.doors))).where`, `entity`, `variable_from`, `contains`, `an(entity(room).where(contains(room.room_type, 'grocery_store'))).first`, `entity(room).where`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.main_entrance`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:804 (Sage10kBrutalistStoreDemo.plan)`

### Class `Sage10kAmericanBuffetDemo`

**Source:** [`experiments/src/experiments/sage_10k/demos.py:L902-L1010`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L902-L1010) | **Bases:** `Sage10kAbstractDemoHSRB` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Moves an object from one place to another in the American buffet restaurant scene.

#### `Sage10kAmericanBuffetDemo.plan`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L910-L937`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L910-L937) (28 LOC)

```python
@property
def plan(self) -> StatechartNode
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.plan` to build a 6-step cup-relocation `Sequence` in the American Buffet Restaurant scene. Combines `Sage10kOpenDoor(door=self.main_entrance)`, `ParkArmsAction`, `MoveAndPickUpAction.from_standing_position` on `self.object_of_interest`, `ParkArmsAction`, an intermediate `NavigateAction` to `(5.14, 2.85)`, and `MoveAndPlaceAction.from_standing_position` to `self.place_pose`.

**Contract (Docstring):** Opens the main entrance and moves the object of interest.

**Returns:** `StatechartNode`

**Implementation Details:**
- Key calls: `Sequence`, `ParkArmsAction`, `MoveAndPickUpAction.from_standing_position`, `self.object_of_interest.grasp_candidates`, `NavigateAction`, `MoveAndPlaceAction.from_standing_position`, `Pose2D.from_xy_yaw`, `Sage10kOpenDoor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.plan`

#### `Sage10kAmericanBuffetDemo.robot_starting_pose`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L940-L941`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L940-L941) (2 LOC)

```python
@property
def robot_starting_pose(self)
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.robot_starting_pose` to return `Pose.from_xyz_rpy(5.45, 13.00, reference_frame=self.world.root)` in `Sage10kActionableScenes.AMERICAN_BUFFET_RESTAURANT` for initial robot placement in `preprocess_world()`.

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.robot_starting_pose`

#### `Sage10kAmericanBuffetDemo.object_of_interest`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L944-L973`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L944-L973) (30 LOC)

```python
@property
def object_of_interest(self) -> NaturalLanguageWithTypeDescription
```

**Explanation:** Property executing a two-stage EQL query over `NaturalLanguageWithTypeDescription` annotations in the American Buffet Restaurant scene. Defines a `table` entity matching `type_description == "table"` within Euclidean distance `< 0.9` of `(4.06, 8.64, 0)` via local `planar_distance`, then resolves the first `v_cup` whose `type_description` contains `"cup"` and satisfies `SupportedBy(supported=v_cup.root, supporting=table.root, maximum_intersection_height=0.05)`.

**Returns:** `NaturalLanguageWithTypeDescription`

**Implementation Details:**
- Key calls: `an(entity(v_cup)).where(contains(v_cup.type_description, 'cup'), SupportedBy(supported=v_cup.root, supporting=table.root`, `an(entity(v_cup)).where`, `an`, `entity`, `contains`, `SupportedBy`, `an(entity(v_table)).where`, `planar_distance`, `variable`, `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:930 (Sage10kAmericanBuffetDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:923 (Sage10kAmericanBuffetDemo.plan)`

##### `Sage10kAmericanBuffetDemo.object_of_interest.<locals>.planar_distance`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L946-L947`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L946-L947) (2 LOC)

```python
@symbolic_function
def planar_distance(point1: Point3, point2: Point3) -> Scalar
```

**Explanation:** Local `@symbolic_function` inside `Sage10kAmericanBuffetDemo.object_of_interest` wrapping `point1.euclidean_distance(point2)` into a symbolic `Scalar`. Used in the EQL table query's `< 0.9` distance constraint around `(4.06, 8.64)`.

**Parameters:**
- `point1`: `Point3`
- `point2`: `Point3`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `point1.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `object_of_interest` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kAmericanBuffetDemo.pickup_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L976-L982`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L976-L982) (7 LOC)

```python
@property
def pickup_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to pick up the object of interest.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=4.66, y=8.62, yaw=0, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:924 (Sage10kAmericanBuffetDemo.plan)`

#### `Sage10kAmericanBuffetDemo.place_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L985-L988`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L985-L988) (4 LOC)

```python
@property
def place_pose(self) -> Pose
```

**Explanation:** Property returning `Pose.from_xyz_rpy(7.61, 0.997, 0.6, yaw=np.pi / 2, reference_frame=self.world.root)` as the cup's placement pose in the American Buffet Restaurant scene, passed as `goal_pose` to `MoveAndPlaceAction.from_standing_position`.

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `Pose.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:933 (Sage10kAmericanBuffetDemo.plan)`

#### `Sage10kAmericanBuffetDemo.place_navigation_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L991-L997`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L991-L997) (7 LOC)

```python
@property
def place_navigation_pose(self) -> Pose2D
```

**Explanation:** Where the robot stands to put the object down at `place_pose`.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=7.23, y=1.16, yaw=np.pi / 2, reference_frame=self.world.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:931 (Sage10kAmericanBuffetDemo.plan)`

#### `Sage10kAmericanBuffetDemo.main_entrance`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/sage_10k/demos.py:L1000-L1010`](../../../../../../experiments/src/experiments/sage_10k/demos.py#L1000-L1010) (11 LOC)

```python
@cached_property
def main_entrance(self)
```

**Explanation:** Overrides `Sage10kAbstractDemoHSRB.main_entrance` as a `cached_property` querying `RoomWithWallsAndDoors` where `room_type` contains `"buffet restaurant"`, then selecting the `DoorWithType` in `gym.doors` whose `type_description` contains `"main"`. Consumed by `preprocess_world()` and `Sage10kAmericanBuffetDemo.plan`.

**Implementation Details:**
- Key calls: `an(entity((v := variable_from(gym.doors))).where(contains(v.type_description, 'main'))).first`, `an`, `entity((v := variable_from(gym.doors))).where`, `entity`, `variable_from`, `contains`, `an(entity(room).where(contains(room.room_type, 'buffet restaurant'))).first`, `entity(room).where`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.sage_10k.demos.Sage10kAbstractDemoHSRB.main_entrance`
- Intra-package callers: `experiments/src/experiments/sage_10k/demos.py:915 (Sage10kAmericanBuffetDemo.plan)`
