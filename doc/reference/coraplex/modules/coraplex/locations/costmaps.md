[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.locations.costmaps`

- **Source:** [`coraplex/src/coraplex/locations/costmaps.py`](../../../../../../coraplex/src/coraplex/locations/costmaps.py) (895 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 5 classes, 1 top-level functions, 26 total functions/methods (23 active, 0 test-only, 3 unreferenced)

## Overview

Implements 2D spatial costmap distributions (`Costmap`, `OccupancyCostmap`, `VisibilityCostmap`, `GaussianCostmap`, and `RingCostmap`) plus a matplotlib `plot_grid` helper. Costmaps support multiplicative composition (`merge`, `+`, `&`), connected-component segmentation (`segment_map`) with proportional budget allocation and weighted sampling without replacement, ray-cast obstacle detection and sliding-window inflation (`OccupancyCostmap`), 4-viewpoint depth-map visibility projection (`VisibilityCostmap`), and radial Gaussian rings sized to arm reach (`RingCostmap`).

> **Module docstring:** Grid maps of the floor around a target that rate each place for a task, such as being
free of obstacles, seeing the target or standing at a set distance from it.

## Contents

- **Top-Level Functions:** [`plot_grid`](#plot_grid)
- **Classes:** [`Costmap`](#class-costmap) (11 methods), [`OccupancyCostmap`](#class-occupancycostmap) (6 methods), [`VisibilityCostmap`](#class-visibilitycostmap) (3 methods), [`GaussianCostmap`](#class-gaussiancostmap) (2 methods), [`RingCostmap`](#class-ringcostmap) (3 methods)

## Top-Level Functions

### `plot_grid`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L880-L895`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L880-L895) (16 LOC)

```python
def plot_grid(data: np.ndarray) -> None
```

**Explanation:** An auxiliary method only used for debugging, it will plot a 2D numpy array using MatplotLib.

**Parameters:**
- `data`: `np.ndarray`

**Returns:** `None`

**Implementation Details:**
- Key calls: `plt.show`, `plt.tick_params`, `axes.set_yticks`, `np.arange`, `axes.set_xticks`, `axes.imshow`, `plt.subplots`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `Costmap`

**Source:** [`coraplex/src/coraplex/locations/costmaps.py:L43-L349`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L43-L349) | **Bases:** `Location` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 2 test

The base class of all Costmaps.
Costmaps describe regions in the world that are suitable for a certaint task.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `resolution` | `float` | *(required)* | The distance in metre in the real-world which is represented by a single entry in the locations. |
| `height` | `int \| None` | `field(kw_only=True, default=None)` | Height of the locations. |
| `width` | `int \| None` | `field(kw_only=True, default=None)` | Width of the locations. |
| `origin` | `Pose` | `field(kw_only=True, default_factory=Pose)` | Origin pose of the locations. |
| `map` | `np.ndarray` | `field(default_factory=lambda: np.zeros((10, 10)), kw_only=True)` | Numpy array to save the locations distribution  Costmaps represent the 2D distribution in a numpy array where axis 0 is the X-Axis of the coordinate system and axis 1  is the Y-Axis of the coordinate system. An increase in the index of the axis of the numpy array corresponds to an increase in the  value of the spatial axis. The factor by how the value of the index of the numpy corresponds to the spatial coordinate  system is given by the resolution.   Furthermore, there is a difference in the origin of the two representations while the numpy arrays start from the top left  corner, the origin given as Pose is placed in the middle of the array. The locations is build around the origin and  since the array start from 0, 0 in the corner this conversion is necessary.               y-axis      0, 10     0,0 ------------------         ------------------         ------------------ x-axis  ------------------         ------------------         ------------------   10, 0 ------------------ |
| `world` | `World` | *(required)* | The world from which this locations was created. |
| `seed` | `int \| None` | `field(default=None, kw_only=True)` | Seed of the sampling, so a run can be repeated; `None` samples afresh each time. |
| `visualization_ids` | `list[int]` | `field(default_factory=list, init=False)` |  |

#### `Costmap.close_visualization`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L99-L105`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L99-L105) (7 LOC)

```python
def close_visualization(self) -> None
```

