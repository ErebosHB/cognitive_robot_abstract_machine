[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.random_events_experiments.robocasa_set_export`

- **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py) (863 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 11 classes, 3 top-level functions, 20 total functions/methods (20 active, 0 test-only, 0 unreferenced)

## Overview

Exports RoboCasa's ground-truth task constraints across five tracks for curated kitchen tasks: placement regions attached as `semantic_digital_twin` `Region`s (`PlacementRegionAttacher`), oriented-rectangle vs. axis-aligned `random_events` IoU fidelity (`PlacementRegionFidelityMeasurer`), spherical gripper exclusion zones (`ForbiddenZoneAttacher`), physical door joint open/closed intervals (`ScalarStateExporter`), and flattened discrete fixture states (`SymbolicStateExporter`). Writes JSON manifests and Typst figures for each track (`main`).

> **Module docstring:** Exports RoboCasa's ground truth of what a scene or a task admits, for a curated set of
tasks: placement regions and gripper exclusion zones as regions of a world, joint openness
and device state as plain intervals and values. For a placement region it measures how
much of its oriented rectangle its axis-aligned bounding box captures.

## Contents

- **Top-Level Functions:** [`write_manifest`](#write_manifest), [`as_json_value`](#as_json_value), [`main`](#main)
- **Classes:** [`AttachedPlacementRegion`](#class-attachedplacementregion) (0 methods), [`PlacementRegionAttacher`](#class-placementregionattacher) (3 methods), [`PlacementRegionFidelity`](#class-placementregionfidelity) (0 methods), [`PlacementRegionFidelityMeasurer`](#class-placementregionfidelitymeasurer) (3 methods), [`AttachedForbiddenZone`](#class-attachedforbiddenzone) (0 methods), [`ForbiddenZoneAttacher`](#class-forbiddenzoneattacher) (3 methods), [`JointOpennessInterval`](#class-jointopennessinterval) (0 methods), [`ScalarStateExporter`](#class-scalarstateexporter) (3 methods), [`StateValueKind`](#class-statevaluekind) (0 methods), [`DiscreteFixtureState`](#class-discretefixturestate) (0 methods), [`SymbolicStateExporter`](#class-symbolicstateexporter) (5 methods)

## Top-Level Functions

### `write_manifest`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L764-L777`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L764-L777) (14 LOC)

```python
def write_manifest(records: list[ExperimentResult], output_directory: pathlib.Path, file_name: str) -> pathlib.Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `records`: `list[ExperimentResult]` — The exported records to summarise.
- `output_directory`: `pathlib.Path` — Directory the manifest is written to.
- `file_name`: `str` — Name of the manifest file.

**Returns:** `pathlib.Path` — Path the manifest was written to.

**Implementation Details:**
- Key calls: `manifest_path.write_text`, `json.dumps`, `as_json_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:805 (main)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:817 (main)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:830 (main)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:841 (main)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:853 (main)`

### `as_json_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L780-L793`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L780-L793) (14 LOC)

```python
def as_json_value(value: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value that may contain enum members or numpy scalars, neither of which `json` can serialise on its own.

**Returns:** `Any` — The value with every enum member replaced by its name and every numpy scalar replaced by the native Python value it holds.

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `as_json_value`, `value.items`, `value.item`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:775 (write_manifest)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L796-L859`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L796-L859) (64 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.random_events_experiments.robocasa_set_export`) that runs all five RoboCasa ground-truth export tracks (`PlacementRegionAttacher`, `PlacementRegionFidelityMeasurer`, `ForbiddenZoneAttacher`, `ScalarStateExporter`, `SymbolicStateExporter`), saves per-track JSON manifests under `robocasa_set_export_output/`, and prints five captioned Typst figures.

**Contract (Docstring):** Exports each track of RoboCasa's ground truth for the surveyed tasks, printing a
table per track and recording its rows alongside.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(ExperimentsTable(device_states)).render_figure`, `TypstRenderer`, `ExperimentsTable`, `len`, `write_manifest`, `SymbolicStateExporter(task_fixture_attribute=TASK_FIXTURE_ATTRIBUTE).export`, `SymbolicStateExporter`, `TypstRenderer(ExperimentsTable(joint_intervals)).render_figure`, `ScalarStateExporter(task_names=JOINT_STATE_TASKS).export` (+12 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:863 (<module>)`

## Classes

### Class `AttachedPlacementRegion`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L99-L138`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L99-L138) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

