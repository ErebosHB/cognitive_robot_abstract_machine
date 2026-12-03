[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py) (170 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Provides backend-specific normal CDF and log-density implementations (`NormalDistributionFunctions`) not covered by the Python Array API standard, dispatching via `from_arrays` to `ScipyNormalDistributionFunctions` (`scipy.special.ndtr`), `JaxNormalDistributionFunctions` (lazy `jax.scipy.special.ndtr`), and `TorchNormalDistributionFunctions` (`torch.special.ndtr`), raising `UnsupportedArrayBackendError` for unsupported backends.

> **Module docstring:** The functions of the normal distribution that the numeric queries of the layers need and
the Python Array API standard does not define, for every supported array backend.

## Contents

- **Classes:** [`NormalDistributionFunctions`](#class-normaldistributionfunctions) (6 methods), [`ScipyNormalDistributionFunctions`](#class-scipynormaldistributionfunctions) (2 methods), [`JaxNormalDistributionFunctions`](#class-jaxnormaldistributionfunctions) (2 methods), [`TorchNormalDistributionFunctions`](#class-torchnormaldistributionfunctions) (2 methods)

## Classes

### Class `NormalDistributionFunctions`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L37-L117`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L37-L117) | **Bases:** `Generic[ArrayType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 8 test

The cumulative distribution function and the log-density of normal distributions,
computed by one array backend.

Every function takes and returns arrays of that backend and broadcasts its
arguments.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace` | `ModuleType` | *(required)* | The Array API namespace of the backend. |

#### `NormalDistributionFunctions.from_arrays`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L52-L63`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L52-L63) (12 LOC)

```python
@classmethod
def from_arrays(cls, *arrays: ArrayType) -> NormalDistributionFunctions[ArrayType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*arrays`: `ArrayType` — Arrays of one backend.

**Returns:** `NormalDistributionFunctions[ArrayType]` — The normal distribution functions of that backend.

**Implementation Details:**
- Key calls: `UnsupportedArrayBackendError`, `cls.__subclasses__`, `subclass.supports`, `subclass`, `array_namespace`
- Raises: `UnsupportedArrayBackendError` (If no subclass computes them for that backend.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:130 (HasLocationAndScale.normal_log_density)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:141 (HasLocationAndScale.normal_cumulative_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:69 (test_numpy_arrays_get_the_scipy_functions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:79 (test_jax_arrays_get_the_jax_functions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:94 (test_arrays_of_an_unsupported_backend_raise)`, `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:105 (test_numpy_log_density_is_that_of_scipy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:118 (test_numpy_cumulative_distribution_is_that_of_scipy)` (+2 more)

#### `NormalDistributionFunctions.supports`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L67-L72`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L67-L72) (6 LOC)

```python
@classmethod
@abstractmethod
def supports(cls, namespace: ModuleType) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `namespace`: `ModuleType` — An Array API namespace.

**Returns:** `bool` — Whether this class computes the functions for that backend.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.ScipyNormalDistributionFunctions.supports`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.JaxNormalDistributionFunctions.supports`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.TorchNormalDistributionFunctions.supports`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:61 (NormalDistributionFunctions.from_arrays)`

#### `NormalDistributionFunctions.standard_cumulative_distribution`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L75-L81`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L75-L81) (7 LOC)

```python
@abstractmethod
def standard_cumulative_distribution(self, values: ArrayType) -> ArrayType
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `values`: `ArrayType` — The values.

**Returns:** `ArrayType` — The cumulative distribution function of the standard normal distribution at every value.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.ScipyNormalDistributionFunctions.standard_cumulative_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.JaxNormalDistributionFunctions.standard_cumulative_distribution`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.TorchNormalDistributionFunctions.standard_cumulative_distribution`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:102 (NormalDistributionFunctions.cumulative_distribution)`

#### `NormalDistributionFunctions.log_normalization_constant`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L84-L90`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L84-L90) (7 LOC)

```python
@classproperty
def log_normalization_constant(cls) -> float
```

**Explanation:** The logarithm of the normalization constant of the standard normal density,
`log(sqrt(2 pi))`.

**Returns:** `float` — Returns `float(np.log(np.sqrt(2 * np.pi)))`.

**Implementation Details:**
- Key calls: `float`, `np.log`, `np.sqrt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:116 (NormalDistributionFunctions.log_density)`

#### `NormalDistributionFunctions.cumulative_distribution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L92-L102`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L92-L102) (11 LOC)

```python
def cumulative_distribution(self, values: ArrayType, location: ArrayType, scale: ArrayType) -> ArrayType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `ArrayType` — The values.
- `location`: `ArrayType` — The mean of the normal distribution.
- `scale`: `ArrayType` — The standard deviation of the normal distribution.

**Returns:** `ArrayType` — The cumulative distribution function of the normal distribution at every value.

**Implementation Details:**
- Key calls: `self.standard_cumulative_distribution`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:141 (HasLocationAndScale.normal_cumulative_distribution)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:118 (test_numpy_cumulative_distribution_is_that_of_scipy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:150 (test_jax_cumulative_distribution_is_that_of_scipy)`

#### `NormalDistributionFunctions.log_density`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L104-L117`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L104-L117) (14 LOC)

```python
def log_density(self, values: ArrayType, location: ArrayType, scale: ArrayType) -> ArrayType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `ArrayType` — The values.
- `location`: `ArrayType` — The mean of the normal distribution.
- `scale`: `ArrayType` — The standard deviation of the normal distribution.

**Returns:** `ArrayType` — The logarithm of the density of the normal distribution at every value.

**Implementation Details:**
- Key calls: `self.namespace.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:130 (HasLocationAndScale.normal_log_density)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:94 (test_log_density_is_the_log_likelihood_of_every_distribution)`, `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:105 (test_numpy_log_density_is_that_of_scipy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_normal_distribution_functions.py:133 (test_jax_log_density_is_that_of_scipy)`

### Class `ScipyNormalDistributionFunctions`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L124-L134`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L124-L134) | **Bases:** `NormalDistributionFunctions[np.ndarray]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

The normal distribution functions of numpy arrays, computed by scipy.

#### `ScipyNormalDistributionFunctions.supports`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L130-L131`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L130-L131) (2 LOC)

```python
@classmethod
def supports(cls, namespace: ModuleType) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `namespace`: `ModuleType` — An Array API namespace.

**Returns:** `bool` — Whether this class computes the functions for that backend.

**Implementation Details:**
- Key calls: `is_numpy_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.supports`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:61 (NormalDistributionFunctions.from_arrays)`

#### `ScipyNormalDistributionFunctions.standard_cumulative_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L133-L134`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L133-L134) (2 LOC)

```python
def standard_cumulative_distribution(self, values: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `np.ndarray` — The values.

**Returns:** `np.ndarray` — The cumulative distribution function of the standard normal distribution at every value.

**Implementation Details:**
- Key calls: `scipy.special.ndtr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.standard_cumulative_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.standard_cumulative_distribution`

### Class `JaxNormalDistributionFunctions`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L138-L152`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L138-L152) | **Bases:** `NormalDistributionFunctions[ArrayType]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

The normal distribution functions of jax arrays, computed by `jax.scipy`, so
that jax stays an optional dependency.

#### `JaxNormalDistributionFunctions.supports`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L145-L146`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L145-L146) (2 LOC)

```python
@classmethod
def supports(cls, namespace: ModuleType) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `namespace`: `ModuleType` — An Array API namespace.

**Returns:** `bool` — Whether this class computes the functions for that backend.

**Implementation Details:**
- Key calls: `is_jax_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.supports`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:61 (NormalDistributionFunctions.from_arrays)`

#### `JaxNormalDistributionFunctions.standard_cumulative_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L148-L152`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L148-L152) (5 LOC)

```python
def standard_cumulative_distribution(self, values: ArrayType) -> ArrayType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `ArrayType` — The values.

**Returns:** `ArrayType` — The cumulative distribution function of the standard normal distribution at every value.

**Implementation Details:**
- Key calls: `jax.scipy.special.ndtr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.standard_cumulative_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.standard_cumulative_distribution`

### Class `TorchNormalDistributionFunctions`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L156-L170`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L156-L170) | **Bases:** `NormalDistributionFunctions[ArrayType]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

The normal distribution functions of torch tensors, computed by `torch.special`
through the namespace, so that torch stays an optional dependency.

Naming
`torch.Tensor` would import torch, so the array type stays a parameter.

#### `TorchNormalDistributionFunctions.supports`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L166-L167`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L166-L167) (2 LOC)

```python
@classmethod
def supports(cls, namespace: ModuleType) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `namespace`: `ModuleType` — An Array API namespace.

**Returns:** `bool` — Whether this class computes the functions for that backend.

**Implementation Details:**
- Key calls: `is_torch_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.supports`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:61 (NormalDistributionFunctions.from_arrays)`

#### `TorchNormalDistributionFunctions.standard_cumulative_distribution`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py:L169-L170`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/normal_distribution_functions.py#L169-L170) (2 LOC)

```python
def standard_cumulative_distribution(self, values: ArrayType) -> ArrayType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `ArrayType` — The values.

**Returns:** `ArrayType` — The cumulative distribution function of the standard normal distribution at every value.

**Implementation Details:**
- Key calls: `self.namespace.special.ndtr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.standard_cumulative_distribution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.normal_distribution_functions.NormalDistributionFunctions.standard_cumulative_distribution`
