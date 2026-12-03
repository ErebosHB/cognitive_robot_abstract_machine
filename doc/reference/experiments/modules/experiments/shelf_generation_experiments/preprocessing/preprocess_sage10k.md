[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.shelf_generation_experiments.preprocessing.preprocess_sage10k`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py) (1167 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 6 classes, 1 top-level functions, 29 total functions/methods (29 active, 0 test-only, 0 unreferenced)

## Overview

Parallelized multi-process ETL pipeline (`PreprocessedObject`, `ShelfContents`, `ShelfExtractor`, `Sage10kPreprocessingRun`, `ObjectPassShardResult`, `PreprocessingSummary`, `main`) that transforms the raw Sage10k SQL database and cached PLY meshes into a fitting-ready ORM database of normalized objects and structured shelves. Discovers shelves and rooms, shards rooms round-robin across a spawned `ProcessPoolExecutor`, centers positions via `MeshMeasurements`, clusters shelf items into vertical layers with 1D `DBSCAN`, expresses item poses in the shelf content frame, and writes both objects and shelves in batches.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`PreprocessedObject`](#class-preprocessedobject) (1 methods), [`ShelfContents`](#class-shelfcontents) (3 methods), [`ObjectPassShardResult`](#class-objectpassshardresult) (0 methods), [`PreprocessingSummary`](#class-preprocessingsummary) (6 methods), [`ShelfExtractor`](#class-shelfextractor) (9 methods), [`Sage10kPreprocessingRun`](#class-sage10kpreprocessingrun) (9 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L1138-L1163`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L1138-L1163) (26 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.shelf_generation_experiments.preprocessing.preprocess_sage10k`) that reads `SAGE10k_DATABASE_URI`, `SAGE10K_PROCESSED_DATABASE_URI`, and `SAGE10K_SCENES_ROOT` from the environment, asserts their presence, and executes `Sage10kPreprocessingRun(...).run()`.

**Contract (Docstring):** Run the sage10k preprocessing pipeline once, reading its database URIs and scenes
root from the environment, and print its progress summary.

See `Sage10kPreprocessingRun.run` for why this is safe to run as this module's
own entry point (`python -m ...preprocess_sage10k`).

**Returns:** `None`

**Implementation Details:**
- Key calls: `Sage10kPreprocessingRun(sage10k_database_uri=sage10k_database_uri, processed_database_uri=processed_database_uri, scenes`, `Sage10kPreprocessingRun`, `Path`, `os.environ.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1167 (<module>)`

## Classes

### Class `PreprocessedObject`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L56-L167`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L56-L167) | **Decorators:** `@dataclass` | **Class references:** 12 prod, 11 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `str` | *(required)* | Unique identifier of the object in the dataset.  Unlike `source_id`, which names a mesh asset that many objects can share, this is what `place_id` and shelf-membership matching join on to tell one placed object apart from another. |
| `room_id` | `str` | *(required)* | The id of the room where the object is located. |
| `place_id` | `str` | *(required)* | The id of the object where the object is located/placed on/at, e.g. wall, floor, anchor, or the id of a piece of furniture it stands on. |
| `object_type` | `ObjectType` | *(required)* | The type of the object. |
| `scale` | `Scale` | *(required)* | The scale of the object. |
| `pose` | `Pose` | *(required)* | Pose of the object.  `roll`/`pitch`/`yaw` are in radians, as `krrood_spatial_math.spatial_types.Pose` requires -- everywhere else in this schema reasons about rotation in degrees, so it is converted at the boundary where a value enters or leaves this field. |
| `source_id` | `str` | *(required)* | Identifier used to look up the PLY mesh file for this object in the dataset. |
| `description` | `str \| None` | `None` | Free-text description of the object as written in the source dataset. |
| `place_guidance` | `str \| None` | `None` | Free-text description of where the object is meant to be placed, as written in the source dataset. |
| `position_is_mesh_corrected` | `bool` | `True` | Whether `pose`'s position was corrected to the object's true mesh bounding-box centre.  `False` means the mesh was unavailable when the object was processed and the source dataset's recorded position was kept unchanged, which is not guaranteed to be the mesh's centre. Consumers that need centred positions should filter on this. |

#### `PreprocessedObject.from_sage10k_object`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L123-L167`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L123-L167) (45 LOC)

```python
@staticmethod
def from_sage10k_object(sage10k_object: Sage10kObjectDAO, classifier: ObjectTypeClassifier, measurements: MeshMeasurements) -> PreprocessedObject
```

**Explanation:** Converts an ORM `Sage10kObjectDAO` row (with `position`, `rotation`, and `dimensions` eager-loaded) into a `PreprocessedObject`. Classifies its raw type via `ObjectTypeClassifier`, applies `MeshMeasurements.corrected_position`, converts Euler angles from degrees to radians inside `Pose.from_xyz_rpy`, maps `(length, width, height)` to `Scale(x, y, z)`, and preserves free-text `description` and `place_guidance`.

**Contract (Docstring):** Build the processed `PreprocessedObject` equivalent of *sage10k_object*:
its free- form type mapped onto a unified `ObjectType`, its horizontal
position corrected onto its mesh's centre, and the dataset's free text carried
through for later placement reasoning.

**Parameters:**
- `sage10k_object`: `Sage10kObjectDAO` — Raw object row, with its `position`, `rotation` and `dimensions` relationships already loaded.
- `classifier`: `ObjectTypeClassifier` — Maps the raw type string onto an `ObjectType`.
- `measurements`: `MeshMeasurements` — Supplies the mesh-centring correction.

**Returns:** `PreprocessedObject` — The processed object.

**Implementation Details:**
- Key calls: `PreprocessedObject`, `classifier.classify`, `Scale`, `Pose.from_xyz_rpy`, `math.radians`, `measurements.corrected_position`, `Point2`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1061 (Sage10kPreprocessingRun._process_room_shard)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:417 (test_conversion_maps_the_raw_type_onto_a_unified_object_type)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:431 (test_conversion_carries_the_datasets_free_text_through)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:446 (test_conversion_corrects_the_position_and_records_that_it_did)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:458 (test_conversion_flags_an_object_whose_mesh_was_unavailable)`

### Class `ShelfContents`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L171-L279`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L171-L279) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 7 test

