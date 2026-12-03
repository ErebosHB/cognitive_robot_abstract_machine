[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.world_source`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_source.py`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world_source.py) (74 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `WorldSource` abstract base class whose `create_world()` contract is implemented by URDF/MJCF/Gazebo/ProcTHOR parsers and `WorldSpecification` to materialize fresh `World` instances.

> **Module docstring:** Anything a `semantic_digital_twin.world.World` can be created from, including
the parsers that read one from a world description format.

## Contents

- **Classes:** [`WorldSource`](#class-worldsource) (1 methods), [`WorldModelParser`](#class-worldmodelparser) (1 methods)

## Classes

### Class `WorldSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_source.py:L20-L35`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world_source.py#L20-L35) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 15 prod, 7 test

A description of a world that can be created anew whenever it is needed, such as a
world model file, a map written in code or a specification of a whole world.

#### `WorldSource.create_world`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_source.py:L27-L35`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world_source.py#L27-L35) (9 LOC)

```python
@abstractmethod
def create_world(self) -> World
```

**Explanation:** Abstract method implemented by parsers and `WorldSpecification` that materializes and returns a freshly constructed `World` instance with unique entity identifiers on every call.

**Contract (Docstring):** Create the world this source describes.

Every call creates a new world, so no two results share a world entity
identifier.

**Returns:** `World` — The created world.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 4)
- Overridden by: `semantic_digital_twin.adapters.fbx.FBXParser.create_world`, `semantic_digital_twin.adapters.gazebo.GazeboParser.create_world`, `semantic_digital_twin.adapters.mesh.MeshParser.create_world`, `semantic_digital_twin.adapters.mjcf.MJCFParser.create_world`, `semantic_digital_twin.adapters.procthor.procthor_parser.ProcTHORParser.create_world`, `semantic_digital_twin.adapters.urdf.URDFParser.create_world`, `semantic_digital_twin.adapters.usd.parser.USDParser.create_world`, `semantic_digital_twin.adapters.usd.parser.USDComponentParser.create_world` (+3 more)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:212 (Giskard.setup)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:139 (ArtVipDatasetLoader.load)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:174 (RobotSpecification._create_described_robot)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:162 (WorldSpecification.create_world)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:176 (test_a_world_with_an_omni_drive_robot_controls_its_drive)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:185 (test_a_world_with_a_differential_drive_robot_controls_its_drive)`, `test/semantic_digital_twin_test/test_specifications.py:373 (test_predefined_maps_share_no_entity_ids)`, `test/semantic_digital_twin_test/test_specifications.py:374 (test_predefined_maps_share_no_entity_ids)`

### Class `WorldModelParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_source.py:L42-L74`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world_source.py#L42-L74) | **Bases:** `WorldSource`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 0 test

Base for every parser that turns a world description format into a
`semantic_digital_twin.world.World`.

Declares only keyword-only fields, so each format keeps its own payload field (the
description text or the path it is read from) as its first constructor parameter.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `use_visual_as_collision_backup` | `bool` | `field(default=False, kw_only=True)` | Whether a body that the description gives no collision geometry collides with its visual geometry instead.  A body that already has collision geometry is left alone, and each format decides what counts as having none. |

#### `WorldModelParser.from_file`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_source.py:L62-L74`](../../../../../semantic_digital_twin/src/semantic_digital_twin/world_source.py#L62-L74) (13 LOC)

```python
@classmethod
@abstractmethod
def from_file(cls, file_path: str, prefix: str | None=None, *args, **kwargs) -> Self
```

**Explanation:** Create a parser for the world described by a file.

**Parameters:**
- `file_path`: `str` — The path or resource URI (such as `package://`) of the file to parse.
- `prefix`: `str | None` = `None` — The prefix for every name used in the parsed world.
- `*args` — Further parameters for the aspects the format supports.
- `**kwargs` — Further keyword parameters for the aspects the format supports.

**Returns:** `Self` — The parser for the described world.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.gazebo.GazeboParser.from_file`, `semantic_digital_twin.adapters.mjcf.MJCFParser.from_file`, `semantic_digital_twin.adapters.urdf.URDFParser.from_file`, `semantic_digital_twin.adapters.usd.parser.USDStageParser.from_file`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:126 (MJCFParser.__post_init__)`
