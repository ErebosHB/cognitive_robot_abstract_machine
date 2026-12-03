[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.robot_part_mixins`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py) (865 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 15 classes, 0 top-level functions, 51 total functions/methods (50 active, 1 test-only, 0 unreferenced)

## Overview

Defines composable semantic robot-part mixins (`HasFingers`, `HasTwoFingers`, `Fingertips`, `HasOneArm`, `HasLeftRightArm`, `HasInputSource`, etc.) that equip end effectors, torsos, and robots with typed access to thumbs/fingers, closing geometry, arm handedness resolution, and live ROS/simulator input sources.

> **Module docstring:** Mixins that give a robot part the parts it has: fingers, sensors, end effectors and
arms.

## Contents

- **Classes:** [`RobotPartMixin`](#class-robotpartmixin) (1 methods), [`HasFingers`](#class-hasfingers) (2 methods), [`Fingertips`](#class-fingertips) (10 methods), [`HasTwoFingers`](#class-hastwofingers) (14 methods), [`HasSensors`](#class-hassensors) (1 methods), [`HasEndEffector`](#class-hasendeffector) (1 methods), [`HasArms`](#class-hasarms) (1 methods), [`HasOneArm`](#class-hasonearm) (2 methods), [`HasLeftRightArm`](#class-hasleftrightarm) (5 methods), [`HasMobileBase`](#class-hasmobilebase) (1 methods), [`HasMountingTable`](#class-hasmountingtable) (1 methods), [`HasTorso`](#class-hastorso) (1 methods), [`HasNeck`](#class-hasneck) (1 methods), [`HasLidar`](#class-haslidar) (2 methods), [`HasInputSource`](#class-hasinputsource) (8 methods)

## Classes

### Class `RobotPartMixin`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L89-L104`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L89-L104) | **Bases:** `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 16 prod, 0 test

Base mixin class for robot parts.

Every mixin states its own assumption in `validate` and then hands the check
on to the next mixin of the part, so that a part combining several of them has all
of their assumptions checked rather than only the first one's.

#### `RobotPartMixin.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L98-L104`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L98-L104) (7 LOC)

```python
def validate(self)
```

**Explanation:** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.robot_part_mixins.HasFingers.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasTwoFingers.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasSensors.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasEndEffector.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasArms.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasOneArm.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasLeftRightArm.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasMobileBase.validate` (+5 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:136 (HasFingers.validate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:506 (HasSensors.validate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:529 (HasEndEffector.validate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:553 (HasArms.validate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:675 (HasMobileBase.validate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:712 (HasTorso.validate)` (+3 more)

### Class `HasFingers`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L108-L146`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L108-L146) | **Bases:** `Generic[TGenericThumb, Unpack[TGenericFingers]]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 16 prod, 3 test

Mixin class for robots or robot parts that have fingers as their direct children.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fingers` | `list[TGenericThumb \| Unpack[TGenericFingers]]` | `field(default_factory=list, kw_only=True)` | The list of fingers attached to the robot. |

#### `HasFingers.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L125-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L125-L136) (12 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `len`, `TooFewFingersError`
- Raises: `TooFewFingersError` (If fewer fingers are attached than this mixin allows.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Overridden by: `semantic_digital_twin.robots.robot_part_mixins.HasTwoFingers.validate`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:327 (HasTwoFingers.validate)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

#### `HasFingers.thumb`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L139-L146`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L139-L146) (8 LOC)

```python
@property
def thumb(self) -> TGenericThumb
```

**Explanation:** Resolves the concrete thumb type bound to the `HasFingers` generic parameter via `get_generic_type_parameters`, filters `self.fingers` for the unique instance of that type, and returns it.

**Returns:** `TGenericThumb`

**Implementation Details:**
- Key calls: `isinstance`, `get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 4, tests: 15)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:132 (bodies_in_gripper)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:137 (bodies_in_gripper)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:148 (bodies_in_gripper)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:295 (PR2Gripper.drive_of_each_joint)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:365 (HasTwoFingers.fingertips)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:90 (Robotiq85Gripper.knuckle_joint)`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:63 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:92 (test_gripper_is_given_the_width_between_its_facing_points)`, `test/segmind_test/test_detectors/test_grasps.py:191 (test_a_body_only_one_side_of_a_hand_touches_is_not_grasped)`, `test/segmind_test/test_detectors/test_grasps.py:206 (test_a_body_only_one_side_of_a_hand_touches_is_not_grasped)`, `test/segmind_test/test_detectors/test_grasps.py:225 (test_a_grasp_is_read_from_the_contacts_found_with_the_hand)` (+10 more)

### Class `Fingertips`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L153-L301`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L153-L301) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

The pair of fingertips a two-finger gripper closes an object between.

Where a gripper grasps and how wide it stands are read off these two bodies rather
than off the gripper's tool frame, which need not sit where the fingers meet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `thumb` | `Body` | *(required)* | The tip of the thumb. |
| `finger` | `Body` | *(required)* | The tip of the other finger. |
| `tool_frame` | `Body` | *(required)* | The frame the measurements are expressed in. |
| `closing_axis` | `Vector3` | *(required)* | The axis the fingers close along, in `tool_frame`. |

#### `Fingertips.both`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L182-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L182-L186) (5 LOC)

```python
@property
def both(self) -> tuple[Body, Body]
```

**Explanation:** The two tips, thumb first.

**Returns:** `tuple[Body, Body]` — Returns `(self.thumb, self.finger)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:204 (Fingertips.tool_P_grasp)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:233 (Fingertips.tool_V_finger_to_thumb)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:364 (test_the_fingertips_are_the_tips_of_the_two_fingers)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:373 (test_the_grasp_point_lies_midway_between_the_fingertips)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:452 (test_the_finger_to_thumb_axis_points_from_the_finger_to_the_thumb)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:604 (test_every_two_finger_gripper_drives_every_joint_up_to_its_fingertips)`

#### `Fingertips.tool_P_grasp`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L191-L205`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L191-L205) (15 LOC)

```python
@property
def tool_P_grasp(self) -> Point3
```

**Explanation:** Where the tips meet as the gripper stands, in `tool_frame`.

A gripper's tool frame need not sit there, and aiming the tool frame itself at
an object then closes the fingers beside it rather than on it. Each tip's own
collision bounding box centre stands in for where that finger is, since a tip's
link origin may sit at an edge of its mesh rather than at its centre.

Read it inside a
`semantic_digital_twin.world.World.reset_state_context` to read it for a
state the gripper is not standing in.

**Returns:** `Point3` — Returns `thumb.midpoint(finger)`.

**Implementation Details:**
- Key calls: `thumb.midpoint`, `self._bounding_box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:403 (HasTwoFingers._meeting_point_in_state)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:377 (test_the_grasp_point_lies_midway_between_the_fingertips)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:384 (test_the_grasp_point_is_read_in_the_frame_it_belongs_to)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:398 (test_every_two_finger_gripper_can_measure_where_its_fingers_meet)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:421 (test_the_tool_frame_goal_for_a_grasp_puts_the_grasp_point_on_it)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:488 (test_the_meeting_point_can_be_read_for_another_state_and_the_world_stands_back_up)` (+3 more)

#### `Fingertips.separation`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L210-L223`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L210-L223) (14 LOC)

```python
@property
def separation(self) -> float
```

**Explanation:** How far apart the tips' facing surfaces stand right now, in metres, measured
along `closing_axis` from `finger_P_facing_point` to
`thumb_P_facing_point`: the widest object the gripper could close on as it
stands.

Negative where the surfaces already overlap, as a fully closed gripper's may.

**Returns:** `float` — Returns `float((tool_P_thumb - tool_P_finger).dot(self.tool_V_finger_to_thumb))`.

**Implementation Details:**
- Key calls: `float`, `(tool_P_thumb - tool_P_finger).dot`, `self._world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:450 (HasTwoFingers.separation_at)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:410 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1957 (test_fingers_sent_to_a_width_stand_that_far_apart)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:264 (test_gripper_stands_its_fingertips_the_width_apart)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:471 (test_opening_the_gripper_moves_the_facing_points_apart)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:469 (test_opening_the_gripper_moves_the_facing_points_apart)` (+5 more)

#### `Fingertips.tool_V_finger_to_thumb`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L226-L237`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L226-L237) (12 LOC)

```python
@property
def tool_V_finger_to_thumb(self) -> Vector3
```

**Explanation:** Projects the bounding-box centers of both fingertips onto `self.closing_axis` and returns `self.closing_axis` (or its negation if the thumb coordinate is smaller than the finger coordinate) so the returned `Vector3` always points from finger tip toward thumb tip in `tool_frame`.

**Contract (Docstring):** `closing_axis`, pointing from the finger's tip towards the thumb's, in
`tool_frame`.

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `self._closing_axis_coordinate`, `self._bounding_box`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:208 (MoveGripper.create_finger_task)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:223 (Fingertips.separation)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:245 (Fingertips.thumb_P_facing_point)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:253 (Fingertips.finger_P_facing_point)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:450 (test_the_finger_to_thumb_axis_points_from_the_finger_to_the_thumb)`

#### `Fingertips.thumb_P_facing_point`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L240-L245`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L240-L245) (6 LOC)

```python
@property
def thumb_P_facing_point(self) -> Point3
```

**Explanation:** Returns the point on the thumb fingertip (`self.thumb`) extending furthest toward the opposing finger along `-self.tool_V_finger_to_thumb`, expressed in the thumb tip's own frame via `self._facing_point`.

**Contract (Docstring):** The point of the thumb's tip that reaches furthest towards the finger's along
`closing_axis`, in the thumb tip's own frame.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `self._facing_point`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:207 (MoveGripper.create_finger_task)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:221 (Fingertips.separation)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:400 (test_every_two_finger_gripper_can_measure_where_its_fingers_meet)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:461 (test_each_facing_point_is_read_in_its_own_tips_frame)`

#### `Fingertips.finger_P_facing_point`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L248-L253`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L248-L253) (6 LOC)

```python
@property
def finger_P_facing_point(self) -> Point3
```

**Explanation:** Returns the point on the non-thumb fingertip (`self.finger`) extending furthest toward the thumb along `self.tool_V_finger_to_thumb`, expressed in `self.finger`'s own frame via `self._facing_point`.

**Contract (Docstring):** The point of the finger's tip that reaches furthest towards the thumb's along
`closing_axis`, in the finger tip's own frame.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `self._facing_point`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:206 (MoveGripper.create_finger_task)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:221 (Fingertips.separation)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:462 (test_each_facing_point_is_read_in_its_own_tips_frame)`

#### `Fingertips._world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L258-L262`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L258-L262) (5 LOC)

```python
@property
def _world(self) -> World
```

**Explanation:** The world the tips belong to.

**Returns:** `World` — Returns `self.thumb._world`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 767, tests: 156)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:220 (Fingertips.separation)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:273 (Fingertips._facing_point)`
- Test references: `test/coraplex_test/conftest.py:99 (grasp_point_of)`, `test/coraplex_test/conftest.py:259 (tool_center_point_goal)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2102 (cup_in_reach)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2161 (cup_held_tilted)`, `test/coraplex_test/test_designator/test_physically_simulated_mobile_robot.py:34 (test_the_hsrb_raises_its_torso_and_drives_to_where_it_is_sent)` (+151 more)

#### `Fingertips._facing_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L264-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L264-L285) (22 LOC)

```python
def _facing_point(self, tip: Body, tool_V_towards_other_tip: Vector3) -> Point3
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tip`: `Body` — One of the two tips.
- `tool_V_towards_other_tip`: `Vector3` — The direction towards the other tip, in `tool_frame`.

**Returns:** `Point3` — The corner of the tip's collision bounding box, taken in the tip's own frame, that reaches furthest in that direction, in the tip's own frame.

**Implementation Details:**
- Key calls: `max`, `float`, `(tool_T_tip @ tip_P_corner).vector3.dot`, `Point3`, `product`, `self._world.compute_forward_kinematics`, `tip.collision.as_bounding_box_collection_in_frame(tip).bounding_box`, `tip.collision.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:245 (Fingertips.thumb_P_facing_point)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:253 (Fingertips.finger_P_facing_point)`

#### `Fingertips._bounding_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L287-L294`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L287-L294) (8 LOC)

```python
def _bounding_box(self, tip: Body) -> BoundingBox
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tip`: `Body` — One of the two tips.

**Returns:** `BoundingBox` — Its collision bounding box, in `tool_frame`.

**Implementation Details:**
- Key calls: `tip.collision.as_bounding_box_collection_in_frame(self.tool_frame).bounding_box`, `tip.collision.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:204 (Fingertips.tool_P_grasp)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:232 (Fingertips.tool_V_finger_to_thumb)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:372 (test_the_grasp_point_lies_midway_between_the_fingertips)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:449 (test_the_finger_to_thumb_axis_points_from_the_finger_to_the_thumb)`

#### `Fingertips._closing_axis_coordinate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L296-L301`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L296-L301) (6 LOC)

```python
def _closing_axis_coordinate(self, tool_P_point: Point3) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tool_P_point`: `Point3` — A point in `tool_frame`.

**Returns:** `float` — Where it lies along `closing_axis`.

**Implementation Details:**
- Key calls: `float`, `tool_P_point.vector3.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:232 (Fingertips.tool_V_finger_to_thumb)`

### Class `HasTwoFingers`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L305-L484`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L305-L484) | **Bases:** `Generic[TGenericLeftFinger, TGenericRightFinger]`, `HasFingers[TGenericLeftFinger, TGenericRightFinger]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 40 prod, 11 test

Mixin class for robots or robot parts that have exactly two fingers, one of which is
a thumb.

#### `HasTwoFingers.validate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L316-L327`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L316-L327) (12 LOC)

```python
def validate(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `len`, `UnexpectedFingerCountError`
- Raises: `TooFewFingersError` (If fewer fingers are attached than this mixin allows.); `UnexpectedFingerCountError` (If a different number of fingers is attached than this mixin allows.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasFingers.validate, semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasFingers.validate`, `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

#### `HasTwoFingers.fingers_are_modelled_like_the_real_ones`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L330-L335`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L330-L335) (6 LOC)

```python
@classproperty
def fingers_are_modelled_like_the_real_ones(cls) -> bool
```

**Explanation:** Classproperty returning `True` by default to indicate that the URDF/modelled finger geometry matches the physical gripper closely enough for width measurements to transfer to hardware.

**Contract (Docstring):** Whether the description's fingers match the real gripper's closely enough that a
width measured or reached on the model holds on the real gripper.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.stretch.StretchGripper.fingers_are_modelled_like_the_real_ones`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/plan_transformations.py:494 (CloseFingersToObjectWidth.is_applicable)`

#### `HasTwoFingers.squeeze`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L338-L345`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L338-L345) (8 LOC)

```python
@classproperty
def squeeze(cls) -> float
```

**Explanation:** Classproperty returning `0.005` m (5 mm) as the default extra closing travel past an object's width in physics simulation so position-controlled servos generate grasping contact force.

**Contract (Docstring):** How far past the width of what it grasps each finger is sent in a physical
simulation, in metres: a servo grips only with the position error it is left
with, so fingers sent no further than the object's surface touch it without
holding it.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 4, tests: 4)
- Overridden by: `semantic_digital_twin.robots.hsrb.HSRBGripper.squeeze`
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:622 (PhysicallySimulatedPlanExecutor._squeeze_of_the_grippers)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:1723 (test_the_squeeze_is_handed_on_to_the_fingers)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1739 (test_the_hsr_hand_is_sent_shut_in_a_physical_simulation)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1768 (test_the_real_hsr_hand_is_squeezed_as_its_executor_says)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1767 (test_the_real_hsr_hand_is_squeezed_as_its_executor_says)`

#### `HasTwoFingers.finger`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L348-L356`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L348-L356) (9 LOC)