**Explanation:** Removes the visualization from the World.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.visualization_ids`
- Key calls: `self.world.remove_visual_object`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Costmap.merge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L107-L160`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L107-L160) (54 LOC)

```python
def merge(self, *, other: Costmap) -> Costmap
```

**Explanation:** Combines this costmap with `other` via element-wise multiplication on cells where both maps are strictly positive (`np.logical_and(self.map > 0, other.map > 0)`), then normalizes by the maximum non-zero value (logging a warning if the intersection is empty). Validates matching dimensions, origin XY and rotation matrix (`np.allclose`), `resolution`, and `world` identity (raising `ValueError` on mismatch), and preserves `self.number_of_samples` and `self.seed` on the returned `Costmap`.

**Contract (Docstring):** Merges the values of two locations and returns a new locations that has for
every cell the merged values of both inputs. To merge two locations they
need to fulfill 3 constrains:

1. They need to have the same size
2. They need to have the same x and y coordinates in the origin
3. They need to have the same resolution

If any of these constrains is not fulfilled a ValueError will be raised.

**Parameters:**
- `other`: `Costmap` — The other locations with which this locations should be merged.

**Returns:** `Costmap` — A new locations that contains the merged values, carrying this map's `number_of_samples` and `seed`.

**Implementation Details:**
- Key calls: `Costmap`, `(new_map / np.max(new_map)).reshape`, `np.max`, `new_map.reshape`, `logger.warning`, `np.logical_and`, `np.zeros`, `ValueError`, `np.allclose`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:171 (Costmap.__add__)`, `coraplex/src/coraplex/locations/costmaps.py:181 (Costmap.__and__)`

#### `Costmap.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L162-L175`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L162-L175) (14 LOC)

```python
def __add__(self, other: Costmap) -> Costmap
```

**Explanation:** Overloading of the "+" operator for merging of Costmaps. Furthermore, checks if 'other' is actual a Costmap and
raises a ValueError if this is not the case. Please check `Costmap.merge` for further information of merging.

**Parameters:**
- `other`: `Costmap` — Another Costmap

**Returns:** `Costmap` — A new Costmap that contains the merged values from this Costmap and the other Costmap

**Implementation Details:**
- Key calls: `isinstance`, `self.merge`, `ValueError`, `type`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Costmap.__and__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L177-L181`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L177-L181) (5 LOC)

```python
def __and__(self, other: Costmap) -> Costmap
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Costmap`

**Returns:** `Costmap` — This map and *other* combined, as `merge` combines them.

**Implementation Details:**
- Key calls: `self.merge`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Costmap.candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L183-L184`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L183-L184) (2 LOC)

```python
def candidates(self) -> Iterator[Pose2D]
```

**Explanation (Inherited from `coraplex.locations.base.Location.candidates`):** Sample pose candidates from this location, `number_of_samples` of them.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Iterator[Pose2D]` — The pose candidates, in the order they should be tried.

**Implementation Details:**
- Key calls: `self.sample`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.locations.base.Location.candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 12)
- Overrides: `coraplex.locations.base.Location.candidates`
- Test references: `test/coraplex_test/test_costmaps.py:247 (test_position_generation)`, `test/coraplex_test/test_costmaps.py:293 (test_sample_x_axis)`, `test/coraplex_test/test_costmaps.py:314 (test_sample_x_axis_offset)`, `test/coraplex_test/test_costmaps.py:336 (test_sample_x_axis_offset_non_id)`, `test/coraplex_test/test_costmaps.py:369 (test_sample_to_pose_gau)` (+7 more)

#### `Costmap.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L186-L208`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L186-L208) (23 LOC)

```python
def sample(self, *, number_of_samples: int, seed: int | None=None) -> Iterator[Pose2D]
```

**Explanation:** Sample pose candidates from this map.

The sample count is capped at the number of entries this map holds, and every
candidate faces this map's origin.

**Parameters:**
- `number_of_samples`: `int` — How many candidates to sample.
- `seed`: `int | None` = `None` — Fixes the sampling, or `None` to sample afresh.

**Returns:** `Iterator[Pose2D]` — The candidate poses, in the order they should be tried.

