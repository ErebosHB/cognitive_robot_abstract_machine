[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.reasoning.robot_predicates`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py) (347 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 9 top-level functions, 13 total functions/methods (7 active, 5 test-only, 1 unreferenced)

## Overview

Implements robot-centric spatial and perception predicates: `bodies_in_gripper` (ray-casting between finger and thumb tips, used cross-package by `coraplex`), `robot_in_collision` (temporary collision-rule checks), `is_pose_free_for_robot`, and `occluding_bodies` (isolated vs. full-scene ray-traced segmentation masks).

## Contents

- **Top-Level Functions:** [`robot_in_collision`](#robot_in_collision), [`robot_holds_body`](#robot_holds_body), [`bodies_in_gripper`](#bodies_in_gripper), [`is_body_in_gripper`](#is_body_in_gripper), [`is_body_gripped`](#is_body_gripped), [`is_gripper_holding_something`](#is_gripper_holding_something), [`is_pose_free_for_robot`](#is_pose_free_for_robot), [`get_visible_bodies`](#get_visible_bodies), [`occluding_bodies`](#occluding_bodies)
- **Classes:** [`VisibleTo`](#class-visibleto) (4 methods)

## Top-Level Functions

### `robot_in_collision`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L61-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L61-L97) (37 LOC)

```python
@symbolic_function
def robot_in_collision(robot: AbstractRobot, ignore_collision_with: list[Body] | None=None, threshold: float=0.001) -> list[ClosestPoints]
```

**Explanation:** Checks whether `robot` collides with any external body in `robot._world` within `threshold` distance, excluding self-collisions and bodies in `ignore_collision_with`. It clears and configures temporary collision rules (`AvoidExternalCollisions`, `AllowSelfCollisions`, `AllowCollisionBetweenGroups`), updates the collision matrix, runs `compute_collisions()`, and returns the resulting `collisions.contacts` list of `ClosestPoints`.

**Contract (Docstring):** Check if the robot collides with any object in the world at the given pose.

**Parameters:**
- `robot`: `AbstractRobot` — The robot object
- `ignore_collision_with`: `list[Body] | None` = `None` — A list of objects to ignore collision with
- `threshold`: `float` = `0.001` — The threshold for contact detection

**Returns:** `list[ClosestPoints]` — True if the robot collides with any object, False otherwise

**Implementation Details:**
- Key calls: `world.collision_manager.compute_collisions`, `world.collision_manager.update_collision_matrix`, `world.modify_world`, `world.collision_manager.clear_temporary_rules`, `world.collision_manager.add_temporary_rule`, `AvoidExternalCollisions`, `AllowSelfCollisions`, `AllowCollisionBetweenGroups`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:210 (test_robot_in_contact)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:215 (test_robot_in_contact)`

### `robot_holds_body`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L101-L118`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L101-L118) (18 LOC)

```python
@symbolic_function
def robot_holds_body(robot: AbstractRobot, body: Body) -> bool
```

**Explanation:** Check if a robot is holding an object.

**Parameters:**
- `robot`: `AbstractRobot` — The robot object
- `body`: `Body` — The body to check if it is picked

**Returns:** `bool` — True if the robot is holding the object, False otherwise

**Implementation Details:**
- Key calls: `any`, `is_body_in_gripper`, `grippers.evaluate`, `an`, `entity(g).where`, `entity`, `variable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:543 (test_is_body_in_gripper)`

### `bodies_in_gripper`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L122-L149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L122-L149) (28 LOC)

```python
@symbolic_function
def bodies_in_gripper(gripper: HasTwoFingers, sample_size: int=100) -> list[Body]
```

**Explanation:** Finds all non-gripper bodies currently situated between the fingers of a two-finger `gripper`. It transforms the collision meshes of `gripper.thumb.tip` and `gripper.finger.tip` into the world frame, samples `sample_size` random surface points on each mesh via `trimesh.sample.sample_surface`, casts rays between paired points with `gripper._world.ray_tracer.ray_test`, and returns hit bodies minus `gripper.finger.bodies` and `gripper.thumb.bodies`. Used cross-package by `coraplex`'s `GraspCheck.on_tick`.

**Contract (Docstring):** Gets all bodies which are between the finger of the gripper.

This method uses samples of rays which are cast between the finger.

**Parameters:**
- `gripper`: `HasTwoFingers` — The gripper for which the check should be done.
- `sample_size`: `int` = `100` — The number of rays to sample.

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `list`, `set`, `gripper._world.ray_tracer.ray_test`, `trimesh.sample.sample_surface`, `finger_mesh.apply_transform`, `gripper.finger.tip.global_transform.to_np`, `thumb_mesh.apply_transform`, `gripper.thumb.tip.global_transform.to_np`, `gripper.finger.tip.collision.combined_mesh.copy`, `gripper.thumb.tip.collision.combined_mesh.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:149 (GraspCheck.on_tick)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:167 (is_body_in_gripper)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:637 (test_bodies_in_gripper)`

### `is_body_in_gripper`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L153-L168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L153-L168) (16 LOC)

```python
@symbolic_function
def is_body_in_gripper(body: Body, gripper: EndEffector, sample_size: int=100) -> float
```

**Explanation:** Check if the body in the gripper.

This method samples random rays between the finger and the thumb and returns the
marginal probability that the rays intersect.

**Parameters:**
- `body`: `Body` — The body for which the check should be done.
- `gripper`: `EndEffector` — The gripper for which the check should be done.
- `sample_size`: `int` = `100` — The number of rays to sample.

**Returns:** `float` — The percentage of rays between the fingers that hit the body.

**Implementation Details:**
- Key calls: `len`, `bodies_in_gripper`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:117 (robot_holds_body)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:185 (is_body_gripped)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:542 (test_is_body_in_gripper)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:545 (test_is_body_in_gripper)`

### `is_body_gripped`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L172-L185`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L172-L185) (14 LOC)

