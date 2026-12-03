[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.datasets`

- **Source:** [`experiments/src/experiments/circuit_learning/datasets.py`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py) (711 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 20 classes, 0 top-level functions, 32 total functions/methods (30 active, 0 test-only, 2 unreferenced)

## Overview

Defines the 14 benchmark datasets spanning binary Density-Estimation-Datasets (`NLTCS`, `MSNBC`, `PLANTS`, `AD`), continuous Masked Autoregressive Flow datasets (`POWER`, `GAS`, `HEPMASS`, `MINIBOONE`, `BSDS300`), and mixed OpenML datasets (`DIAMONDS`, `ALLSTATE_CLAIMS_SEVERITY`, `NYC_GREEN_TAXI`, `KDD_CUP_99`, `ZURICH_TRANSPORT_DELAYS`). Encapsulates atomic downloading/unpacking (`DatasetSource`, `BinaryDatasetSource`, `MaskedAutoregressiveFlowSource`, `OpenMLSource`), legacy pandas unpickling (`LegacyPandasUnpickler`), typed `BenchmarkDataset` train/validation/test splits with inferred `Continuous`/`Symbolic` random variables, and pickle caching via `PreparedDatasets`.

> **Module docstring:** The fourteen datasets of the circuit learning benchmark: binary datasets with their
published splits, continuous datasets as the masked autoregressive flow paper prepared
them, and mixed datasets from OpenML, downloaded on first use and kept in a cache.

## Contents

- **Classes:** [`DatasetName`](#class-datasetname) (0 methods), [`BenchmarkDataset`](#class-benchmarkdataset) (3 methods), [`DatasetSource`](#class-datasetsource) (3 methods), [`BinaryDatasetFile`](#class-binarydatasetfile) (0 methods), [`BinarySplit`](#class-binarysplit) (0 methods), [`BinaryDatasetSource`](#class-binarydatasetsource) (1 methods), [`PandasModule`](#class-pandasmodule) (0 methods), [`RemovedPandasIndex`](#class-removedpandasindex) (0 methods), [`LegacyPandasUnpickler`](#class-legacypandasunpickler) (1 methods), [`MaskedAutoregressiveFlowSource`](#class-maskedautoregressiveflowsource) (8 methods), [`PowerSource`](#class-powersource) (2 methods), [`GasSource`](#class-gassource) (3 methods), [`HepmassSource`](#class-hepmasssource) (2 methods), [`MiniBooNESource`](#class-miniboonesource) (2 methods), [`BSDS300Source`](#class-bsds300source) (2 methods), [`OpenMLIdentifier`](#class-openmlidentifier) (0 methods), [`OpenMLSource`](#class-openmlsource) (2 methods), [`DatasetSources`](#class-datasetsources) (1 methods), [`DatasetSplit`](#class-datasetsplit) (0 methods), [`PreparedDatasets`](#class-prepareddatasets) (2 methods)

## Classes

### Class `DatasetName`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L33-L51`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L33-L51) | **Bases:** `StrEnum` | **Class references:** 32 prod, 8 test

The datasets of the benchmark.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BenchmarkDataset`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L58-L128`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L58-L128) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 26 prod, 7 test

A dataset split into training, validation and test rows, with symbolic columns as
strings and every other column as floats.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `DatasetName` | *(required)* | The name of the dataset. |
| `train` | `pd.DataFrame` | *(required)* | The training rows. |
| `validation` | `pd.DataFrame` | *(required)* | The rows methods that stop on held-out rows stop on. |
| `test` | `pd.DataFrame` | *(required)* | The test rows. |
| `variables` | `SortedSet` | `field(init=False)` | One variable per column: symbolic over the values of all splits, or continuous. |

#### `BenchmarkDataset.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L89-L106`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L89-L106) (18 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Infer `variables` from the values of all splits.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.variables`
- Key calls: `SortedSet`, `pd.api.types.is_float_dtype`, `variables.append`, `Continuous`, `sorted`, `set`, `Symbolic`, `Set.from_iterable`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BenchmarkDataset.is_symbolic`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L109-L113`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L109-L113) (5 LOC)

```python
@property
def is_symbolic(self) -> bool
```

