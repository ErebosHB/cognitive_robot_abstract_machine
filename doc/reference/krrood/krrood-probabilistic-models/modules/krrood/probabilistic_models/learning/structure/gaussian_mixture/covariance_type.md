[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.gaussian_mixture.covariance_type`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py) (71 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `CovarianceType` `StrEnum` (`FULL`, `TIED`, `DIAGONAL`, `SPHERICAL`) mapping between scikit-learn/StepMix covariance names and normalizing fitted covariance arrays to full `(K, D, D)` tensors via `full_covariances`.

> **Module docstring:** The shapes a Gaussian mixture's covariances can have.

## Contents

- **Classes:** [`CovarianceType`](#class-covariancetype) (2 methods)

## Classes

### Class `CovarianceType`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py:L13-L71`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py#L13-L71) | **Bases:** `enum.StrEnum` | **Class references:** 8 prod, 3 test

The shape of each component's covariance, with scikit-learn's names as values.

#### `CovarianceType.stepmix_model`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py:L39-L43`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py#L39-L43) (5 LOC)

```python
@property
def stepmix_model(self) -> str
```

**Explanation:** Read-only property returning `f'gaussian_{self.value}'`.

**Returns:** `str` — The name of StepMix's measurement model for this type.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/measurement.py:79 (GaussianBlock.model)`

#### `CovarianceType.full_covariances`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py:L45-L71`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/covariance_type.py#L45-L71) (27 LOC)

```python
def full_covariances(self, covariances: npt.NDArray, number_of_components: int, number_of_features: int) -> npt.NDArray
```

**Explanation:** Converts scikit-learn/StepMix covariance tensors into a uniform `(number_of_components, number_of_features, number_of_features)` layout according to the enum variant: returning `FULL` unchanged, broadcasting `TIED` across components, lifting `DIAGONAL` vectors via `np.diag`, and scaling identity matrices for `SPHERICAL` variances.

**Parameters:**
- `covariances`: `npt.NDArray` — The covariances in scikit-learn's layout for this type.
- `number_of_components`: `int` — The number of components.
- `number_of_features`: `int` — The number of continuous variables.

**Returns:** `npt.NDArray` — The covariance matrix of each component, of shape `(number_of_components, number_of_features, number_of_features)`.

**Implementation Details:**
- Key calls: `np.broadcast_to`, `np.stack`, `np.diag`, `np.eye`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:86 (GaussianMixtureLearningMethod._circuit)`
