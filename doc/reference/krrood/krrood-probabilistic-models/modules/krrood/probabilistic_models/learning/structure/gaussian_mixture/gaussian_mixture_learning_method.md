[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.gaussian_mixture.gaussian_mixture_learning_method`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py) (110 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides the `GaussianMixtureLearningMethod` abstract base class shared by `GaussianMixtureModel` and `StepMixModel`, assembling fitted mixture weights, multivariate Gaussians, and discrete leaves into a simplified rustworkx `ProbabilisticCircuit` via `_circuit`.

> **Module docstring:** The circuit shared by the Gaussian mixture learning methods.

## Contents

- **Classes:** [`GaussianMixtureLearningMethod`](#class-gaussianmixturelearningmethod) (3 methods)

## Classes

### Class `GaussianMixtureLearningMethod`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:L38-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py#L38-L110) | **Bases:** `LearningMethod`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

A learning method whose circuit is a sum unit over one product per component: a
multivariate Gaussian leaf times one leaf per discrete variable.

#### `GaussianMixtureLearningMethod._variables`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:L45-L53`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py#L45-L53) (9 LOC)

```python
@staticmethod
def _variables(data: pd.DataFrame, variables: Iterable[AnnotatedVariable] | None) -> list[Variable]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `pd.DataFrame`
- `variables`: `Iterable[AnnotatedVariable] | None`

**Returns:** `list[Variable]` — The given variables, or those inferred from the data.

**Implementation Details:**
- Key calls: `infer_variables_from_dataframe`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py:48 (GaussianMixtureModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:91 (StepMixModel.fit)`

#### `GaussianMixtureLearningMethod._continuous_values`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:L56-L62`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py#L56-L62) (7 LOC)

```python
@staticmethod
def _continuous_values(data: pd.DataFrame, continuous: Sequence[Continuous]) -> npt.NDArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `pd.DataFrame`
- `continuous`: `Sequence[Continuous]`

**Returns:** `npt.NDArray` — The columns of the continuous variables, in their order, as floats.

**Implementation Details:**
- Key calls: `data[[variable.name for variable in continuous]].to_numpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py:54 (GaussianMixtureModel.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:98 (StepMixModel.fit)`

#### `GaussianMixtureLearningMethod._circuit`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:L65-L110`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py#L65-L110) (46 LOC)

```python
@staticmethod
def _circuit(covariance_type: CovarianceType, continuous: Sequence[Continuous], weights: npt.NDArray, means: npt.NDArray | None, covariances: npt.NDArray | None, discrete_distributions: Sequence[Sequence[DiscreteDistribution]]) -> ProbabilisticCircuit
```

**Explanation:** Assembles a fitted mixture model (weights, optional continuous `means`/`covariances`, and per-component `discrete_distributions`) into a rustworkx `ProbabilisticCircuit`. Expands covariances via `covariance_type.full_covariances`, creates one `ProductUnit` per mixture component combining a `MultivariateGaussianDistribution` leaf (when continuous variables exist) and each discrete leaf, connects them under a root `SumUnit` weighted by `math.log(weight)`, and simplifies the circuit.

**Parameters:**
- `covariance_type`: `CovarianceType` — The layout of the covariances.
- `continuous`: `Sequence[Continuous]` — The continuous variables, in the order of the means.
- `weights`: `npt.NDArray` — The weight of each component.
- `means`: `npt.NDArray | None` — The mean of each component, or `None` without continuous variables.
- `covariances`: `npt.NDArray | None` — The covariances, or `None` without continuous variables.
- `discrete_distributions`: `Sequence[Sequence[DiscreteDistribution]]` — For each component, the distributions of the discrete variables.

**Returns:** `ProbabilisticCircuit` — The mixture as a simplified circuit.

**Implementation Details:**
- Key calls: `circuit.simplify`, `enumerate`, `zip`, `ProductUnit`, `product.add_subcircuit`, `leaf`, `MultivariateGaussianDistribution`, `Covariance.from_matrix`, `root.add_subcircuit`, `math.log` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_model.py:66 (GaussianMixtureModel.to_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:132 (StepMixModel.fit)`