**Implementation Details:**
- Key calls: `self._sample`, `min`, `np.random.default_rng`, `NonPositiveLimitValue`
- Raises: `NonPositiveLimitValue` (If asked for fewer than one candidate.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 14)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:184 (Costmap.candidates)`, `coraplex/src/coraplex/locations/locations.py:76 (CostmapLocation.candidates)`
- Test references: `test/coraplex_test/test_costmaps.py:223 (test_a_reachability_map_rates_only_the_side_the_robot_can_reach_from)`, `test/coraplex_test/test_costmaps.py:554 (_stand_off_distances)`, `test/coraplex_test/test_costmaps.py:631 (test_how_many_candidates_to_sample_is_the_callers_to_say)`, `test/coraplex_test/test_costmaps.py:632 (test_how_many_candidates_to_sample_is_the_callers_to_say)`, `test/coraplex_test/test_costmaps.py:648 (test_a_sampled_candidate_faces_the_maps_origin)` (+9 more)

#### `Costmap._orientation_facing_origin`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L210-L227`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L210-L227) (18 LOC)

```python
def _orientation_facing_origin(self, *, position: Point3) -> Quaternion
```

**Explanation:** The orientation a candidate sampled at the given position is offered with.

A candidate faces this map's origin, so that whatever the map was built around
is in front of the robot standing there.

**Parameters:**
- `position`: `Point3` — Where the candidate lies, in world frame.

**Returns:** `Quaternion` — The orientation for that candidate.

**Implementation Details:**
- Key calls: `RotationMatrix.from_rpy`, `np.arctan2`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:318 (Costmap._sample)`
- Test references: `test/coraplex_test/test_costmaps.py:670 (test_a_candidate_faces_the_maps_origin_from_every_side)`, `test/coraplex_test/test_costmaps.py:689 (test_a_candidate_at_the_maps_origin_still_has_an_orientation)`

#### `Costmap._budget_per_segment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L229-L255`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L229-L255) (27 LOC)

```python
def _budget_per_segment(self, *, segments: list[np.ndarray], number_of_samples: int) -> list[int]
```

**Explanation:** Distributes a total `number_of_samples` budget across connected costmap `segments` in proportion to each segment's summed ratings while capping every segment at its number of non-zero cells (`capacities`). Any leftover samples from flooring or capped segments are allocated greedily to the highest-rated segments first (relying on `segment_map`'s descending sort order) up to their remaining capacities.

**Contract (Docstring):** Split a sample budget over this map's segments in proportion to their summed
ratings; what a segment cannot take goes to the best rated segments that can.

**Parameters:**
- `segments`: `list[np.ndarray]` — This map's segments, the best rated first.
- `number_of_samples`: `int` — How many candidates the whole map was asked for.

**Returns:** `list[int]` — How many to sample from each segment, in the order they were given.

**Implementation Details:**
- Key calls: `budgets.tolist`, `enumerate`, `min`, `int`, `budgets.sum`, `np.minimum`, `np.floor(shares).astype`, `np.floor`, `ratings.sum`, `ratings.any` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:295 (Costmap._sample)`
- Test references: `test/coraplex_test/test_costmaps.py:770 (test_what_a_full_segment_cannot_take_goes_to_the_next)`

#### `Costmap._pick_entries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L257-L278`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L257-L278) (22 LOC)

```python
def _pick_entries(self, *, ratings: NDArray[np.float64], count: int, random_generator: np.random.Generator) -> NDArray[np.intp]
```

**Explanation:** Draw entries without repetition, each with a probability proportional to its
rating; entries rated zero are never drawn.

**Parameters:**
- `ratings`: `NDArray[np.float64]` — The flattened map, one rating per entry.
- `count`: `int` — How many entries to pick at most.
- `random_generator`: `np.random.Generator` — The source of randomness to sample from.

**Returns:** `NDArray[np.intp]` — The indices to offer, in the order they should be offered.