```python
@property
def finger(self) -> TGenericLeftFinger | TGenericRightFinger
```

**Explanation:** Resolves the thumb's concrete class via `get_generic_type_parameters(self, HasFingers)[0]` and returns the unique entry in `self.fingers` that is not an instance of that thumb class.

**Returns:** `TGenericLeftFinger | TGenericRightFinger`

**Implementation Details:**
- Key calls: `isinstance`, `get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 3, tests: 9)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:133 (bodies_in_gripper)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:138 (bodies_in_gripper)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:147 (bodies_in_gripper)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:366 (HasTwoFingers.fingertips)`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:63 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:91 (test_gripper_is_given_the_width_between_its_facing_points)`, `test/segmind_test/test_detectors/test_grasps.py:192 (test_a_body_only_one_side_of_a_hand_touches_is_not_grasped)`, `test/segmind_test/test_detectors/test_grasps.py:226 (test_a_grasp_is_read_from_the_contacts_found_with_the_hand)`, `test/segmind_test/test_detectors/test_grasps.py:250 (test_a_hand_touching_a_body_is_recorded_as_touching_it)` (+4 more)

#### `HasTwoFingers.fingertips`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L359-L369`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L359-L369) (11 LOC)

```python
@property
def fingertips(self) -> Fingertips
```

