[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.partnet_mobility_dataset.loader`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py) (221 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (5 active, 0 test-only, 1 unreferenced)

## Overview

Implements `PartNetMobilityDatasetLoader` to download PartNet-Mobility articulated object URDFs via SAPIEN, patch missing limit tags, parse them with `URDFParser`, and attach `PartNetLabel` semantic annotations.

## Contents

- **Classes:** [`PartNetMobilityDatasetLoader`](#class-partnetmobilitydatasetloader) (6 methods), [`PartNetLabelClassDescription`](#class-partnetlabelclassdescription) (0 methods)

## Classes

### Class `PartNetMobilityDatasetLoader`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L32-L204`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L32-L204) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Loader for articulated assets from the PartNet-Mobility dataset (https://sapien.ucsd.edu/browse).

For this to work out of the box, the environment variable SAPIEN_ACCESS_TOKEN must be set,
and you have to install sapien.

The URDF files provided by sapien are missing some information. This loader also adds the missing information.
The semantics are also added to the world, utilizing the PartNet-Mobility dataset semantics and the subclasses of
PartNetLabel.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `token` | `str` | `field(default_factory=lambda: os.environ[SAPIEN_ACCESS_TOKEN_ENVIRONMENT_VARIABLE_NAME])` | The token to use for communication with the partnet server. |
| `directory` | `Path` | `field(default_factory=lambda: Path.home() / 'partnet-mobility-dataset')` | The directory where to save the downloaded URDF files into. |
| `default_effort_for_limit_tags` | `float` | `100.0` | The default effort value to use for limit tags in the URDF files. |
| `default_velocity_for_limit_tags` | `float` | `100.0` | The default velocity value to use for limit tags in the URDF files. |

#### `PartNetMobilityDatasetLoader.load`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L70-L94`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L70-L94) (25 LOC)

```python
def load(self, model_id: int=179) -> World
```

**Explanation:** Downloads a PartNet-Mobility object URDF by `model_id` using `sapien.asset.download_partnet_mobility`, patches missing URDF joint limit attributes via `_add_missing_information_to_limit_tags`, parses the URDF into a `World` using `URDFParser.from_file` with a `FileUriResolver`, and attaches PartNet semantic annotations via `_apply_semantics_to_world`.

**Contract (Docstring):** Load a world given the model id.

> **Note:**
    The PartNet model ids are distributed without any structure.
    Use the browser of PartNet (https://sapien.ucsd.edu/browse) to find the model id of the model you want to
    load. Or download the entire dataset and figure it out with `available_model_ids`.

**Parameters:**
- `model_id`: `int` = `179` — The id of the model to load.

**Returns:** `World` — The loaded world.

**Implementation Details:**
- Key calls: `self._apply_semantics_to_world`, `URDFParser.from_file(file_path=urdf_file, path_resolver=FileUriResolver(base_directory=self.directory / str(model_id))).`, `URDFParser.from_file`, `FileUriResolver`, `str`, `self._add_missing_information_to_limit_tags`, `sapien.asset.download_partnet_mobility`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:328 (GraphOfConvexSetsFreespaceBenchmark.for_partnet_model)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_partnet_mobility.py:22 (test_loader)`

#### `PartNetMobilityDatasetLoader._apply_semantics_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L96-L122`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L96-L122) (27 LOC)

```python
def _apply_semantics_to_world(self, world: World, model_id: int)
```

**Explanation:** Reads `<directory>/<model_id>/semantics.txt` to map link names to PartNet semantic labels, looks up the matching `PartNetLabel` subclass via `recursive_subclasses(PartNetLabel)`, instantiates the annotation on each link's `Body`, and adds it to `world` inside `world.modify_world()`.

**Contract (Docstring):** Apply the semantics of a model to the world by creating semantic annotations.

**Parameters:**
- `world`: `World` — The world to apply the semantics to.
- `model_id`: `int` — The id of the model to apply the semantics from.

**Implementation Details:**
- Key calls: `link_labels.items`, `world.get_body_by_name`, `recursive_subclasses`, `part_net_semantic_annotations_class`, `world.modify_world`, `world.add_semantic_annotation`, `line.strip().split`, `line.strip`, `semantics_file.open`, `f.readlines` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:93 (PartNetMobilityDatasetLoader.load)`

#### `PartNetMobilityDatasetLoader._add_missing_information_to_limit_tags`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L124-L135`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L124-L135) (12 LOC)

```python
def _add_missing_information_to_limit_tags(self, file_path: str)
```

**Explanation:** Add the missing information to all limit tags in a URDF file.

**Parameters:**
- `file_path`: `str` — Path to the URDF file.

**Implementation Details:**
- Key calls: `tree.write`, `root.findall`, `limit.set`, `str`, `tree.getroot`, `ET.parse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:86 (PartNetMobilityDatasetLoader.load)`

#### `PartNetMobilityDatasetLoader._create_python_file_with_semantic_annotations_from_dataset`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L137-L188`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L137-L188) (52 LOC)

```python
def _create_python_file_with_semantic_annotations_from_dataset(self)
```

**Explanation:** Code-generation maintenance helper that scans `semantics.txt` across all downloaded PartNet-Mobility models, groups labels by CamelCase class name, renders `partnet_annotations_template.jinja` into `generated_semantic_annotations.py`, and formats the generated file with `black`.

**Contract (Docstring):** Write all semantic annotations classes from the dataset to a Python file.

This requires the entire dataset to be located in the specified directory. Only
call this when you want to generate/update the
`generated_semantic_annotations.py` file.

**Implementation Details:**
- Key calls: `subprocess.run`, `str`, `open`, `os.path.join`, `f.write`, `template.render`, `env.get_template`, `jinja2.Environment`, `jinja2.FileSystemLoader`, `os.path.dirname` (+10 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartNetMobilityDatasetLoader.class_name_from_label`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L191-L197`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L191-L197) (7 LOC)

```python
@classmethod
def class_name_from_label(cls, label: str) -> str
```

**Explanation:** Converts a raw PartNet-Mobility snake_case label string into a Python UpperCamelCase class name by stripping `_body`, title-casing words, and removing underscores.

**Parameters:**
- `label`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `label.title().replace`, `label.title`, `label.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:156 (PartNetMobilityDatasetLoader._create_python_file_with_semantic_annotations_from_dataset)`

#### `PartNetMobilityDatasetLoader.available_model_ids`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L200-L204`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L200-L204) (5 LOC)

```python
@property
def available_model_ids(self) -> list[int]
```

**Explanation:** Returns a list of integer PartNet-Mobility model IDs corresponding to the subdirectory names currently present under `self.directory`.

**Returns:** `list[int]` — A list of all downloaded models ids.

**Implementation Details:**
- Key calls: `int`, `self.directory.glob`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:727 (main)`

### Class `PartNetLabelClassDescription`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:L208-L221`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py#L208-L221) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Class description for a PartNet label.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_name` | `str` | *(required)* | Class name of the label. |
| `labels` | `Set[str]` | *(required)* | Set of labels for the class. |

*No methods defined directly on this class (pure data/enum/marker class).*