**Explanation:** Read-only property returning `all((isinstance(variable, Symbolic) for variable in self.variables))`.

**Returns:** `bool` — Whether every variable is symbolic.

**Implementation Details:**
- Key calls: `all`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BenchmarkDataset.encoded`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L115-L128`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L115-L128) (14 LOC)

```python
def encoded(self, *, frame: pd.DataFrame) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `frame`: `pd.DataFrame` — Rows of one of the splits.

**Returns:** `np.ndarray` — The rows with every symbolic value replaced by the hash of its domain element, the columns in the order of `variables`.

**Implementation Details:**
- Key calls: `np.stack`, `isinstance`, `columns.append`, `values.map(hash).to_numpy`, `values.map`, `values.to_numpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 1, tests: 11)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:122 (TrainingMeasurement.run)`, `experiments/src/experiments/circuit_learning/measurements.py:125 (TrainingMeasurement.run)`, `experiments/src/experiments/circuit_learning/measurements.py:312 (QueryMeasurement.likelihood_speed)`, `experiments/src/experiments/circuit_learning/methods.py:424 (RandomTensorizedSumProductNetworkByMiniBatches.learn)`, `experiments/src/experiments/circuit_learning/methods.py:702 (HiddenChowLiuTreeByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:752 (HiddenChowLiuTreeByExpectationMaximization.initial_circuit)` (+3 more)
- Test references: `test/experiments_test/circuit_learning_test/test_hidden_chow_liu_tree_by_expectation_maximization.py:100 (test_every_phase_trains_and_raises_the_training_log_likelihood)`, `test/experiments_test/circuit_learning_test/test_latent_variable_distillation_by_expectation_maximization.py:114 (test_fine_tuning_raises_the_training_log_likelihood_of_the_distilled_circuit)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:77 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_learn_sum_product_network_by_validation.py:78 (test_learning_keeps_the_circuit_of_the_best_validation_likelihood)`, `test/experiments_test/circuit_learning_test/test_methods.py:69 (test_tensorized_expectation_maximization_learns_what_the_host_one_learns)` (+6 more)

### Class `DatasetSource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L135-L177`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L135-L177) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Where the rows of a dataset come from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cache_directory` | `Path` | *(required)* | The directory downloaded files are kept in. |

#### `DatasetSource.load`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L146-L149`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L146-L149) (4 LOC)

```python
@abstractmethod
def load(self) -> BenchmarkDataset
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `BenchmarkDataset` — The dataset, downloaded if it is not in the cache yet.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.circuit_learning.datasets.BinaryDatasetSource.load`, `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.load`, `experiments.circuit_learning.datasets.OpenMLSource.load`
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:705 (PreparedDatasets.load)`

#### `DatasetSource.cached_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L151-L166`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L151-L166) (16 LOC)

```python
def cached_file(self, *, url: str, filename: str) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `url`: `str` — The address of the file.
- `filename`: `str` — The name of the file in the cache.

**Returns:** `Path` — The file in the cache, downloaded on first use; an interrupted download leaves no file behind under that name.

**Implementation Details:**
- Key calls: `partial.rename`, `urllib.request.urlopen`, `partial.open`, `shutil.copyfileobj`, `path.with_name`, `path.parent.mkdir`, `path.exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:227 (BinaryDatasetSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:324 (MaskedAutoregressiveFlowSource.unpack_archive)`

#### `DatasetSource.float_frame`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L169-L177`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L169-L177) (9 LOC)

```python
@staticmethod
def float_frame(*, values: np.ndarray) -> pd.DataFrame
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `np.ndarray` — Rows of continuous values.

**Returns:** `pd.DataFrame` — The rows as a frame with one named float column per variable.

**Implementation Details:**
- Key calls: `pd.DataFrame`, `values.astype`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:352 (MaskedAutoregressiveFlowSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:351 (MaskedAutoregressiveFlowSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:350 (MaskedAutoregressiveFlowSource.load)`

### Class `BinaryDatasetFile`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L183-L191`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L183-L191) | **Bases:** `StrEnum` | **Class references:** 3 prod, 2 test

The names of the binary datasets in the repository of :cite:`liu2021tractable`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BinarySplit`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L194-L201`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L194-L201) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The splits of a binary dataset, as their files are named.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BinaryDatasetSource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L205-L241`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L205-L241) | **Bases:** `DatasetSource` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

A binary dataset of the Density-Estimation-Datasets repository, with its own splits.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dataset` | `BinaryDatasetFile` | *(required)* | The dataset. |
| `repository_url` | `str` | `'https://raw.githubusercontent.com/UCLA-StarAI/Density-Estimation-Datasets/master/datasets'` | The address of the directory of the datasets. |