**Explanation:** Constructs and returns a `Fingertips` descriptor pairing `self.thumb.tip` and `self.finger.tip` with `self.tool_frame` and `self.closing_axis` for grasp-point and opening-width calculations.

**Contract (Docstring):** The pair of tips this gripper closes an object between, which is what answers
where it grasps and how wide it stands.

**Returns:** `Fingertips`

**Implementation Details:**
- Key calls: `Fingertips`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 26)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:202 (MoveGripper.create_finger_task)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:382 (HasTwoFingers.travel_when_closing)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:421 (HasTwoFingers.tool_P_grasp_when_closed)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:450 (HasTwoFingers.separation_at)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:410 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1957 (test_fingers_sent_to_a_width_stand_that_far_apart)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:264 (test_gripper_stands_its_fingertips_the_width_apart)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:364 (test_the_fingertips_are_the_tips_of_the_two_fingers)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:373 (test_the_grasp_point_lies_midway_between_the_fingertips)` (+21 more)

#### `HasTwoFingers.travel_when_closing`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L372-L389`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L372-L389) (18 LOC)

```python
@cached_property
def travel_when_closing(self) -> float
```

**Explanation:** Cached property that temporarily transitions the gripper through `GripperState.OPEN` and `GripperState.CLOSE` inside `world.reset_state_context()`, computes the displacement between their fingertip meeting points, and projects it onto `self.approach_axis` to measure linkage forward travel in meters.

