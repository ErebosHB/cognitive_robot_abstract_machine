[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.shelf_generation_experiments.utils`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py) (324 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 3 classes, 1 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the 100+ generalized `ObjectType` enum categories, `MeshCandidate` asset descriptors, `MeshTypeMatcher` (selecting category-matched meshes respecting `max_extents` and log-ratio `target_extents` tolerance), and `build_source_id_to_path` (indexing unambiguous `{source_id}.ply` + texture pairs across Sage10k scene folders while excluding colliding IDs).

## Contents

- **Top-Level Functions:** [`build_source_id_to_path`](#build_source_id_to_path)
- **Classes:** [`ObjectType`](#class-objecttype) (0 methods), [`MeshCandidate`](#class-meshcandidate) (0 methods), [`MeshTypeMatcher`](#class-meshtypematcher) (3 methods)

## Top-Level Functions

### `build_source_id_to_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py:L293-L324`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py#L293-L324) (32 LOC)

```python
def build_source_id_to_path(scenes_root: Path) -> dict[str, Path]
```

**Explanation:** Scans all scene subdirectories under `scenes_root` for `objects/{source_id}.ply` files that have a companion `{source_id}_texture.png`, returning `{source_id: scene_directory}` exclusively for source IDs that appear in exactly one scene (filtering out hash collisions across independent Sage10k scene generations).

**Contract (Docstring):** Scan *scenes_root* and return a mapping from source_id to its scene directory.

Each scene directory is expected to contain an `objects/` sub- folder with files
named `{source_id}.ply`.

A source_id found under more than one scene directory is left out of the result
rather than resolved to either one: source_ids are short, hash-like strings, and two
scenes' independent generation processes can produce the same one for two unrelated
meshes (confirmed against the live sage10k corpus: ~30 of 564,896 distinct
source_ids collide this way). Picking one scene would silently measure objects in
the other against the wrong mesh's bounding box.

**Parameters:**
- `scenes_root`: `Path` — Root directory that contains individual scene folders.

**Returns:** `dict[str, Path]` — `{source_id: scene_directory}` for every unambiguous PLY file found under any scene.

**Implementation Details:**
- Key calls: `scene_directories_by_source_id.items`, `len`, `scenes_root.iterdir`, `objects_directory.is_dir`, `objects_directory.glob`, `texture_file.exists`, `scene_directories_by_source_id[ply_file.stem].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:890 (Sage10kPreprocessingRun.run)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_utils.py:39 (test_a_source_id_resolves_to_its_own_scene_directory)`, `test/experiments_test/test_circuit_shelves_experiments/test_utils.py:54 (test_a_source_id_shared_by_two_scenes_is_dropped)`, `test/experiments_test/test_circuit_shelves_experiments/test_utils.py:68 (test_an_unambiguous_source_id_survives_alongside_a_collision)`

## Classes

### Class `ObjectType`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py:L14-L129`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py#L14-L129) | **Bases:** `StrEnum` | **Class references:** 50 prod, 50 test

Generalized object categories that unify the tens of thousands of distinct, near-
instance-specific `object_type` strings found in the raw sage10k dataset (for
example `"book1"`, `"book_table2"` and `"bookchair8eba7fdc"` all belong to the
same real-world category of object).

> **Note:**
    Mapping the raw sage10k strings onto these generalized members is
    handled separately; this enum only defines the target categories.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MeshCandidate`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py:L134-L164`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py#L134-L164) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 10 prod, 12 test

A mesh asset available for rendering a sampled object, together with the generalized
object type it was captured from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_directory` | `Path` | *(required)* | Directory containing the `objects/` sub-folder with this mesh's PLY and texture files. |
| `source_id` | `str` | *(required)* | Identifier used to look up this mesh's PLY and texture files within `scene_directory`. |
| `object_type` | `ObjectType` | *(required)* | The generalized category of the object this mesh was captured from. |
| `scale` | `Scale \| None` | `None` | The mesh's own real-world size, as `(length, width, height)` on `(x, y, z)`, used to decide whether it fits a target space.  `None` when the size is unknown, in which case the candidate is treated as always fitting. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MeshTypeMatcher`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py:L168-L290`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py#L168-L290) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Selects, from a pool of candidate meshes, a random one captured from an object of
the same `ObjectType`.

Object-type labels in the source dataset are effectively per-
instance identifiers rather than real categories, so grouping meshes by
their already-generalized `ObjectType` -- rather than matching
declared size -- is what keeps a randomly-drawn mesh semantically
plausible for the category an object was sampled as.

> **Note:**
    If the pool holds no mesh of the requested type, `None` is returned
    rather than a mesh of some other type. Substituting was what strewed
    generated rooms with arbitrary objects: the cache holds only a few
    hundred floor-capable meshes across dozens of types, so a sampled bed or
    sofa routinely became whichever mesh happened to be drawn.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `candidates` | `list[MeshCandidate]` | *(required)* | Pool of meshes to choose from. |

#### `MeshTypeMatcher.random_match`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py:L192-L241`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py#L192-L241) (50 LOC)

```python
def random_match(self, object_type: ObjectType, max_extents: Scale | None=None, target_extents: Scale | None=None, maximum_size_ratio: float=2.0) -> MeshCandidate | None
```

**Explanation:** Selects a `MeshCandidate` from `self.candidates` matching `object_type` and optionally bounded per-axis by `max_extents` (`_fits`). Returns a uniform random eligible choice when `target_extents` is `None`, or filters candidates within `math.log(maximum_size_ratio)` under `_size_mismatch` and returns the closest match (or `None` if no candidate qualifies, avoiding cross-category substitution).

**Contract (Docstring):** Return a candidate whose `MeshCandidate.object_type` equals *object_type*,
or `None` when the pool holds none.

*max_extents* is an upper bound: candidates larger than it on any axis are
ineligible, which is how shelf contents are kept from piercing the layer above.
*target_extents* is a size to aim for: candidates further than
*maximum_size_ratio* from it on any axis are ineligible, and the closest
remaining one is returned rather than a random one.

**Parameters:**
- `object_type`: `ObjectType` — The category of the object a mesh is selected for.
- `max_extents`: `Scale | None` = `None` — Upper bound on the mesh's width/length/height, as ``(length, width, height)` on `(x, y, z)``.
- `target_extents`: `Scale | None` = `None` — Size the mesh should match as closely as possible, in the same axis convention as *max_extents*.
- `maximum_size_ratio`: `float` = `2.0` — Largest factor by which a candidate's real size may differ from *target_extents* on any axis, in either direction.

**Returns:** `MeshCandidate | None` — The selected candidate, or `None` when nothing is eligible.

**Implementation Details:**
- Key calls: `min`, `math.log`, `self._size_mismatch`, `random.choice`, `self._fits`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:804 (RelationalCircuitExperimentShelf.match_meshes)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_utils.py:88 (test_a_candidate_at_the_maximum_size_ratio_is_still_matched)`, `test/experiments_test/test_circuit_shelves_experiments/test_utils.py:101 (test_a_candidate_beyond_the_maximum_size_ratio_is_not_matched)`

#### `MeshTypeMatcher._size_mismatch`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py:L244-L270`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py#L244-L270) (27 LOC)

```python
@staticmethod
def _size_mismatch(candidate: MeshCandidate, target_extents: Scale) -> float
```

**Explanation:** Computes the worst-case per-axis scale discrepancy between `candidate.scale` and `target_extents` as `max(abs(log(measured / target)))` over positive dimensions (returning `0.0` when `candidate.scale` is `None`), treating half-size and double-size mismatches symmetrically.

**Contract (Docstring):** How far *candidate*'s real size is from *target_extents*, as the largest
absolute log-ratio across the three axes.

A log-ratio is used so that being twice too large and half too large count
equally. Candidates of unknown size score as a perfect match, since there is
nothing to judge them on and dropping them would thin an already sparse pool.

**Parameters:**
- `candidate`: `MeshCandidate` — The mesh candidate to score.
- `target_extents`: `Scale` — The size the mesh should match, as ``(length, width, height)` on `(x, y, z)``.

**Returns:** `float` — The mismatch, zero being an exact match.

**Implementation Details:**
- Key calls: `max`, `abs`, `math.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/utils.py:231 (MeshTypeMatcher.random_match)`

#### `MeshTypeMatcher._fits`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/utils.py:L273-L290`](../../../../../../experiments/src/experiments/shelf_generation_experiments/utils.py#L273-L290) (18 LOC)

```python
@staticmethod
def _fits(candidate: MeshCandidate, max_extents: Scale) -> bool
```

**Explanation:** Whether *candidate*'s real-world size stays within *max_extents* on every axis.
Candidates of unknown size are treated as fitting.

**Parameters:**
- `candidate`: `MeshCandidate` — The mesh candidate to test.
- `max_extents`: `Scale` — Per-axis upper bound, as `(length, width, height)` on `(x, y, z)`.

**Returns:** `bool` — `True` if the candidate fits or its size is unknown.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/utils.py:225 (MeshTypeMatcher.random_match)`