#### `BinaryDatasetSource.load`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L223-L241`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L223-L241) (19 LOC)

```python
def load(self) -> BenchmarkDataset
```

**Explanation:** Implementation defined in source.

**Returns:** `BenchmarkDataset` — The dataset, downloaded if it is not in the cache yet.

**Implementation Details:**
- Key calls: `BenchmarkDataset`, `DatasetName`, `self.cached_file(url=f'{self.repository_url}/{self.dataset}/{filename}', filename=f'binary/{filename}').read_bytes`, `self.cached_file`, `np.loadtxt`, `io.BytesIO`, `pd.DataFrame`, `values.astype`, `range`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.DatasetSource.load) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `experiments.circuit_learning.datasets.DatasetSource.load`
- Test references: `test/experiments_test/circuit_learning_test/test_datasets.py:81 (test_binary_file_is_downloaded_once)`, `test/experiments_test/circuit_learning_test/test_datasets.py:83 (test_binary_file_is_downloaded_once)`

### Class `PandasModule`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L247-L260`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L247-L260) | **Bases:** `StrEnum` | **Class references:** 2 prod, 2 test

The pandas modules that held the index classes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RemovedPandasIndex`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L263-L269`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L263-L269) | **Bases:** `StrEnum` | **Class references:** 1 prod, 3 test

The index classes that pandas 2 merged into `pandas.Index`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LegacyPandasUnpickler`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L272-L283`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L272-L283) | **Bases:** `pickle.Unpickler` | **Class references:** 1 prod, 3 test

Reads a frame pickled by a pandas version before 0.20, which current pandas no
longer reads, by finding its index classes where current pandas keeps them.

#### `LegacyPandasUnpickler.find_class`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L278-L283`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L278-L283) (6 LOC)

```python
def find_class(self, module: str, name: str) -> Any
```

**Explanation:** Overrides `pickle.Unpickler.find_class` to deserialize legacy pre-pandas-0.20 pickle files such as `ethylene_CO.pickle` in `GasSource`. Intercepts references to the removed `pandas.core.index` module, mapping `Int64Index` and `Float64Index` directly to `pandas.Index` and redirecting any other index symbols to `pandas.core.indexes.base` while delegating all other imports to the parent unpickler. Invoked implicitly by `pickle.Unpickler.load()` during `GasSource.splits()` (flagged unreferenced by static call-graph analysis because Python's C/stdlib pickle machinery dispatches to `find_class` dynamically).

**Parameters:**
- `module`: `str`
- `name`: `str`

**Returns:** `Any`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().find_class`, `super`, `list`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `MaskedAutoregressiveFlowSource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L290-L387`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L290-L387) | **Bases:** `DatasetSource`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

A continuous dataset prepared as :cite:`papamakarios2017masked` prepares it, read
from the `data` directory of their archive at `archive_url`, which is
downloaded and unpacked once.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `archive_url` | `str` | `'https://zenodo.org/record/1161203/files/data.tar.gz'` | The address of the archive of the prepared datasets. |

#### `MaskedAutoregressiveFlowSource.archive_directory`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L303-L307`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L303-L307) (5 LOC)

```python
@property
def archive_directory(self) -> Path
```

**Explanation:** Read-only property returning `self.cache_directory / 'maf'`.

**Returns:** `Path` — The directory the archive is downloaded and unpacked in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:314 (MaskedAutoregressiveFlowSource.data_directory)`, `experiments/src/experiments/circuit_learning/datasets.py:325 (MaskedAutoregressiveFlowSource.unpack_archive)`

#### `MaskedAutoregressiveFlowSource.data_directory`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L310-L314`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L310-L314) (5 LOC)