**Contract (Docstring):** How much further along `EndEffector.approach_axis` the fingers meet when
closed than when open, in metres. Zero for fingers that only slide.

A constant of the gripper's description, read once and kept. The gripper is put
through its own open and closed states to read it, inside a
`semantic_digital_twin.world.World.reset_state_context` that stands the
world back up afterwards.

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `travelled.dot`, `self._world.reset_state_context`, `self._meeting_point_in_state`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:207 (PieceGrip.grasp_height)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:509 (test_swinging_fingers_carry_the_point_they_meet_at_further_out)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:528 (test_the_travel_is_read_between_the_grippers_own_open_and_closed_states)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:542 (test_reading_the_travel_stands_the_world_back_up)`, `test/semantic_digital_twin_test/test_robots/test_tiago_mujoco.py:143 (test_the_fingers_meet_at_the_same_point_however_wide_the_hand_stands)`

#### `HasTwoFingers._meeting_point_in_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L391-L403`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L391-L403) (13 LOC)

```python
def _meeting_point_in_state(self, fingertips: Fingertips, state_type: JointStateType) -> Point3
```

**Explanation:** > **Warning:** This leaves the gripper standing in that state. Call it inside a
    `semantic_digital_twin.world.World.reset_state_context`.

**Parameters:**
- `fingertips`: `Fingertips` — The tips to read.
- `state_type`: `JointStateType` — The state to stand the gripper in.

**Returns:** `Point3` — Where the tips meet with the gripper standing in that state.

**Implementation Details:**
- Key calls: `self.get_joint_state_by_type(state_type).apply_to`, `self.get_joint_state_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:385 (HasTwoFingers.travel_when_closing)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:421 (HasTwoFingers.tool_P_grasp_when_closed)`

#### `HasTwoFingers.tool_P_grasp_when_closed`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L406-L421`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L406-L421) (16 LOC)

```python
@cached_property
def tool_P_grasp_when_closed(self) -> Point3
```

**Explanation:** Cached property that computes the fingertip meeting point in `tool_frame` with the gripper placed in `GripperState.CLOSE` inside `world.reset_state_context()`. Ensures pick and place goals target the same holding point even for linkage grippers that translate while closing.

**Contract (Docstring):** Where the fingers meet once closed, in `tool_frame`.

Jaws on a linkage carry the meeting point `travel_when_closing` further
out as they close, so where the fingers meet depends on how far the gripper
happens to stand open. A grasp planned while open and a release planned while
holding would then be aimed at two different points, and an object placed after
being picked up would land beside its target by that difference. This is the
point an object is held at, which is the one both have to be aimed at.

A constant of the gripper's description, read once and kept. The same point as
`Fingertips.tool_P_grasp` for fingers that only slide.

**Returns:** `Point3`

**Implementation Details:**
- Key calls: `self._world.reset_state_context`, `self._meeting_point_in_state`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 1, tests: 5)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:203 (PieceGrip.grasp_height)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:474 (HasTwoFingers.tool_frame_goal_for_grasp)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:484 (HasTwoFingers.held_body_T_grasp)`
- Test references: `test/coraplex_test/conftest.py:101 (grasp_point_of)`, `test/coraplex_test/test_approach_sequence.py:112 (_fingers_at)`, `test/coraplex_test/test_perception.py:472 (test_detection_corrects_a_grasp_planned_before_it)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:305 (test_the_held_grasp_sits_where_the_gripper_holds_the_object)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:346 (test_the_grasp_on_a_body_not_below_the_tool_frame_is_read_the_same)`

#### `HasTwoFingers.separation_when_open`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L424-L431`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L424-L431) (8 LOC)

```python
@cached_property
def separation_when_open(self) -> float
```

**Explanation:** Cached property returning `self.separation_in(GripperState.OPEN)`, giving the maximum inter-fingertip opening width in meters for the gripper.

**Contract (Docstring):** How far apart the fingertips' facing surfaces stand with the gripper open, in
metres: the widest object it can close on.

A constant of the gripper's description, read once and kept.

**Returns:** `float`