Holds back the objects that layer extraction reads -- the shelves and whatever
stands on them -- while the rest of the dataset streams past.

Extraction only ever looks at a shelf and the objects naming it as their place, so
every other object can be written to the processed database and released straight
away. Keeping the whole dataset instead exhausts memory long before it is written.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shelf_ids` | `set[str]` | *(required)* | Ids of the raw objects classified as shelf-like. |
| `relevant_source_ids` | `set[str]` | `field(default_factory=set)` | Source ids of the shelves and of the objects standing on them.  Mesh measurement -- and so mesh-corrected positions -- only ever feeds layer extraction (`ShelfExtractor.extract`), which only ever reads shelves and their own contents. Every other mesh in the raw dataset can be measured for nothing, so this is the scope the object pass's mesh lookups should be narrowed to instead of every distinct source id in the dataset. |
| `objects` | `list[PreprocessedObject]` | `field(default_factory=list)` | The kept objects, in the order they were read. |

#### `ShelfContents.from_raw_objects`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L203-L244`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L203-L244) (42 LOC)

```python
@classmethod
def from_raw_objects(cls, session: Session, classifier: ShelfMembershipClassifier, stream_chunk_size: int=2000) -> ShelfContents
```

**Explanation:** Performs a lightweight four-column streaming scan (`id`, `type`, `place_id`, `source_id`) over `Sage10kObjectDAO` using `yield_per=stream_chunk_size`. Identifies all `shelf_ids` passing `ShelfMembershipClassifier.is_shelf_like` and collects `relevant_source_ids` for both shelves and items placed on them so subsequent mesh measurement skips unrelated room clutter.

**Contract (Docstring):** Find the shelves among the raw objects, and the source ids worth measuring for
them, reading only the four columns that decide it so the whole dataset can be
scanned cheaply.

The raw type string has to be read here rather than recovered later, since the
generalized object type merges bookcases and open shelves into one category.
Deciding which source ids are relevant needs every row's `place_id` compared
against the now-complete set of shelf ids, so the rows are read into memory once
rather than streamed straight into a single comprehension.

**Parameters:**
- `session`: `Session` — Session on the raw sage10k database.
- `classifier`: `ShelfMembershipClassifier` — Decides whether a raw type string is shelf-like.
- `stream_chunk_size`: `int` = `2000` — Rows fetched per round trip.

**Returns:** `ShelfContents` — Collector primed with the shelves it has to keep and the source ids worth measuring for them.

**Implementation Details:**
- Key calls: `cls`, `classifier.is_shelf_like`, `list`, `session.execute`, `select(Sage10kObjectDAO.id, Sage10kObjectDAO.type, Sage10kObjectDAO.place_id, Sage10kObjectDAO.source_id).execution_opti`, `select`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:938 (Sage10kPreprocessingRun._discover_shelves_and_rooms)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:843 (test_shelf_ids_come_from_the_classified_types_of_the_raw_objects)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:877 (test_relevant_source_ids_are_shelves_and_their_members)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1346 (test_only_shelf_relevant_meshes_are_measured)`

#### `ShelfContents.collect`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L246-L256`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L246-L256) (11 LOC)

```python
def collect(self, processed_object: PreprocessedObject) -> None
```

**Explanation:** Keep *processed_object* when it is a shelf or stands on one.

**Parameters:**
- `processed_object`: `PreprocessedObject` — An object just read from the raw dataset.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.objects.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1065 (Sage10kPreprocessingRun._process_room_shard)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:889 (test_shelves_and_the_objects_standing_on_them_are_kept)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1009 (test_extraction_from_the_kept_objects_matches_extraction_from_all_of_them)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1040 (test_kept_shelves_supply_the_bounds_their_layers_need)`

#### `ShelfContents.shelf_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L258-L279`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L258-L279) (22 LOC)

```python
def shelf_bounds(self, measurements: MeshMeasurements) -> dict[str, VolumetricBoundingBox]
```

**Explanation:** Measure the kept shelves' meshes, which is what locates their base and top.

Shelves whose mesh is not cached are absent, and are skipped by
`ShelfExtractor.extract` in turn.

**Parameters:**
- `measurements`: `MeshMeasurements` — Supplies each mesh's measurements.

**Returns:** `dict[str, VolumetricBoundingBox]` — The measurements, by mesh source id.

**Implementation Details:**
- Key calls: `measurements.bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1071 (Sage10kPreprocessingRun._process_room_shard)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1042 (test_kept_shelves_supply_the_bounds_their_layers_need)`

### Class `ObjectPassShardResult`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L283-L315`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L283-L315) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

