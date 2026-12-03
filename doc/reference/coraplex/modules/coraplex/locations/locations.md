[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.locations.locations`

- **Source:** [`coraplex/src/coraplex/locations/locations.py`](../../../../../../coraplex/src/coraplex/locations/locations.py) (189 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 3 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines `CostmapLocation` and its two concrete world-aware location samplers: `ReachabilityLocation` and `VisibilityLocation`. Both resolve their `target_pose` in `world.root` lazily at sampling time, inherit the deterministic `sampling_seed` from `StatementGrounding`, intersect an `OccupancyCostmap` with either a `RingCostmap` (filtering out samples beyond `arm.approximate_length()`) or a `VisibilityCostmap` using the default camera's vertical limits.

> **Module docstring:** Where the robot can stand to reach or to see a target, sampled from costmaps of the
world as it is when they are sampled.

## Contents

- **Classes:** [`CostmapLocation`](#class-costmaplocation) (5 methods), [`ReachabilityLocation`](#class-reachabilitylocation) (2 methods), [`VisibilityLocation`](#class-visibilitylocation) (1 methods)

## Classes

### Class `CostmapLocation`

**Source:** [`coraplex/src/coraplex/locations/locations.py:L29-L87`](../../../../../../coraplex/src/coraplex/locations/locations.py#L29-L87) | **Bases:** `Location`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A location whose candidates are sampled from a costmap of the world as it is when
they are sampled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `StatechartContext` | `field(kw_only=True)` | The context of the plan the location is sampled for, whose robot is the one to stand and whose world the costmap is built from. |
| `map_resolution` | `float` | `field(default=0.02, kw_only=True)` | Edge length, in meters, of a cell of the costmap the candidates are sampled from. |
| `map_cells` | `int` | `field(default=200, kw_only=True)` | Number of cells along each side of that costmap. |

#### `CostmapLocation.robot`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L52-L56`](../../../../../../coraplex/src/coraplex/locations/locations.py#L52-L56) (5 LOC)

```python
@property
def robot(self) -> AbstractRobot
```

**Explanation:** Read-only property returning `self.context.require_extension(extension_type=RobotAccess).robot`.

**Returns:** `AbstractRobot` — The robot to stand.

**Implementation Details:**
- Key calls: `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/locations.py:125 (ReachabilityLocation.costmap)`, `coraplex/src/coraplex/locations/locations.py:173 (VisibilityLocation.costmap)`, `coraplex/src/coraplex/locations/locations.py:175 (VisibilityLocation.costmap)`

#### `CostmapLocation.sampling_seed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L59-L66`](../../../../../../coraplex/src/coraplex/locations/locations.py#L59-L66) (8 LOC)

```python
@property
def sampling_seed(self) -> int | None
```

**Explanation:** Read-only property returning `self.context.require_extension(extension_type=StatementGrounding).sampling_seed`.

**Returns:** `int | None` — The seed of the plan the location is sampled for, so a run can be repeated; `None` samples afresh each time.

**Implementation Details:**
- Key calls: `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/locations/locations.py:77 (CostmapLocation.candidates)`
- Test references: `test/coraplex_test/test_dataclasses/test_context_extensions.py:149 (test_a_shared_fixture_fixes_the_samples_its_plans_make)`, `test/coraplex_test/test_locations.py:265 (test_a_reachability_location_offers_no_standing_pose_farther_than_the_arm_is_long)`, `test/coraplex_test/test_locations.py:301 (test_a_reachability_location_offers_the_poses_in_reach_in_the_order_sampled)`, `test/coraplex_test/test_locations.py:371 (test_a_reachability_location_samples_afresh_without_one)`

#### `CostmapLocation.costmap`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L69-L73`](../../../../../../coraplex/src/coraplex/locations/locations.py#L69-L73) (5 LOC)

```python
@abstractmethod
def costmap(self) -> Costmap
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Costmap` — The costmap the candidates are sampled from, built from the world as it is now.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.locations.locations.ReachabilityLocation.costmap`, `coraplex.locations.locations.VisibilityLocation.costmap`
- Intra-package callers: `coraplex/src/coraplex/locations/locations.py:76 (CostmapLocation.candidates)`

#### `CostmapLocation.candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L75-L78`](../../../../../../coraplex/src/coraplex/locations/locations.py#L75-L78) (4 LOC)

```python
def candidates(self) -> Iterator[Pose2D]
```

**Explanation (Inherited from `coraplex.locations.base.Location.candidates`):** Sample pose candidates from this location, `number_of_samples` of them.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Iterator[Pose2D]` — The pose candidates, in the order they should be tried.

**Implementation Details:**
- Key calls: `self.costmap().sample`, `self.costmap`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Overrides: `coraplex.locations.base.Location.candidates`
- Overridden by: `coraplex.locations.locations.ReachabilityLocation.candidates`
- Intra-package callers: `coraplex/src/coraplex/locations/locations.py:148 (ReachabilityLocation.candidates)`
- Test references: `test/coraplex_test/test_costmaps.py:369 (test_sample_to_pose_gau)`, `test/coraplex_test/test_locations.py:443 (test_a_visibility_location_offers_poses_facing_its_target)`, `test/coraplex_test/test_locations.py:468 (test_a_costmap_location_samples_with_the_seed_of_its_plan)`, `test/coraplex_test/test_locations.py:495 (test_a_plan_without_a_seed_of_its_own_samples_the_same_candidates_every_run)`

#### `CostmapLocation._in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L80-L87`](../../../../../../coraplex/src/coraplex/locations/locations.py#L80-L87) (8 LOC)

```python
def _in_world(self, *, pose: Pose) -> Pose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `pose`: `Pose` — A pose in any frame of the world.

**Returns:** `Pose` — Where `pose` is in the world frame now, so a pose given relative to a body follows that body.

**Implementation Details:**
- Key calls: `world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/locations/locations.py:123 (ReachabilityLocation.costmap)`, `coraplex/src/coraplex/locations/locations.py:146 (ReachabilityLocation.candidates)`, `coraplex/src/coraplex/locations/locations.py:172 (VisibilityLocation.costmap)`

### Class `ReachabilityLocation`

**Source:** [`coraplex/src/coraplex/locations/locations.py:L91-L151`](../../../../../../coraplex/src/coraplex/locations/locations.py#L91-L151) | **Bases:** `CostmapLocation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 17 test

Where the robot can stand to reach a target with one arm.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_pose` | `Pose` | *(required)* | The pose the arm is to reach.  Given relative to a body, it is where that body is when the candidates are sampled. |
| `arm` | `Arm` | *(required)* | The arm with which to reach the target. |
| `reach_fraction` | `float` | `ReachFraction.GRASPING` | The fraction of the arm's length the robot stands off the target by. |
| `ring_standard_deviation` | `int` | `field(default=15, kw_only=True)` | How far, in cells, the standing poses spread around the stand-off distance. |

#### `ReachabilityLocation.costmap`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L118-L138`](../../../../../../coraplex/src/coraplex/locations/locations.py#L118-L138) (21 LOC)

```python
def costmap(self) -> Costmap
```

**Explanation:** Implementation defined in source.

**Returns:** `Costmap` — Standing poses clear of the surroundings, at the arm's reach distance around the target.

**Implementation Details:**
- Key calls: `RingCostmap.from_arm_reach_distance`, `OccupancyCostmap.default_map`, `self._in_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.locations.locations.CostmapLocation.costmap) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `coraplex.locations.locations.CostmapLocation.costmap`
- Test references: `test/coraplex_test/test_locations.py:264 (test_a_reachability_location_offers_no_standing_pose_farther_than_the_arm_is_long)`, `test/coraplex_test/test_locations.py:299 (test_a_reachability_location_offers_the_poses_in_reach_in_the_order_sampled)`, `test/coraplex_test/test_locations.py:353 (test_a_reachability_location_is_sampled_around_its_target)`, `test/coraplex_test/test_locations.py:391 (test_a_costmap_location_builds_its_costmap_only_when_sampled_from)`, `test/coraplex_test/test_locations.py:425 (test_a_target_given_in_a_body_frame_follows_the_body)`

#### `ReachabilityLocation.candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L140-L151`](../../../../../../coraplex/src/coraplex/locations/locations.py#L140-L151) (12 LOC)

```python
def candidates(self) -> Iterator[Pose2D]
```

**Explanation (Inherited from `coraplex.locations.base.Location.candidates`):** Sample pose candidates from this location, `number_of_samples` of them.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Iterator[Pose2D]` — The poses sampled from the costmap, in the order they were sampled, leaving out those farther from the target along the floor than the arm is long, since the target cannot be reached from there.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Delegates partially to `super()`.
- Key calls: `super().candidates`, `super`, `candidate.position.to_np`, `target.to_np`, `np.linalg.norm`, `float`, `self.arm.approximate_length`, `self._in_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.locations.locations.CostmapLocation.candidates, coraplex.locations.base.Location.candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `coraplex.locations.locations.CostmapLocation.candidates`, `coraplex.locations.base.Location.candidates`
- Test references: `test/coraplex_test/test_costmaps.py:369 (test_sample_to_pose_gau)`, `test/coraplex_test/test_locations.py:240 (test_a_reachability_location_stands_around_the_reach_fraction_of_the_arm)`, `test/coraplex_test/test_locations.py:274 (test_a_reachability_location_offers_no_standing_pose_farther_than_the_arm_is_long)`, `test/coraplex_test/test_locations.py:310 (test_a_reachability_location_offers_the_poses_in_reach_in_the_order_sampled)`

### Class `VisibilityLocation`

**Source:** [`coraplex/src/coraplex/locations/locations.py:L155-L189`](../../../../../../coraplex/src/coraplex/locations/locations.py#L155-L189) | **Bases:** `CostmapLocation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 7 test

Where the robot can stand to see a target with its camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_pose` | `Pose` | *(required)* | The pose that should be visible.  Given relative to a body, it is where that body is when the candidates are sampled. |

#### `VisibilityLocation.costmap`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/locations/locations.py:L167-L189`](../../../../../../coraplex/src/coraplex/locations/locations.py#L167-L189) (23 LOC)

```python
def costmap(self) -> Costmap
```

**Explanation:** Implementation defined in source.

**Returns:** `Costmap` — Standing poses clear of the surroundings from which the target is in view.

**Implementation Details:**
- Key calls: `VisibilityCostmap`, `OccupancyCostmap.default_map`, `self.robot.get_default_camera`, `self._in_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.locations.locations.CostmapLocation.costmap) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `coraplex.locations.locations.CostmapLocation.costmap`
- Test references: `test/coraplex_test/test_locations.py:472 (test_a_costmap_location_samples_with_the_seed_of_its_plan)`