**Implementation Details:**
- Key calls: `self.separation_in`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/exceptions.py:61 (WidthBeyondGripperOpening.error_message)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:115 (MoveFingersToWidthAction.create_goal)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1971 (test_fingers_are_not_sent_wider_than_their_gripper_opens)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1987 (test_fingers_may_be_sent_as_wide_as_their_gripper_opens)`, `test/coraplex_test/test_plan/test_garmi_franka_grippers.py:94 (test_garmi_opens_its_gripper_through_the_franka_driver)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:60 (_half_open)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:560 (test_a_gripper_opens_as_wide_as_its_fingertips_stand_in_its_open_state)` (+1 more)

#### `HasTwoFingers.separation_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L433-L439`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L433-L439) (7 LOC)

```python
def separation_in(self, state_type: JointStateType) -> float
```

**Explanation:** Looks up the declared `JointState` for `state_type` via `self.get_joint_state_by_type(state_type)` and returns the fingertip separation at that state via `self.separation_at(...)`.

**Parameters:**
- `state_type`: `JointStateType` — The state to stand the gripper in.

**Returns:** `float` — How far apart the fingertips' facing surfaces stand with the gripper in the joint state of that type, see `separation_at`.

**Implementation Details:**
- Key calls: `self.separation_at`, `self.get_joint_state_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 5)
- Cross-package callers: `coraplex/src/coraplex/garmi_franka_grippers.py:128 (DriveGarmiGripperStatesWithTheirFrankaDriver.apply)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:431 (HasTwoFingers.separation_when_open)`
- Test references: `test/coraplex_test/test_container_actions.py:88 (test_gripper_backs_off_the_handle_after_letting_go)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:411 (test_move_gripper_multi)`, `test/coraplex_test/test_plan/test_garmi_franka_grippers.py:118 (test_garmi_shuts_its_gripper_with_a_grasp_of_the_franka_driver_while_doing_more)`, `test/coraplex_test/test_plan/test_plan_transformations.py:1630 (shutting_goals_of)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:573 (test_a_gripper_stands_as_wide_in_a_state_as_its_fingertips_do_there)`

#### `HasTwoFingers.separation_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L441-L450`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L441-L450) (10 LOC)

```python
def separation_at(self, joint_state: JointState) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `joint_state`: `JointState` — The joint state to stand the gripper in.

**Returns:** `float` — How far apart the fingertips' facing surfaces stand with the gripper in that joint state, in metres, see `Fingertips.separation`. The world stands as it did afterwards.

**Implementation Details:**
- Key calls: `self._world.reset_state_context`, `joint_state.apply_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:439 (HasTwoFingers.separation_in)`

#### `HasTwoFingers.finger_connections`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L453-L462`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L453-L462) (10 LOC)

```python
@property
def finger_connections(self) -> list[ActiveConnection1DOF]
```

**Explanation:** Collects and returns a deduplicated list of all `ActiveConnection1DOF` instances referenced across `self.joint_states`, preserving first-seen order.

**Contract (Docstring):** The connections the gripper's own states drive its fingers by, each once.

**Returns:** `list[ActiveConnection1DOF]`

**Implementation Details:**
- Key calls: `connections.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:195 (MoveGripper.finger_connections)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1479 (test_set_gripper_drives_the_gripper_it_names)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1480 (test_set_gripper_drives_the_gripper_it_names)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:218 (test_gripper_speed_cap_limits_the_finger_joints)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:586 (test_the_finger_connections_are_those_the_grippers_states_drive)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:587 (test_the_finger_connections_are_those_the_grippers_states_drive)` (+1 more)

#### `HasTwoFingers.tool_frame_goal_for_grasp`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L466-L474`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L466-L474) (9 LOC)

```python
def tool_frame_goal_for_grasp(self, grasp_pose: Pose) -> Pose
```

**Explanation:** Computes the `tool_frame` target `Pose` (in `grasp_pose`'s reference frame) that aligns `self.tool_P_grasp_when_closed` with `grasp_pose` by delegating to `self.tool_frame_goal_for_point`.

**Contract (Docstring):** Express a grasp frame as the goal that puts `tool_P_grasp_when_closed` on
it.

**Parameters:**
- `grasp_pose`: `Pose` — The grasp frame to meet.

**Returns:** `Pose` — The pose the tool frame has to reach, in `grasp_pose`'s frame.

**Implementation Details:**
- Key calls: `self.tool_frame_goal_for_point`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 7)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:608 (GarmiCleanUpDemonstration._lay_the_milk_into_the_drawer)`, `coraplex/src/coraplex/robot_plans/actions/core/misc.py:183 (MoveToReach.create_steps)`, `coraplex/src/coraplex/robot_plans/mixins.py:437 (HasGraspApproach.grasp_pose_sequence)`, `coraplex/src/coraplex/robot_plans/mixins.py:464 (HasGraspApproach.pre_grasp_pose)`
- Test references: `test/coraplex_test/test_approach_sequence.py:243 (test_grasp_pose_is_the_middle_of_the_sequence)`, `test/coraplex_test/test_approach_sequence.py:388 (test_a_grasp_is_aimed_at_the_point_the_fingers_meet_at)`, `test/coraplex_test/test_container_actions.py:114 (test_back_off_pose_clears_the_grasp_by_the_release_clearance)`, `test/coraplex_test/test_container_actions.py:149 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`, `test/coraplex_test/test_tracy_montessori_demo.py:76 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)` (+2 more)

#### `HasTwoFingers.held_body_T_grasp`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L477-L484`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L477-L484) (8 LOC)

```python
@property
def held_body_T_grasp(self) -> Pose
```

**Explanation:** The grasp this gripper has on the body it holds, read at the point it holds an
object, which is the point `tool_frame_goal_for_grasp` aims at.

**Returns:** `Pose` — The grasp frame, in the held body's frame.

**Implementation Details:**
- Key calls: `self.held_body_T_grasp_at`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/coraplex_test/test_placing.py:118 (test_a_place_runs_the_grasp_backwards)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:273 (test_the_grasp_of_an_empty_gripper_cannot_be_read)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:283 (test_the_held_grasp_is_turned_the_way_the_gripper_faces)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:304 (test_the_held_grasp_sits_where_the_gripper_holds_the_object)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:309 (test_the_held_grasp_sits_where_the_gripper_holds_the_object)` (+1 more)

### Class `HasSensors`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L488-L506`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L488-L506) | **Bases:** `Generic[Unpack[TGenericSensors]]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 3 test

Mixin class for robots or robot parts that have sensors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sensors` | `list[Unpack[TGenericSensors]]` | `field(default_factory=list, kw_only=True)` | The list of sensors associated with the robot part. |

