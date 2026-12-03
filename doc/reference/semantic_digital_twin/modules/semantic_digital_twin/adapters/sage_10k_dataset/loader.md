[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.sage_10k_dataset.loader`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py) (177 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (4 active, 1 test-only, 1 unreferenced)

## Overview

Implements `Sage10kDatasetLoader` to list scene URLs from the `nvidia/SAGE-10k` Hugging Face dataset, download and unzip scene archives, and parse them into `Sage10kScene` objects.

## Contents

- **Classes:** [`Sage10kDatasetLoader`](#class-sage10kdatasetloader) (6 methods)

## Classes

### Class `Sage10kDatasetLoader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L32-L177`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py#L32-L177) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 5 test

Loader for scenes from the Sage10k dataset.

This loader currently does not load Windows of walls.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | `field(default_factory=lambda: Path.home() / 'sage-10k-scenes')` | The directory where the scene should be downloaded to. |

#### `Sage10kDatasetLoader._download_scene_if_not_exists`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L44-L78`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py#L44-L78) (35 LOC)

```python
def _download_scene_if_not_exists(self, scene_url: str) -> Path
```

**Explanation:** Downloads a zipped SAGE-10k scene from `scene_url` via streaming `requests.get`, extracts it into `self.directory / <stem>`, deletes the temporary archive, and returns the extracted directory (short-circuiting immediately if already extracted).

**Contract (Docstring):** Download the scene from the Sage10k dataset and unzip it.

Returns early if a directory with the requested scene already exists.

**Parameters:**
- `scene_url`: `str` — The URL of the scene to be downloaded.

**Returns:** `Path` — The path to the unzipped scene.

**Implementation Details:**
- Key calls: `logger.info`, `os.remove`, `str`, `ZipFile`, `zip_ref.extractall`, `extraction_directory.mkdir`, `requests.get`, `response.raise_for_status`, `zipped_scene.open`, `response.iter_content` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:128 (Sage10kDatasetLoader.create_scene)`

#### `Sage10kDatasetLoader._parse_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L80-L103`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py#L80-L103) (24 LOC)

```python
def _parse_json(self, extracted_dir: Path) -> Sage10kScene
```

**Explanation:** Parses the extracted directory to locate and load a specific JSON file, ensuring
there is exactly one valid file matching the naming pattern. Load the JSON into
a Sage10kScene object.

**Parameters:**
- `extracted_dir`: `Path` — The directory containing the extracted files to be parsed.

**Returns:** `Sage10kScene` — A Sage10kScene object created from the parsed JSON content. The object's `directory_path` attribute is also updated to the given `extracted_dir`.

**Implementation Details:**
- Key calls: `Sage10kScene._from_json`, `json.loads`, `json_file.read_text`, `ValueError`, `len`, `list`, `extracted_dir.glob`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:129 (Sage10kDatasetLoader.create_scene)`

#### `Sage10kDatasetLoader._delete_assets`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L105-L118`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py#L105-L118) (14 LOC)

```python
def _delete_assets(self, extracted_dir: Path)
```

**Explanation:** Delete the assets of a scene.

Use this when you only want to fetch all layout JSONS.

**Parameters:**
- `extracted_dir`: `Path` — The directory containing the extracted scene.

**Implementation Details:**
- Key calls: `shutil.rmtree`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Sage10kDatasetLoader.create_scene`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L120-L130`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py#L120-L130) (11 LOC)

```python
def create_scene(self, scene_url: str) -> Sage10kScene
```

**Explanation:** Downloads (if needed) a SAGE-10k scene archive from `scene_url` via `_download_scene_if_not_exists` and parses its JSON layout into a `Sage10kScene` via `_parse_json`.

**Contract (Docstring):** Create a scene from the given URL by downloading it and loading it into the
memory.

**Parameters:**
- `scene_url`: `str` — The URL of the scene to be loaded.

**Returns:** `Sage10kScene` — The Sage10kScene object.

**Implementation Details:**
- Key calls: `self._parse_json`, `self._download_scene_if_not_exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:353 (GraphOfConvexSetsFreespaceBenchmark.for_sage10k_scene)`, `experiments/src/experiments/sage_10k/demos.py:79 (Sage10kAbstractDemoHSRB.create_world)`
- Test references: `test/semantic_digital_twin_test/test_sage_10k/test_loader.py:61 (get_sage10k_scene)`

#### `Sage10kDatasetLoader.environment_name`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L133-L143`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py#L133-L143) (11 LOC)

```python
@staticmethod
def environment_name(scene_url: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene_url`: `str` — URL of a Sage10k scene.

**Returns:** `str` — A label for the scene, taken from the curated scene's name where the URL is one of `Sage10kActionableScenes` and from the URL's filename otherwise.

**Implementation Details:**
- Key calls: `Path`, `urlparse`, `str`, `scene.name.lower`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_sage_10k/test_loader.py:122 (test_curated_sage10k_scenes_are_named_after_the_scene)`, `test/semantic_digital_twin_test/test_sage_10k/test_loader.py:125 (test_curated_sage10k_scenes_are_named_after_the_scene)`

#### `Sage10kDatasetLoader.available_scenes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:L146-L177`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py#L146-L177) (32 LOC)

```python
@classmethod
def available_scenes(cls, repository: str='nvidia/SAGE-10k', folder_path: str='scenes') -> list[str]
```

**Explanation:** Lists all available scene download URLs in the Hugging Face SAGE-10k repository (`nvidia/SAGE-10k` by default) by globbing `datasets/<repo>/<folder_path>/**/*` via `huggingface_hub.HfFileSystem` and formatting each entry as a `resolve/main/` HTTPS URL.

**Contract (Docstring):** Use this to select random scenes from the dataset.

Requires the extra requirement huggingface_hu.

**Parameters:**
- `repository`: `str` = `'nvidia/SAGE-10k'` — The repo id of the dataset.
- `folder_path`: `str` = `'scenes'` — The path to the folder containing the scenes in the repository.

**Returns:** `list[str]` — A list of all possible URLs to the scenes in the dataset.

**Implementation Details:**
- Key calls: `file.replace`, `urls.append`, `fs.glob`, `huggingface_hub.HfFileSystem`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:746 (main)`
- Test references: `test/semantic_digital_twin_test/test_sage_10k/test_loader.py:61 (get_sage10k_scene)`
