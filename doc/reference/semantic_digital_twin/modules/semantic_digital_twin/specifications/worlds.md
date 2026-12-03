[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.specifications.worlds`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py) (171 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WorldSpecification` (with `from_urdf`, `from_mjcf`, `from_gazebo`, and `create_world`) to compose an environment `WorldSource`, a list of `RobotSpecification`s, and a list of `SpawnSpecification` objects into a complete `World`.

> **Module docstring:** Specifications of whole worlds: an environment, the robots in it and the objects around
them.

## Contents

- **Classes:** [`WorldSpecification`](#class-worldspecification) (4 methods)

## Classes

### Class `WorldSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:L25-L171`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py#L25-L171) | **Bases:** `WorldSource` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

World-independent description of a world: an environment, the robots in it, and
objects around them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_source` | `WorldSource \| None` | `None` | Describes the world the robots and starting objects are added to.  `None` describes an environment holding nothing but its root body. |
| `robots` | `list[RobotSpecification]` | `field(default_factory=list)` | The robots merged into the environment, each with its own localization and start pose. |
| `objects` | `list[SpawnSpecification]` | `field(default_factory=list)` | Specifications spawned relative to the world root once the robots are in place. |

#### `WorldSpecification.from_urdf`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:L50-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py#L50-L77) (28 LOC)

```python
@classmethod
def from_urdf(cls, file_path: str, *, prefix: str | None=None, path_resolver: PathResolver | None=None, robots: list[RobotSpecification] | None=None, objects: list[SpawnSpecification] | None=None) -> Self
```

**Explanation:** Classmethod factory that wraps an environment URDF file in `URDFParser.from_file` (with optional `prefix` and `path_resolver`) and returns a `WorldSpecification` combining that environment source with optional `robots` and `objects` specifications.

**Contract (Docstring):** Build a specification whose environment is parsed from a URDF file.

**Parameters:**
- `file_path`: `str` — Path to the environment URDF. This is never a robot description; robots are supplied through `robots`.
- `prefix`: `str | None` = `None` — Optional name prefix for the parsed environment.
- `path_resolver`: `PathResolver | None` = `None` — Resolver for mesh/package paths referenced by the URDF.
- `robots`: `list[RobotSpecification] | None` = `None` — The robots merged into the environment.
- `objects`: `list[SpawnSpecification] | None` = `None` — Specifications spawned once the robots are in place.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `URDFParser.from_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:293 (BulletWorldDemonstration.scene_specification)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:396 (FailureHandlingDemonstration.scene_specification)`
- Test references: `test/coraplex_test/test_bullet_world_demo_place_setting.py:47 (test_the_place_setting_rests_where_it_starts_and_where_it_is_laid)`, `test/semantic_digital_twin_test/test_specifications.py:317 (test_world_specification_from_urdf_environment)`, `test/semantic_digital_twin_test/test_specifications.py:328 (test_materialized_environments_share_no_entity_ids)`, `test/semantic_digital_twin_test/test_specifications.py:744 (test_world_specification_from_urdf_with_robot)`

#### `WorldSpecification.from_mjcf`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:L80-L116`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py#L80-L116) (37 LOC)

```python
@classmethod
def from_mjcf(cls, file_path: str, *, prefix: str | None=None, mimic_joints: dict[str, str] | None=None, use_visual_as_collision_backup: bool=False, robots: list[RobotSpecification] | None=None, objects: list[SpawnSpecification] | None=None) -> Self
```

**Explanation:** Classmethod factory that wraps an environment MuJoCo XML file in `MJCFParser` (forwarding `mimic_joints`, `prefix`, and `use_visual_as_collision_backup`) and returns a `WorldSpecification` with optional `robots` and `objects`.

**Contract (Docstring):** Build a specification whose environment is parsed from an MJCF (MuJoCo XML)
file.

**Parameters:**
- `file_path`: `str` — Path to the environment MJCF. This is never a robot description; robots are supplied through `robots`.
- `prefix`: `str | None` = `None` — Optional name prefix for the parsed environment.
- `mimic_joints`: `dict[str, str] | None` = `None` — Mapping of joint names to the joints they mimic.
- `use_visual_as_collision_backup`: `bool` = `False` — Whether a body with no geom that takes part in contact collides with the geoms it does have.
- `robots`: `list[RobotSpecification] | None` = `None` — The robots merged into the environment.
- `objects`: `list[SpawnSpecification] | None` = `None` — Specifications spawned once the robots are in place.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `MJCFParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:288 (GarmiCleanUpDemonstration.scene_specification)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:383 (test_world_specification_from_mjcf_environment)`, `test/semantic_digital_twin_test/test_specifications.py:392 (test_world_specification_from_mjcf_keeps_visual_only_geoms_out_of_collision)`, `test/semantic_digital_twin_test/test_specifications.py:401 (test_world_specification_from_mjcf_collides_every_geom_when_asked)`

#### `WorldSpecification.from_gazebo`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:L119-L150`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py#L119-L150) (32 LOC)

```python
@classmethod
def from_gazebo(cls, file_path: str, *, prefix: str | None=None, path_resolver: PathResolver | None=None, robots: list[RobotSpecification] | None=None, objects: list[SpawnSpecification] | None=None) -> Self
```

**Explanation:** Classmethod factory that wraps a Gazebo SDF world/model file in `GazeboParser.from_file` (with optional `prefix` and `path_resolver`) and returns a `WorldSpecification` with optional `robots` and `objects`.

**Contract (Docstring):** Build a specification whose environment is parsed from a Gazebo SDF world or
model file.

**Parameters:**
- `file_path`: `str` — Path to the environment world or model file. This is never a robot description; robots are supplied through `robots`.
- `prefix`: `str | None` = `None` — Optional name prefix for the parsed environment.
- `path_resolver`: `PathResolver | None` = `None` — Resolver for the `model://` and mesh URIs the file references. Defaults to one that searches next to the file.
- `robots`: `list[RobotSpecification] | None` = `None` — The robots merged into the environment.
- `objects`: `list[SpawnSpecification] | None` = `None` — Specifications spawned once the robots are in place.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `GazeboParser.from_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:97 (build_world)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:410 (test_world_specification_from_gazebo_environment)`

#### `WorldSpecification.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:L152-L171`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py#L152-L171) (20 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Materializes a complete `World` by first creating the base environment via `self.world_source.create_world()` (or `World.create_with_root_body()` if `world_source` is `None`), then spawning every `RobotSpecification` in `self.robots`, and finally spawning every `SpawnSpecification` in `self.objects`.

**Contract (Docstring):** Differs from
`semantic_digital_twin.world_source.WorldSource.create_world` in
merging every robot into a new world of `world_source` first, then
spawning all `objects` relative to the world root.

**Returns:** `World` — The world of `world_source`, holding the robots and objects.

**Implementation Details:**
- Key calls: `object_specification.spawn`, `robot_specification.spawn`, `self.world_source.create_world`, `World.create_with_root_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 22)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:97 (build_world)`, `coraplex/src/coraplex/demonstrations.py:317 (RobotDemonstration.build_scene)`
- Test references: `test/coraplex_test/test_bullet_world_demo_place_setting.py:47 (test_the_place_setting_rests_where_it_starts_and_where_it_is_laid)`, `test/coraplex_test/test_locations.py:81 (_world_with_a_robot_behind_a_displaced_odom)`, `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:85 (test_the_scene_counts_as_populated_once_the_cereal_is_spawned)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:176 (test_a_world_with_an_omni_drive_robot_controls_its_drive)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:185 (test_a_world_with_a_differential_drive_robot_controls_its_drive)` (+17 more)