**Implementation Details:**
- Key calls: `random_generator.choice`, `ratings.sum`, `np.empty`, `min`, `int`, `np.count_nonzero`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:299 (Costmap._sample)`

#### `Costmap._sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L280-L321`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L280-L321) (42 LOC)

```python
def _sample(self, *, number_of_samples: int, random_generator: np.random.Generator) -> Iterator[Pose2D]
```

**Explanation:** Generator that yields up to `number_of_samples` `Pose2D` candidates distributed across all connected components from `self.segment_map()`. For each segment it draws grid indices without replacement weighted by cell rating via `_pick_entries`, converts `(row, col)` indices relative to the grid center into world-frame XY offsets scaled by `self.resolution` added to `self.origin.position`, and orients every pose toward `self.origin` via `_orientation_facing_origin`.

**Contract (Docstring):** Sample candidates, the given number of them spread over this map's segments.

:Yield: A candidate pose.

**Parameters:**
- `number_of_samples`: `int` — How many candidates to sample, no more than this map holds.
- `random_generator`: `np.random.Generator` — The source of randomness to sample with.

**Returns:** `Iterator[Pose2D]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `zip`, `self._pick_entries`, `segmented_map.flatten`, `np.column_stack`, `np.unravel_index`, `np.array`, `Vector3`, `Pose2D.from_pose`, `Pose`, `self._orientation_facing_origin` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:205 (Costmap.sample)`

#### `Costmap.segment_map`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L323-L349`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L323-L349) (27 LOC)

```python
def segment_map(self) -> list[NDArray[np.float64]]
```

**Explanation:** Partitions `self.map` into isolated 8-connected components using `skimage.measure.label(..., connectivity=2)` on a binarized non-zero mask. For each label it extracts a masked copy of the original continuous ratings, sorts the resulting component arrays in descending order of peak rating (`np.max(segment)`), and returns `[self.map]` directly when the map is entirely zero.

**Contract (Docstring):** Finds partitions in the locations and isolates them, a partition is a number of entries in the locations which are
neighbours. Returns a list of numpy arrays with one partition per array.

**Returns:** `list[NDArray[np.float64]]` — A list of numpy arrays with one partition per array

**Implementation Details:**
- Key calls: `result_maps.sort`, `np.max`, `range`, `deepcopy`, `result_maps.append`, `label`, `np.copy`, `np.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:294 (Costmap._sample)`
- Test references: `test/coraplex_test/test_costmaps.py:268 (test_segment_map)`, `test/coraplex_test/test_costmaps.py:487 (test_segment_highest_first)`, `test/coraplex_test/test_costmaps.py:507 (test_segment_empty_map)`, `test/coraplex_test/test_costmaps.py:732 (test_a_budget_smaller_than_the_segment_count_still_offers_candidates)`

### Class `OccupancyCostmap`

**Source:** [`coraplex/src/coraplex/locations/costmaps.py:L353-L518`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L353-L518) | **Bases:** `Costmap` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 7 test

The occupancy Costmap represents a map of the environment where obstacles or
positions which are inaccessible for a robot have a value of -1.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distance_to_obstacle` | `float` | *(required)* | The distance by which obstacles in the occupancy map are inflated and are therefore not valid positions, in meter |
| `robot_view` | `AbstractRobot` | *(required)* | Robot semantic annotation which is used to create the map |
| `_distance_to_obstacle_index` | `int` | `field(init=False, default=None)` | Conversion of the distance_to_obstacle to index range for the internal representation. |

#### `OccupancyCostmap.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L374-L378`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L374-L378) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Converts `self.distance_to_obstacle` into an integer grid cell margin `_distance_to_obstacle_index = max(int(distance_to_obstacle / resolution), 1)` and immediately populates `self.map` by calling `self._create_from_world()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._distance_to_obstacle_index`, `self.map`
- Key calls: `self._create_from_world`, `max`, `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OccupancyCostmap.create_ray_mask_around_origin`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L380-L432`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L380-L432) (53 LOC)

```python
def create_ray_mask_around_origin(self) -> np.ndarray
```

**Explanation:** Constructs a 2D free-space grid around `self.origin` by casting vertical rays downward from `robot_view.mobile_base.bounding_box.height + 0.1` to `z = 0` at every cell center using `RayTracer(self.world).ray_test`. Cells whose ray hits nothing, a floor root body (`_floor_bodies`), or any kinematic entity attached under `self.robot_view.root` (including carried objects) are marked `1` (free) while all other hits are marked `0` (occupied), then reshaped and flipped to match costmap indexing.