#### `HasSensors.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L500-L506`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L500-L506) (7 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `MissingSensorsError`
- Raises: `MissingSensorsError` (If no sensor is attached.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1479 (AbstractRobot.validate)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

### Class `HasEndEffector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L510-L529`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L510-L529) | **Bases:** `Generic[TGenericEndEffector]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 3 test

Mixin class for robots or robot parts that have an end effector as their direct
child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `TGenericEndEffector` | `field(default=None, kw_only=True)` | The end effector attached to the robot part. |

#### `HasEndEffector.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L523-L529`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L523-L529) (7 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `MissingEndEffectorError`
- Raises: `MissingEndEffectorError` (If no end effector is attached.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1479 (AbstractRobot.validate)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

### Class `HasArms`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L533-L553`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L533-L553) | **Bases:** `Generic[Unpack[TGenericArms]]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 4 test

Mixin class for robots or robot parts that have arms as their direct children.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `arms` | `list[Unpack[TGenericArms]]` | `field(default_factory=list, kw_only=True)` | The list of arms attached to the robot part. |

#### `HasArms.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L543-L553`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L543-L553) (11 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `len`, `TooFewArmsError`
- Raises: `TooFewArmsError` (If fewer arms are attached than this mixin allows.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Overridden by: `semantic_digital_twin.robots.robot_part_mixins.HasOneArm.validate`, `semantic_digital_twin.robots.robot_part_mixins.HasLeftRightArm.validate`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:573 (HasOneArm.validate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:599 (HasLeftRightArm.validate)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

### Class `HasOneArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L557-L578`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L557-L578) | **Bases:** `HasArms[TGenericArm]`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 3 test

Mixin class for robots or robot parts that have exactly one arm.

#### `HasOneArm.validate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L562-L573`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L562-L573) (12 LOC)

```python
def validate(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `len`, `UnexpectedArmCountError`
- Raises: `TooFewArmsError` (If fewer arms are attached than this mixin allows.); `UnexpectedArmCountError` (If a different number of arms is attached than this mixin allows.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasArms.validate, semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasArms.validate`, `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

#### `HasOneArm.arm`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L576-L578`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L576-L578) (3 LOC)

```python
@property
def arm(self) -> TGenericArm
```

**Explanation:** Property that unpacks and returns the single arm element from `self.arms`.

**Returns:** `TGenericArm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (53 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 55, tests: 23)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_failure_handling_demo/demo.py:246 (CheckGraspBeforeAttaching.nodes_to_insert)`, `coraplex/src/coraplex/exceptions.py:208 (MissingToolFrame.error_message)`, `coraplex/src/coraplex/locations/locations.py:131 (ReachabilityLocation.costmap)`, `coraplex/src/coraplex/locations/locations.py:147 (ReachabilityLocation.candidates)`, `coraplex/src/coraplex/plans/failures.py:276 (BodyUnfetchable.error_message)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:169 (ToolMotionAction.create_temporary_collision_rules)` (+49 more)
- Test references: `test/coraplex_test/test_bowl_and_cup.py:333 (test_bowl_and_cup_picked_up_as_statements_are_moved_onto_the_kitchen_island)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2135 (test_a_pick_up_from_above_comes_down_onto_the_objects_origin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2476 (CupForEachArm.places)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2547 (test_a_gripper_closes_at_its_grasp_although_the_other_arm_is_moving)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2628 (test_a_gripper_may_touch_its_surroundings_while_its_grasp_is_reattached)` (+18 more)

### Class `HasLeftRightArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L582-L653`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L582-L653) | **Bases:** `HasArms[TGenericLeftArm, TGenericRightArm]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 24 prod, 2 test

Mixin class for robots or robot parts that have two arms and can specify which is
the left and which is the right arm.

#### `HasLeftRightArm.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L593-L599`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L593-L599) (7 LOC)

```python
def validate(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `self._validate_arm_count`
- Raises: `TooFewArmsError` (If fewer arms are attached than this mixin allows.); `UnexpectedArmCountError` (If a different number of arms is attached than this mixin allows.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasArms.validate`, `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1479 (AbstractRobot.validate)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

#### `HasLeftRightArm._validate_arm_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L601-L611`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L601-L611) (11 LOC)

```python
def _validate_arm_count(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Key calls: `len`, `UnexpectedArmCountError`
- Raises: `UnexpectedArmCountError` (If a different number of arms is attached than this mixin allows.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:598 (HasLeftRightArm.validate)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:638 (HasLeftRightArm._assign_left_right_arms)`

#### `HasLeftRightArm.left_arm`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L614-L617`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L614-L617) (4 LOC)

```python
@cached_property
def left_arm(self) -> TGenericLeftArm
```

**Explanation:** Cached property that identifies and returns the robot's left arm by delegating to `self._assign_left_right_arms(LeftOf)` using spatial predicate reasoning.

**Returns:** `TGenericLeftArm`

**Implementation Details:**
- Key calls: `self._assign_left_right_arms`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 13, tests: 138)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:304 (MontessoriScene.sorting_arm)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:512 (DAiSy.all_end_effectors)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:811 (PR2.left_arm)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:570 (Tracy.all_end_effectors)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:575 (test_an_action_keeps_its_collision_allowances_in_force_while_it_runs)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:596 (test_an_action_takes_its_collision_allowances_out_once_it_ended)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:613 (test_a_reset_action_takes_its_collision_allowances_out)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:638 (test_an_aborted_run_takes_the_collision_allowances_of_a_running_action_out)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:660 (test_an_action_is_sent_with_its_collision_allowances)` (+133 more)

#### `HasLeftRightArm.right_arm`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L620-L623`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L620-L623) (4 LOC)

```python
@cached_property
def right_arm(self) -> TGenericRightArm
```

**Explanation:** Cached property that identifies and returns the robot's right arm by delegating to `self._assign_left_right_arms(RightOf)` using spatial predicate reasoning.

**Returns:** `TGenericRightArm`

**Implementation Details:**
- Key calls: `self._assign_left_right_arms`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 22, tests: 138)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:512 (DAiSy.all_end_effectors)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:815 (PR2.right_arm)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:570 (Tracy.all_end_effectors)`
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:736 (test_opening_lets_the_gripper_on_the_handle_touch)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:742 (test_opening_lets_the_gripper_on_the_handle_touch)`, `test/coraplex_test/test_bowl_and_cup.py:208 (pick_ups_from_above)`, `test/coraplex_test/test_bowl_and_cup.py:266 (transport_plan)`, `test/coraplex_test/test_locations.py:178 (test_a_ring_from_the_arm_reach_distance_stands_off_by_the_reach_fraction)` (+133 more)

#### `HasLeftRightArm._assign_left_right_arms`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L625-L653`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L625-L653) (29 LOC)

```python
def _assign_left_right_arms(self, relation: type[LeftOf | RightOf]) -> TGenericLeftArm | TGenericRightArm
```

**Explanation:** Validates that the robot has exactly two arms via `_validate_arm_count()`, compares the global positions of each arm's first non-root body (`bodies[1]`) from the point of view of `self.root.global_transform` using `relation` (`LeftOf` or `RightOf`), and returns the matching arm.

**Contract (Docstring):** Assigns the left and right arms based on their position relative to the robot's
root body.

**Parameters:**
- `relation`: `type[LeftOf | RightOf]` — The relation to use for determining left or right (LeftOf or RightOf).

**Returns:** `TGenericLeftArm | TGenericRightArm` — The arm that is on the left or right side of the robot.

**Implementation Details:**
- Key calls: `relation(point=world_P_first_body, other=world_P_second_body, point_of_view=pov)`, `relation`, `self._validate_arm_count`
- Raises: `UnexpectedArmCountError` (If a different number of arms is attached than this mixin allows.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:617 (HasLeftRightArm.left_arm)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:623 (HasLeftRightArm.right_arm)`

### Class `HasMobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L657-L675`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L657-L675) | **Bases:** `Generic[TGenericMobileBase]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 38 prod, 13 test

Mixin class for robots that have a mobile base.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mobile_base` | `TGenericMobileBase` | `field(default=None, kw_only=True)` | The mobile base attached to the robot part. |

#### `HasMobileBase.validate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L669-L675`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L669-L675) (7 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `MissingMobileBaseError`
- Raises: `MissingMobileBaseError` (If no mobile base is attached.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

### Class `HasMountingTable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L679-L692`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L679-L692) | **Bases:** `Generic[TGenericMountingTable]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Mixin class for stationary robots bolted onto a table.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `table` | `TGenericMountingTable` | `field(default=None, kw_only=True)` | The table the robot is mounted on. |

#### `HasMountingTable.validate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L691-L692`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L691-L692) (2 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`

### Class `HasTorso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L696-L712`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L696-L712) | **Bases:** `Generic[TGenericTorso]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 21 prod, 4 test

Mixin class for robots or robot parts that have a torso as their direct child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `torso` | `TGenericTorso` | `field(default=None, kw_only=True)` | The torso attached to the robot part. |

#### `HasTorso.validate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L706-L712`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L706-L712) (7 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `MissingTorsoError`
- Raises: `MissingTorsoError` (If no torso is attached.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

### Class `HasNeck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L716-L732`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L716-L732) | **Bases:** `Generic[TGenericNeck]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 19 prod, 4 test

Mixin class for robots or robot parts that have a neck as their direct child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `neck` | `TGenericNeck` | `field(default=None, kw_only=True)` | The neck attached to the robot part. |

#### `HasNeck.validate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L726-L732`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L726-L732) (7 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `MissingNeckError`
- Raises: `MissingNeckError` (If no neck is attached.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

### Class `HasLidar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L736-L758`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L736-L758) | **Bases:** `Generic[TGenericLidar]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 4 test

Mixin class for robots or robot parts that have a lidar as their direct child.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lidar` | `TGenericLidar` | `field(default=None, kw_only=True)` | The lidar attached to the robot part. |

#### `HasLidar.validate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L746-L752`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L746-L752) (7 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `MissingLidarError`
- Raises: `MissingLidarError` (If no lidar is attached.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Test references: `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:175 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+5 more)

#### `HasLidar.get_lidar_reading`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L754-L758`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L754-L758) (5 LOC)

```python
def get_lidar_reading(self) -> LidarReading
```

**Explanation:** Implementation defined in source.

**Returns:** `LidarReading` — The most recent sweep of the attached lidar.

**Implementation Details:**
- Key calls: `self.lidar.get_lidar_reading`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 16)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:136 (Lidar.get_lidar_reading)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:110 (test_the_mobile_base_reports_one_measurement_per_beam)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:119 (test_the_beams_are_expressed_in_the_lidars_own_frame)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:132 (test_a_lidar_in_a_furnished_world_measures_the_surfaces_around_it)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:195 (test_subscribed_source_reports_the_reading_of_its_latest_scan)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:208 (test_a_subscribed_source_reports_a_scan_without_changing_the_lidar)` (+11 more)

### Class `HasInputSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L765-L865`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L765-L865) | **Bases:** `Generic[TGenericInputSource]`, `SubClassSafeGeneric`, `RobotPartMixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 11 prod, 5 test

Mixin class for robot parts that can be read either from the world they stand in or
from the robot they stand for.

The kind of source a part can be read from is bound as the generic parameter, so a
part cannot be handed a source meant for another kind of part.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `TGenericInputSource \| None` | `field(default=None, kw_only=True)` | Where this part is read from.  > **Note:** A family of parts re-declares this field under the same type variable, to     give it the default its own kind of source has. |

#### `HasInputSource.topic_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L785-L790`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L785-L790) (6 LOC)

```python
@classproperty
def topic_name(cls) -> str | None
```

**Explanation:** The topic the real robot publishes this part's state on, if its description
names one.

**Returns:** `str | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 3)
- Overridden by: `semantic_digital_twin.robots.hsrb.HSRBMobileBase.topic_name`, `semantic_digital_twin.robots.pr2.PR2MobileBase.topic_name`, `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.topic_name`, `semantic_digital_twin.robots.stretch.StretchMobileBase.topic_name`, `semantic_digital_twin.robots.tiago.TiagoMobileBase.topic_name`, `semantic_digital_twin.robots.tracy.TracyLeftGripperLeftFinger.topic_name`, `semantic_digital_twin.robots.tracy.TracyLeftGripperRightFinger.topic_name`, `semantic_digital_twin.robots.tracy.TracyRightGripperLeftFinger.topic_name` (+3 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sensors/lidar.py:151 (Lidar.real_source)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:844 (HasInputSource.use_real_source)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1067 (MobileBase.real_source)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:122 (PartReadFromADeclaredTopic.real_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:209 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:236 (test_a_base_lidar_whose_scanner_topic_is_unknown_declares_none)`

#### `HasInputSource.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L792-L798`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L792-L798) (7 LOC)

```python
def validate(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`):** Checks the assumptions this mixin makes about the robot part.

Ends the chain of checks a part's mixins hand along, so a mixin that makes no
assumption of its own needs no implementation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().validate`, `super`, `MissingInputSourceError`
- Raises: `MissingInputSourceError` (If nothing says where this part is read from.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 11)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.RobotPartMixin.validate`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1479 (AbstractRobot.validate)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:167 (test_a_part_that_was_not_told_where_it_is_read_from_says_so)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:135 (test_every_independent_mixin_is_checked)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:141 (test_a_part_satisfying_every_independent_mixin_passes)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:155 (test_a_narrowing_mixin_hands_the_check_on_to_the_mixins_after_it)`, `test/semantic_digital_twin_test/test_robots/test_robot_part_mixin_validation.py:173 (test_a_part_satisfying_a_narrowing_mixin_satisfies_the_mixin_it_narrows)` (+6 more)

#### `HasInputSource.source_family`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L801-L814`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L801-L814) (14 LOC)