What one worker's slice of the read-convert-write object pass produced.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stored_count` | `int` | *(required)* | Objects written to the processed database by this shard. |
| `corrected_count` | `int` | *(required)* | Of those, how many had their position mesh-corrected. |
| `shelf_count` | `int` | *(required)* | Shelves this shard extracted from its own rooms and wrote to the processed database. |
| `layer_count` | `int` | *(required)* | Layers across this shard's own `shelf_count` shelves. |
| `measured_mesh_count` | `int` | *(required)* | Distinct meshes this shard measured for itself.  A source_id belongs to exactly one scene directory, so no two shards ever measure the same one -- summing this across shards gives the true corpus-wide count, the same as a single shared measurement pass would have. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PreprocessingSummary`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L319-L404`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L319-L404) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

The object pass's totals across every shard, and the run's overall progress report
built from them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shard_results` | `list[ObjectPassShardResult]` | *(required)* | Every shard's own counts from `Sage10kPreprocessingRun._process_objects_in_parallel`. |
| `relevant_source_id_count` | `int` | *(required)* | How many source ids were shelf-relevant and so worth measuring at all. |
| `total_shelf_id_count` | `int` | *(required)* | How many raw objects were classified as shelf-like, whether or not extraction kept them. |
| `worker_count` | `int` | *(required)* | How many worker processes the object pass ran across. |
| `elapsed_seconds` | `float` | *(required)* | Wall-clock time of the whole run, from schema setup through the object pass. |

#### `PreprocessingSummary.stored_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L353-L357`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L353-L357) (5 LOC)

```python
@property
def stored_count(self) -> int
```

**Explanation:** Objects written to the processed database across every shard.

**Returns:** `int` — Returns `sum((result.stored_count for result in self.shard_results))`.

**Implementation Details:**
- Key calls: `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 1)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:393 (PreprocessingSummary.report)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1188 (test_sharded_object_pass_writes_every_object_exactly_once)`

#### `PreprocessingSummary.corrected_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L360-L364`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L360-L364) (5 LOC)

```python
@property
def corrected_count(self) -> int
```

**Explanation:** Of `stored_count`, how many had their position mesh-corrected.

**Returns:** `int` — Returns `sum((result.corrected_count for result in self.shard_results))`.

**Implementation Details:**
- Key calls: `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:393 (PreprocessingSummary.report)`

#### `PreprocessingSummary.shelf_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L367-L371`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L367-L371) (5 LOC)

```python
@property
def shelf_count(self) -> int
```

**Explanation:** Shelves extracted and written across every shard.

**Returns:** `int` — Returns `sum((result.shelf_count for result in self.shard_results))`.

**Implementation Details:**
- Key calls: `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:399 (PreprocessingSummary.report)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1290 (test_sharded_object_pass_keeps_shelf_contents_regardless_of_shard)`

#### `PreprocessingSummary.layer_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L374-L378`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L374-L378) (5 LOC)

```python
@property
def layer_count(self) -> int
```

**Explanation:** Layers across every extracted shelf.

**Returns:** `int` — Returns `sum((result.layer_count for result in self.shard_results))`.

**Implementation Details:**
- Key calls: `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:399 (PreprocessingSummary.report)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1291 (test_sharded_object_pass_keeps_shelf_contents_regardless_of_shard)`

#### `PreprocessingSummary.measured_source_id_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L381-L386`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L381-L386) (6 LOC)

```python
@property
def measured_source_id_count(self) -> int
```

**Explanation:** How many of the shelf-relevant source ids had a mesh actually cached and
measured, across every shard.

**Returns:** `int` — Returns `sum((result.measured_mesh_count for result in self.shard_results))`.

**Implementation Details:**
- Key calls: `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:395 (PreprocessingSummary.report)`

#### `PreprocessingSummary.report`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L388-L404`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L388-L404) (17 LOC)

```python
def report(self) -> None
```

**Explanation:** Print the run's progress summary.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:903 (Sage10kPreprocessingRun.run)`
- Test references: `test/experiments_test/live_session_test/test_session.py:28 (test_a_report_shows_its_label_and_status)`, `test/experiments_test/live_session_test/test_session.py:50 (test_a_report_tells_how_its_plan_ended)`

### Class `ShelfExtractor`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L409-L754`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L409-L754) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 12 test

Groups the objects standing on each shelf into the shelf's horizontal layers, each
carrying where it sits in its shelf and its objects' poses in the shelf's content
frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer_clustering_tolerance` | `float` | `0.05` | Largest height difference, in metres, between two objects still considered to be standing on the same shelf layer. |
| `edge_margin_fraction` | `float` | `0.1` | Fraction of a shelf's width and length kept free at its edges when deciding whether an object really stands on it, so a learned layout never places an object where it would protrude. |

#### `ShelfExtractor._wrap_angle_radians`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L430-L437`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L430-L437) (8 LOC)

```python
@staticmethod
def _wrap_angle_radians(angle: float) -> float
```

**Explanation:** Wrap *angle* into the half-open interval (-pi, pi] radians.

**Parameters:**
- `angle`: `float` — Angle in radians.

**Returns:** `float` — The equivalent angle in (-pi, pi].

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:514 (ShelfExtractor._object_in_content_frame)`

#### `ShelfExtractor._is_within_shelf_footprint`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L440-L469`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L440-L469) (30 LOC)