**Contract (Docstring):** Determines the occupied space around the origin position using ray testing. A
ray is cast from the robot's base height straight down to the ground and if it
hits something the position is considered occupied.

Neither the robot itself, nor whatever it carries, nor the floor it drives on
makes a position occupied.

**Returns:** `np.ndarray` — A 2d numpy array of the occupied space

**Implementation Details:**
- Key calls: `np.flip`, `np.reshape`, `unoccupied_entities.update`, `self.world.get_kinematic_structure_entities_of_branch`, `ray_tracer.ray_test`, `RayTracer`, `np.ones`, `len`, `np.dstack`, `np.pad` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:469 (OccupancyCostmap._create_from_world)`
- Test references: `test/coraplex_test/test_costmaps.py:169 (test_occupancy_leaves_the_floor_free)`

#### `OccupancyCostmap._floor_bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L435-L446`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L435-L446) (12 LOC)

```python
@property
def _floor_bodies(self) -> set[Body]
```

**Explanation:** The floor slabs of the world, which a robot drives on rather than around.

Only each floor's own body counts: a floor annotation also reaches the rooms
standing on it, and their walls are obstacles like any other.

**Returns:** `set[Body]` — The bodies of the world's floors.

**Implementation Details:**
- Key calls: `self.world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:421 (OccupancyCostmap.create_ray_mask_around_origin)`

#### `OccupancyCostmap.inflate_obstacles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L448-L460`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L448-L460) (13 LOC)

```python
def inflate_obstacles(self, *, free_space: np.ndarray) -> np.ndarray
```

**Explanation:** Inflates found obstacles in the environment by the distance_to_obstacle factor.

**Parameters:**
- `free_space`: `np.ndarray` — 1 where a cell is free, 0 where an obstacle occupies it.

**Returns:** `np.ndarray` — 1 where the whole window of `distance_to_obstacle` around a cell is free, 0 elsewhere, shrunk by the window's size.

**Implementation Details:**
- Key calls: `(window_sums == window_size ** 2).astype`, `np.lib.stride_tricks.sliding_window_view(free_space, (window_size, window_size)).sum`, `np.lib.stride_tricks.sliding_window_view`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:479 (OccupancyCostmap._create_from_world)`

#### `OccupancyCostmap._create_from_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L462-L486`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L462-L486) (25 LOC)

```python
def _create_from_world(self) -> np.ndarray
```

**Explanation:** Builds the final obstacle-inflated occupancy grid by calling `create_ray_mask_around_origin()`, padding the border by half `_distance_to_obstacle_index`, running `inflate_obstacles` (sliding-window all-free test over a `2 * _distance_to_obstacle_index` square), padding back to `(self.width, self.width)`, and flipping the array into the costmap coordinate convention.

**Contract (Docstring):** Creates an Occupancy Costmap for the specified World.
This map marks every position as valid that has no object above it. After
creating the locations the distance to obstacle parameter is applied.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.flip`, `np.pad`, `self.inflate_obstacles`, `int`, `self.create_ray_mask_around_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:378 (OccupancyCostmap.__post_init__)`

#### `OccupancyCostmap.default_map`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L489-L518`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L489-L518) (30 LOC)

```python
@classmethod
def default_map(cls, *, robot: AbstractRobot, target: Pose, resolution: float=0.02, cells: int=200) -> OccupancyCostmap
```

**Explanation:** Classmethod factory that projects `target` onto the floor (`z = 0`) and instantiates an `OccupancyCostmap` of `cells x cells` at `resolution` (default 0.02 m, 200x200) inflated by `robot.mobile_base.base_radius`. Used by both `ReachabilityLocation` and `VisibilityLocation`.

**Contract (Docstring):** Creates an occupancy costmap around a target, keeping the robot base's radius
clear of obstacles.

**Parameters:**
- `robot`: `AbstractRobot` — The robot whose base is kept clear of obstacles.
- `target`: `Pose` — The target pose for the occupancy cost map.
- `resolution`: `float` = `0.02` — Edge length of a cell, in meters.
- `cells`: `int` = `200` — Number of cells along each side of the map.