One placement region attached to a task's world as a Region, with the summary
statistics used to sanity check the attachment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task` | `str` | *(required)* | Task the region belongs to. |
| `object_name` | `str` | *(required)* | Name the scene gave the object the region was resolved for. |
| `width` | `float` | *(required)* | Extent of the region along the sampler's own x axis. |
| `depth` | `float` | *(required)* | Extent of the region along the sampler's own y axis. |
| `world_x` | `float` | *(required)* | World x coordinate the region was attached at. |
| `world_y` | `float` | *(required)* | World y coordinate the region was attached at. |
| `world_z` | `float` | *(required)* | World z coordinate the region was attached at. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PlacementRegionAttacher`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L142-L201`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L142-L201) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Reads the placement regions a set of RoboCasa tasks resolve and attaches each as a
Region to that task's own world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_names` | `list[str]` | *(required)* | Tasks to instantiate. |

#### `PlacementRegionAttacher.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L153-L161`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L153-L161) (9 LOC)

```python
def run(self) -> list[AttachedPlacementRegion]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[AttachedPlacementRegion]` — One entry per attached region, across every task.

**Implementation Details:**
- Key calls: `records.extend`, `self.run_task`, `RoboCasaDatasetLoader`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:804 (main)`

#### `PlacementRegionAttacher.run_task`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L163-L182`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L163-L182) (20 LOC)

```python
def run_task(self, loader: RoboCasaDatasetLoader, task_name: str) -> list[AttachedPlacementRegion]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `loader`: `RoboCasaDatasetLoader` — Loader used to build the task's environment and parse its world.
- `task_name`: `str` — Task to instantiate.

**Returns:** `list[AttachedPlacementRegion]` — One entry per region the task resolved.

**Implementation Details:**
- Key calls: `environment.close`, `self.attach`, `PlacementSamplerRegionReader().read_all`, `PlacementSamplerRegionReader`, `loader.load_task_from_environment`, `loader.build_task_environment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:160 (PlacementRegionAttacher.run)`

#### `PlacementRegionAttacher.attach`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L185-L201`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L185-L201) (17 LOC)

```python
@staticmethod
def attach(world, region_data: PlacementSamplerRegion) -> AttachedPlacementRegion
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world` — The task's world to attach the region to.
- `region_data`: `PlacementSamplerRegion` — The region to attach.

**Returns:** `AttachedPlacementRegion` — The attached region's summary statistics.

**Implementation Details:**
- Key calls: `AttachedPlacementRegion`, `float`, `region_data.attach_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:180 (PlacementRegionAttacher.run_task)`

### Class `PlacementRegionFidelity`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L205-L245`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L205-L245) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

How closely a placement region's axis-aligned random_events representation matches
the oriented rectangle RoboCasa actually resolved, measured by intersection over
union.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task` | `str` | *(required)* | Task the region belongs to. |
| `object_name` | `str` | *(required)* | Name the scene gave the object the region was resolved for. |
| `dimensions` | `int` | *(required)* | Number of variables the random_events representation spans. |
| `simple_set_count` | `int` | *(required)* | Number of simple sets composing the random_events representation. |
| `intersection_over_union` | `float` | *(required)* | Volume of the region's oriented footprint divided by the volume of its axis-aligned random_events representation.  The oriented footprint is always fully contained in its own axis-aligned bounding box, so the intersection is the footprint's own volume and the union is the bounding box's volume. |
| `duration` | `float` | *(required)* | Time, in seconds, spent building the representation and computing the measure. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PlacementRegionFidelityMeasurer`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L249-L354`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L249-L354) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Measures how faithfully an axis-aligned random_events representation captures the
oriented rectangle a RoboCasa placement sampler resolved, via intersection over
union.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_names` | `list[str]` | *(required)* | Tasks to instantiate. |

#### `PlacementRegionFidelityMeasurer.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L261-L269`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L261-L269) (9 LOC)

```python
def run(self) -> list[PlacementRegionFidelity]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[PlacementRegionFidelity]` — One entry per placement region the tasks resolved.

**Implementation Details:**
- Key calls: `records.extend`, `self.run_task`, `RoboCasaDatasetLoader`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:814 (main)`

#### `PlacementRegionFidelityMeasurer.run_task`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L271-L289`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L271-L289) (19 LOC)

