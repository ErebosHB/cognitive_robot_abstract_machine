[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.specifications.robots`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py) (288 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RobotSpecification` with `specify_real_robot` and `spawn` to parse robot descriptions in isolated worlds, annotate them, and merge them into a target `World` either behind an odometry/drive chain (for mobile bases) or at a localization connection.

> **Module docstring:** Specifications of robots placed into a world.

## Contents

- **Classes:** [`RobotSpecification`](#class-robotspecification) (10 methods)

## Classes

### Class `RobotSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L37-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L37-L288) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

World-independent description of a robot placed into a world.

`spawn` merges a robot with a mobile base as ``world.root -> localization ->
odometry -> drive -> robot` and any other robot as `world.root -> localization ->
robot``.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation_type` | `type[AbstractRobot]` | *(required)* | The robot to create. |
| `description_parser` | `WorldModelParser \| None` | `None` | The parser reading the robot's description, whose settings, such as the prefix of the names it reads, the robot keeps.  If None, the robot is read from its own description with `semantic_digital_twin.robots.robot_parts.AbstractRobot.from_description`. |
| `localization_pose` | `HomogeneousTransformationMatrix \| None` | `None` | The pose, in the `world.root` frame, of the body the localization attaches: the odometry body of a robot with a mobile base, and the root of the robot's description otherwise.  If None, identity is used. |
| `odometry_T_robot_start` | `HomogeneousTransformationMatrix \| None` | `None` | The start pose of a robot with a mobile base in the frame of its odometry body.  If None, identity is used. |
| `localization_connection_type` | `type[FixedConnection \| Connection6DoF]` | `FixedConnection` | The connection attaching the localized body to the `world.root`. |

#### `RobotSpecification.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L83-L104`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L83-L104) (22 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `VisualCollisionBackupDisabledError`, `issubclass`, `StartPoseWithoutMobileBaseError`
- Raises: `StartPoseWithoutMobileBaseError` (If a start pose is given for a robot without a mobile base.); `VisualCollisionBackupDisabledError` (If the robot needs its visual geometry as collision backup and the `description_parser` does not use it.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_hsr.py:43 (HSRTester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:83 (PR2Tester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_stretch.py:50 (StretchTester.__post_init__)`

#### `RobotSpecification.specify_real_robot`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L107-L143`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L107-L143) (37 LOC)

```python
@classmethod
def specify_real_robot(cls, semantic_annotation_type: type[AbstractRobot], urdf: str | None=None) -> Self
```

**Explanation:** Cross-package classmethod factory (used across `giskardpy` ROS 2 launch scripts and `experiments`) that builds a `RobotSpecification` for `semantic_annotation_type` using either an explicit `urdf` string or `semantic_annotation_type.get_ros_file_path()` (raising `RobotDescriptionMissingError` if both are absent). Configures an unprefixed `URDFParser` so TF/joint names match hardware and selects `Connection6DoF` for `HasMobileBase` robots or `FixedConnection` otherwise.

**Parameters:**
- `semantic_annotation_type`: `type[AbstractRobot]` — The robot to create.
- `urdf`: `str | None` = `None` — The description the real robot publishes. If None, the robot is read from the description file its class declares.

**Returns:** `Self` — The robot with exactly the names of its description, which its tf frames and joint states carry, localized by a movable connection if it has a mobile base and by a fixed one otherwise.

**Implementation Details:**
- Key calls: `cls`, `issubclass`, `URDFParser.from_file`, `URDFParser`, `RobotDescriptionMissingError`, `semantic_annotation_type.get_ros_file_path`
- Raises: `RobotDescriptionMissingError` (If no `urdf` is given and the robot class declares no description file.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (15 sites) (cross-pkg: 15, intra-pkg: 0, dynamic: 0, tests: 15)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:208 (BenchmarkRobot.setup_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:28 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_velocity.py:26 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:21 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:26 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/pr2/pr2_standalone.py:21 (create_giskard)` (+9 more)
- Test references: `test/giskardpy_test/conftest.py:395 (pr2_world_specification)`, `test/giskardpy_test/conftest.py:403 (hsr_world_specification)`, `test/giskardpy_test/conftest.py:411 (stretch_world_specification)`, `test/giskardpy_test/conftest.py:419 (tracy_world_specification)`, `test/giskardpy_test/conftest.py:427 (daisy_world_specification)` (+10 more)

#### `RobotSpecification.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L145-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L145-L164) (20 LOC)

```python
def spawn(self, world: World) -> AbstractRobot
```

**Explanation:** Instantiates and annotates the robot in its own isolated temporary world via `_create_described_robot()` (avoiding joint-name collisions with existing robots), merges it into `world` via `_merge_behind_its_odometry` (for `HasMobileBase`) or `_merge_at_its_localization`, and returns the merged `AbstractRobot` retrieved from `world` by UUID.

**Contract (Docstring):** Read the robot and merge it into `world`.

The robot is annotated while it still owns the world it was read into, so that
the annotation's name-based lookups cannot be confused by an equally named joint
of a robot already present in `world`.

**Parameters:**
- `world`: `World` — The world the robot is merged into.

**Returns:** `AbstractRobot` — The semantic annotation of the merged robot.

**Implementation Details:**
- Key calls: `cast`, `world.get_semantic_annotation_by_id`, `isinstance`, `self._merge_behind_its_odometry`, `self._merge_at_its_localization`, `self._create_described_robot`
- Raises: `RobotDescriptionMissingError` (If no `description_parser` is given and the robot class declares no description file.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 3, tests: 39)
- Cross-package callers: `coraplex/src/coraplex/demonstrations.py:329 (RobotDemonstration.build_simulated_world)`
- Test references: `test/coraplex_test/conftest.py:369 (simulated_hsrb)`, `test/coraplex_test/test_plan/test_plan_execution.py:470 (tiago_world_with_a_stretch)`, `test/cramph_test/test_executor/test_pacer.py:313 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/giskardpy_test/test_executor/test_mujoco_live_control.py:51 (parked_tracy)`, `test/giskardpy_test/test_executor/test_pr2_mujoco_live_drive.py:54 (test_the_simulated_base_reaches_the_pose_giskard_commands_live)` (+34 more)

#### `RobotSpecification._create_described_robot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L166-L175`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L166-L175) (10 LOC)

```python
def _create_described_robot(self) -> AbstractRobot
```

**Explanation:** Implementation defined in source.

**Returns:** `AbstractRobot` — The robot, in a world holding nothing but it, read by the `description_parser` if given and from its own description otherwise.

**Implementation Details:**
- Key calls: `self.semantic_annotation_type.from_world`, `self.description_parser.create_world`, `self.semantic_annotation_type.from_description`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:158 (RobotSpecification.spawn)`

#### `RobotSpecification._merge_at_its_localization`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L177-L192`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L177-L192) (16 LOC)

```python
def _merge_at_its_localization(self, world: World, described_robot: AbstractRobot) -> None
```

**Explanation:** Merge a robot without a mobile base as `world.root -> localization -> robot`.

**Parameters:**
- `world`: `World` — The world the robot is merged into.
- `described_robot`: `AbstractRobot` — The robot, in the world it was read into.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._move_localization_to_its_pose`, `world.modify_world`, `self._create_localization`, `cast`, `world.merge_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:163 (RobotSpecification.spawn)`

#### `RobotSpecification._merge_behind_its_odometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L194-L223`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L194-L223) (30 LOC)

```python
def _merge_behind_its_odometry(self, world: World, described_robot: HasMobileBase) -> None
```

**Explanation:** Merges a mobile-base robot into `world` as `world.root -> localization -> odometry_body -> drive -> robot_root` inside `world.modify_world()`, enables hardware interfaces on `drive.active_dofs`, declares drive servos on the merged robot's `mobile_base`, and then applies the initial localization pose and optional `odometry_T_robot_start` origin after exiting the modification block.

**Contract (Docstring):** Merge a robot with a mobile base as ``world.root -> localization -> odometry ->
drive -> robot``, where the drive is the one its mobile base creates, controlled
by the servos the base declares.

**Parameters:**
- `world`: `World` — The world the robot is merged into.
- `described_robot`: `HasMobileBase` — The robot, in the world it was read into.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._move_localization_to_its_pose`, `world.modify_world`, `Body`, `self._odometry_body_name`, `self._create_localization`, `world.add_connection`, `described_robot.mobile_base.create_drive`, `cast`, `world.merge_world`, `world.set_dofs_has_hardware_interface` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:161 (RobotSpecification.spawn)`

#### `RobotSpecification._odometry_body_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L226-L234`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L226-L234) (9 LOC)

```python
@staticmethod
def _odometry_body_name(robot: HasMobileBase) -> PrefixedName
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `robot`: `HasMobileBase` — The robot whose odometry body is named.

**Returns:** `PrefixedName` — The name its mobile base declares, with the prefix of the robot's own names.

**Implementation Details:**
- Key calls: `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:207 (RobotSpecification._merge_behind_its_odometry)`

#### `RobotSpecification._create_localization`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L236-L255`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L236-L255) (20 LOC)

```python
def _create_localization(self, world: World, localized_body: Body) -> FixedConnection | Connection6DoF
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the connection is created in.
- `localized_body`: `Body` — The body the localization attaches to the world root.

**Returns:** `FixedConnection | Connection6DoF` — The connection between the world root and `localized_body`, holding the localization pose only if it is fixed.

**Implementation Details:**
- Key calls: `self.localization_connection_type.create_with_dofs`, `cast`, `self._reframe_localization_pose`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:188 (RobotSpecification._merge_at_its_localization)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:208 (RobotSpecification._merge_behind_its_odometry)`

#### `RobotSpecification._move_localization_to_its_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L257-L273`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L257-L273) (17 LOC)

```python
def _move_localization_to_its_pose(self, world: World, localization: FixedConnection | Connection6DoF) -> None
```

**Explanation:** Set the localization pose on a movable localization, whose pose is degree of
freedom state and so cannot be given at creation.

**Parameters:**
- `world`: `World` — The world holding the localization.
- `localization`: `FixedConnection | Connection6DoF` — The connection between the world root and the localized body.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._reframe_localization_pose`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:192 (RobotSpecification._merge_at_its_localization)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:221 (RobotSpecification._merge_behind_its_odometry)`

#### `RobotSpecification._reframe_localization_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:L275-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py#L275-L288) (14 LOC)

```python
def _reframe_localization_pose(self, world: World, localized_body: Body) -> HomogeneousTransformationMatrix | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world whose root is the reference frame.
- `localized_body`: `Body` — The body the localization attaches, which is the child frame.

**Returns:** `HomogeneousTransformationMatrix | None` — The localization pose between these frames, if one is given.

**Implementation Details:**
- Key calls: `self.localization_pose.copy_with_new_reference_frames`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:251 (RobotSpecification._create_localization)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:273 (RobotSpecification._move_localization_to_its_pose)`
