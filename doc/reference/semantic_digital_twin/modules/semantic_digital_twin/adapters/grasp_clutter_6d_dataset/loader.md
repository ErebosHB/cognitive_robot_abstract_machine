[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.grasp_clutter_6d_dataset.loader`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py) (308 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 8 total functions/methods (5 active, 3 test-only, 0 unreferenced)

## Overview

Implements `GraspClutter6DDatasetLoader` along with model-variant, object-set, and split enums to download and extract `.7z` archives (via optional `py7zr`) and locate/load individual `GraspClutter6DScene` records.

## Contents

- **Classes:** [`GraspClutter6DModelVariant`](#class-graspclutter6dmodelvariant) (0 methods), [`GraspClutter6DObjectSet`](#class-graspclutter6dobjectset) (0 methods), [`GraspClutter6DSplit`](#class-graspclutter6dsplit) (0 methods), [`GraspClutter6DDatasetLoader`](#class-graspclutter6ddatasetloader) (8 methods)

## Classes

### Class `GraspClutter6DModelVariant`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L41-L53`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L41-L53) | **Bases:** `StrEnum` | **Class references:** 1 prod, 3 test

The dataset's model archives: millimeter- and meter-unit point-cloud (`.ply`) and mesh
(`.obj`) variants, plus a simplified/watertight `EVAL` variant used for pose-error
metrics. See `GraspClutter6DDatasetLoader.download_models`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspClutter6DObjectSet`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L56-L66`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L56-L66) | **Bases:** `StrEnum` | **Class references:** 1 prod, 4 test

The two object catalogs GraspClutter6D's scenes are built from. See
`GraspClutter6DDatasetLoader.available_scene_ids`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspClutter6DSplit`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L69-L76`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L69-L76) | **Bases:** `StrEnum` | **Class references:** 1 prod, 4 test

The dataset's train/test split. See
`GraspClutter6DDatasetLoader.available_scene_ids`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspClutter6DDatasetLoader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L80-L308`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L80-L308) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

Loader for scenes of the GraspClutter6D dataset
(https://huggingface.co/datasets/GraspClutter6D/GraspClutter6D), a dataset of 1000
densely cluttered bin/shelf/table scenes (~14 objects/scene, 200 object models plus
the standard YCB-Video objects), annotated with per-frame 6D object poses in the BOP
dataset format (https://github.com/thodan/bop_toolkit).

> **Important:**
    Unlike this package's other dataset loaders (e.g.
    `semantic_digital_twin.adapters.sage_10k_dataset.loader.Sage10kDatasetLoader`),
    GraspClutter6D does not store scenes as separate repository files - all 1000
    scenes are packed into one combined, 5-volume, ~203 GB `scenes.7z` archive, so
    there is no way to fetch a single scene without downloading and extracting that
    entire archive first. `download_split_info` and `download_models` are
    comparatively small (KB-GB) and safe to call freely; `download_scenes` is
    not.

> **Note:**
    Requires the `huggingface_hub` and `py7zr` packages.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | `field(default_factory=lambda: Path.home() / 'graspclutter6d-dataset')` | The directory archives are downloaded to and extracted in. |
| `token` | `str \| None` | `field(default_factory=lambda: os.environ.get('HF_TOKEN'))` | The Hugging Face access token used to download the dataset.  The dataset is public, so this is only needed to raise Hugging Face's anonymous- access rate limit. |
| `repository_id` | `str` | `'GraspClutter6D/GraspClutter6D'` | The Hugging Face dataset repository ID. |
| `_scenes_archive_parts` | `tuple[str, ...]` | `field(default=('scenes.7z.001', 'scenes.7z.002', 'scenes.7z.003', 'scenes.7z.004', 'scenes.7z.005'), init=False, repr=False)` | The 5 volumes of the dataset's one combined scenes archive (~203 GB total), split because Hugging Face Hub caps individual file size. |

#### `GraspClutter6DDatasetLoader._download_archive`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L134-L149`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L134-L149) (16 LOC)

```python
def _download_archive(self, filename: str) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `filename`: `str` — The archive's path within the repository, e.g. `"models_eval.7z"`.

**Returns:** `Path` — The path the archive was downloaded to. Returns early without a network call if it is already there.

**Implementation Details:**
- Key calls: `Path`, `huggingface_hub.hf_hub_download`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:204 (GraspClutter6DDatasetLoader.download_split_info)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:222 (GraspClutter6DDatasetLoader.download_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:239 (GraspClutter6DDatasetLoader.download_scenes)`