```python
def run_task(self, loader: RoboCasaDatasetLoader, task_name: str) -> list[PlacementRegionFidelity]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `loader`: `RoboCasaDatasetLoader` — Loader used to build the task's environment.
- `task_name`: `str` — Task to instantiate.

**Returns:** `list[PlacementRegionFidelity]` — One entry per placement region the task resolved.

**Implementation Details:**
- Key calls: `environment.close`, `self.measure`, `PlacementSamplerRegionReader().read_all`, `PlacementSamplerRegionReader`, `loader.build_task_environment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:268 (PlacementRegionFidelityMeasurer.run)`

#### `PlacementRegionFidelityMeasurer.measure`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L292-L354`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L292-L354) (63 LOC)

```python
@staticmethod
def measure(region: PlacementSamplerRegion) -> PlacementRegionFidelity
```

**Explanation:** Computes the axis-aligned `random_events` bounding representation of an oriented RoboCasa `PlacementSamplerRegion` and its intersection-over-union fidelity. Transforms all 8 local cuboid corners into world coordinates via `region.world_T_sampler.dot(corner)`, builds a closed 3D `SimpleEvent` over `SpatialVariables.x/y/z`, divides the oriented footprint volume (`width * depth * thickness`) by the world AABB volume, and returns a timed `PlacementRegionFidelity` row.

**Parameters:**
- `region`: `PlacementSamplerRegion` — The placement region to measure the fidelity of.

**Returns:** `PlacementRegionFidelity` — The region's random_events representation size and its intersection over union with the region's own oriented footprint.

**Implementation Details:**
- Key calls: `PlacementRegionFidelity`, `len`, `time.perf_counter`, `max`, `min`, `Event.from_simple_sets`, `SimpleEvent.from_data`, `SimpleInterval.from_data`, `float`, `region.world_T_sampler.dot` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:287 (PlacementRegionFidelityMeasurer.run_task)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:28 (test_every_query_is_measured_once_in_order)`

### Class `AttachedForbiddenZone`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L358-L392`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L358-L392) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

One gripper exclusion zone attached to a task's world as a Region, with the summary
statistics used to sanity check the attachment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task` | `str` | *(required)* | Task the zone belongs to. |
| `body_name` | `str` | *(required)* | Name of the body the gripper must stay away from. |
| `radius` | `float` | *(required)* | Distance from the centre the gripper must stay beyond. |
| `world_x` | `float` | *(required)* | World x coordinate the zone was attached at. |
| `world_y` | `float` | *(required)* | World y coordinate the zone was attached at. |
| `world_z` | `float` | *(required)* | World z coordinate the zone was attached at. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ForbiddenZoneAttacher`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L396-L466`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L396-L466) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Reads the gripper exclusion zones a set of RoboCasa tasks' success conditions
resolve and attaches each as a Region to that task's own world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_zones` | `dict[str, list[tuple[str, float]]]` | *(required)* | Tasks to instantiate, mapped to the `(body_name, threshold)` pairs their success condition checks the gripper against. |

#### `ForbiddenZoneAttacher.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L408-L416`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L408-L416) (9 LOC)

```python
def run(self) -> list[AttachedForbiddenZone]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[AttachedForbiddenZone]` — One entry per attached zone, across every task.

**Implementation Details:**
- Key calls: `self.task_zones.items`, `records.extend`, `self.run_task`, `RoboCasaDatasetLoader`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:829 (main)`

#### `ForbiddenZoneAttacher.run_task`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L418-L449`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L418-L449) (32 LOC)

```python
def run_task(self, loader: RoboCasaDatasetLoader, task_name: str, zones: list[tuple[str, float]]) -> list[AttachedForbiddenZone]
```

**Explanation:** Instantiates a RoboCasa task environment across any supported layout/style (`ALL_LAYOUTS_AND_STYLES`), loads its CRAM `World`, extracts each configured `(object_name, radius)` spherical gripper clearance zone via `GripperExclusionZoneReader.read`, attaches each as a `Region` to `task.world`, closes the environment, and returns the resulting `AttachedForbiddenZone` records.

**Parameters:**
- `loader`: `RoboCasaDatasetLoader` — Loader used to build the task's environment and parse its world.
- `task_name`: `str` — Task to instantiate.
- `zones`: `list[tuple[str, float]]` — The `(object_name, threshold)` pairs to resolve.

**Returns:** `list[AttachedForbiddenZone]` — One entry per zone the task resolved.

**Implementation Details:**
- Key calls: `environment.close`, `self.attach`, `GripperExclusionZoneReader.read`, `loader.load_task_from_environment`, `loader.build_task_environment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:415 (ForbiddenZoneAttacher.run)`

