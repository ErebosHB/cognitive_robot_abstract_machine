[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.gaussian_mixture.step_mix_model`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py) (181 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `StepMixModel`, a `GaussianMixtureLearningMethod` wrapping `stepmix.StepMix` to fit heterogeneous continuous, symbolic, and integer DataFrames into a unified mixture `ProbabilisticCircuit`.

> **Module docstring:** Fitting continuous, symbolic and integer variables with StepMix.

## Contents

- **Classes:** [`StepMixModel`](#class-stepmixmodel) (3 methods)

## Classes

### Class `StepMixModel`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:L46-L181`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py#L46-L181) | **Bases:** `GaussianMixtureLearningMethod` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Fits continuous, symbolic and integer variables with a `StepMix` mixture.

A component is a Gaussian over the continuous variables times one categorical
distribution per discrete variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `StepMix` | `field(default_factory=lambda: StepMix(init_params=InitializationMethod.K_MEANS, n_init=10, verbose=0, progress_bar=0))` | The mixture to fit, by default started from the best of ten k-means runs, since a single random start often ends in a poor local optimum.  Its `init_params` is one of `InitializationMethod`. Each `fit` replaces it by a copy fitted on the data. |
| `covariance_type` | `CovarianceType` | `CovarianceType.FULL` | The shape of the Gaussians' covariances. |
| `covariance_regularization` | `float` | `1e-06` | The regularization added to the diagonal of the covariances. |
| `clipped_probability` | `float` | `1e-12` | StepMix clips categorical probabilities to at least `1e-15`; probabilities up to this are read as zero. |

#### `StepMixModel.fit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:L86-L139`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py#L86-L139) (54 LOC)

```python
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> ProbabilisticCircuit
```

**Explanation:** Implements `LearningMethod.fit` for mixed continuous, symbolic, and integer DataFrames using `StepMix`. Encodes discrete variables into integer outcome codes, constructs a StepMix `Measurement` schema (`GaussianBlock` + `CategoricalBlock`s), fits a freshly `clone`d StepMix estimator (avoiding stale outcome state across fits), extracts fitted mixture weights, Gaussian parameters, and categorical probabilities, and compiles them into a `ProbabilisticCircuit` via `self._circuit`.

**Inherited Contract (`krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`):** Fit a circuit on the rows of a dataframe.

**Parameters:**
- `data`: `pd.DataFrame` — The training rows, one column per variable.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The variables inferred over the rows, one per column, carrying the annotation (mean, standard deviation, split thresholds) the fit is guided by. `None` infers them from the data.

**Returns:** `ProbabilisticCircuit` — The fitted circuit.

**Implementation Details:**
- Mutates state: `self.model`
- Key calls: `self._circuit`, `gaussian.get`, `self._distribution`, `zip`, `range`, `self.model.get_parameters`, `self.model.fit`, `np.column_stack`, `clone(self.model).set_params`, `clone` (+11 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.learning.learning_method.LearningMethod.fit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:175 (test_a_mixture_fitted_outside_is_converted)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:209 (test_refitting_leaves_an_earlier_circuit_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:212 (test_refitting_leaves_an_earlier_circuit_unchanged)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:238 (_two_component_fit)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:272 (test_stepmix_fits_continuous_data_with_the_density_of_its_mixture)` (+1 more)

#### `StepMixModel._outcome_codes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:L142-L156`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py#L142-L156) (15 LOC)

```python
@staticmethod
def _outcome_codes(variable: Symbolic | Integer, values: pd.Series) -> tuple[npt.NDArray, list[Any]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Symbolic | Integer`
- `values`: `pd.Series`

**Returns:** `tuple[npt.NDArray, list[Any]]` — The code `0, 1, ...` of every row's outcome, which StepMix reads, and the key of each code in a distribution of the variable.

**Implementation Details:**
- Key calls: `hash`, `np.unique`, `values.to_numpy`, `isinstance`, `list`, `enumerate`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:101 (StepMixModel.fit)`

#### `StepMixModel._distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:L158-L181`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py#L158-L181) (24 LOC)

```python
def _distribution(self, variable: Symbolic | Integer, probabilities: npt.NDArray, keys: list[Any]) -> DiscreteDistribution
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Symbolic | Integer`
- `probabilities`: `npt.NDArray` — One component's probability of each outcome code.
- `keys`: `list[Any]` — The key of each outcome code.

**Returns:** `DiscreteDistribution` — The distribution, without the outcomes StepMix only kept by clipping.

**Implementation Details:**
- Key calls: `distribution_class`, `isinstance`, `zip`, `np.asarray`, `len`, `float`, `MissingDict`, `probabilities[kept].sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:124 (StepMixModel.fit)`
