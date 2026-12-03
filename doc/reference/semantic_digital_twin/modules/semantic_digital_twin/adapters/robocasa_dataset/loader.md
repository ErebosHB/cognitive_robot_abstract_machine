[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.robocasa_dataset.loader`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py) (774 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 3 top-level functions, 21 total functions/methods (18 active, 3 test-only, 0 unreferenced)

## Overview

Implements `RoboCasaDatasetLoader`, `RoboCasaTask`, and `_parse_robosuite_mjcf` to compose and parse RoboCasa kitchens, standalone appliances/objects, and robot-free manipulation tasks with semantic annotations; actively used by `experiments`.

> **Module docstring:** Loads objects, kitchen appliances, whole kitchen scenes and manipulation tasks from the
RoboCasa dataset into a world.

## Contents

- **Top-Level Functions:** [`_mjcf_document_from_element_copy`](#_mjcf_document_from_element_copy), [`_parse_robosuite_mjcf`](#_parse_robosuite_mjcf), [`_category_from_class_name`](#_category_from_class_name)
- **Classes:** [`RoboCasaTask`](#class-robocasatask) (0 methods), [`RoboCasaDatasetLoader`](#class-robocasadatasetloader) (18 methods)

## Top-Level Functions

### `_mjcf_document_from_element_copy`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L122-L136`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L122-L136) (15 LOC)

```python
def _mjcf_document_from_element_copy(element: ET.Element) -> str
```

**Explanation:** Wrap a copy of a single MJCF XML element (for example one kitchen appliance's
geometry) into a minimal standalone MJCF document so it can be parsed on its own. A
copy is used so the original element is not reparented out of whatever tree RoboCasa
still holds it in.

**Parameters:**
- `element`: `ET.Element` — The XML element to wrap, typically a RoboCasa fixture's underlying body element.

**Returns:** `str` — The MJCF document as a string.

**Implementation Details:**
- Key calls: `ET.tostring`, `worldbody.append`, `copy.deepcopy`, `ET.SubElement`, `ET.Element`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:83 (test_mjcf_document_from_element_copy_wraps_element_in_worldbody)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:95 (test_mjcf_document_from_element_copy_does_not_mutate_original_element)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:112 (test_mjcf_document_from_element_copy_is_parseable_by_mjcf_parser)`

### `_parse_robosuite_mjcf`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L139-L163`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L139-L163) (25 LOC)

```python
def _parse_robosuite_mjcf(parser: MJCFParser) -> World
```

**Explanation:** Reconciles robosuite/RoboCasa's geom group numbering with Semantic Digital Twin's convention before calling `parser.create_world()`. Because robosuite places collision-only proxy geoms in group `0` (`VISIBLE_AND_COLLIDABLE_1`), it relabels all group-0 geoms on `parser.spec.bodies` to `ONLY_COLLIDABLE` so debug collision proxies are not rendered as visuals.

**Contract (Docstring):** Relabels a robosuite/RoboCasa-composed MJCF parser's collision-only geoms, then
parses it.

Robosuite's own convention (its `robosuite.utils.mjcf_utils.sort_elements`) treats a geom
with an unset or `0`-valued `group` as collision-only ("contact_geoms"), reserving
`group 1` for visual geoms ("visual_geoms") - the opposite of this project's own MJCF
convention, where `GeomVisibilityAndCollisionType.VISIBLE_AND_COLLIDABLE_1` (group 0)
is visible. MuJoCo compiles an omitted `group` attribute to 0 either way, so the two
conventions are indistinguishable by group number alone once parsed: RoboCasa's own
collision-decomposition proxy geoms (arbitrary debug colors, never meant to be rendered)
must be relabelled to this project's `GeomVisibilityAndCollisionType.ONLY_COLLIDABLE`
group before the shared, convention-agnostic `MJCFParser` sees them, or they would be
parsed as visible and rendered on top of the real materials.

**Parameters:**
- `parser`: `MJCFParser` — The parser, already constructed from a robosuite/RoboCasa-composed MJCF document, to relabel and parse.

**Returns:** `World` — The parsed world.