#### `ForbiddenZoneAttacher.attach`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L452-L466`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L452-L466) (15 LOC)

```python
@staticmethod
def attach(world, zone_data) -> AttachedForbiddenZone
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world` — The task's world to attach the zone to.
- `zone_data` — The zone to attach.

**Returns:** `AttachedForbiddenZone` — The attached zone's summary statistics.

**Implementation Details:**
- Key calls: `AttachedForbiddenZone`, `float`, `zone_data.attach_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:437 (ForbiddenZoneAttacher.run_task)`

### Class `JointOpennessInterval`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L470-L531`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L470-L531) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

The physical range of a fixture's door joint, with the sub intervals of it RoboCasa
treats as open and as closed. Both sides state it as a plain interval.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task` | `str` | *(required)* | Task the joint belongs to. |
| `fixture_type` | `str` | *(required)* | Class name of the fixture the joint was read from. |
| `joint_name` | `str` | *(required)* | Name MuJoCo gave the joint. |
| `physical_minimum` | `float` | *(required)* | Smallest value the joint can take. |
| `physical_maximum` | `float` | *(required)* | Largest value the joint can take. |
| `open_threshold` | `float` | *(required)* | Normalized position, read from the fixture's own `is_open` check, above which RoboCasa considers the joint open. |
| `closed_threshold` | `float` | *(required)* | Normalized position, read from the fixture's own `is_closed` check, below which RoboCasa considers the joint closed. |
| `open_minimum` | `float` | *(required)* | Smallest physical value RoboCasa still considers open. |
| `open_maximum` | `float` | *(required)* | Largest physical value the joint can take while still counting as open. |
| `closed_minimum` | `float` | *(required)* | Smallest physical value the joint can take while still counting as closed. |
| `closed_maximum` | `float` | *(required)* | Largest physical value RoboCasa still considers closed. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ScalarStateExporter`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L535-L605`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L535-L605) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Exports the physical open and closed intervals of the door joints a set of RoboCasa
tasks resolve.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_names` | `list[str]` | *(required)* | Tasks to instantiate. |

#### `ScalarStateExporter.export`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L546-L554`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L546-L554) (9 LOC)

```python
def export(self) -> list[JointOpennessInterval]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[JointOpennessInterval]` — One entry per door joint the tasks' fixtures resolved.

**Implementation Details:**
- Key calls: `records.extend`, `self.export_task`, `RoboCasaDatasetLoader`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:840 (main)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:172 (_cache_off_center_mesh)`

#### `ScalarStateExporter.export_task`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L556-L575`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L556-L575) (20 LOC)

```python
def export_task(self, loader: RoboCasaDatasetLoader, task_name: str) -> list[JointOpennessInterval]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `loader`: `RoboCasaDatasetLoader` — Loader used to build the task's environment.
- `task_name`: `str` — Task to instantiate.

**Returns:** `list[JointOpennessInterval]` — One entry per door joint the task's fixture resolved.

**Implementation Details:**
- Key calls: `environment.close`, `self.joint_interval_of`, `loader.build_task_environment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:553 (ScalarStateExporter.export)`

#### `ScalarStateExporter.joint_interval_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L578-L605`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L578-L605) (28 LOC)

```python
@staticmethod
def joint_interval_of(environment, task_name: str, fixture, joint_name: str) -> JointOpennessInterval
```

**Explanation:** Reads a door joint's physical `[minimum, maximum]` limits from MuJoCo (`sim.model.jnt_range`), inspects the default `th` parameter thresholds of `fixture.is_open` and `fixture.is_closed` via `inspect.signature`, scales those normalized thresholds into physical joint ranges (`[min + open_th * span, max]` and `[min, min + closed_th * span]`), and returns a `JointOpennessInterval`.

**Parameters:**
- `environment` — The scene the fixture was resolved in.
- `task_name`: `str` — Task the scene belongs to.
- `fixture` — The fixture the joint belongs to.
- `joint_name`: `str` — Name of the joint to read.

**Returns:** `JointOpennessInterval` — The joint's physical range and its resolved open and closed intervals.

**Implementation Details:**
- Key calls: `JointOpennessInterval`, `type`, `float`, `inspect.signature`, `environment.sim.model.joint_name2id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:571 (ScalarStateExporter.export_task)`

### Class `StateValueKind`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L608-L625`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L608-L625) | **Bases:** `enum.Enum` | **Class references:** 3 prod, 0 test