```python
@classmethod
def source_family(cls) -> type[TGenericInputSource]
```

**Explanation:** > **Note:** Read off `source`, which `SubClassSafeGeneric` narrows to
    the type the part binds, so the binding stays the only place it is stated.

**Returns:** `type[TGenericInputSource]` — The kind of source this part can be read from.

**Implementation Details:**
- Key calls: `get_args`, `get_origin`, `get_existing_field_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:861 (HasInputSource.use_source)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:857 (HasInputSource.use_source)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:138 (test_a_part_is_read_from_the_kind_of_source_it_binds)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:145 (test_a_chain_is_read_from_the_positions_of_its_joints)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:149 (test_a_mobile_base_is_read_from_its_pose)`

#### `HasInputSource.simulated_source`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L818-L821`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L818-L821) (4 LOC)

```python
@classmethod
@abstractmethod
def simulated_source(cls) -> TGenericInputSource
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `TGenericInputSource` — The source reading this part from the world it stands in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.sensors.lidar.Lidar.simulated_source`, `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.simulated_source`, `semantic_digital_twin.robots.robot_parts.MobileBase.simulated_source`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:835 (HasInputSource.use_simulated_source)`

#### `HasInputSource.real_source`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L824-L829`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L824-L829) (6 LOC)

```python
@abstractmethod
def real_source(self, node: Node) -> TGenericInputSource
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `node`: `Node` — The ros node the messages are received on.

**Returns:** `TGenericInputSource` — The source reading this part from the robot itself, on the topic this part declares.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.sensors.lidar.Lidar.real_source`, `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.real_source`, `semantic_digital_twin.robots.robot_parts.MobileBase.real_source`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:846 (HasInputSource.use_real_source)`

#### `HasInputSource.use_simulated_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L831-L835`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L831-L835) (5 LOC)

```python
def use_simulated_source(self) -> None
```

**Explanation:** Read this part from the world it stands in.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.use_source`, `self.simulated_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1654 (AbstractRobot.use_simulated_sources)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:179 (test_a_switched_part_reads_the_world_it_stands_in_again)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:189 (test_a_switched_part_releases_the_source_it_was_read_from)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:234 (test_switching_a_lidar_away_from_its_scanner_destroys_the_subscription)`