**Returns:** `OccupancyCostmap` — The occupancy cost map.

**Implementation Details:**
- Key calls: `OccupancyCostmap`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/locations.py:124 (ReachabilityLocation.costmap)`, `coraplex/src/coraplex/locations/locations.py:174 (VisibilityLocation.costmap)`

### Class `VisibilityCostmap`

**Source:** [`coraplex/src/coraplex/locations/costmaps.py:L522-L743`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L522-L743) | **Bases:** `Costmap` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A locations that represents the visibility of a specific point for every position around
this point. For a detailed explanation on how the creation of the locations works
please look here: `PhD Thesis (page 173) <https://mediatum.ub.tum.de/doc/1239461/1239461.pdf>`_

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_height` | `float` | *(required)* |  |
| `maximum_height` | `float` | *(required)* |  |
| `target_object` | `Body \| Pose \| None` | `None` |  |

#### `VisibilityCostmap.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L535-L539`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L535-L539) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Defaults `self.origin` to an identity `Pose` in `self.world.root` if none was supplied and immediately runs `self._generate_map()` to compute the binary visibility grid.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.origin`
- Key calls: `self._generate_map`, `Pose`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VisibilityCostmap._create_images`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L541-L571`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L541-L571) (31 LOC)

```python
def _create_images(self) -> list[np.ndarray]
```

**Explanation:** Renders four 90-degree-rotated square depth maps (`width x width`, `min_distance=0.1`) centered at `self.origin` using `RayTracer(self.world).create_depth_map` to cover the full 360-degree azimuth around the target point.

**Contract (Docstring):** Creates four depth images in every direction around the point
for which the locations should be created. The depth images are converted
to metre, meaning that every entry in the depth images represents the
distance to the next object in metre.

**Returns:** `list[np.ndarray]` — A list of four depth images, the images are represented as 2D arrays.

**Implementation Details:**
- Key calls: `range`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `images.append`, `ray_tracer.create_depth_map`, `CameraResolution`, `deepcopy`, `RayTracer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:579 (VisibilityCostmap._generate_map)`

#### `VisibilityCostmap._generate_map`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L573-L743`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L573-L743) (171 LOC)

```python
def _generate_map(self)
```

**Explanation:** Implements Mösenlechner's depth-image visibility costmap algorithm over the four panoramic depth images from `_create_images()`. It maps every `(x, y)` cell to its quadrant image index (`0..3`), projects each cell's horizontal offset and vertical camera band (`minimum_height` to `maximum_height` relative to `self.origin.z`) into depth-image columns and row masks, marks cells occluded wherever the depth map distance is shorter than the Euclidean cell distance times `self.resolution`, flips axes to match world coordinates, and inverts the normalized occlusion count into a binary visible/occluded map stored in `self.map`.

**Contract (Docstring):** This method generates the resulting density map by using the algorithm explained
in Lorenz Mösenlechners `PhD Thesis (page 178) <https://mediatum.ub.tum.de/doc/1239461/1239461.pdf>`_
The resulting map is then saved to `self.map`

**Implementation Details:**
- Mutates state: `self.map`
- Key calls: `np.zeros`, `np.flip`, `np.max`, `range`, `columns[image_indices == image_index].flatten`, `np.tile`, `np.ma.masked_array`, `np.sum`, `((row_ranges[:, 0, None] <= row_indices) & (row_ranges[:, 1, None] > row_indices)).reshape`, `np.arange` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:539 (VisibilityCostmap.__post_init__)`

### Class `GaussianCostmap`

**Source:** [`coraplex/src/coraplex/locations/costmaps.py:L747-L802`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L747-L802) | **Bases:** `Costmap` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 18 test

Gaussian Costmaps are 2D gaussian distributions around the origin with the given mean and sigma

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mean` | `int` | *(required)* | The mean input for the gaussian distribution, this also specifies  the length of the side of the resulting locations. The locations is Created as a square. |
| `sigma` | `float` | *(required)* | The sigma input for the gaussian distribution. |
| `world` | `World` | *(required)* | The world to use. |