What an extracted device state value tells a candidate representation about its own
domain.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DiscreteFixtureState`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L629-L657`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L629-L657) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

One entry of a fixture's device state, as returned by its own `get_state`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task` | `str` | *(required)* | Task the fixture belongs to. |
| `fixture_type` | `str` | *(required)* | Class name of the fixture the state was read from. |
| `state_key` | `str` | *(required)* | Name RoboCasa gave this entry in the fixture's state dictionary. |
| `observed_value` | `Any` | *(required)* | Value the entry held right after the scene was reset. |
| `kind` | `StateValueKind` | *(required)* | Whether this entry's domain is established by this extractor. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SymbolicStateExporter`

**Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L661-L761`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L661-L761) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Exports the discrete device state a set of RoboCasa tasks' fixtures resolve.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_fixture_attribute` | `dict[str, str]` | *(required)* | Tasks to instantiate, mapped to the attribute their built environment exposes the relevant fixture under. |

#### `SymbolicStateExporter.export`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L672-L680`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L672-L680) (9 LOC)

```python
def export(self) -> list[DiscreteFixtureState]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[DiscreteFixtureState]` — One entry per state dictionary key the tasks' fixtures resolved.

**Implementation Details:**
- Key calls: `self.task_fixture_attribute.items`, `records.extend`, `self.export_task`, `RoboCasaDatasetLoader`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:850 (main)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:172 (_cache_off_center_mesh)`

#### `SymbolicStateExporter.export_task`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L682-L704`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L682-L704) (23 LOC)

```python
def export_task(self, loader: RoboCasaDatasetLoader, task_name: str, attribute_name: str) -> list[DiscreteFixtureState]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `loader`: `RoboCasaDatasetLoader` — Loader used to build the task's environment.
- `task_name`: `str` — Task to instantiate.
- `attribute_name`: `str` — Attribute the built environment exposes the fixture under.

**Returns:** `list[DiscreteFixtureState]` — One entry per state dictionary key the task's fixture resolved.

**Implementation Details:**
- Key calls: `environment.close`, `self.classify`, `type`, `state.items`, `self.flatten`, `self.state_of`, `getattr`, `loader.build_task_environment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:679 (SymbolicStateExporter.export)`

#### `SymbolicStateExporter.state_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L707-L719`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L707-L719) (13 LOC)

```python
@staticmethod
def state_of(fixture, environment) -> dict[str, Any]
```

**Explanation:** A fixture's `get_state` does not take the same parameters everywhere in
RoboCasa: some read the scene they were resolved in, most do not need it.

**Parameters:**
- `fixture` — The fixture to read the state of.
- `environment` — The scene the fixture was resolved in.

**Returns:** `dict[str, Any]` — The fixture's state dictionary.

**Implementation Details:**
- Key calls: `fixture.get_state`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:698 (SymbolicStateExporter.export_task)`

#### `SymbolicStateExporter.flatten`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L722-L737`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L722-L737) (16 LOC)

```python
@classmethod
def flatten(cls, state: dict[Any, Any], prefix: str='') -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `state`: `dict[Any, Any]` — A fixture's state dictionary, possibly nested (for instance one entry per slot of a multi slot appliance).
- `prefix`: `str` = `''` — Dotted path of the keys already descended into.

**Returns:** `dict[str, Any]` — The state with every nested dictionary inlined into a single level, keyed by the dotted path to each leaf value.

**Implementation Details:**
- Recursive implementation.
- Key calls: `state.items`, `str`, `isinstance`, `flattened.update`, `cls.flatten`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:698 (SymbolicStateExporter.export_task)`

#### `SymbolicStateExporter.classify`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/robocasa_set_export.py:L740-L761`](../../../../../../experiments/src/experiments/random_events_experiments/robocasa_set_export.py#L740-L761) (22 LOC)

```python
@staticmethod
def classify(task_name: str, fixture_type: str, state_key: str, value: Any) -> DiscreteFixtureState
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `task_name`: `str` — Task the fixture belongs to.
- `fixture_type`: `str` — Class name of the fixture the state was read from.
- `state_key`: `str` — Name of the state dictionary entry.
- `value`: `Any` — Value the entry held.

**Returns:** `DiscreteFixtureState` — The entry, classified by whether its domain is established.

**Implementation Details:**
- Key calls: `DiscreteFixtureState`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:700 (SymbolicStateExporter.export_task)`
