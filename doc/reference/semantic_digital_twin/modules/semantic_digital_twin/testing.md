[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.testing`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py) (330 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 5 top-level functions, 6 total functions/methods (1 active, 4 test-only, 1 unreferenced)

## Overview

Provides shared test fixtures and helper worlds (`StateChangeCounter`, `world_setup`, `world_setup_simple`, `ray_test_world`, `pr2_world`) used across `semantic_digital_twin` test suites.

> **Module docstring:** Fixtures and helpers that the tests of semantic_digital_twin share.

## Contents

- **Top-Level Functions:** [`world_setup`](#world_setup), [`world_setup_simple`](#world_setup_simple), [`ray_test_world`](#ray_test_world), [`two_arm_robot_world`](#two_arm_robot_world), [`pr2_world`](#pr2_world)
- **Classes:** [`StateChangeCounter`](#class-statechangecounter) (1 methods)

## Top-Level Functions

### `world_setup`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py:L71-L125`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py#L71-L125) (55 LOC)

```python
@pytest.fixture
def world_setup() -> tuple[World, Body, Body, Body, Body, Body]
```

**Explanation:** Test-only fixture helper returning a 6-body world (`world, l1, l2, bf, r1, r2`) where a free-floating `bf` hangs from `root` via `Connection6DoF` and branches into a prismatic `l1 -> l2` slider and a revolute `r1 -> r2` hinge sharing a single `DegreeOfFreedom`.

**Returns:** `tuple[World, Body, Body, Body, Body, Body]` — A world whose root carries a free-floating base, from which two branches hang: `l1` with `l2` on a slider, and `r1` with `r2` on a hinge; and the bodies `l1`, `l2`, the base, `r1` and `r2`.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_kinematic_structure_entity`, `DegreeOfFreedom`, `PrefixedName`, `DegreeOfFreedomLimits.from_position_range_and_speed`, `world.add_degree_of_freedom`, `ScrewAxisConnection`, `ScrewAxisConnection.create_prismatic_screw_axis`, `Vector3.X`, `ScrewAxisConnection.create_revolute_screw_axis` (+6 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (109 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 109)
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:31 (test_applying_a_joint_state_respects_multiplier_and_offset)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:73 (_record_trajectory)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:168 (test_physical_width_and_time_normalization)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:198 (test_subplot_titles_labels_and_shared_xlabel)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:241 (test_a_short_trajectory_is_widened_to_the_minimum_plot_width)` (+104 more)

### `world_setup_simple`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py:L129-L222`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py#L129-L222) (94 LOC)

```python
@pytest.fixture
def world_setup_simple()
```

**Explanation:** Test-only fixture helper returning a world and five collidable bodies (`box`, `cylinder`, `sphere`, `mesh` loaded from `jeroen_cup.stl`, and a two-box `compound` body), each attached to `root` by its own `Connection6DoF`.

**Returns:** A world with a box, a cylinder, a sphere, a mesh and a compound body, each on a 6 DoF connection to the root, followed by these five bodies.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_kinematic_structure_entity`, `Connection6DoF.create_with_dofs`, `world.add_connection`, `Body`, `PrefixedName`, `ShapeCollection`, `Box`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Scale` (+4 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_rerun.py:16 (test_records_every_body)`, `test/semantic_digital_twin_test/test_adapters/test_rerun.py:36 (test_adapter_registers_handles_state_and_stops)`, `test/semantic_digital_twin_test/test_adapters/test_rerun.py:52 (test_batched_body_fks_match_per_body)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:23 (test_simple_collision)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_detectors.py:32 (test_contact_distance)` (+4 more)

### `ray_test_world`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py:L226-L288`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py#L226-L288) (63 LOC)

```python
@pytest.fixture()
def ray_test_world()
```

**Explanation:** Test-only fixture helper returning a world and four collidable bodies (two 0.25 m boxes and two 0.01 m spheres), each attached to `root` via `Connection6DoF` for ray-tracing unit tests.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_kinematic_structure_entity`, `Connection6DoF.create_with_dofs`, `world.add_connection`, `Body`, `PrefixedName`, `ShapeCollection`, `Sphere`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Box` (+2 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (26 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 26)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:115 (test_stop_without_start_raises)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:129 (test_default_camera_is_resolved_at_construction_not_at_start)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:141 (test_non_positive_frames_per_second_raises)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:148 (test_non_positive_capture_decimation_raises)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:159 (test_recorder_captures_frames_at_the_configured_resolution)` (+21 more)

### `two_arm_robot_world`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py:L292-L310`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py#L292-L310) (19 LOC)

```python
@pytest.fixture
def two_arm_robot_world()
```

**Explanation:** Implementation defined in source.

**Returns:** A world with the simple two arm robot on an omnidirectional drive.

**Implementation Details:**
- Key calls: `world.modify_world`, `Body`, `PrefixedName`, `world.add_kinematic_structure_entity`, `URDFParser.from_file`, `robot_parser.create_world`, `OmniDrive.create_with_dofs`, `world.merge_world`, `World`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:17 (test_applying_a_joint_state_announces_one_state_change)`, `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:48 (test_a_joint_state_gives_the_target_value_of_each_of_its_connections)`, `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:49 (test_a_joint_state_gives_the_target_value_of_each_of_its_connections)`, `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:61 (test_a_joint_state_has_no_target_value_for_a_connection_it_leaves_out)`, `test/semantic_digital_twin_test/test_datastructures/test_joint_state.py:62 (test_a_joint_state_has_no_target_value_for_a_connection_it_leaves_out)` (+2 more)

### `pr2_world`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py:L314-L330`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py#L314-L330) (17 LOC)

```python
@pytest.fixture
def pr2_world()
```

**Explanation:** Unreferenced test helper that parses `resources/urdf/pr2_kinematic_tree.urdf` with `URDFParser.from_file` and attaches the PR2 root to an `odom_combined` body via an `OmniDrive` connection.

**Implementation Details:**
- Key calls: `world_with_pr2.modify_world`, `Body`, `PrefixedName`, `world_with_pr2.add_kinematic_structure_entity`, `OmniDrive.create_with_dofs`, `world_with_pr2.add_connection`, `pr2_parser.create_world`, `URDFParser.from_file`, `os.path.join`, `os.path.dirname` (+1 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `StateChangeCounter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py:L47-L64`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py#L47-L64) | **Bases:** `StateChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 10 test

Counts how often the world announced a state change.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `count` | `int` | `field(default=0, init=False)` | Number of state changes announced since this callback was registered. |
| `publish_changes_of_last_call` | `bool \| None` | `field(default=None, init=False)` | The `publish_changes` the most recent announcement carried. |

#### `StateChangeCounter.on_state_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/testing.py:L62-L64`](../../../../../semantic_digital_twin/src/semantic_digital_twin/testing.py#L62-L64) (3 LOC)

```python
def on_state_change(self, **kwargs)
```

**Explanation:** Test callback override that increments `self.count` and records `kwargs.get("publish_changes")` in `self.publish_changes_of_last_call` on each world state change.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.count`, `self.publish_changes_of_last_call`
- Key calls: `kwargs.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`