```python
@staticmethod
def _is_within_shelf_footprint(position: Point2, shelf: PreprocessedObject, maximum_relative_x: float, maximum_relative_y: float) -> bool
```

**Explanation:** Checks whether a candidate item's world-frame 2D `position` falls inside the owning `shelf`'s horizontal footprint inset by the caller's edge margin. Translates the offset relative to `(shelf.pose.x, shelf.pose.y)`, rotates by `-shelf.pose.yaw` into the shelf's local frame, and verifies `|local_x| <= maximum_relative_x` and `|local_y| <= maximum_relative_y`.

**Contract (Docstring):** Whether *position* lies within the shelf's own footprint, inset by the caller's
edge margin.

The offset is rotated into the shelf's own frame first, since the bounds are
expressed along the shelf's width and length. Testing the raw world-frame offset
instead reads the wrong axes for any shelf whose orientation is not a multiple
of 180 degrees.

**Parameters:**
- `position`: `Point2` — The candidate's world-frame position.
- `shelf`: `PreprocessedObject` — The shelf the position is tested against.
- `maximum_relative_x`: `float` — Half the shelf's width, inset by the margin.
- `maximum_relative_y`: `float` — Half the shelf's length, inset by the margin.

**Returns:** `bool` — Whether the position falls within the inset footprint.

**Implementation Details:**
- Key calls: `abs`, `float`, `world_offset.transform`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Point2`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:621 (ShelfExtractor._layers_of_shelf)`

#### `ShelfExtractor._dominant_object_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L472-L485`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L472-L485) (14 LOC)

```python
@staticmethod
def _dominant_object_type(objects: Iterable[PreprocessedObject]) -> ObjectType
```

**Explanation:** The object type that occurs most often among *objects*.

Ties break on the type's own value, ascending, so the result is deterministic
regardless of iteration order.

**Parameters:**
- `objects`: `Iterable[PreprocessedObject]` — The objects to find the mode of. Must be non-empty.

**Returns:** `ObjectType` — The most frequent `ObjectType` among *objects*.

**Implementation Details:**
- Key calls: `min`, `Counter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:631 (ShelfExtractor._layers_of_shelf)`

#### `ShelfExtractor._object_in_content_frame`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L488-L524`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L488-L524) (37 LOC)

```python
@staticmethod
def _object_in_content_frame(shelf: PreprocessedObject, object_: PreprocessedObject) -> RelationalCircuitExperimentObject2D
```

**Explanation:** Transforms a placed `PreprocessedObject` into a `RelationalCircuitExperimentObject2D` expressed in the owning shelf's canonical content frame (`content_frame_yaw(shelf.pose.yaw)`). Rotates the world xy offset by `-content_frame_yaw_radians` and wraps the relative yaw into `(-pi, pi]` so extracted layouts align with `RelationalCircuitExperimentShelf.spawn`.

**Contract (Docstring):** Express *object_*'s pose relative to *shelf* in the shelf's content frame.

The content frame is the one `RelationalCircuitExperimentShelf.content_frame_yaw`
gives for the shelf's own yaw, the frame
`RelationalCircuitExperimentShelf.spawn` builds its corpus in. Storing the pose in any other frame
makes the contents' spread land on the corpus's shallow depth axis and overflow
front and back.

**Parameters:**
- `shelf`: `PreprocessedObject` — The shelf the object stands on.
- `object_`: `PreprocessedObject` — The object whose pose is converted.

**Returns:** `RelationalCircuitExperimentObject2D` — The object with a shelf-relative, content-frame pose.

**Implementation Details:**
- Key calls: `RelationalCircuitExperimentObject2D`, `Pose2D.from_xy_yaw`, `ShelfExtractor._wrap_angle_radians`, `float`, `world_offset.transform`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Point2`, `RelationalCircuitExperimentShelf.content_frame_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:669 (ShelfExtractor._layers_of_shelf)`

#### `ShelfExtractor._object_bottom`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L527-L543`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L527-L543) (17 LOC)

```python
@staticmethod
def _object_bottom(object_: PreprocessedObject, measurements: MeshMeasurements) -> float
```

**Explanation:** Height at which *object_* rests, which is the height of the slab beneath it.

Falls back to the object's own origin when its mesh is not cached, which reads
as an object of no height rather than inventing a reach for it.

**Parameters:**
- `object_`: `PreprocessedObject` — The object standing on a slab.
- `measurements`: `MeshMeasurements` — Supplies the mesh's measurements.

**Returns:** `float` — The height of the object's underside.

**Implementation Details:**
- Key calls: `float`, `measurements.bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:659 (ShelfExtractor._layers_of_shelf)`

#### `ShelfExtractor._relative_height`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L546-L562`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L546-L562) (17 LOC)

```python
@staticmethod
def _relative_height(slab_height: float, base_height: float, shelf_height: float) -> float
```

**Explanation:** Where a slab sits between its shelf's base and top, as a fraction.

A shelf mesh of no measurable height leaves the fraction undefined, so it reads
as sitting at the base rather than dividing by zero.

**Parameters:**
- `slab_height`: `float` — The slab's height in world coordinates.
- `base_height`: `float` — The shelf's base in world coordinates.
- `shelf_height`: `float` — The shelf's total height.

