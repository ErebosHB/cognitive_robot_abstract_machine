[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.robocasa_dataset.region_extraction`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py) (278 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PlacementSamplerRegion`/`PlacementSamplerRegionReader` and `GripperExclusionZoneData`/`GripperExclusionZoneReader` to extract geometric ground-truth placement areas and gripper exclusion spheres from reset RoboCasa environments and attach them as `World` `Region`s.

> **Module docstring:** This module reads geometric ground truth that only exists as RoboCasa's own runtime
state -- a placement sampler's resolved rectangle, a success condition's gripper
exclusion zone -- and attaches it to a `semantic_digital_twin.world.World` as a
`semantic_digital_twin.world_description.world_entity.Region` carrying a
`semantic_digital_twin.semantic_annotations.semantic_annotations.PlacementArea`
or
`semantic_digital_twin.semantic_annotations.semantic_annotations.GripperExclusionZone`
annotation, so both the shape and what it means to the task live in the same model as
everything else the world already represents, instead of a parallel, adapter specific
format.

Unlike `semantic_digital_twin.adapters.robocasa_dataset.loader.RoboCasaDatasetLoader`,
this module does not know which tasks or bodies are of interest: it is handed an already
resolved value (a sampler, or a body name and a radius) and turns it into an annotated
Region. Deciding which values are worth reading is left to the caller.

## Contents

- **Classes:** [`PlacementSamplerRegion`](#class-placementsamplerregion) (1 methods), [`PlacementSamplerRegionReader`](#class-placementsamplerregionreader) (2 methods), [`GripperExclusionZoneData`](#class-gripperexclusionzonedata) (1 methods), [`GripperExclusionZoneReader`](#class-gripperexclusionzonereader) (1 methods)

## Classes

### Class `PlacementSamplerRegion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L39-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L39-L115) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 6 prod, 0 test

The rectangle a RoboCasa placement sampler resolves for one object, read from its
sampler parameters rather than reconstructed from the task's source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `PrefixedName` | *(required)* | Name the attached Region is given. |
| `body_name` | `str` | *(required)* | Name of the body, already present in the world, this region was resolved for. |
| `local_center` | `Point3` | *(required)* | Centre of the region in the sampler's own frame, before the reference rotation and translation are applied. |
| `world_T_sampler` | `HomogeneousTransformationMatrix` | *(required)* | Pose of the sampler's frame in world coordinates. |
| `width` | `float` | *(required)* | Extent of the region along the sampler's own x axis. |
| `depth` | `float` | *(required)* | Extent of the region along the sampler's own y axis. |
| `thickness` | `float` | `0.01` | Vertical extent given to the region's box.  A placement region is a horizontal rectangle rather than a volume, so it has no thickness of its own. A box needs one to have a non zero volume, and this is thin enough relative to the surveyed regions to leave the represented area effectively unchanged. |

#### `PlacementSamplerRegion.attach_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L86-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L86-L115) (30 LOC)

```python
def attach_to(self, world: World) -> PlacementArea
```

**Explanation:** Materializes a `PlacementSamplerRegion` in `world` as a `Box`-shaped `Region` connected to `world.root` by a `FixedConnection` at `self.world_T_sampler`, and attaches a `PlacementArea` semantic annotation referencing `world.get_body_by_name(self.body_name)`.

**Parameters:**
- `world`: `World` — The world to attach the region to, connected to its root at this region's resolved world pose.

**Returns:** `PlacementArea` — The attached region's semantic annotation, recording which object it was resolved for.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_connection`, `world.add_semantic_annotation`, `PlacementArea`, `world.get_body_by_name`, `FixedConnection`, `HomogeneousTransformationMatrix`, `self.world_T_sampler.to_np`, `Region.from_shape_collection`, `ShapeCollection` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:191 (PlacementRegionAttacher.attach)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:59 (test_placement_sampler_regions_are_annotated_and_attached_at_their_resolved_pose)`

### Class `PlacementSamplerRegionReader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L119-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L119-L191) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Reads the placement regions a reset RoboCasa environment's samplers resolved.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sampler_suffix` | `str` | `'_Sampler'` | Suffix RoboCasa appends to an object's name when it names that object's sampler. |

#### `PlacementSamplerRegionReader.read_all`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L129-L155`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L129-L155) (27 LOC)

```python
def read_all(self, environment: Any, name_prefix: str) -> list[PlacementSamplerRegion]
```

**Explanation:** Extracts all non-degenerate `PlacementSamplerRegion`s from a reset RoboCasa `environment.placement_initializer.samplers`, matching each sampler name (minus `self.sampler_suffix`) to an environment object with `get_bbox_points` and delegating extraction to `read_one`.

**Parameters:**
- `environment`: `Any` — A reset RoboCasa/robosuite task environment.
- `name_prefix`: `str` — Prefix the attached regions' names are given, so regions read from different tasks or resets stay distinguishable.

**Returns:** `list[PlacementSamplerRegion]` — One entry per object with a known footprint whose sampler resolved a non degenerate region.

**Implementation Details:**
- Key calls: `environment.placement_initializer.samplers.items`, `len`, `environment.objects.get`, `hasattr`, `self.read_one`, `regions.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:177 (PlacementRegionAttacher.run_task)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:284 (PlacementRegionFidelityMeasurer.run_task)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:53 (test_placement_sampler_regions_are_annotated_and_attached_at_their_resolved_pose)`

#### `PlacementSamplerRegionReader.read_one`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L158-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L158-L191) (34 LOC)

```python
@staticmethod
def read_one(sampler: Any, name_prefix: str, object_name: str, body_name: str) -> PlacementSamplerRegion | None
```

**Explanation:** Converts a single robosuite placement `sampler` into a `PlacementSamplerRegion` using its `x_range`, `y_range`, `reference_pos`, and `reference_rot`, returning `None` if the resolved width or depth is non-positive.

**Parameters:**
- `sampler`: `Any` — The sampler an environment built for an object.
- `name_prefix`: `str` — Prefix the attached region's name is given.
- `object_name`: `str` — Name the environment gave the object.
- `body_name`: `str` — Name of the object's root body in the world.

**Returns:** `PlacementSamplerRegion | None` — The region's data, or `None` when the sampler resolved a degenerate (zero area) region.

**Implementation Details:**
- Key calls: `PlacementSamplerRegion`, `PrefixedName`, `Point3`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:150 (PlacementSamplerRegionReader.read_all)`

### Class `GripperExclusionZoneData`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L195-L251`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L195-L251) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 0 test

A ball around a body's position that a task's success condition requires the gripper
to stay outside of, read from a live environment rather than reconstructed from a
task's source.

The admissible region this describes is this ball's complement, not the ball
itself: unlike a placement region, what a success condition states directly is the
excluded volume, and the space the gripper may occupy is everything else in the
world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `PrefixedName` | *(required)* | Name the attached Region is given. |
| `body_name` | `str` | *(required)* | Name of the body, already present in the world, the gripper must stay away from. |
| `center` | `Point3` | *(required)* | World coordinates of the body at the moment the zone was resolved. |
| `radius` | `float` | *(required)* | Distance from the centre the gripper must stay beyond. |

#### `GripperExclusionZoneData.attach_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L227-L251`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L227-L251) (25 LOC)

```python
def attach_to(self, world: World) -> GripperExclusionZone
```

**Explanation:** Materializes a `GripperExclusionZoneData` sphere in `world` as a `Region` fixed to `world.root` at `self.center` with `self.radius`, and registers a `GripperExclusionZone` semantic annotation linking it to `world.get_body_by_name(self.body_name)`.

**Parameters:**
- `world`: `World` — The world to attach the zone to, connected to its root at this zone's resolved world position.

**Returns:** `GripperExclusionZone` — The attached region's semantic annotation, recording which object the gripper is being kept away from.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_connection`, `world.add_semantic_annotation`, `GripperExclusionZone`, `world.get_body_by_name`, `FixedConnection`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Region.from_shape_collection`, `ShapeCollection`, `Sphere`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:458 (ForbiddenZoneAttacher.attach)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:59 (test_placement_sampler_regions_are_annotated_and_attached_at_their_resolved_pose)`, `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:92 (test_gripper_exclusion_zone_is_annotated_and_attached_at_the_bodys_resolved_position)`

### Class `GripperExclusionZoneReader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L255-L278`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L255-L278) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Reads a gripper exclusion zone from a reset RoboCasa environment.

#### `GripperExclusionZoneReader.read`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:L261-L278`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py#L261-L278) (18 LOC)

```python
@staticmethod
def read(environment: Any, name_prefix: str, object_name: str, radius: float) -> GripperExclusionZoneData
```

**Explanation:** Reads the current MuJoCo world position (`environment.sim.data.body_xpos`) of `object_name` from a reset RoboCasa `environment` and returns a `GripperExclusionZoneData` centered on that body with the specified `radius`.

**Parameters:**
- `environment`: `Any` — A reset RoboCasa/robosuite task environment.
- `name_prefix`: `str` — Prefix the attached region's name is given.
- `object_name`: `str` — Name the environment gave the object the gripper must stay away from.
- `radius`: `float` — Distance from the body's centre the gripper must stay beyond.

**Returns:** `GripperExclusionZoneData` — The zone's data, centred on the body's resolved position.

**Implementation Details:**
- Key calls: `GripperExclusionZoneData`, `PrefixedName`, `Point3`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:439 (ForbiddenZoneAttacher.run_task)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:89 (test_gripper_exclusion_zone_is_annotated_and_attached_at_the_bodys_resolved_position)`