```python
@symbolic_function
def is_body_gripped(body: Body, gripper: EndEffector, threshold: float=0.9, sample_size: int=100) -> bool
```

**Explanation:** Check if the body is held by the gripper with at least the given confidence.

**Parameters:**
- `body`: `Body` — The body for which the check should be done.
- `gripper`: `EndEffector` — The gripper for which the check should be done.
- `threshold`: `float` = `0.9` — Minimum fraction of sampled rays that must hit `body` (see `is_body_in_gripper`) for it to count as held.
- `sample_size`: `int` = `100` — The number of rays to sample.

**Returns:** `bool` — Whether `body` is held by `gripper`.

**Implementation Details:**
- Key calls: `is_body_in_gripper`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `is_gripper_holding_something`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L189-L196`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L189-L196) (8 LOC)

```python
@symbolic_function
def is_gripper_holding_something(gripper: EndEffector) -> bool
```

**Explanation:** Check if the gripper is holding something.

**Parameters:**
- `gripper`: `EndEffector` — The gripper for which the check should be done.

**Returns:** `bool` — True if there is a body mounted beneath the gripper in the kinematic chain.

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:695 (test_empty_gripper_is_not_holding_something)`

### `is_pose_free_for_robot`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L200-L211`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L200-L211) (12 LOC)

```python
@symbolic_function
def is_pose_free_for_robot(robot: AbstractRobot, pose: Pose) -> bool
```

**Explanation:** Tests whether `robot`'s mobile base bounding box at `pose` is free of collisions in `robot._world`. It negates a `PlaceIsOccupied` check configured with `robot.mobile_base.bounding_box`, ignoring all of `robot.bodies_with_collision` as well as all kinematic entities belonging to `Floor` semantic annotations.

**Parameters:**
- `robot`: `AbstractRobot`
- `pose`: `Pose`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `PlaceIsOccupied(box=robot.mobile_base.bounding_box, pose=pose, world=robot._world, allowed_bodies=robot.bodies_with_coll`, `PlaceIsOccupied`, `robot._world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_predicates.py:581 (test_is_pose_free_for_robot)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:586 (test_is_pose_free_for_robot)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:595 (test_is_pose_free_for_robot)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:600 (test_is_pose_free_for_robot)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:608 (test_is_pose_free_for_robot_with_robot_pose)` (+1 more)