**Returns:** `float` — The fraction, zero at the base and one at the top.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:674 (ShelfExtractor._layers_of_shelf)`

#### `ShelfExtractor._vertical_clearance`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L565-L580`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L565-L580) (16 LOC)

```python
@staticmethod
def _vertical_clearance(index: int, slab_heights: list[float], top_height: float) -> float
```

**Explanation:** Space above the slab at *index*, up to the next slab or, for the topmost, the
shelf's own top.

**Parameters:**
- `index`: `int` — Position of the slab in *slab_heights*.
- `slab_heights`: `list[float]` — Every slab's height, lowest first.
- `top_height`: `float` — The shelf's top in world coordinates.

**Returns:** `float` — The clearance, never negative.

**Implementation Details:**
- Key calls: `max`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:677 (ShelfExtractor._layers_of_shelf)`

#### `ShelfExtractor._layers_of_shelf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L582-L684`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L582-L684) (103 LOC)

```python
def _layers_of_shelf(self, shelf: PreprocessedObject, members: list[PreprocessedObject], shelf_bounds: VolumetricBoundingBox, measurements: MeshMeasurements) -> list[RelationalCircuitExperimentShelfLayer]
```

**Explanation:** Clusters mesh-corrected items standing within the inset footprint of `shelf` into bottom-up `RelationalCircuitExperimentShelfLayer` objects. Uses 1D `DBSCAN(eps=self.layer_clustering_tolerance, min_samples=1)` on object z-heights, sorts clusters by mean height, computes each slab height by averaging mesh-underside `_object_bottom` elevations, calculates `height_above_shelf_base`, `relative_height`, and `vertical_clearance`, and assigns the shelf's `_dominant_object_type` theme.

**Contract (Docstring):** Group the objects standing on *shelf* into its horizontal layers, ordered from
the bottom up and each carrying where it sits in the shelf.

Objects are assigned to a layer by clustering their heights, so the layer
structure comes from the arrangement itself rather than from a fixed assumption
about how many layers a shelf has.

Only mesh-centred positions take part. A layer records each object's offset from
the shelf's own origin, so an uncorrected *shelf* position shifts every offset
on it, and an uncorrected *object* position shifts that object's own. Unlike the
object table -- which keeps uncorrected rows and marks them -- layers are
training data whose whole content is those offsets, so admitting an uncorrected
one would teach a circuit an arrangement nobody built.

**Parameters:**
- `shelf`: `PreprocessedObject` — The shelf whose contents are grouped.
- `members`: `list[PreprocessedObject]` — Objects declaring *shelf* as the place they stand on.
- `shelf_bounds`: `VolumetricBoundingBox` — The shelf mesh's own measurements, whose vertical reach locates its base and top and so gives the layers their heights.
- `measurements`: `MeshMeasurements` — Supplies each object mesh's reach, which locates the slab an object rests on.

**Returns:** `list[RelationalCircuitExperimentShelfLayer]` — The shelf's layers, lowest first; empty when nothing qualifies.

**Implementation Details:**
- Key calls: `RelationalCircuitExperimentShelfLayer`, `ShelfExtractor._object_in_content_frame`, `ShelfExtractor._relative_height`, `ShelfExtractor._vertical_clearance`, `enumerate`, `zip`, `sum`, `ShelfExtractor._object_bottom`, `len`, `float` (+11 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:735 (ShelfExtractor.extract)`

#### `ShelfExtractor.extract`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L686-L754`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L686-L754) (69 LOC)

```python
def extract(self, objects: list[PreprocessedObject], bounds_by_source_id: dict[str, VolumetricBoundingBox], shelf_ids: set[str], measurements: MeshMeasurements) -> list[RelationalCircuitExperimentShelf]
```

**Explanation:** Groups non-shelf objects in `objects` by `place_id` (excluding shelf-like objects placed atop other shelves so shelves are not trained to contain shelves), iterates over all `shelf_ids` that have both contents and cached `bounds_by_source_id`, extracts layers via `_layers_of_shelf`, and returns one `RelationalCircuitExperimentShelf` per populated shelf using `shelf_bounds.height` as z-scale.

**Contract (Docstring):** Build one `RelationalCircuitExperimentShelf` per shelf that holds
something, carrying its own pose and its layers in order from the bottom up.

Shelf membership comes from an object's `place_id` naming the shelf it stands
on, rather than from spatial containment. Keeping the shelf itself, rather than
loose layers, is what preserves both that grouping and the layers' order -- and
lets a caller draw how many layers a generated shelf should have from the real
distribution.

Objects whose position could not be centred on their mesh are left out; see
`_layers_of_shelf`. An object that is itself classified as a shelf-like
parent is also left out of *another* shelf's contents -- the raw dataset records
a smaller piece of shelf-like furniture standing on a bigger one this way, and
counting it as ordinary content teaches the circuit that shelves commonly hold
other shelves.

**Parameters:**
- `objects`: `list[PreprocessedObject]` — Processed objects.
- `bounds_by_source_id`: `dict[str, VolumetricBoundingBox]` — Each shelf mesh's own measurements, by source id. A shelf with no entry is skipped, since its layers' heights would be guesswork.
- `shelf_ids`: `set[str]` — Ids of the raw objects classified as shelf-like; an object absent from it is not treated as a shelf, and one present in it is never treated as another shelf's content.
- `measurements`: `MeshMeasurements` — Supplies each object mesh's reach, used to locate slabs.