```python
@property
def data_directory(self) -> Path
```

**Explanation:** Read-only property returning `self.archive_directory / 'data'`.

**Returns:** `Path` — The `data` directory of the unpacked archive.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:322 (MaskedAutoregressiveFlowSource.unpack_archive)`, `experiments/src/experiments/circuit_learning/datasets.py:329 (MaskedAutoregressiveFlowSource.unpack_archive)`, `experiments/src/experiments/circuit_learning/datasets.py:402 (PowerSource.splits)`, `experiments/src/experiments/circuit_learning/datasets.py:436 (GasSource.splits)`, `experiments/src/experiments/circuit_learning/datasets.py:472 (HepmassSource.splits)`, `experiments/src/experiments/circuit_learning/datasets.py:508 (MiniBooNESource.splits)` (+1 more)
- Test references: `test/experiments_test/circuit_learning_test/test_datasets.py:101 (test_archive_is_downloaded_and_unpacked_once)`

#### `MaskedAutoregressiveFlowSource.unpack_archive`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L316-L330`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L316-L330) (15 LOC)

```python
def unpack_archive(self) -> None
```

**Explanation:** Download the archive and unpack its `data` directory into
`data_directory`, unless an earlier call did; an interrupted unpacking
leaves no `data_directory` behind.

**Returns:** `None`

**Implementation Details:**
- Key calls: `shutil.rmtree`, `(unpacking / 'data').rename`, `tarfile.open`, `file.extractall`, `self.cached_file`, `self.data_directory.exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:346 (MaskedAutoregressiveFlowSource.load)`

#### `MaskedAutoregressiveFlowSource.splits`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L333-L336`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L333-L336) (4 LOC)

```python
@abstractmethod
def splits(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The training, validation and test rows, as the paper's code makes them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.circuit_learning.datasets.PowerSource.splits`, `experiments.circuit_learning.datasets.GasSource.splits`, `experiments.circuit_learning.datasets.HepmassSource.splits`, `experiments.circuit_learning.datasets.MiniBooNESource.splits`, `experiments.circuit_learning.datasets.BSDS300Source.splits`
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:347 (MaskedAutoregressiveFlowSource.load)`

#### `MaskedAutoregressiveFlowSource.name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L340-L343`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L340-L343) (4 LOC)

```python
@property
@abstractmethod
def name(self) -> DatasetName
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `DatasetName` — The name of the dataset.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Overridden by: `experiments.circuit_learning.datasets.PowerSource.name`, `experiments.circuit_learning.datasets.GasSource.name`, `experiments.circuit_learning.datasets.HepmassSource.name`, `experiments.circuit_learning.datasets.MiniBooNESource.name`, `experiments.circuit_learning.datasets.BSDS300Source.name`
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:349 (MaskedAutoregressiveFlowSource.load)`

#### `MaskedAutoregressiveFlowSource.load`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L345-L353`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L345-L353) (9 LOC)

```python
def load(self) -> BenchmarkDataset
```

**Explanation:** Implementation defined in source.

**Returns:** `BenchmarkDataset` — The dataset, downloaded if it is not in the cache yet.

**Implementation Details:**
- Key calls: `BenchmarkDataset`, `self.float_frame`, `train.astype`, `validation.astype`, `test.astype`, `self.splits`, `self.unpack_archive`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.DatasetSource.load) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `experiments.circuit_learning.datasets.DatasetSource.load`
- Test references: `test/experiments_test/circuit_learning_test/test_datasets.py:97 (test_archive_is_downloaded_and_unpacked_once)`, `test/experiments_test/circuit_learning_test/test_datasets.py:98 (test_archive_is_downloaded_and_unpacked_once)`

#### `MaskedAutoregressiveFlowSource.split_off_tenths`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L356-L370`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L356-L370) (15 LOC)

