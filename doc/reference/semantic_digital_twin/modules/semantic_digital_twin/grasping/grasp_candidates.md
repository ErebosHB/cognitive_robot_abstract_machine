[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.grasping.grasp_candidates`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py) (114 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GraspCandidate`, a robot-independent grasp pose expressed in a graspable object's root frame, providing bounding-box closing-width estimation (`width_along_closing_axis`), world-frame projection (`world_T_grasp`), and placement-pose transformation (`moved_to`).

> **Module docstring:** The grasps an object offers, independent of the robot performing them.

## Contents

- **Classes:** [`GraspCandidate`](#class-graspcandidate) (5 methods)

## Classes

### Class `GraspCandidate`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py:L26-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py#L26-L114) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A grasp an object offers, together with the object offering it.

A grasp frame has its x-axis pointing the way the gripper travels toward the object,
its y-axis along the axis the fingers close along, and its z-axis completing the
frame. Every end effector states the same two axes in its own tool frame, as
`semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis` and
`semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`, which is
how a grasp stays independent of the robot performing it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graspable` | `IsGraspable` | *(required)* | The annotation of the object offering this grasp. |
| `grasp_pose` | `Pose` | *(required)* | The grasp frame relative to `graspable`'s root body, so that it stays correct when the object moves. |

#### `GraspCandidate.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py:L49-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py#L49-L57) (9 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates on construction that `self.grasp_pose.reference_frame` is not `None` (`MissingReferenceFrameError`) and is identical to `self.graspable.root` (`ReferenceFrameMismatchError`), enforcing the invariant that grasp candidates are always object-relative.

**Implementation Details:**
- Key calls: `ReferenceFrameMismatchError`, `MissingReferenceFrameError`
- Raises: `MissingReferenceFrameError`; `ReferenceFrameMismatchError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraspCandidate.from_body_origin`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py:L60-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py#L60-L67) (8 LOC)

```python
@classmethod
def from_body_origin(cls, *, graspable: IsGraspable) -> GraspCandidate
```

**Explanation:** Classmethod factory returning a `GraspCandidate` whose `grasp_pose` is the identity `Pose(reference_frame=graspable.root)` at the object's origin. Used cross-package as a fallback or baseline grasp.

**Contract (Docstring):** The grasp that takes an object at the origin of its own body.

**Parameters:**
- `graspable`: `IsGraspable` — The annotation of the object to be grasped.

**Returns:** `GraspCandidate` — A grasp at that object's origin.

**Implementation Details:**
- Key calls: `cls`, `Pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 13)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:174 (build_statechart)`
- Test references: `test/coraplex_test/test_approach_sequence.py:80 (grasp_at_origin)`, `test/coraplex_test/test_container_actions.py:80 (test_gripper_backs_off_the_handle_after_letting_go)`, `test/coraplex_test/test_container_actions.py:109 (test_back_off_pose_clears_the_grasp_by_the_release_clearance)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:548 (test_grasping)`, `test/coraplex_test/test_plan/test_plan_execution.py:220 (executor_reaching_out_of_range)` (+8 more)

#### `GraspCandidate.width_along_closing_axis`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py:L70-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py#L70-L97) (28 LOC)

```python
@property
def width_along_closing_axis(self) -> float
```

**Explanation:** Computes the object's apparent width in meters along the grasp frame's closing axis (the local Y-axis column `grasp_pose.to_np()[:3, 1]`) by taking `|closing_direction| @ extents` of `body.collision`'s axis-aligned bounding box in `body`'s frame. Raises `ObjectHasNoWidthWithoutCollision` if `graspable.root` has no collision geometry.

**Contract (Docstring):** How wide the object stands along the axis the fingers close along, in metres.

Read as the width of the object's bounding box seen along that axis, which is
the object's own width wherever the grasp lies square to the box.

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `np.abs`, `self.grasp_pose.to_np`, `np.array`, `body.collision.as_bounding_box_collection_in_frame(body).bounding_box`, `body.collision.as_bounding_box_collection_in_frame`, `body.has_collision`, `ObjectHasNoWidthWithoutCollision`
- Raises: `ObjectHasNoWidthWithoutCollision` (If the object carries no collision geometry.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/plan_transformations.py:506 (CloseFingersToObjectWidth.apply)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:1663 (test_a_grasp_closes_to_the_objects_width_where_objects_push_back)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1066 (test_the_width_is_the_objects_extent_along_the_closing_axis)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1087 (test_turning_the_grasp_changes_the_width_it_meets)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1088 (test_turning_the_grasp_changes_the_width_it_meets)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1108 (test_a_diagonal_grasp_meets_the_box_across_its_shadow)` (+1 more)

#### `GraspCandidate.world_T_grasp`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py:L100-L105`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py#L100-L105) (6 LOC)

```python
@property
def world_T_grasp(self) -> Pose
```

**Explanation:** Property that transforms `self.grasp_pose` from `self.graspable.root` into `world.root` using `world.transform`, giving the grasp's current pose in the world frame.

**Returns:** `Pose` — The grasp frame in the world frame, where the object is now.

**Implementation Details:**
- Key calls: `world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:280 (NudgeWhileClosing.nodes_to_insert)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:996 (test_a_grasp_in_the_world_frame_follows_where_the_object_stands)`

#### `GraspCandidate.moved_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py:L107-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_candidates.py#L107-L114) (8 LOC)

```python
def moved_to(self, reference_T_object: Pose) -> Pose
```

**Explanation:** Computes `reference_T_object.homogeneous_matrix @ self.grasp_pose` to project this object-relative grasp to where it will sit once the object is placed at `reference_T_object`. Used cross-package by transport/placement planners.

**Contract (Docstring):** Transform this grasp candidate to where it would be, once the object is placed.

**Parameters:**
- `reference_T_object`: `Pose` — The pose the object is going to have.

**Returns:** `Pose` — `reference_T_grasp`, the grasp in the same frame that pose is in.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:609 (GarmiCleanUpDemonstration._lay_the_milk_into_the_drawer)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:167 (PlaceAction.on_start)`
- Test references: `test/coraplex_test/test_placing.py:120 (test_a_place_runs_the_grasp_backwards)`