### `get_visible_bodies`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L215-L236`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L215-L236) (22 LOC)

```python
@symbolic_function
def get_visible_bodies(camera: Camera) -> list[KinematicStructureEntity]
```

**Explanation:** Get all bodies and regions that are visible from the given camera using a
segmentation mask.

**Parameters:**
- `camera`: `Camera` — The camera for which the visible objects should be returned

**Returns:** `list[KinematicStructureEntity]` — A list of bodies/regions that are visible from the camera

**Implementation Details:**
- Key calls: `np.unique`, `rt.create_segmentation_mask`, `rt.update_scene`, `RayTracer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:281 (VisibleTo.__call__)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1327 (test_search_action)`, `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:141 (test_camera_predicates_use_projection_model_resolution)`

### `occluding_bodies`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L285-L347`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L285-L347) (63 LOC)

```python
@symbolic_function
def occluding_bodies(camera: Camera, body: Body) -> list[Body]
```

**Explanation:** Identifies all bodies in `camera._world` that visually occlude `body` from `camera`'s forward view. It creates an isolated deep-copied world containing only a serialized copy of `body` at its global transform, renders segmentation masks via `RayTracer.create_segmentation_mask` both without occlusion and in the full scene, and collects all unique non-background body indices covering pixels where the isolated target was visible.

**Contract (Docstring):** Determines the bodies that occlude a given body in the scene as seen from a
specified camera.

This function uses a ray-tracing approach to check occlusion. Every body that hides
anything from the target body is an occluding body.

**Parameters:**
- `camera`: `Camera` — The camera for which the occluding bodies should be returned
- `body`: `Body` — The body for which the occluding bodies should be returned

**Returns:** `list[Body]` — A list of bodies that are occluding the given body.

**Implementation Details:**
- Key calls: `np.unique`, `ray_tracer_with_occlusion.create_segmentation_mask`, `ray_tracer_with_occlusion.update_scene`, `RayTracer`, `ray_tracer_without_occlusion.create_segmentation_mask`, `ray_tracer_without_occlusion.update_scene`, `world_without_occlusion.modify_world`, `world_without_occlusion.clear`, `world_without_occlusion.add_body`, `world_without_occlusion.add_connection` (+6 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:139 (test_camera_predicates_use_projection_model_resolution)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:335 (test_occluding_bodies)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:389 (test_occluding_bodies_follows_camera_orientation)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:759 (test_nothing_occludes_a_body_in_clear_line_of_sight)`

## Classes

### Class `VisibleTo`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L240-L281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L240-L281) | **Bases:** `Triple[TKinematicStructureEntity, TCamera]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 7 test

Whether a camera can see something.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity` | `TKinematicStructureEntity` | *(required)* | The thing that may be in view. |
| `camera` | `TCamera` | *(required)* | The camera looking. |

#### `VisibleTo.subject`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L256-L257`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L256-L257) (2 LOC)

```python
@property
def subject(self) -> TKinematicStructureEntity
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.subject`):** The subject of the predicate.

Read-only property returning `self.entity`.

**Returns:** `TKinematicStructureEntity` — Returns `self.entity`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.subject) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple.subject`

#### `VisibleTo.object`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L260-L261`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L260-L261) (2 LOC)

```python
@property
def object(self) -> TCamera
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Triple.object`):** The object of the predicate.

Read-only property returning `self.camera`.

**Returns:** `TCamera` — Returns `self.camera`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Triple.object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple.object`

#### `VisibleTo._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L264-L278`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L264-L278) (15 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
```

**Explanation:** Reads as *"the entity is visible to the camera"*.

**Parameters:**
- `fields`: `RenderedFields` — The rendered fragment for each field, keyed by field name.

**Returns:** `VerbalizationFragment` — Returns `clause(Noun(content=fields['entity']), Copula(), Adjective(word='visible'), Prepositions.TO, Noun(content=fields['camera']))`.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Adjective`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Triple._verbalization_fragment_`, `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

#### `VisibleTo.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:L280-L281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py#L280-L281) (2 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.entity in get_visible_bodies(self.camera)`.

**Implementation Details:**
- Key calls: `get_visible_bodies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`