**Returns:** `list[RelationalCircuitExperimentShelf]` — The shelves that hold at least one layer.

**Implementation Details:**
- Key calls: `bounds_by_source_id.get`, `self._layers_of_shelf`, `shelves.append`, `RelationalCircuitExperimentShelf`, `Scale`, `objects_by_place_id[object_.place_id].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1069 (Sage10kPreprocessingRun._process_room_shard)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:153 (_layers_by_shelf)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:559 (test_a_wider_clustering_tolerance_merges_nearby_heights_into_one_layer)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:579 (test_a_wider_edge_margin_excludes_an_object_near_the_shelf_edge)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:721 (test_a_shelf_of_no_measurable_height_reads_as_sitting_at_its_base)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:744 (test_a_shelf_whose_mesh_was_never_measured_is_skipped)` (+6 more)

### Class `Sage10kPreprocessingRun`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L759-L1132`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L759-L1132) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 7 test

Orchestrates one run of the sage10k preprocessing pipeline against a pair of
database URIs: dropping and rebuilding the processed schema, discovering shelves and
rooms, and running the read-convert-write object pass across worker processes.

Mesh measurement has no pass of its own: a source_id names a mesh cached under
exactly one scene directory (never shared between rooms -- confirmed against the
live sage10k corpus, see `experiments.shelf_generation_experiments.utils.build_source_id_to_path`),
so nothing is gained by measuring ahead of time in a separate, shared pool. Each
shard's own `_process_room_shard` measures a mesh the first time one of its
own objects needs it, memoized by `MeshMeasurements` for the rest of that
shard's run, and never reports it back to this process or another shard.

Holds only the run's own configuration -- URIs, read and worker-pool tuning, and
the `ShelfExtractor` each shard groups its shelves with -- never a database
session or engine: `_process_objects` delegates to
`_process_objects_in_parallel`, which submits `_process_room_shard` to
its own worker pool -- each shard builds its own worker-local sessions from
`sage10k_database_uri`/`processed_database_uri` rather than sharing a
connection held here. `_process_objects_in_parallel` and
`_process_room_shard` read those URIs straight off `self` instead of taking
them as parameters: a bound instance method pickles by pickling the instance behind
it, and this dataclass holds nothing but plain configuration, so it pickles as
cleanly as the staticmethods that submit to the same
`spawn`-context `concurrent.futures.ProcessPoolExecutor`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sage10k_database_uri` | `str` | *(required)* | Connection string for the raw database. |
| `processed_database_uri` | `str` | *(required)* | Connection string for the processed database this run writes to. |
| `scenes_root` | `Path` | *(required)* | Root directory that contains individual scene folders, passed to `build_source_id_to_path` to locate shelf-relevant meshes. |
| `object_pass_worker_cap` | `int` | `32` | Upper bound on parallel workers for the read-convert-write object pass.  The constraint here is concurrent write throughput to the processed database, not CPU, so this stays far below the host's core count. |
| `stream_chunk_size` | `int` | `2000` | Rows fetched per round trip while the raw dataset is read.  The dataset does not fit in memory as a whole, so it is walked in chunks and each object is written out and let go of before the next arrives. |
| `shelf_extractor` | `ShelfExtractor` | `field(default_factory=ShelfExtractor)` | Groups each shard's shelf contents into layers. |

#### `Sage10kPreprocessingRun._available_worker_count`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L825-L837`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L825-L837) (13 LOC)

```python
@staticmethod
def _available_worker_count(cap: int) -> int
```

**Explanation:** How many worker processes to use for a parallel pass, bounded by *cap*.

**Parameters:**
- `cap`: `int` — The most workers ever worth using for this pass, regardless of how many cores the host has.

**Returns:** `int` — The worker count to use.