**Implementation Details:**
- Key calls: `parser.create_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:303 (RoboCasaDatasetLoader.load_kitchen)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:389 (RoboCasaDatasetLoader.load_task_from_environment)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:553 (RoboCasaDatasetLoader.load_kitchen_appliance)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:646 (RoboCasaDatasetLoader.load_object)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:138 (test_parse_robosuite_mjcf_excludes_default_group_geoms_from_visuals)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:154 (test_parse_robosuite_mjcf_keeps_default_group_geoms_collidable)`

### `_category_from_class_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L166-L176`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L166-L176) (11 LOC)

```python
def _category_from_class_name(class_name: str) -> str
```

**Explanation:** Convert a RoboCasa `Fixture` subclass name (upper camel case, for example
`"HingeCabinet"`) into a lower snake case category string (for example
`"hinge_cabinet"`) suitable for :meth:`~semantic_digital_twin.adapters.robocasa_da
taset.semantics.RoboCasaCategoryResolver.resolve`.

**Parameters:**
- `class_name`: `str` — The RoboCasa `Fixture` subclass name.

**Returns:** `str` — The lower snake case category string.

**Implementation Details:**
- Key calls: `'_'.join`, `token.lower`, `camel_case_split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:590 (RoboCasaDatasetLoader._find_configured_appliance)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:667 (RoboCasaDatasetLoader._apply_kitchen_appliance_semantics)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:74 (test_category_from_class_name_converts_upper_camel_case)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:75 (test_category_from_class_name_converts_upper_camel_case)`

## Classes

### Class `RoboCasaTask`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L82-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L82-L119) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A RoboCasa manipulation task bound to the
`semantic_digital_twin.world.World` it is defined over.

RoboCasa expresses a task as an environment class that, on top of a kitchen scene, places the
objects to manipulate, describes the activity in natural language, and positions the robot. This
wrapper carries the parsed world together with those task-level facts, so a task and the scene it
plays out in can be passed around as a single value.

> **Note:**
    RoboCasa's robot is only used to compose the scene and is not represented here: the robot is
    owned by `semantic_digital_twin` and is expected to be spawned separately at
    `robot_base_pose`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The kitchen scene the task is defined over, with semantic annotations attached to its appliances and manipulated objects. |
| `instruction` | `str` | *(required)* | The natural-language description of the task (for example ``"Press the start button on the microwave."``). |
| `manipulated_objects` | `list[Body]` | *(required)* | The bodies in `world` that the task requires the robot to interact with. |
| `robot_base_pose` | `HomogeneousTransformationMatrix` | *(required)* | The pose, relative to the world root, at which RoboCasa intends the robot to start, for spawning the `semantic_digital_twin`-owned robot. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RoboCasaDatasetLoader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L180-L774`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L180-L774) | **Decorators:** `@dataclass` | **Class references:** 14 prod, 14 test

Loader for objects, kitchen appliances, and full kitchen scenes from the RoboCasa dataset
(https://github.com/robocasa/robocasa).

RoboCasa composes its assets with robosuite/MuJoCo. This loader drives RoboCasa's own Python
composition code to build the MJCF for a requested kitchen appliance or kitchen, and parses the
resulting MJCF with the existing `semantic_digital_twin.adapters.mjcf.MJCFParser`.

For this to work, `robocasa` and `robosuite` (installed from git) must be available, and the
RoboCasa fixture/object assets must be downloaded via
`python -m robocasa.scripts.download_kitchen_assets`.

> **Note:**
    RoboCasa does not version its internal Python module layout as a stable public API. The import
    paths used here match the module layout at the time this loader was written; if they no longer
    match the installed version, adjust the module-level imports at the top of this file
    accordingly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | `field(default_factory=lambda: Path.home() / 'robocasa-assets')` | The directory where the RoboCasa fixture/object assets were downloaded to via `python -m robocasa.scripts.download_kitchen_assets`. |
| `kitchen_appliance_annotator` | `RoboCasaKitchenApplianceResolver` | `field(default_factory=RoboCasaKitchenApplianceResolver)` | Resolver mapping RoboCasa fixture category names to SemanticAnnotation subclasses. |
| `object_annotator` | `RoboCasaObjectResolver` | `field(default_factory=RoboCasaObjectResolver)` | Resolver mapping RoboCasa object category names to SemanticAnnotation subclasses. |
| `self_contained_object_groups` | `ClassVar[tuple[str, ...]]` | `('objaverse', 'lightwheel')` | RoboCasa object asset groups (subdirectories of `objects`) whose `model.xml` files reference their textures and meshes by relative paths and can therefore be parsed on any machine.  The `aigen_objs` group is deliberately excluded: in the published assets its models reference textures by absolute paths from the dataset author's machine, so they fail to load elsewhere. |
| `scene_composition_robot` | `ClassVar[str]` | `'PandaOmron'` | The RoboCasa robot used to compose a task scene.  RoboCasa requires a robot to build a task, but it is stripped from the resulting world because `semantic_digital_twin` owns the robot. |
| `robot_body_name_prefixes` | `ClassVar[tuple[str, ...]]` | `('robot', 'mobilebase', 'gripper', 'mount')` | Prefixes of the MJCF body names RoboCasa/robosuite give to the robot and its mounts, used to remove the robot from a composed task scene. |
| `robot_referencing_mjcf_sections` | `ClassVar[tuple[str, ...]]` | `('actuator', 'sensor', 'tendon', 'equality', 'contact', 'keyframe')` | Top-level MJCF sections that reference the robot's joints or bodies and must be removed together with the robot so the remaining document parses without dangling references. |

#### `RoboCasaDatasetLoader.load_kitchen`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L269-L305`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L269-L305) (37 LOC)