#### `HasInputSource.use_real_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L837-L846`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L837-L846) (10 LOC)

```python
def use_real_source(self, node: Node) -> None
```

**Explanation:** Checks that `self.topic_name` is declared (raising `UndeclaredTopicError` otherwise) and binds the part's live hardware input source via `self.use_source(self.real_source(node))`.

**Contract (Docstring):** Read this part from the robot itself, on the topic it declares.

**Parameters:**
- `node`: `Node` — The ros node the messages are received on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.use_source`, `self.real_source`, `UndeclaredTopicError`
- Raises: `UndeclaredTopicError` (If this part declares no topic.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:225 (ClosedLoopRobotInterfaceConfig.sync_robot_part)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:177 (test_a_switched_part_reads_the_world_it_stands_in_again)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:207 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:216 (test_a_part_declaring_no_topic_cannot_be_read_from_its_robot)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:171 (test_a_lidar_switched_onto_its_robot_listens_on_the_given_topic)`

#### `HasInputSource.use_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:L848-L865`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py#L848-L865) (18 LOC)

```python
def use_source(self, source: TGenericInputSource) -> None
```

**Explanation:** Read this part from the given source from now on, releasing the one it was read
from before.

**Parameters:**
- `source`: `TGenericInputSource` — Where this part is read from.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.source`
- Key calls: `self.source.close`, `isinstance`, `self.source_family`, `UnexpectedInputSourceError`
- Raises: `UnexpectedInputSourceError` (If the source is not one this part can be read from.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:835 (HasInputSource.use_simulated_source)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:846 (HasInputSource.use_real_source)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:156 (test_a_part_is_not_read_from_a_source_of_another_kind)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:187 (test_a_switched_part_releases_the_source_it_was_read_from)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:197 (test_a_part_handed_its_own_source_again_keeps_it_open)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:199 (test_a_part_handed_its_own_source_again_keeps_it_open)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:290 (test_a_part_read_from_the_robot_becomes_an_input_to_apply)` (+5 more)