**Implementation Details:**
- Key calls: `min`, `hasattr`, `len`, `os.sched_getaffinity`, `os.cpu_count`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:894 (Sage10kPreprocessingRun.run)`

#### `Sage10kPreprocessingRun.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L839-L909`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L839-L909) (71 LOC)

```python
def run(self) -> None
```

**Explanation:** Top-level orchestrator for a full Sage10k preprocessing pass. Drops and rebuilds the processed ORM schema, discovers shelves and distinct room IDs, narrows `build_source_id_to_path(self.scenes_root)` to shelf-relevant `source_id`s, executes room-sharded parallel conversion and shelf extraction across up to `object_pass_worker_cap` workers, and prints a consolidated `PreprocessingSummary.report()`.

**Contract (Docstring):** Read the raw sage10k layouts and store a processed, fitting-ready copy of them
in the processed database, then print a summary of what it wrote.

Every correction that shelf-layout fitting used to repeat on each run --
unifying object types, centring positions on their meshes, discarding
objects that overhang their shelf, grouping shelf contents into layers and
expressing their poses in the shelf's content frame -- is applied once here
instead.

The read-convert-write object pass runs across several worker processes,
split by room, since a shelf and everything standing on it always share one:
each shard resolves both its own objects and its own shelves start to finish,
measuring their meshes itself along the way, and writes them to the processed
database itself. Only the summary counts `PreprocessingSummary` reports
are gathered back into this process.

The processed database is dropped and rebuilt, so a re-run replaces the
stored dataset rather than appending a second copy of it.

> **Note:**
    Safe to run as this module's own entry point (`python -m ...preprocess_sage10k`).
    The object pass spawns worker processes that re-execute whatever module ran as
    the entry point, which gives `PreprocessedObject` a second identity there, distinct
    from the one the generated DAO interface maps. `krrood.ormatic.data_access_objects.helper.get_dao_class`
    resolves that back to the same DAO regardless, by falling back to matching on
    the defining file and qualified name when a straight identity match fails and
    one of the two candidates was loaded as `__main__` or `__mp_main__`.

> **Note:**
    The stored `description` and `place_guidance` text is deliberately
    left unscored. Running
    `semantic_digital_twin.semantic_annotations.description_matching.DescriptionCategoryScorer`
    over it is a natural enrichment of this data, but it is transformer
    inference per object over the whole dataset and belongs in its own
    opt-in stage.

**Returns:** `None`

**Implementation Details:**
- Key calls: `PreprocessingSummary(shard_results=shard_results, relevant_source_id_count=len(shelf_contents.relevant_source_ids), tota`, `PreprocessingSummary`, `len`, `time.time`, `self._process_objects`, `Sage10kPreprocessingRun._available_worker_count`, `build_source_id_to_path(self.scenes_root).items`, `build_source_id_to_path`, `print`, `self._discover_shelves_and_rooms` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1159 (main)`

#### `Sage10kPreprocessingRun._drop_and_create_processed_schema`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L911-L920`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L911-L920) (10 LOC)

```python
def _drop_and_create_processed_schema(self) -> None
```

**Explanation:** Drop and recreate the processed database's schema, so a re-run replaces the
stored dataset rather than appending a second copy of it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Base.metadata.create_all`, `drop_database`, `create_engine`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:878 (Sage10kPreprocessingRun.run)`

#### `Sage10kPreprocessingRun._discover_shelves_and_rooms`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L922-L950`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L922-L950) (29 LOC)

```python
def _discover_shelves_and_rooms(self) -> tuple[ShelfContents, list[str]]
```

**Explanation:** Opens a short-lived SQLAlchemy session on `self.sage10k_database_uri`, invokes `ShelfContents.from_raw_objects`, queries all distinct `Sage10kObjectDAO.room_id` values, and closes the session and disposes the engine before returning so no parent DB connection leaks into spawned worker processes.

**Contract (Docstring):** Find the shelves among the raw objects and every room id to distribute across
the object-pass shards.

Closes its own session and disposes its own engine before returning: nothing
after this point may hold a database connection open once the worker process
pools are created, since a connection opened here is not safe to share with a
forked or spawned worker.

**Returns:** `tuple[ShelfContents, list[str]]` — The discovered shelf contents, and every room id in the raw dataset.

**Implementation Details:**
- Key calls: `sage10k_engine.dispose`, `sage10k_session.close`, `list`, `sage10k_session.execute(select(Sage10kObjectDAO.room_id).distinct()).scalars`, `sage10k_session.execute`, `select(Sage10kObjectDAO.room_id).distinct`, `select`, `ShelfContents.from_raw_objects`, `ShelfMembershipClassifier`, `Session` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:880 (Sage10kPreprocessingRun.run)`

#### `Sage10kPreprocessingRun._process_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L952-L969`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L952-L969) (18 LOC)

```python
def _process_objects(self, room_ids: list[str], source_id_to_path: dict[str, Path], shelf_ids: set[str], worker_count: int) -> list[ObjectPassShardResult]
```

**Explanation:** Run the read-convert-write object pass across a capped worker pool.

**Parameters:**
- `room_ids`: `list[str]`
- `source_id_to_path`: `dict[str, Path]`
- `shelf_ids`: `set[str]`
- `worker_count`: `int`

**Returns:** `list[ObjectPassShardResult]` — One result per shard.

**Implementation Details:**
- Key calls: `self._process_objects_in_parallel`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:897 (Sage10kPreprocessingRun.run)`

#### `Sage10kPreprocessingRun._streamed_raw_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L971-L995`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L971-L995) (25 LOC)

```python
def _streamed_raw_objects(self, session: Session, room_ids: list[str] | None=None) -> Iterator[Sage10kObjectDAO]
```

**Explanation:** Constructs a chunked SQLAlchemy query (`yield_per=self.stream_chunk_size`) over `Sage10kObjectDAO` with eager `joinedload` on `position`, `rotation`, and `dimensions`, optionally filtered by `room_ids`, and returns a streaming iterator of raw DAO rows.

**Contract (Docstring):** Walk raw objects, in chunks, with the pose relationships already loaded.

**Parameters:**
- `session`: `Session` — Session on the raw sage10k database.
- `room_ids`: `list[str] | None` = `None` — When given, only objects in these rooms are walked -- how the object pass is split into independent shards.

**Returns:** `Iterator[Sage10kObjectDAO]` — The raw objects, one at a time.

**Implementation Details:**
- Key calls: `iter`, `session.scalars`, `statement.where`, `Sage10kObjectDAO.room_id.in_`, `select(Sage10kObjectDAO).options(joinedload(Sage10kObjectDAO.position), joinedload(Sage10kObjectDAO.rotation), joinedloa`, `select(Sage10kObjectDAO).options`, `select`, `joinedload`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1060 (Sage10kPreprocessingRun._process_room_shard)`

#### `Sage10kPreprocessingRun._partition_round_robin`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L998-L1014`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L998-L1014) (17 LOC)