```python
def load_kitchen(self, layout_id: LayoutType, style_id: StyleType, random_number_generator: numpy.random.Generator | None=None) -> World
```

**Explanation:** Composes a full RoboCasa kitchen scene for `(layout_id, style_id)` by loading layout/style YAML configs, constructing `KitchenArena`, `scene_builder.create_fixtures`, and a robot-free `ManipulationTask`, parsing the generated MJCF via `_parse_robosuite_mjcf`, and attaching kitchen appliance semantic annotations.

**Contract (Docstring):** Compose a full RoboCasa kitchen scene and parse it into a World.

**Parameters:**
- `layout_id`: `LayoutType` — A member of `robocasa.models.scenes.scene_registry.LayoutType`.
- `style_id`: `StyleType` — A member of `robocasa.models.scenes.scene_registry.StyleType`.
- `random_number_generator`: `numpy.random.Generator | None` = `None` — The random number generator used for the (deterministic, non-physical) fixture placement within the layout. Defaults to RoboCasa's own default generator.

**Returns:** `World` — The composed world, with a SemanticAnnotation attached to each appliance's root body.

**Implementation Details:**
- Key calls: `self._apply_kitchen_appliance_semantics`, `_parse_robosuite_mjcf`, `MJCFParser.from_xml_string`, `task.get_xml`, `ManipulationTask`, `list`, `kitchen_appliances.values`, `scene_builder.create_fixtures`, `KitchenArena`, `open` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:422 (load_kitchen)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_loader.py:36 (test_load_kitchen)`

#### `RoboCasaDatasetLoader.load_task`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L307-L330`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L307-L330) (24 LOC)

```python
def load_task(self, task_name: str, layout_id: LayoutType, style_id: StyleType) -> RoboCasaTask
```

**Explanation:** Compose a RoboCasa task scene and return it bound to its parsed World.

RoboCasa builds the task's scene, places the objects to manipulate, and positions the robot
when the task environment is reset. The robot is removed from the resulting world because
`semantic_digital_twin` owns the robot; its intended start pose is preserved on the
returned `RoboCasaTask`.

**Parameters:**
- `task_name`: `str` — The name of a registered RoboCasa kitchen task environment (for example `"TurnOnMicrowave"`).
- `layout_id`: `LayoutType` — A member of `robocasa.models.scenes.scene_registry.LayoutType`.
- `style_id`: `StyleType` — A member of `robocasa.models.scenes.scene_registry.StyleType`.

**Returns:** `RoboCasaTask` — The task bound to the world it is defined over.

**Implementation Details:**
- Key calls: `self.load_task_from_environment`, `self.build_task_environment`
- Raises: `RoboCasaTaskNotFoundError` (if `task_name` is not a registered RoboCasa kitchen task.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_loader.py:86 (test_load_task_binds_instruction_and_world)`, `test/semantic_digital_twin_test/test_robocasa/test_loader.py:102 (test_load_task_omits_robot)`, `test/semantic_digital_twin_test/test_robocasa/test_loader.py:119 (test_load_task_manipulated_objects_are_in_world)`, `test/semantic_digital_twin_test/test_robocasa/test_loader.py:136 (test_load_task_unknown_name_raises)`

#### `RoboCasaDatasetLoader.build_task_environment`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L332-L372`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L332-L372) (41 LOC)