#### `GraspClutter6DDatasetLoader._extract_archive`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L152-L194`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L152-L194) (43 LOC)

```python
@staticmethod
def _extract_archive(archive_path: Path, extraction_root: Path, expected_name: str) -> Path
```

**Explanation:** Extracts a single- or multi-volume `.7z` GraspClutter6D archive into `extraction_root` using `py7zr.SevenZipFile` and returns `extraction_root / expected_name`, short-circuiting immediately if that directory already exists. It raises `ImportError` if the optional `py7zr` dependency is missing, cleans up partial extractions on failure, and validates the expected top-level folder structure via `GraspClutter6DArchiveLayoutError`.

**Contract (Docstring):** Extract a (possibly multi-volume) 7z archive into `extraction_root`, returning
the subdirectory the archive itself creates.

Every one of this dataset's archives is packed with one top-level folder
matching the archive's own name (confirmed for `split_info.7z` and
`models_eval.7z`; assumed by the same naming convention for the others, and
checked below rather than trusted blindly) - so this extracts straight into
`extraction_root` instead of a pre-named subdirectory, which would otherwise
double that path segment (e.g. `models_eval/models_eval/obj_000001.ply`).

**Parameters:**
- `archive_path`: `Path` — The archive's first (or only) volume.
- `extraction_root`: `Path` — The parent directory to extract into.
- `expected_name`: `str` — The top-level folder name the archive is expected to create.

**Returns:** `Path` — `extraction_root / expected_name`. Returns early without extracting if this already exists.

**Implementation Details:**
- Key calls: `expected_directory.is_dir`, `GraspClutter6DArchiveLayoutError`, `py7zr.SevenZipFile`, `str`, `archive.extractall`, `shutil.rmtree`, `extraction_root.mkdir`, `ImportError`, `expected_directory.exists`
- Raises: `GraspClutter6DArchiveLayoutError` (if extraction does not produce `extraction_root / expected_name`.); `ImportError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:205 (GraspClutter6DDatasetLoader.download_split_info)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:223 (GraspClutter6DDatasetLoader.download_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:241 (GraspClutter6DDatasetLoader.download_scenes)`

#### `GraspClutter6DDatasetLoader.download_split_info`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L196-L205`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L196-L205) (10 LOC)

```python
def download_split_info(self) -> Path
```

**Explanation:** Download and extract `split_info.7z` (~12 KB): the train/test scene id lists used
by `available_scene_ids`, and an `obj_ids_per_scene.json` used by
`object_ids_for_scene`.

**Returns:** `Path` — The extracted `split_info` directory.

**Implementation Details:**
- Key calls: `self._extract_archive`, `self._download_archive`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:255 (GraspClutter6DDatasetLoader.available_scene_ids)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:274 (GraspClutter6DDatasetLoader.object_ids_for_scene)`

#### `GraspClutter6DDatasetLoader.download_models`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L207-L223`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L207-L223) (17 LOC)

```python
def download_models(self, variant: GraspClutter6DModelVariant=GraspClutter6DModelVariant.EVAL) -> Path
```

**Explanation:** Download and extract one of the dataset's model archives.

**Parameters:**
- `variant`: `GraspClutter6DModelVariant` = `GraspClutter6DModelVariant.EVAL` — Defaults to `GraspClutter6DModelVariant.EVAL` (~87 MB, simplified/watertight meshes) as the cheapest variant to fetch; pass `GraspClutter6DModelVariant.MODELS` for the full-detail millimeter- unit meshes, or `GraspClutter6DModelVariant.METERS` for the meter-unit variant (pair this with `mesh_unit_scale=1.0` on `semantic_digital_twin.adapters.grasp_clutter_6d_dataset.schema.GraspClutter6DScene.create_world`).

**Returns:** `Path` — The extracted directory, containing `obj_%06d.ply`/`.obj` files and `models_info.json`.