```python
@staticmethod
def split_off_tenths(*, data: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `np.ndarray` — All rows.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The last tenth as test rows, the last tenth of the rest as validation rows and the remaining rows for training, in that order reversed.

**Implementation Details:**
- Key calls: `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:414 (PowerSource.splits)`, `experiments/src/experiments/circuit_learning/datasets.py:445 (GasSource.splits)`, `experiments/src/experiments/circuit_learning/datasets.py:509 (MiniBooNESource.splits)`

#### `MaskedAutoregressiveFlowSource.normalized_by_training_and_validation`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L373-L387`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L373-L387) (15 LOC)

```python
@staticmethod
def normalized_by_training_and_validation(*, train: np.ndarray, validation: np.ndarray, test: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `train`: `np.ndarray`
- `validation`: `np.ndarray`
- `test`: `np.ndarray`

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The splits standardized by the mean and deviation of the training and validation rows together.

**Implementation Details:**
- Key calls: `data.std`, `data.mean`, `np.vstack`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:415 (PowerSource.splits)`, `experiments/src/experiments/circuit_learning/datasets.py:510 (MiniBooNESource.splits)`

### Class `PowerSource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L391-L417`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L391-L417) | **Bases:** `MaskedAutoregressiveFlowSource` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

POWER, `datasets/power.py` of the paper's code.

#### `PowerSource.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L397-L398`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L397-L398) (2 LOC)

```python
@property
def name(self) -> DatasetName
```

**Explanation:** Read-only property returning `DatasetName.POWER`.