```python
def build_task_environment(self, task_name: str, layout_id: LayoutType, style_id: StyleType) -> Any
```

**Explanation:** Validates `task_name` against `_available_task_names()` (raising `RoboCasaTaskNotFoundError` if unknown), instantiates a headless `robosuite.make` environment for `(task_name, layout_id, style_id)` with `self.scene_composition_robot`, and calls `environment.reset()`. Exposed separately from `load_task_from_environment` so cross-package callers in `experiments` can extract ground-truth placement regions from the exact same reset environment.

**Contract (Docstring):** Build and reset the RoboCasa/robosuite environment a task's scene is composed
in, without parsing it into a World yet.

Exposed on its own, rather than folded into `load_task`, so a caller that
needs ground truth `load_task` does not read (for example a placement
sampler's resolved region, or a success condition's resolved threshold) can read
it from the exact same reset environment `load_task_from_environment`
would otherwise have discarded, instead of building a second, independently
sampled one.

**Parameters:**
- `task_name`: `str` — The name of a registered RoboCasa kitchen task environment (for example `"TurnOnMicrowave"`).
- `layout_id`: `LayoutType` — A member of `robocasa.models.scenes.scene_registry.LayoutType`.
- `style_id`: `StyleType` — A member of `robocasa.models.scenes.scene_registry.StyleType`.

**Returns:** `Any` — The reset environment.

**Implementation Details:**
- Key calls: `environment.reset`, `robosuite.make`, `int`, `self._available_task_names`, `RoboCasaTaskNotFoundError`
- Raises: `RoboCasaTaskNotFoundError` (if `task_name` is not a registered RoboCasa kitchen task.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:171 (PlacementRegionAttacher.run_task)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:279 (PlacementRegionFidelityMeasurer.run_task)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:430 (ForbiddenZoneAttacher.run_task)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:564 (ScalarStateExporter.export_task)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:692 (SymbolicStateExporter.export_task)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:329 (RoboCasaDatasetLoader.load_task)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:36 (turn_on_microwave_task)`

#### `RoboCasaDatasetLoader.load_task_from_environment`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L374-L403`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L374-L403) (30 LOC)

```python
def load_task_from_environment(self, environment: Any) -> RoboCasaTask
```

**Explanation:** Converts an already-reset RoboCasa/robosuite `environment` into a `RoboCasaTask` bound to a `World`. It reads episode metadata and sampled object world poses, strips the robot and bakes object poses into the MJCF XML via `_strip_robot_and_bake_object_poses`, parses the scene with `_parse_robosuite_mjcf`, attaches fixture and task-object semantics, and returns `RoboCasaTask` with instruction, manipulated objects, and initial robot base pose.

**Contract (Docstring):** Parse an already built and reset task environment into a
`RoboCasaTask`.

**Parameters:**
- `environment`: `Any` — A reset RoboCasa/robosuite task environment, typically obtained from `build_task_environment`.

**Returns:** `RoboCasaTask` — The task bound to the world it is defined over.

**Implementation Details:**
- Key calls: `RoboCasaTask`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `self._apply_task_object_semantics`, `self._apply_kitchen_appliance_semantics`, `_parse_robosuite_mjcf`, `MJCFParser.from_xml_string`, `self._strip_robot_and_bake_object_poses`, `environment.sim.model.get_xml`, `self._object_world_poses`, `environment.get_ep_meta`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:176 (PlacementRegionAttacher.run_task)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:435 (ForbiddenZoneAttacher.run_task)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:330 (RoboCasaDatasetLoader.load_task)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:39 (turn_on_microwave_task)`

#### `RoboCasaDatasetLoader._available_task_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L406-L418`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L406-L418) (13 LOC)

```python
@staticmethod
def _available_task_names() -> list[str]
```

**Explanation:** Return the names of the registered RoboCasa kitchen task environments, in sorted
order.

**Returns:** `list[str]` — The registered kitchen task names.

**Implementation Details:**
- Key calls: `sorted`, `REGISTERED_ENVS.items`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:358 (RoboCasaDatasetLoader.build_task_environment)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:357 (RoboCasaDatasetLoader.build_task_environment)`

