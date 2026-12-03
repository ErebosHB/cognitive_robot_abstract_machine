[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.artvip_dataset.loader`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py) (229 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (4 active, 1 test-only, 1 unreferenced)

## Overview

Implements `ArtVipDatasetLoader` to browse, download (preserving relative USD directory structure via `hf_hub_download`), and parse articulated objects from the ArtVIP Hugging Face dataset into `World` instances using `USDParser`.

## Contents

- **Classes:** [`ArtVipDatasetLoader`](#class-artvipdatasetloader) (6 methods)

## Classes

### Class `ArtVipDatasetLoader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L35-L229`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py#L35-L229) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 15 test

Loader for professionally modelled, articulated digital-twin objects from the ArtVIP
dataset (https://x-humanoid-artvip.github.io/), including a dedicated IKEA furniture
category.

ArtVIP's meshes are clean, hand-authored CAD, decomposed into rigid links connected
by real USD Physics joints
(`UsdPhysics.FixedJoint`/`RevoluteJoint`/`PrismaticJoint`), each carrying an
authored axis, position, and limits. This loader downloads one object's files from
its Hugging Face repository and parses its main USD stage with
`semantic_digital_twin.adapters.usd.parser.USDParser`.

> **Note:**
    Requires the `usd-core` package (`pxr`) to read the object's USD stage.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | `field(default_factory=lambda: Path.home() / 'artvip-dataset')` | The directory object files are downloaded to. |
| `token` | `str \| None` | `field(default_factory=lambda: os.environ.get('HF_TOKEN'))` | The Hugging Face access token used to download the dataset.  The dataset is public, so this is only needed to raise Hugging Face's anonymous- access rate limit. |
| `repository_id` | `str` | `'x-humanoid-robomind/ArtVIP'` | The Hugging Face dataset repository ID. |
| `_repository_files` | `tuple[str, ...] \| None` | `field(default=None, init=False, repr=False)` | Every file path in the dataset repository, cached here after the first listing so that loading many objects (e.g. sweeping the whole catalog) only lists the repository's ~5000+ files once instead of once per `available_objects`/ `load` call. |

#### `ArtVipDatasetLoader.available_objects`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L80-L91`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py#L80-L91) (12 LOC)

```python
def available_objects(self, category: ArtVipCategory) -> tuple[str, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `category`: `ArtVipCategory` — The category to list objects of.

**Returns:** `tuple[str, ...]` — Every object name in `category` - the path (relative to the category, `/`-separated) of each directory that directly contains a top-level USD stage file. Most objects are one path segment deep; some categories nest an extra subcategory level (e.g. a name of `"refrigerator/fridge_01"`), in which case the returned name includes that segment too.

**Implementation Details:**
- Key calls: `self._object_names`, `self._list_repository_files`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ArtVipDatasetLoader._object_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L94-L113`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py#L94-L113) (20 LOC)

```python
@staticmethod
def _object_names(files: tuple[str, ...], prefix: str) -> tuple[str, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `files`: `tuple[str, ...]` — Every file path in the dataset repository.
- `prefix`: `str` — The category's path prefix, e.g. `"Articulated_objects/small_furniture/"`.

**Returns:** `tuple[str, ...]` — The name of every object directory directly under `prefix`, found by looking for a top-level (not nested under a `resource` directory) `.usd` file rather than assuming a fixed nesting depth or file-naming convention.

**Implementation Details:**
- Key calls: `tuple`, `sorted`, `file_path.startswith`, `file_path[len(prefix):].split`, `len`, `segments[-1].endswith`, `names.add`, `'/'.join`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:91 (ArtVipDatasetLoader.available_objects)`
- Test references: `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:18 (test_object_names_finds_a_flat_object_by_its_main_usd_file)`, `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:23 (test_object_names_ignores_usd_files_nested_under_resource)`, `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:33 (test_object_names_includes_a_nested_subcategory_segment)`, `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:49 (test_object_names_does_not_collapse_nested_objects_into_their_subcategory)`, `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:57 (test_object_names_finds_a_main_file_that_does_not_use_the_model_prefix)`

#### `ArtVipDatasetLoader._list_repository_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L115-L126`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py#L115-L126) (12 LOC)

```python
def _list_repository_files(self) -> tuple[str, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[str, ...]` — Every file path in the dataset repository, listing the repository only on the first call and reusing that listing afterward.

**Implementation Details:**
- Mutates state: `self._repository_files`
- Key calls: `tuple`, `HfApi(token=self.token).list_repo_files`, `HfApi`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:91 (ArtVipDatasetLoader.available_objects)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:167 (ArtVipDatasetLoader._download_object_if_not_exists)`

#### `ArtVipDatasetLoader.load`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L128-L146`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py#L128-L146) (19 LOC)

```python
def load(self, category: ArtVipCategory, name: str) -> ArtVipObject
```

**Explanation:** Load one object as a World, with joints for its links.

**Parameters:**
- `category`: `ArtVipCategory` — The object's category.
- `name`: `str` — The object's folder name, e.g. `"EKET_Cabinet_with_door_brown_walnut_effect_35x35x35cm"`.

**Returns:** `ArtVipObject` — The loaded object.

**Implementation Details:**
- Key calls: `ArtVipObject`, `world.modify_world`, `world.add_semantic_annotation`, `NaturalLanguageWithTypeDescription`, `USDParser.from_file(str(main_usd_path), prefix=name).create_world`, `USDParser.from_file`, `str`, `self._download_object_if_not_exists`
- Raises: `ArtVipObjectNotFoundError` (if no dataset entry matches category and name.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_artvip/test_build_world.py:36 (test_load_delegates_stage_parsing_to_usd_parser)`, `test/semantic_digital_twin_test/test_artvip/test_build_world.py:51 (test_load_annotates_the_root_body_with_category_and_name)`

#### `ArtVipDatasetLoader._download_object_if_not_exists`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L148-L194`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py#L148-L194) (47 LOC)

```python
def _download_object_if_not_exists(self, category: ArtVipCategory, name: str) -> Path
```

**Explanation:** Downloads all files belonging to a single ArtVIP articulated object from the Hugging Face dataset repository into `self.directory`, preserving the dataset's relative layout so relative USD references resolve. It filters `_list_repository_files()` by the prefix `Articulated_objects/{category.value}/{name}/`, raises `ArtVipObjectNotFoundError` when empty, identifies the primary stage via `_main_stage_file`, and downloads each file with `hf_hub_download` before returning the local `Path` to the main `.usd` file.

**Contract (Docstring):** Download every file of one object if not already present, preserving the
dataset's own relative file layout so the object's USD stage's relative
references resolve.

**Parameters:**
- `category`: `ArtVipCategory` — The object's category.
- `name`: `str` — The object's folder name.

**Returns:** `Path` — The path to the object's main USD file.

**Implementation Details:**
- Key calls: `logger.info`, `Path`, `hf_hub_download`, `self._main_stage_file`, `ArtVipObjectNotFoundError`, `self._list_repository_files`, `file_path.startswith`
- Raises: `ArtVipMainStageFileAmbiguousError` (if the object's directory does not contain exactly one top-level USD file to treat as its main stage.); `ArtVipObjectNotFoundError` (if no dataset entry matches category and name.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:138 (ArtVipDatasetLoader.load)`

#### `ArtVipDatasetLoader._main_stage_file`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:L197-L229`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py#L197-L229) (33 LOC)

```python
@staticmethod
def _main_stage_file(object_files: list[str], prefix: str, *, category: ArtVipCategory, name: str) -> str
```

**Explanation:** Identifies the unique top-level `.usd` stage file directly inside an ArtVIP object directory rather than nested `resource/` reference files, avoiding reliance on inconsistent object file naming conventions. It filters `object_files` for entries after `prefix` containing no `/` and ending with `.usd`, raising `ArtVipMainStageFileAmbiguousError` if the candidate count is not exactly one.

**Contract (Docstring):** Pick out an object's main USD stage file: the one `.usd` file directly inside
its directory (not one of its `resource/` reference files). Objects do not
agree on a single naming convention - some use `model_<name>.usd`, others
reuse the object's own name or an unrelated one (e.g.
`cabinet_1/cabinet_1.usd`, `Collected_AirFryer1/AirFryer1.usd`) - so the
directory position, not the file name, is what identifies it.

**Parameters:**
- `object_files`: `list[str]` — Every file path under the object's directory.
- `prefix`: `str` — The object's directory path prefix.
- `category`: `ArtVipCategory` — The object's category, for the error if this is ambiguous.
- `name`: `str` — The object's name, for the error if this is ambiguous.

**Returns:** `str` — The main USD file's path.

**Implementation Details:**
- Key calls: `len`, `ArtVipMainStageFileAmbiguousError`, `tuple`, `file_path.endswith`
- Raises: `ArtVipMainStageFileAmbiguousError` (if there is not exactly one such file.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:173 (ArtVipDatasetLoader._download_object_if_not_exists)`
- Test references: `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:66 (test_main_stage_file_picks_the_one_top_level_usd_file)`, `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:79 (test_main_stage_file_does_not_require_the_model_prefix_naming_convention)`, `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:92 (test_main_stage_file_raises_when_no_top_level_usd_file_exists)`, `test/semantic_digital_twin_test/test_artvip/test_object_discovery.py:106 (test_main_stage_file_raises_when_more_than_one_top_level_usd_file_exists)`