**Implementation Details:**
- Key calls: `self._extract_archive`, `self._download_archive`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_loader.py:75 (test_download_models_eval)`

#### `GraspClutter6DDatasetLoader.download_scenes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L225-L241`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L225-L241) (17 LOC)

```python
def download_scenes(self) -> Path
```

**Explanation:** Download and extract the entire ~203 GB, 5-part `scenes.7z` archive.

> **Warning:**
    There is no way to fetch a single scene from this dataset - see the class
    docstring. This downloads and extracts all 1000 scenes.

**Returns:** `Path` — The extracted `scenes` directory.

**Implementation Details:**
- Key calls: `self._extract_archive`, `self._download_archive`, `expected_directory.exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:294 (GraspClutter6DDatasetLoader.load_scene)`

#### `GraspClutter6DDatasetLoader.available_scene_ids`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L243-L259`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L243-L259) (17 LOC)

```python
def available_scene_ids(self, object_set: GraspClutter6DObjectSet=GraspClutter6DObjectSet.GRASP, split: GraspClutter6DSplit=GraspClutter6DSplit.TRAIN) -> tuple[str, ...]
```

**Explanation:** List the scene ids of one split, without downloading any scene data.

**Parameters:**
- `object_set`: `GraspClutter6DObjectSet` = `GraspClutter6DObjectSet.GRASP` — Which object catalog the scenes are built from.
- `split`: `GraspClutter6DSplit` = `GraspClutter6DSplit.TRAIN` — Which split to list.

**Returns:** `tuple[str, ...]` — The scene ids of that split, e.g. `("000005", "000009", ...)`.

**Implementation Details:**
- Key calls: `tuple`, `json.loads`, `file_path.read_text`, `self.download_split_info`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_loader.py:54 (test_available_scene_ids)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_loader.py:62 (test_object_ids_for_scene)`

#### `GraspClutter6DDatasetLoader.object_ids_for_scene`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L261-L277`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L261-L277) (17 LOC)

```python
def object_ids_for_scene(self, scene_id: str) -> tuple[int, ...]
```

**Explanation:** > **Note:**
    That file keys scenes by their plain (non-zero-padded) integer index rather
    than the zero-padded id used everywhere else in the dataset (including
    `available_scene_ids`); this method converts between the two under the
    assumption that they correspond 1:1 in numeric order, which matches every
    scene id observed so far but is not documented by the dataset itself.

**Parameters:**
- `scene_id`: `str` — A scene id, e.g. `"000005"`.

**Returns:** `tuple[int, ...]` — The object ids present anywhere in that scene, from `split_info/obj_ids_per_scene.json`.

**Implementation Details:**
- Key calls: `tuple`, `str`, `int`, `json.loads`, `file_path.read_text`, `self.download_split_info`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_loader.py:67 (test_object_ids_for_scene)`

#### `GraspClutter6DDatasetLoader.load_scene`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:L279-L308`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py#L279-L308) (30 LOC)

```python
def load_scene(self, scene_id: str) -> GraspClutter6DScene
```

**Explanation:** Locates and parses a single GraspClutter6D scene by `scene_id` from the extracted scenes directory returned by `download_scenes()`. Because internal split/object-set nesting is not fixed ahead of time, it recursively searches with `rglob(scene_id)` for directories containing `scene_camera.json`, raises `GraspClutter6DSceneNotFoundError` unless exactly one match is found, and delegates parsing to `GraspClutter6DScene.from_directory`.

**Contract (Docstring):** Load one scene's annotations from the already-downloaded/extracted scenes
directory (see `download_scenes`).

Since this dataset's internal folder nesting under `scenes/` (e.g. by split
and/or object set) is not documented anywhere fetchable without downloading the
entire ~203 GB archive, this searches for it by name instead of assuming a fixed
path.

**Parameters:**
- `scene_id`: `str` — The scene id to load, e.g. `"000005"`.

**Returns:** `GraspClutter6DScene` — The parsed scene.

**Implementation Details:**
- Key calls: `GraspClutter6DScene.from_directory`, `len`, `GraspClutter6DSceneNotFoundError`, `tuple`, `scenes_directory.rglob`, `path.is_dir`, `(path / 'scene_camera.json').is_file`, `self.download_scenes`
- Raises: `GraspClutter6DSceneNotFoundError` (if `scene_id` does not resolve to exactly one folder under the scenes directory.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:76 (ObjectClassMesh.estimator_mesh_file)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:792 (Mesh._load_in_meters)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:991 (Mesh.is_textured)`
- Test references: `test/robokudo_test/test_foundation_pose.py:405 (test_mesh_file_declaring_its_unit_is_rewritten_in_meters)`