#### `RoboCasaDatasetLoader._object_world_poses`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L421-L442`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L421-L442) (22 LOC)

```python
@staticmethod
def _object_world_poses(environment: Any) -> dict[str, tuple[Any, Any]]
```

**Explanation:** Read the world pose of each manipulated object's root body from the reset
simulation.

RoboCasa places manipulated objects by writing their pose into the simulation
state (they are attached with free joints), so the pose is not present in the
composed MJCF document and must be read from the simulation and baked back in.

**Parameters:**
- `environment`: `Any` — The reset RoboCasa task environment.

**Returns:** `dict[str, tuple[Any, Any]]` — Mapping from each object's root body name to its ``(position, orientation)`` world pose, with the orientation as a scalar-first quaternion.

**Implementation Details:**
- Key calls: `environment.objects.values`, `environment.sim.model.body_name2id`, `environment.sim.data.body_xpos[body_id].copy`, `environment.sim.data.body_xquat[body_id].copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:384 (RoboCasaDatasetLoader.load_task_from_environment)`

#### `RoboCasaDatasetLoader._strip_robot_and_bake_object_poses`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L445-L483`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L445-L483) (39 LOC)

```python
@classmethod
def _strip_robot_and_bake_object_poses(cls, mjcf_document: str, object_world_poses: dict[str, tuple[Any, Any]]) -> str
```

**Explanation:** Rewrites a composed RoboCasa task MJCF XML string to remove robot bodies (matching `robot_body_name_prefixes` or `_eef_target`) and robot-referencing MJCF sections, while writing each manipulated object's sampled world `pos` and `quat` from `object_world_poses` directly onto its `<body ...>` XML element.

**Contract (Docstring):** Remove the robot from a composed task's MJCF document and write the sampled
world poses of the manipulated objects into it.

The robot bodies and the MJCF sections referencing them are removed so the
document parses without a robot. Each manipulated object body is given the pose
RoboCasa sampled for it, which the composed document does not carry because
free-jointed objects are placed via the simulation state.

**Parameters:**
- `mjcf_document`: `str` — The composed task's MJCF document.
- `object_world_poses`: `dict[str, tuple[Any, Any]]` — Mapping from object root body name to its sampled world pose, as returned by `_object_world_poses`.

**Returns:** `str` — The robot-free MJCF document with object poses baked in.

**Implementation Details:**
- Key calls: `ET.tostring`, `worldbody.iter`, `object_world_poses.get`, `body.get`, `body.set`, `cls._format_vector`, `root.findall`, `root.remove`, `list`, `worldbody.findall` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:385 (RoboCasaDatasetLoader.load_task_from_environment)`

#### `RoboCasaDatasetLoader._format_vector`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L486-L493`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L486-L493) (8 LOC)

```python
@staticmethod
def _format_vector(vector: Any) -> str
```

**Explanation:** Format a numeric vector as a space-separated MJCF attribute value.

**Parameters:**
- `vector`: `Any` — The numeric vector to format.

**Returns:** `str` — The space-separated string representation.

**Implementation Details:**
- Key calls: `' '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:481 (RoboCasaDatasetLoader._strip_robot_and_bake_object_poses)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:480 (RoboCasaDatasetLoader._strip_robot_and_bake_object_poses)`

#### `RoboCasaDatasetLoader._apply_task_object_semantics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L495-L529`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L495-L529) (35 LOC)

```python
def _apply_task_object_semantics(self, world: World, object_configurations: list[dict[str, Any]], objects: dict[str, Any]) -> list[Body]
```

**Explanation:** Iterates over RoboCasa's `object_configurations` (`env.object_cfgs`), looks up each spawned object's root `Body` in `world` (skipping stochastically absent objects), attaches a semantic annotation for its category via `_attach_semantic_annotation`, and returns the list of annotated manipulated object bodies.

**Contract (Docstring):** Attach a SemanticAnnotation to each manipulated object's body and collect those
bodies.

