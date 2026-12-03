[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark`

- **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py) (332 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 6 classes, 5 top-level functions, 17 total functions/methods (17 active, 0 test-only, 0 unreferenced)

## Overview

Compares `GaussianMixtureModel`, `StepMixModel`, and `JointProbabilityTree` (`Dataset`, `Method`, `MixtureSetting`, `TreeSetting`, `measure`, `benchmark`, `main`) on five standardized float32 scikit-learn datasets (`IRIS`, `WINE`, `BREAST_CANCER`, `DIABETES`, `CALIFORNIA_HOUSING`). Records fit duration, circuit node count, average log-likelihood, and zero-density (`impossible_rows`) counts, printing one Typst figure per dataset.

> **Module docstring:** Gaussian mixtures and joint probability trees, fitted and scored on the same rows.

The continuous columns are standardized and cast to single precision, the precision
`krrood.random_events.interval.SimpleInterval` stores its bounds at, so that no tree
leaves the extreme training rows out of its support.

## Contents

- **Top-Level Functions:** [`standardized`](#standardized), [`measure`](#measure), [`log_likelihood`](#log_likelihood), [`benchmark`](#benchmark), [`main`](#main)
- **Classes:** [`Dataset`](#class-dataset) (4 methods), [`Method`](#class-method) (0 methods), [`Setting`](#class-setting) (2 methods), [`MixtureSetting`](#class-mixturesetting) (3 methods), [`TreeSetting`](#class-treesetting) (3 methods), [`GaussianMixtureBenchmarkResult`](#class-gaussianmixturebenchmarkresult) (0 methods)

## Top-Level Functions

### `standardized`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L126-L131`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L126-L131) (6 LOC)

```python
def standardized(features: pd.DataFrame) -> pd.DataFrame
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `features`: `pd.DataFrame`

**Returns:** `pd.DataFrame` — The columns with zero mean and unit standard deviation, at single precision.

**Implementation Details:**
- Key calls: `((features - features.mean()) / features.std()).astype`, `features.mean`, `features.std`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:94 (Dataset.load)`, `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:91 (Dataset.load)`, `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:96 (Dataset.load)`

### `measure`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L268-L291`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L268-L291) (24 LOC)

```python
def measure(dataset: Dataset, data: pd.DataFrame, setting: Setting) -> GaussianMixtureBenchmarkResult
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `Dataset` — The dataset the rows are from.
- `data`: `pd.DataFrame` — The rows, as `Dataset.load` returns them.
- `setting`: `Setting` — The configuration to fit.

**Returns:** `GaussianMixtureBenchmarkResult` — The configuration fitted and scored on the rows.

**Implementation Details:**
- Key calls: `GaussianMixtureBenchmarkResult`, `str`, `float`, `np.mean`, `int`, `np.sum`, `np.isfinite`, `len`, `circuit.nodes`, `log_likelihood` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:313 (benchmark)`

### `log_likelihood`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L294-L299`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L294-L299) (6 LOC)

```python
def log_likelihood(circuit: ProbabilisticCircuit, data: pd.DataFrame) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circuit`: `ProbabilisticCircuit`
- `data`: `pd.DataFrame`

**Returns:** `np.ndarray` — The log-likelihood of every row under the circuit.

**Implementation Details:**
- Key calls: `circuit.log_likelihood`, `data[columns].to_numpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:281 (measure)`

### `benchmark`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L302-L316`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L302-L316) (15 LOC)

```python
def benchmark(dataset: Dataset, settings: Sequence[Setting] | None=None) -> ExperimentsTable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dataset`: `Dataset` — The dataset to fit on.
- `settings`: `Sequence[Setting] | None` = `None` — The configurations to fit, by default `Dataset.settings`.

**Returns:** `ExperimentsTable` — One row per configuration.

**Implementation Details:**
- Key calls: `ExperimentsTable`, `measure`, `tqdm.tqdm`, `dataset.settings`, `str`, `dataset.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:322 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L319-L328`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L319-L328) (10 LOC)

```python
def main(datasets_to_run: Sequence[Dataset]=tuple(Dataset))
```

**Explanation:** CLI entry point (`python -m experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark`) that iterates over all `Dataset` enum members (or a caller-supplied subset), runs `benchmark(dataset)` across GMM/StepMix component counts and JPT leaf-share settings, and prints one captioned Typst figure per dataset.

**Parameters:**
- `datasets_to_run`: `Sequence[Dataset]` = `tuple(Dataset)`

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(benchmark(dataset)).render_figure`, `TypstRenderer`, `benchmark`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:332 (<module>)`

## Classes

### Class `Dataset`

**Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L41-L123`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L41-L123) | **Bases:** `enum.StrEnum` | **Class references:** 8 prod, 0 test

The scikit-learn datasets the methods are compared on.

#### `Dataset.symbolic_column`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L72-L81`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L72-L81) (10 LOC)

```python
@property
def symbolic_column(self) -> str | None
```

**Explanation:** Implementation defined in source.

**Returns:** `str | None` — The name of the symbolic column, if there is one.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:119 (Dataset.settings)`

#### `Dataset.load`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L83-L96`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L83-L96) (14 LOC)

```python
def load(self) -> pd.DataFrame
```

**Explanation:** Implementation defined in source.