#### `GaussianCostmap.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L769-L789`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L769-L789) (21 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Fills `map` with a square 2D Gaussian of `mean` cells per side and
standard deviation `sigma`, zeroed around its centre so that no candidate
stands right at the origin.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.gaussian_window`, `self.height`, `self.map`, `self.size`, `self.width`
- Key calls: `int`, `np.outer`, `self._create_gaussian_window`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GaussianCostmap._create_gaussian_window`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L791-L802`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L791-L802) (12 LOC)

```python
def _create_gaussian_window(self, *, mean: int, standard_deviation: float) -> np.ndarray
```

**Explanation:** Creates a window of values with a gaussian distribution of the given size
and standard deviation.

Code from `Scipy <https://github.com/scipy/scipy/blob/v0.14.0/scipy/signal/windows.py#L976>`_

**Parameters:**
- `mean`: `int`
- `standard_deviation`: `float`

**Returns:** `np.ndarray` — Returns `np.exp(-offsets ** 2 / twice_variance)`.

**Implementation Details:**
- Key calls: `np.exp`, `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:775 (GaussianCostmap.__post_init__)`

### Class `RingCostmap`

**Source:** [`coraplex/src/coraplex/locations/costmaps.py:L806-L872`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L806-L872) | **Bases:** `Costmap` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Creates a ring locations, similar to the gaussian locations but this looks more like a donut. Can be used to create poses
for reaching a point for the robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `standard_deviation` | `int` | *(required)* | Standard deviation of the gaussian distribution that makes up the ring. |
| `distance` | `float` | *(required)* | Distance between the center of the locations and the center of the ring. A distance of 0 results in a gaussian locations |

#### `RingCostmap.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L822-L823`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L822-L823) (2 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Populates `self.map` upon initialization by invoking `self.ring()` to evaluate the radial Gaussian donut distribution.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.map`
- Key calls: `self.ring`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RingCostmap.from_arm_reach_distance`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L826-L857`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L826-L857) (32 LOC)

```python
@classmethod
def from_arm_reach_distance(cls, *, arm: Arm, origin: Pose, reach_fraction: float, resolution: float=0.02, cells: int=200, standard_deviation: int=15) -> RingCostmap
```

**Explanation:** Classmethod factory that creates a `RingCostmap` centered at `origin` with ring radius `arm.approximate_length() * reach_fraction` and configurable grid `resolution`, `cells`, and `standard_deviation` (in cells). Used by `ReachabilityLocation` to bias standing-pose sampling around comfortable arm reach.

**Contract (Docstring):** Creates a ring costmap around a target the robot is to reach with one arm.

**Parameters:**
- `arm`: `Arm` — The arm that will do the reaching.
- `origin`: `Pose` — The target the ring is drawn around.
- `reach_fraction`: `float` — The fraction of the arm's length the ring stands off the target by.
- `resolution`: `float` = `0.02` — Edge length of a cell, in meters.
- `cells`: `int` = `200` — Number of cells along each side of the map.
- `standard_deviation`: `int` = `15` — How far, in cells, the ring spreads around its stand-off distance.

**Returns:** `RingCostmap` — The ring costmap.

**Implementation Details:**
- Key calls: `cls`, `arm.approximate_length`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/locations/locations.py:130 (ReachabilityLocation.costmap)`
- Test references: `test/coraplex_test/test_locations.py:184 (test_a_ring_from_the_arm_reach_distance_stands_off_by_the_reach_fraction)`, `test/coraplex_test/test_locations.py:229 (test_a_reachability_location_stands_around_the_reach_fraction_of_the_arm)`

#### `RingCostmap.ring`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/costmaps.py:L859-L872`](../../../../../../coraplex/src/coraplex/locations/costmaps.py#L859-L872) (14 LOC)

```python
def ring(self) -> np.ndarray
```

**Explanation:** Evaluates a radial 2D Gaussian grid `exp(-((d - radius_in_pixels) ** 2) / (2 * standard_deviation ** 2))` over `(self.width, self.height)` centered on the grid midpoint, where `radius_in_pixels = self.distance / self.resolution`.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.exp`, `np.sqrt`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/costmaps.py:823 (RingCostmap.__post_init__)`
