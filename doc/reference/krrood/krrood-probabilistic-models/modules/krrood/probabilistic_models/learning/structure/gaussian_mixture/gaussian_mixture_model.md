[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.gaussian_mixture.gaussian_mixture_model`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py) (73 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GaussianMixtureModel`, a `GaussianMixtureLearningMethod` wrapping scikit-learn's `GaussianMixture` to fit pure-continuous DataFrames into a `ProbabilisticCircuit` of multivariate Gaussian leaves.

> **Module docstring:** Fitting continuous variables with scikit-learn's Gaussian mixture.

## Contents

- **Classes:** [`GaussianMixtureModel`](#class-gaussianmixturemodel) (2 methods)

## Classes

### Class `GaussianMixtureModel`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py:L30-L73`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py#L30-L73) | **Bases:** `GaussianMixtureLearningMethod` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 16 test

Fits continuous variables with a scikit-learn `GaussianMixture`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `GaussianMixture` | `field(default_factory=GaussianMixture)` | The mixture to fit. |

#### `GaussianMixtureModel.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py:L40-L55`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py#L40-L55) (16 LOC)

```python
def fit(self, data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None=None) -> ProbabilisticCircuit
```

**Explanation:** Implements `LearningMethod.fit` using scikit-learn's `GaussianMixture` for continuous-only datasets. Resolves variables via `_variables`, rejects any non-`Continuous` variable with `NonContinuousVariableError`, fits `self.model` on the continuous column matrix, and returns the compiled circuit via `to_probabilistic_circuit`. Called cross-package in `gaussian_mixture_speed.py`.

**Inherited Contract (`krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`):** Fit a circuit on the rows of a dataframe.

**Parameters:**
- `data`: `pd.DataFrame` — The training rows, one column per variable.
- `variables`: `Iterable[AnnotatedVariable] | None` = `None` — The variables inferred over the rows, one per column, carrying the annotation (mean, standard deviation, split thresholds) the fit is guided by. `None` infers them from the data.

**Returns:** `ProbabilisticCircuit` — The fitted circuit.

**Implementation Details:**
- Key calls: `self.to_probabilistic_circuit`, `self.model.fit`, `self._continuous_values`, `NonContinuousVariableError`, `isinstance`, `self._variables`
- Raises: `NonContinuousVariableError` (If a variable is not continuous.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 19)
- Overrides: `krrood.probabilistic_models.learning.learning_method.LearningMethod.fit`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:149 (ClusteredSamplesFactory.learn_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:83 (test_the_circuit_has_the_density_of_the_fitted_mixture)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:93 (test_the_root_weighs_one_component_per_mixture_component)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:106 (test_every_component_is_one_multivariate_gaussian_leaf)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:116 (test_a_single_variable_is_fitted_into_one_dimensional_gaussians)`, `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:126 (test_a_single_component_is_simplified_into_its_leaf)` (+14 more)

#### `GaussianMixtureModel.to_probabilistic_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py:L57-L73`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py#L57-L73) (17 LOC)

```python
def to_probabilistic_circuit(self, variables: Sequence[Continuous]) -> ProbabilisticCircuit
```

**Explanation:** Convert the fitted mixture, also one fitted outside of `fit`.

**Parameters:**
- `variables`: `Sequence[Continuous]` — The variables, in the order of the columns it was fitted on.

**Returns:** `ProbabilisticCircuit` — The mixture as a circuit.

**Implementation Details:**
- Key calls: `self._circuit`, `CovarianceType`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py:55 (GaussianMixtureModel.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_gaussian_mixture.py:180 (test_a_mixture_fitted_outside_is_converted)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:69 (test_a_region_graph_builds_a_layered_circuit_with_numpy_parameters)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:81 (test_the_circuit_of_a_region_graph_moves_to_jax_with_the_same_likelihoods)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:137 (test_the_circuit_of_a_region_graph_is_folded)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:154 (test_fitting_a_layered_circuit_raises_the_log_likelihood_of_its_data)`