**Returns:** `pd.DataFrame` — The dataset, with its continuous columns standardized.

**Implementation Details:**
- Key calls: `standardized(features).assign`, `standardized`, `labels.astype`, `np.asarray`, `bunch.target.to_numpy`, `np.where`, `features.pop`, `bunch.data.astype`, `self.bunch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:310 (benchmark)`

#### `Dataset.bunch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L98-L112`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L98-L112) (15 LOC)

```python
def bunch(self) -> Bunch
```

**Explanation:** Implementation defined in source.

**Returns:** `Bunch` — The dataset as scikit-learn provides it, with pandas frames.

**Implementation Details:**
- Key calls: `datasets.load_iris`, `datasets.load_wine`, `datasets.load_breast_cancer`, `datasets.load_diabetes`, `datasets.fetch_california_housing`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:87 (Dataset.load)`, `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:174 (ExpectationMaximizationSpeedComparison.measure)`

#### `Dataset.settings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L114-L123`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L114-L123) (10 LOC)

```python
def settings(self) -> list[Setting]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Setting]` — The configurations the dataset is fitted with.

**Implementation Details:**
- Key calls: `MixtureSetting`, `TreeSetting`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:314 (benchmark)`

### Class `Method`

**Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L134-L152`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L134-L152) | **Bases:** `enum.Enum` | **Class references:** 7 prod, 0 test

The learning methods compared.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Setting`

**Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L156-L172`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L156-L172) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

One configuration of a method.

#### `Setting.method`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L163-L166`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L163-L166) (4 LOC)

```python
@property
@abstractmethod
def method(self) -> Method
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Method` — The method configured.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.MixtureSetting.method`, `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.TreeSetting.method`
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:285 (measure)`

#### `Setting.learning_method`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L169-L172`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L169-L172) (4 LOC)

```python
@abstractmethod
def learning_method(self) -> LearningMethod
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `LearningMethod` — The configured method, not yet fitted.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.MixtureSetting.learning_method`, `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.TreeSetting.learning_method`
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:278 (measure)`

### Class `MixtureSetting`

**Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L176-L201`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L176-L201) | **Bases:** `Setting` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A Gaussian mixture with a number of components.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mixture` | `Method` | *(required)* | The mixture, `Method.GAUSSIAN_MIXTURE` or `Method.STEPMIX`. |
| `number_of_components` | `int` | *(required)* | The number of components. |

#### `MixtureSetting.method`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L192-L193`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L192-L193) (2 LOC)

```python
@property
def method(self) -> Method
```

**Explanation:** Read-only property returning `self.mixture`.

**Returns:** `Method` — The method configured.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.Setting.method) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.Setting.method`

#### `MixtureSetting.learning_method`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L195-L198`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L195-L198) (4 LOC)

```python
def learning_method(self) -> LearningMethod
```

**Explanation:** Implementation defined in source.

**Returns:** `LearningMethod` — The configured method, not yet fitted.

**Implementation Details:**
- Key calls: `method.model.set_params`, `self.mixture.value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.Setting.learning_method) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.Setting.learning_method`

#### `MixtureSetting.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L200-L201`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L200-L201) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats a `MixtureSetting` configuration for benchmark table cells as `'<number_of_components> components'`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `TreeSetting`

**Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L205-L223`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L205-L223) | **Bases:** `Setting` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A joint probability tree with a minimum share of the rows in each leaf.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_leaf_share` | `float` | *(required)* | The minimum share of the rows in a leaf. |

#### `TreeSetting.method`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L216-L217`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L216-L217) (2 LOC)

```python
@property
def method(self) -> Method
```

**Explanation:** Read-only property returning `Method.JOINT_PROBABILITY_TREE`.

**Returns:** `Method` — The method configured.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.Setting.method`
- Intra-package callers: `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:220 (TreeSetting.learning_method)`

#### `TreeSetting.learning_method`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L219-L220`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L219-L220) (2 LOC)

```python
def learning_method(self) -> LearningMethod
```

**Explanation:** Implementation defined in source.

**Returns:** `LearningMethod` — The configured method, not yet fitted.

**Implementation Details:**
- Key calls: `self.method.value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.Setting.learning_method) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.probabilistic_circuit_experiments.gaussian_mixture_benchmark.Setting.learning_method`

#### `TreeSetting.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L222-L223`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L222-L223) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats a `TreeSetting` configuration for benchmark table cells as `'leaves of at least <minimum_leaf_share:.0%> of the rows'`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `GaussianMixtureBenchmarkResult`

**Source:** [`experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:L227-L265`](../../../../../../experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py#L227-L265) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One configuration of a method, fitted on one dataset.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dataset` | `Dataset` | *(required)* | The dataset fitted and scored on. |
| `method` | `Method` | *(required)* | The method fitted. |
| `setting` | `str` | *(required)* | The configuration of the method. |
| `average_log_likelihood` | `float` | *(required)* | The mean log-likelihood of a row. |
| `impossible_rows` | `int` | *(required)* | The number of rows with zero density. |
| `nodes` | `int` | *(required)* | The number of units of the circuit. |
| `duration` | `float` | *(required)* | The time spent fitting, in seconds. |

*No methods defined directly on this class (pure data/enum/marker class).*