**Returns:** `DatasetName` — The name of the dataset.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/datasets.py:123 (BenchmarkDataset.encoded)`, `experiments/src/experiments/circuit_learning/datasets.py:162 (DatasetSource.cached_file)`, `experiments/src/experiments/circuit_learning/datasets.py:586 (OpenMLSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:639 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:636 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:644 (DatasetSources.find)` (+1 more)

#### `PowerSource.splits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L400-L417`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L400-L417) (18 LOC)

```python
def splits(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The training, validation and test rows, as the paper's code makes them.

**Implementation Details:**
- Key calls: `self.normalized_by_training_and_validation`, `self.split_off_tenths`, `np.hstack`, `np.zeros`, `random_state.rand`, `np.delete`, `random_state.shuffle`, `np.load`, `np.random.RandomState`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits`

### Class `GasSource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L421-L453`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L421-L453) | **Bases:** `MaskedAutoregressiveFlowSource` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

GAS, `datasets/gas.py` of the paper's code.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `correlation_threshold` | `float` | `0.98` | The correlation above which two columns count as duplicates. |

#### `GasSource.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L432-L433`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L432-L433) (2 LOC)

```python
@property
def name(self) -> DatasetName
```

**Explanation:** Read-only property returning `DatasetName.GAS`.

**Returns:** `DatasetName` — The name of the dataset.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/datasets.py:123 (BenchmarkDataset.encoded)`, `experiments/src/experiments/circuit_learning/datasets.py:162 (DatasetSource.cached_file)`, `experiments/src/experiments/circuit_learning/datasets.py:586 (OpenMLSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:639 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:636 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:644 (DatasetSources.find)` (+1 more)

#### `GasSource.splits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L435-L445`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L435-L445) (11 LOC)

```python
def splits(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The training, validation and test rows, as the paper's code makes them.

**Implementation Details:**
- Key calls: `self.split_off_tenths`, `data.to_numpy`, `data.mean`, `data.std`, `np.any`, `np.where`, `data.drop`, `self.correlated_counts`, `(self.data_directory / 'gas' / 'ethylene_CO.pickle').open`, `LegacyPandasUnpickler(file, encoding='latin1').load` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits`

#### `GasSource.correlated_counts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L447-L453`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L447-L453) (7 LOC)

```python
def correlated_counts(self, *, data: pd.DataFrame) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `pd.DataFrame` — The columns.

**Returns:** `np.ndarray` — For every column, the number of columns it is correlated with above `correlation_threshold`, itself included.

**Implementation Details:**
- Key calls: `(data.corr() > self.correlation_threshold).to_numpy().sum`, `(data.corr() > self.correlation_threshold).to_numpy`, `data.corr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:439 (GasSource.splits)`, `experiments/src/experiments/circuit_learning/datasets.py:443 (GasSource.splits)`

### Class `HepmassSource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L457-L494`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L457-L494) | **Bases:** `MaskedAutoregressiveFlowSource` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

HEPMASS, `datasets/hepmass.py` of the paper's code.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `maximum_count_of_smallest_value` | `int` | `5` | How often the smallest value of a column may occur before the column is removed. |

#### `HepmassSource.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L468-L469`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L468-L469) (2 LOC)

```python
@property
def name(self) -> DatasetName
```

**Explanation:** Read-only property returning `DatasetName.HEPMASS`.

**Returns:** `DatasetName` — The name of the dataset.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/datasets.py:123 (BenchmarkDataset.encoded)`, `experiments/src/experiments/circuit_learning/datasets.py:162 (DatasetSource.cached_file)`, `experiments/src/experiments/circuit_learning/datasets.py:586 (OpenMLSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:639 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:636 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:644 (DatasetSources.find)` (+1 more)

#### `HepmassSource.splits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L471-L494`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L471-L494) (24 LOC)

```python
def splits(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The training, validation and test rows, as the paper's code makes them.

**Implementation Details:**
- Key calls: `int`, `enumerate`, `Counter`, `feature.min`, `((test - mean) / deviation).to_numpy`, `((train - mean) / deviation).to_numpy`, `train.std`, `train.mean`, `test.drop`, `test[test[test.columns[0]] == 1].drop` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits`

### Class `MiniBooNESource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L498-L512`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L498-L512) | **Bases:** `MaskedAutoregressiveFlowSource` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

MINIBOONE, `datasets/miniboone.py` of the paper's code.

#### `MiniBooNESource.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L504-L505`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L504-L505) (2 LOC)

```python
@property
def name(self) -> DatasetName
```

**Explanation:** Read-only property returning `DatasetName.MINIBOONE`.

**Returns:** `DatasetName` — The name of the dataset.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/datasets.py:123 (BenchmarkDataset.encoded)`, `experiments/src/experiments/circuit_learning/datasets.py:162 (DatasetSource.cached_file)`, `experiments/src/experiments/circuit_learning/datasets.py:586 (OpenMLSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:639 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:636 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:644 (DatasetSources.find)` (+1 more)

#### `MiniBooNESource.splits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L507-L512`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L507-L512) (6 LOC)

```python
def splits(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The training, validation and test rows, as the paper's code makes them.

**Implementation Details:**
- Key calls: `self.normalized_by_training_and_validation`, `self.split_off_tenths`, `np.load`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits`

### Class `BSDS300Source`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L516-L531`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L516-L531) | **Bases:** `MaskedAutoregressiveFlowSource` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

BSDS300, `datasets/bsds300.py` of the paper's code.

#### `BSDS300Source.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L522-L523`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L522-L523) (2 LOC)

```python
@property
def name(self) -> DatasetName
```

**Explanation:** Read-only property returning `DatasetName.BSDS300`.

**Returns:** `DatasetName` — The name of the dataset.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.name`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/datasets.py:123 (BenchmarkDataset.encoded)`, `experiments/src/experiments/circuit_learning/datasets.py:162 (DatasetSource.cached_file)`, `experiments/src/experiments/circuit_learning/datasets.py:586 (OpenMLSource.load)`, `experiments/src/experiments/circuit_learning/datasets.py:639 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:636 (DatasetSources.find)`, `experiments/src/experiments/circuit_learning/datasets.py:644 (DatasetSources.find)` (+1 more)

#### `BSDS300Source.splits`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L525-L531`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L525-L531) (7 LOC)

```python
def splits(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — The training, validation and test rows, as the paper's code makes them.

**Implementation Details:**
- Key calls: `h5py.File`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.MaskedAutoregressiveFlowSource.splits`

### Class `OpenMLIdentifier`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L537-L546`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L537-L546) | **Bases:** `IntEnum` | **Class references:** 3 prod, 0 test

The OpenML data identifiers of the mixed datasets.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OpenMLSource`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L550-L614`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L550-L614) | **Bases:** `DatasetSource` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A dataset of OpenML with symbolic and numeric columns, split at random into training
and test rows, the validation rows taken from the training rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dataset` | `OpenMLIdentifier` | *(required)* | The dataset. |
| `test_fraction` | `float` | `0.2` | The fraction of the rows that become test rows. |
| `validation_fraction` | `float` | `0.1` | The fraction of the training rows that become validation rows. |
| `seed` | `int` | `69` | The seed of the split. |

#### `OpenMLSource.load`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L576-L590`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L576-L590) (15 LOC)

```python
def load(self) -> BenchmarkDataset
```

**Explanation:** Implementation defined in source.

**Returns:** `BenchmarkDataset` — The dataset, downloaded if it is not in the cache yet.

**Implementation Details:**
- Key calls: `BenchmarkDataset`, `train.reset_index`, `validation.reset_index`, `test.reset_index`, `int`, `len`, `np.random.default_rng(self.seed).permutation`, `np.random.default_rng`, `self.typed_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.circuit_learning.datasets.DatasetSource.load) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.circuit_learning.datasets.DatasetSource.load`

#### `OpenMLSource.typed_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L592-L614`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L592-L614) (23 LOC)

```python
def typed_frame(self) -> pd.DataFrame
```

**Explanation:** Implementation defined in source.

**Returns:** `pd.DataFrame` — All rows as published, with numeric columns as floats, every other column as strings, and rows with a missing value left out, since a circuit has no value for them.

**Implementation Details:**
- Key calls: `pd.api.types.is_datetime64_any_dtype`, `frame[column].astype('int64').astype`, `frame[column].astype`, `pd.api.types.is_numeric_dtype`, `pd.api.types.is_bool_dtype`, `frame.dropna(axis=1, how='all').dropna().reset_index`, `frame.dropna(axis=1, how='all').dropna`, `frame.dropna`, `fetch_openml`, `int` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:577 (OpenMLSource.load)`

### Class `DatasetSources`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L621-L653`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L621-L653) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The source of every dataset of the benchmark.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cache_directory` | `Path` | *(required)* | The directory downloaded files are kept in. |

#### `DatasetSources.find`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L631-L653`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L631-L653) (23 LOC)