The object's sampled category drives the annotation, falling back to
NaturalLanguageWithTypeDescription when the category has no matching
SemanticAnnotation subclass. An object whose body is not present in `world`
(RoboCasa's object sampling is stochastic per reset) is skipped.

**Parameters:**
- `world`: `World` — The world the task scene was parsed into.
- `object_configurations`: `list[dict[str, Any]]` — The task's object configurations, as produced by RoboCasa's `env.object_cfgs`.
- `objects`: `dict[str, Any]` — Mapping from object name to the RoboCasa object instance, as produced by RoboCasa's `env.objects`.

**Returns:** `list[Body]` — The annotated manipulated object bodies.

**Implementation Details:**
- Key calls: `objects.get`, `self._find_body`, `self._attach_semantic_annotation`, `str`, `manipulated_objects.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:391 (RoboCasaDatasetLoader.load_task_from_environment)`

#### `RoboCasaDatasetLoader.load_kitchen_appliance`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L531-L555`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L531-L555) (25 LOC)

```python
def load_kitchen_appliance(self, category: RoboCasaKitchenApplianceCategory, style_id: StyleType | None=None) -> World
```

**Explanation:** Loads a single fully-configured RoboCasa kitchen appliance of `category` (and optional `style_id`) as a standalone `World` by searching composed layouts via `_find_configured_appliance`, parsing its XML with `_parse_robosuite_mjcf`, and applying appliance semantic annotations.

**Contract (Docstring):** Load a single RoboCasa kitchen appliance (for example a cabinet or a microwave)
as a standalone world.

The appliance is taken from a composed kitchen so that it carries the size, model, and
texture configuration RoboCasa authored for it: the first fixture whose category matches
`category` across the available kitchen layouts is used. RoboCasa realises a single
semantic category with several concrete fixture variants (for example a cabinet as a hinged,
single, open, panel, or housing cabinet); any of them satisfies the request.

**Parameters:**
- `category`: `RoboCasaKitchenApplianceCategory` — The appliance category to load.
- `style_id`: `StyleType | None` = `None` — The visual style to compose the source kitchen with. Defaults to RoboCasa's first style.

**Returns:** `World` — The loaded world, with a SemanticAnnotation attached to the appliance's root body.

**Implementation Details:**
- Key calls: `self._apply_kitchen_appliance_semantics`, `_parse_robosuite_mjcf`, `MJCFParser.from_xml_string`, `appliance.get_xml`, `self._find_configured_appliance`
- Raises: `RoboCasaApplianceNotFoundError` (if no layout contains a fixture of `category`.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_loader.py:44 (test_load_kitchen_appliance)`, `test/semantic_digital_twin_test/test_robocasa/test_loader.py:55 (test_load_kitchen_appliance_attaches_matching_annotation)`

#### `RoboCasaDatasetLoader._find_configured_appliance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L557-L596`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L557-L596) (40 LOC)

```python
def _find_configured_appliance(self, category: RoboCasaKitchenApplianceCategory, style_id: StyleType | None) -> Any
```

**Explanation:** Searches across all available RoboCasa kitchen layouts using the requested (or first default) visual style to find the first composed fixture whose class name resolves via `kitchen_appliance_annotator` to `category`'s annotation class, raising `RoboCasaApplianceNotFoundError` if none is found.

**Contract (Docstring):** Search the RoboCasa kitchen layouts for the first fully configured fixture whose
category matches `category`. Composing a kitchen is what gives each fixture
the size, model, and texture configuration that standalone fixture construction
lacks.

**Parameters:**
- `category`: `RoboCasaKitchenApplianceCategory` — The appliance category to search for.
- `style_id`: `StyleType | None` — The visual style to compose candidate kitchens with, or None for the default.

**Returns:** `Any` — The matching RoboCasa fixture instance.

**Implementation Details:**
- Key calls: `RoboCasaApplianceNotFoundError`, `self._kitchen_layouts`, `open`, `scene_registry.get_layout_path`, `yaml.safe_load`, `scene_builder.create_fixtures(layout_config, style_config).values`, `scene_builder.create_fixtures`, `_category_from_class_name`, `type`, `self.kitchen_appliance_annotator.resolve` (+3 more)
- Raises: `RoboCasaApplianceNotFoundError` (if no layout contains a matching fixture.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:552 (RoboCasaDatasetLoader.load_kitchen_appliance)`

#### `RoboCasaDatasetLoader._kitchen_layouts`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L599-L610`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L599-L610) (12 LOC)

```python
@staticmethod
def _kitchen_layouts() -> list[LayoutType]
```

**Explanation:** Return the concrete RoboCasa kitchen layouts, excluding the aggregate selectors
(such as `ALL` or `TRAIN`) that do not denote a single kitchen.

**Returns:** `list[LayoutType]` — The concrete layouts, in registry order.

**Implementation Details:**
- Key calls: `layout.name.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:584 (RoboCasaDatasetLoader._find_configured_appliance)`

#### `RoboCasaDatasetLoader.load_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L612-L648`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L612-L648) (37 LOC)

```python
def load_object(self, category: RoboCasaObjectCategory, instance_index: int=0) -> World
```

**Explanation:** Loads a single standalone RoboCasa kitchen object for `category` and `instance_index` by globbing `model.xml` files under `self.self_contained_object_groups`. It raises `RoboCasaObjectAssetsNotFoundError` or `RoboCasaObjectInstanceIndexError` on missing/out-of-range assets, parses the selected MJCF via `_parse_robosuite_mjcf`, and attaches object semantics.

**Contract (Docstring):** Load a single RoboCasa object as a standalone world.

**Parameters:**
- `category`: `RoboCasaObjectCategory` — The object category, a key of `robocasa.models.objects.kitchen_objects.OBJ_CATEGORIES`. RoboCasa groups its object assets by source (for example `objaverse`); only the self-contained groups listed in `self_contained_object_groups` are searched.
- `instance_index`: `int` = `0` — Which of the category's downloaded asset instances to load.

**Returns:** `World` — The loaded world, with a SemanticAnnotation attached to the object's root body.

**Implementation Details:**
- Key calls: `self._apply_object_semantics`, `_parse_robosuite_mjcf`, `MJCFParser`, `str`, `len`, `RoboCasaObjectInstanceIndexError`, `RoboCasaObjectAssetsNotFoundError`, `sorted`, `(objects_directory / group).glob`
- Raises: `RoboCasaObjectAssetsNotFoundError`; `RoboCasaObjectInstanceIndexError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:328 (_spawn_robot_and_prepare_pick_up)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_loader.py:64 (test_load_object)`, `test/semantic_digital_twin_test/test_robocasa/test_loader.py:75 (test_load_object_from_group_without_objaverse_assets)`

#### `RoboCasaDatasetLoader._apply_kitchen_appliance_semantics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L650-L668`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L650-L668) (19 LOC)

```python
def _apply_kitchen_appliance_semantics(self, world: World, kitchen_appliances: dict[str, Any]) -> None
```

**Explanation:** Attach a SemanticAnnotation to the root body of each kitchen appliance, using
the appliance annotator where the appliance's category matches a known
SemanticAnnotation subclass, and falling back to
NaturalLanguageWithTypeDescription otherwise.

**Parameters:**
- `world`: `World` — The world the appliances were parsed into.
- `kitchen_appliances`: `dict[str, Any]` — Mapping from appliance name to the RoboCasa `Fixture` instance it was built from.

**Returns:** `None`

**Implementation Details:**
- Key calls: `kitchen_appliances.items`, `self._find_body`, `_category_from_class_name`, `type`, `self._attach_semantic_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:304 (RoboCasaDatasetLoader.load_kitchen)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:390 (RoboCasaDatasetLoader.load_task_from_environment)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:554 (RoboCasaDatasetLoader.load_kitchen_appliance)`

#### `RoboCasaDatasetLoader._apply_object_semantics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L670-L686`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L670-L686) (17 LOC)

```python
def _apply_object_semantics(self, world: World, category: RoboCasaObjectCategory) -> None
```

**Explanation:** Attach a SemanticAnnotation to the root body of a loaded object.

The object's own body is the first body in the world with collision geometry:
`semantic_digital_twin.adapters.mjcf.MJCFParser.create_world` always creates an empty placeholder root body named after the
MJCF worldbody, distinct from the loaded content.

**Parameters:**
- `world`: `World` — The world the object was parsed into.
- `category`: `RoboCasaObjectCategory` — The RoboCasa object category the object belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._attach_semantic_annotation`, `RoboCasaObjectHasNoCollisionError`
- Raises: `RoboCasaObjectHasNoCollisionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:647 (RoboCasaDatasetLoader.load_object)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:242 (test_apply_object_semantics_annotates_body_with_collision_not_root)`

#### `RoboCasaDatasetLoader._attach_semantic_annotation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L688-L713`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L688-L713) (26 LOC)

```python
def _attach_semantic_annotation(self, world: World, body: Body, category: str) -> None
```

**Explanation:** Resolves `category` against `kitchen_appliance_annotator` or `object_annotator` and adds the matching `SemanticAnnotation` (falling back to `NaturalLanguageWithTypeDescription`) to `body` inside `world.modify_world()`, then recurses into child bodies via `_attach_sub_part_annotations`.

**Contract (Docstring):** Attach the SemanticAnnotation matching `category` to `body`, falling back to
NaturalLanguageWithTypeDescription if no matching SemanticAnnotation subclass is
known, and attaching any handle/door/drawer sub-part annotations found under
`body`.

**Parameters:**
- `world`: `World` — The world `body` belongs to.
- `body`: `Body` — The body to annotate.
- `category`: `str` — The RoboCasa appliance or object category of `body`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `annotation_class`, `NaturalLanguageWithTypeDescription`, `world.add_semantic_annotation`, `self._attach_sub_part_annotations`, `self.kitchen_appliance_annotator.resolve`, `self.object_annotator.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:525 (RoboCasaDatasetLoader._apply_task_object_semantics)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:668 (RoboCasaDatasetLoader._apply_kitchen_appliance_semantics)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:686 (RoboCasaDatasetLoader._apply_object_semantics)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:169 (test_attach_semantic_annotation_uses_kitchen_appliance_resolver)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:183 (test_attach_semantic_annotation_falls_back_to_natural_language)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:200 (test_attach_semantic_annotation_attaches_door_and_handle_sub_parts)`

#### `RoboCasaDatasetLoader._attach_sub_part_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L715-L751`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L715-L751) (37 LOC)

```python
def _attach_sub_part_annotations(self, world: World, parent_annotation: SemanticAnnotation, parent_body: Body) -> None
```

**Explanation:** Recursively walks `parent_body.child_kinematic_structure_entities` to attach `Handle`, `Door`, and `Drawer` semantic annotations based on lowercased body names (`handle`, `door`, `drawer`) whenever the enclosing `parent_annotation` implements `HasHandle`, `HasDoors`, or `HasDrawers`, nesting sub-parts under their nearest enclosing annotation.

**Contract (Docstring):** Attach the handle, door and drawer bodies under `parent_body`, recognised by
RoboCasa's body-naming convention, as parts of the nearest enclosing annotation,
so that a handle inside a door becomes a part of the door, not of the cabinet.

**Parameters:**
- `world`: `World` — The world `parent_body` belongs to.
- `parent_annotation`: `SemanticAnnotation` — The SemanticAnnotation of `parent_body` to attach newly found direct sub-parts to.
- `parent_body`: `Body` — The body to search direct children of for sub-part bodies.

**Returns:** `None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `child_body.name.name.lower`, `Handle`, `world.add_semantic_annotation`, `parent_annotation.add`, `Door`, `Drawer`, `self._attach_sub_part_annotations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:713 (RoboCasaDatasetLoader._attach_semantic_annotation)`

#### `RoboCasaDatasetLoader._find_body`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:L754-L774`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py#L754-L774) (21 LOC)

```python
@staticmethod
def _find_body(world: World, name: str) -> Body | None
```

**Explanation:** Look up a body by name, returning None instead of raising if it is not present.

Falls back to the first body whose name starts with `name` if no exact match
exists, since robosuite may rename a merged object's root body (for example to
`f"{name}_main"`).

**Parameters:**
- `world`: `World` — The world to search.
- `name`: `str` — The name of the body to look up.

**Returns:** `Body | None` — The body, or None if no matching body exists in the world.

**Implementation Details:**
- Key calls: `body.name.name.startswith`, `world.get_body_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:522 (RoboCasaDatasetLoader._apply_task_object_semantics)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:664 (RoboCasaDatasetLoader._apply_kitchen_appliance_semantics)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:222 (test_find_body_returns_none_for_missing_body)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:230 (test_find_body_falls_back_to_prefix_match)`