```python
@staticmethod
def _partition_round_robin(items: list[str], partition_count: int) -> list[list[str]]
```

**Explanation:** Split *items* into *partition_count* roughly equal, interleaved groups.

Round-robin, rather than contiguous slices, so an ordering correlated with how
busy a room is (if any) does not concentrate onto one shard.

**Parameters:**
- `items`: `list[str]` — The items to split.
- `partition_count`: `int` — How many groups to split into.

**Returns:** `list[list[str]]` — The groups, each in *items*'s original relative order.

**Implementation Details:**
- Key calls: `enumerate`, `partitions[index % partition_count].append`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1114 (Sage10kPreprocessingRun._process_objects_in_parallel)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1126 (test_partition_round_robin_splits_evenly_and_preserves_relative_order)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1134 (test_partition_round_robin_leaves_extra_partitions_empty)`

#### `Sage10kPreprocessingRun._process_room_shard`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L1016-L1087`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L1016-L1087) (72 LOC)

```python
def _process_room_shard(self, room_ids: list[str], source_id_to_path: dict[str, Path], shelf_ids: set[str], shard_label: str) -> ObjectPassShardResult
```

**Explanation:** Worker entry point executing inside a spawned child process for a disjoint slice of `room_ids`. Creates worker-local raw and processed DB sessions, streams and converts objects into `PreprocessedObject` via `from_sage10k_object`, retains shelf-relevant items in `ShelfContents`, writes all converted objects with `BatchedRecordWriter`, extracts and stores `RelationalCircuitExperimentShelf` rows via `self.shelf_extractor.extract`, and returns an `ObjectPassShardResult`.

**Contract (Docstring):** Read, convert and write every object in *room_ids*, then extract and store the
shelves among them, all in one worker process.

A shelf and everything standing on it always share a room, so a shard that owns
a room already owns everything shelf extraction needs for it -- nothing has to
travel back to the parent process, unlike the objects and shelves themselves,
which this shard writes straight to the processed database through its own
session. Mesh measurement is no exception: a source_id belongs to exactly one
scene directory, so this shard's own `MeshMeasurements` measures whatever
it needs the first time it is asked, and neither receives another shard's
measurements nor reports its own back.

Runs in its own, freshly spawned process with its own database connections: a
connection opened in the parent is not safe to share across processes, so this
builds everything it needs from scratch rather than inheriting anything from the
parent.

**Parameters:**
- `room_ids`: `list[str]` — The rooms this shard is responsible for.
- `source_id_to_path`: `dict[str, Path]` — Maps a mesh's source id to its cached scene directory.
- `shelf_ids`: `set[str]` — Ids of the raw objects classified as shelf-like.
- `shard_label`: `str` — Distinguishes this shard's progress output from the other shards running alongside it.

**Returns:** `ObjectPassShardResult` — This shard's counts.

**Implementation Details:**
- Key calls: `ObjectPassShardResult`, `len`, `sum`, `BatchedRecordWriter(session=processed_session, label=f'shelves[{shard_label}]').store_all`, `BatchedRecordWriter`, `self.shelf_extractor.extract`, `shelf_contents.shelf_bounds`, `object_writer.finish`, `self._streamed_raw_objects`, `PreprocessedObject.from_sage10k_object` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1124 (Sage10kPreprocessingRun._process_objects_in_parallel)`

#### `Sage10kPreprocessingRun._process_objects_in_parallel`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:L1089-L1132`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py#L1089-L1132) (44 LOC)

```python
def _process_objects_in_parallel(self, room_ids: list[str], source_id_to_path: dict[str, Path], shelf_ids: set[str], worker_count: int) -> list[ObjectPassShardResult]
```

**Explanation:** Distributes `room_ids` round-robin into non-empty shards via `_partition_round_robin`, launches a `spawn`-context `ProcessPoolExecutor(max_workers=worker_count)`, submits `self._process_room_shard` for each shard, and gathers all `ObjectPassShardResult` summaries.

**Contract (Docstring):** Read, convert and write every raw object across *worker_count* worker processes,
each responsible for a disjoint slice of rooms, storing both the objects and the
shelves it finds among them.

A shelf and everything standing on it always share a room, so splitting on room
id is what lets each shard resolve its own objects and its own shelves start to
finish, with no coordination -- and no data -- passed back to this process
beyond counts.

**Parameters:**
- `room_ids`: `list[str]` — Every room id to distribute across shards.
- `source_id_to_path`: `dict[str, Path]` — Maps a mesh's source id to its cached scene directory.
- `shelf_ids`: `set[str]` — Ids of the raw objects classified as shelf-like.
- `worker_count`: `int` — How many worker processes to split the work across.

**Returns:** `list[ObjectPassShardResult]` — One result per shard.

**Implementation Details:**
- Key calls: `ProcessPoolExecutor`, `multiprocessing.get_context`, `pool.submit`, `len`, `enumerate`, `future.result`, `Sage10kPreprocessingRun._partition_round_robin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:964 (Sage10kPreprocessingRun._process_objects)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1181 (test_sharded_object_pass_writes_every_object_exactly_once)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1220 (test_reading_the_raw_dataset_in_chunks_smaller_than_it_stores_every_object)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1283 (test_sharded_object_pass_keeps_shelf_contents_regardless_of_shard)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1364 (test_only_shelf_relevant_meshes_are_measured)`
