[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.world_description.graph_of_convex_sets.base`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py) (178 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 2 top-level functions, 5 total functions/methods (2 active, 2 test-only, 1 unreferenced)

## Overview

Defines the abstract `GraphOfConvexSets` base class for free-space convex-set navigation graphs along with spatial event translation and yaw-only reference frame helpers.

> **Module docstring:** Graphs of convex free-space regions a robot can move through.

## Contents

- **Top-Level Functions:** [`translate_event_to`](#translate_event_to), [`create_reference_frame_with_only_yaw_from_body`](#create_reference_frame_with_only_yaw_from_body)
- **Classes:** [`GraphOfConvexSets`](#class-graphofconvexsets) (3 methods)

## Top-Level Functions

### `translate_event_to`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L105-L140`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py#L105-L140) (36 LOC)

```python
def translate_event_to(event: Event, position: Point3) -> Event
```

**Explanation:** Translates every `SimpleInterval` of every `SimpleEvent` in a 3D `random_events` `Event` by adding `position.x`, `position.y`, and `position.z` offsets along `SpatialVariables` `x`, `y`, and `z`, preserving bound openness/closedness. Currently unreferenced in production code.

**Contract (Docstring):** Translates an event by a given position.

A translation is a change in the position of an entity in space without altering its
shape or orientation.

**Parameters:**
- `event`: `Event` — The event to translate.
- `position`: `Point3` — The position to translate the event by.

**Returns:** `Event` — The translated event.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `dict`, `variable_to_offset.items`, `Interval.from_simple_sets`, `SimpleInterval.from_data`, `results.append`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `create_reference_frame_with_only_yaw_from_body`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L143-L178`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py#L143-L178) (36 LOC)

```python
def create_reference_frame_with_only_yaw_from_body(body: Body) -> Body
```

**Explanation:** Creates a new geometry-less `Body` named `<body.name>/base_with_yaw` at the global `(x, y, z)` and `yaw` of `body` (zeroing out roll and pitch) and attaches it to `world.root` with a `FixedConnection` inside `world.modify_world()`. Currently only exercised in tests.

**Contract (Docstring):** Create a reference frame (new body without visual and collision) in the world.

This reference frame is a body that ignores the roll and pitch but keeps the yaw and
position.

**Parameters:**
- `body`: `Body` — The body to create the reference frame from.

**Returns:** `Body` — The newly created reference frame.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_body`, `FixedConnection`, `world.add_connection`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `world.transform`, `Body`, `PrefixedName`, `str`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:437 (test_from_world_with_rotated_box)`

## Classes

### Class `GraphOfConvexSets`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L39-L102`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py#L39-L102) | **Bases:** `Generic[PointT, SearchSpaceT]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Abstract base for planning graphs whose nodes are convex sets of free space.

A graph of convex sets (GCS) represents the navigable free space of a world as a
collection of convex regions, connected by edges wherever two regions are adjacent
or overlapping. Concrete subclasses differ in how they represent those regions and
how they solve a shortest-path query over them.

You can read more about GCS in :cite:t:`marcucci2021motion`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world that the graph is based on. |
| `search_space` | `SearchSpaceT \| None` | `None` | The bounding box of the search space.  Pass `None` to default to the entire search space `_default_search_space` describes; `__post_init__` resolves that default, so this attribute is never `None` once the object exists. |

#### `GraphOfConvexSets.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L65-L67`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py#L65-L67) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that populates `self.search_space` with `self._default_search_space()` whenever no explicit search space was supplied.

**Implementation Details:**
- Mutates state: `self.search_space`
- Key calls: `self._default_search_space`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphOfConvexSets.path_from_to`

- **Kind:** `abstractmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L70-L80`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py#L70-L80) (11 LOC)

```python
@abstractmethod
def path_from_to(self, start: PointT, goal: PointT) -> list[PointT] | None
```

**Explanation:** Calculate a connected path from a start pose to a goal pose.

**Parameters:**
- `start`: `PointT` — The start pose.
- `goal`: `PointT` — The goal pose.

**Returns:** `list[PointT] | None` — The path as a sequence of points to navigate to, or None if no path exists.

**Implementation Details:**
- Raises: `NotImplementedError`; `PointOccupiedError` (If `start` or `goal` lies inside an obstacle.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes.path_from_to`, `semantic_digital_twin.world_description.graph_of_convex_sets.polygons.GraphOfConvexPolygons.path_from_to`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:128 (test_reachability)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:740 (test_planar_free_space_lays_its_path_on_the_surface_top)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:803 (test_path_from_to_answers_every_waypoint_in_the_search_spaces_frame)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:859 (test_path_from_to_rejects_a_point_outside_the_search_space)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:875 (test_path_from_to_rejects_a_point_inside_an_obstacle)` (+1 more)

#### `GraphOfConvexSets._default_search_space`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:L82-L102`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py#L82-L102) (21 LOC)

```python
def _default_search_space(self) -> BoundingBoxCollection
```

**Explanation:** Implementation defined in source.

**Returns:** `BoundingBoxCollection` — A search space spanning the entire three-dimensional space around `self.world.root`.

**Implementation Details:**
- Key calls: `BoundingBoxCollection`, `VolumetricBoundingBox`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes._default_search_space`, `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.VolumetricGraphOfBoundingBoxes._default_search_space`, `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.PlanarGraphOfBoundingBoxes._default_search_space`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:67 (GraphOfConvexSets.__post_init__)`