```python
def find(self, *, name: DatasetName) -> DatasetSource
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `DatasetName` — The name of a dataset.

**Returns:** `DatasetSource` — Its source.

**Implementation Details:**
- Key calls: `continuous[name]`, `OpenMLSource`, `BinaryDatasetSource`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:705 (PreparedDatasets.load)`

### Class `DatasetSplit`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L659-L666`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L659-L666) | **Bases:** `StrEnum` | **Class references:** 12 prod, 2 test

The splits of a prepared dataset, as their files are named.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PreparedDatasets`

**Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L670-L711`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L670-L711) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

The datasets of the benchmark, loaded once from their sources and kept as one file
per split.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cache_directory` | `Path` | *(required)* | The directory of the downloaded and prepared datasets. |

#### `PreparedDatasets.split_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L681-L687`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L681-L687) (7 LOC)

```python
def split_file(self, *, name: DatasetName, split: DatasetSplit) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `DatasetName` — A dataset.
- `split`: `DatasetSplit` — One of its splits.

**Returns:** `Path` — The file the rows of the split are kept in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/datasets.py:695 (PreparedDatasets.load)`
- Test references: `test/experiments_test/circuit_learning_test/test_runner.py:40 (prepared_cache)`

#### `PreparedDatasets.load`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/datasets.py:L689-L711`](../../../../../../experiments/src/experiments/circuit_learning/datasets.py#L689-L711) (23 LOC)

```python
def load(self, *, name: DatasetName) -> BenchmarkDataset
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `DatasetName` — A dataset.

**Returns:** `BenchmarkDataset` — The dataset, prepared from its source on first use.

**Implementation Details:**
- Key calls: `dataset.test.to_pickle`, `dataset.validation.to_pickle`, `dataset.train.to_pickle`, `files[DatasetSplit.TRAIN].parent.mkdir`, `DatasetSources(cache_directory=self.cache_directory).find(name=name).load`, `DatasetSources(cache_directory=self.cache_directory).find`, `DatasetSources`, `all`, `file.exists`, `files.values` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:173 (RunExecution.execute)`, `experiments/src/experiments/circuit_learning/runner.py:337 (BenchmarkRunner.runs)`
