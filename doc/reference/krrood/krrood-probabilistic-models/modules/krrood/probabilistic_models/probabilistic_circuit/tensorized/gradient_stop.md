[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py) (106 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Provides a backend-agnostic `GradientStop` abstraction to treat intermediate arrays as autodiff constants across Python Array API backends (which do not standardize stop-gradient). Dispatches via `GradientStop.from_arrays` to `JaxGradientStop` (`jax.lax.stop_gradient`), `TorchGradientStop` (`values.detach()`), or the base no-op `GradientStop` for non-differentiating backends like NumPy.

> **Module docstring:** Keeping values out of the gradient, for every array backend that differentiates
automatically; the Python Array API standard does not define it.

## Contents

- **Classes:** [`GradientStop`](#class-gradientstop) (3 methods), [`JaxGradientStop`](#class-jaxgradientstop) (2 methods), [`TorchGradientStop`](#class-torchgradientstop) (2 methods)

## Classes

### Class `GradientStop`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L23-L60`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L23-L60) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 7 test

Treats values as constants of automatic differentiation, for a backend that does
not differentiate: the values stay as they are.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace` | `ModuleType` | *(required)* | The Array API namespace of the backend. |

#### `GradientStop.from_arrays`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L35-L45`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L35-L45) (11 LOC)

```python
@classmethod
def from_arrays(cls, *, arrays: Collection[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arrays`: `Collection[BackendArray]` — Arrays of one backend.

**Returns:** `Self` — The gradient stop of the subclass that supports that backend, this class if none does.

**Implementation Details:**
- Key calls: `cls`, `cls.__subclasses__`, `subclass.supports`, `subclass`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 5)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:122 (RowReduction.finite_largest_value)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:30 (test_numpy_arrays_get_the_gradient_stop_that_keeps_them)`, `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:39 (test_jax_arrays_get_the_jax_gradient_stop)`, `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:48 (test_torch_tensors_get_the_torch_gradient_stop)`, `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:66 (test_stopped_jax_values_have_no_gradient.total)`, `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:80 (test_stopped_torch_values_have_no_gradient)`

#### `GradientStop.supports`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L48-L53`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L48-L53) (6 LOC)

```python
@classmethod
def supports(cls, *, namespace: ModuleType) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `namespace`: `ModuleType` — An Array API namespace.

**Returns:** `bool` — Whether this class stops the gradients of that backend.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.JaxGradientStop.supports`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.TorchGradientStop.supports`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:43 (GradientStop.from_arrays)`

#### `GradientStop.stop_gradient`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L55-L60`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L55-L60) (6 LOC)

```python
def stop_gradient(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `BackendArray` — Arrays of the backend.

**Returns:** `BackendArray` — The same values, which automatic differentiation treats as constants.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.JaxGradientStop.stop_gradient`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.TorchGradientStop.stop_gradient`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:122 (RowReduction.finite_largest_value)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:32 (test_numpy_arrays_get_the_gradient_stop_that_keeps_them)`, `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:66 (test_stopped_jax_values_have_no_gradient.total)`, `test/krrood_probabilistic_models_test/test_tensorized/test_gradient_stop.py:80 (test_stopped_torch_values_have_no_gradient)`

### Class `JaxGradientStop`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L67-L86`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L67-L86) | **Bases:** `GradientStop` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

The gradient stop of jax arrays.

#### `JaxGradientStop.supports`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L73-L77`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L73-L77) (5 LOC)

```python
@classmethod
def supports(cls, *, namespace: ModuleType) -> bool
```

**Explanation:** `GradientStop.supports` for jax.

**Parameters:**
- `namespace`: `ModuleType` — An Array API namespace.

**Returns:** `bool` — Whether this class stops the gradients of that backend.

**Implementation Details:**
- Key calls: `is_jax_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.GradientStop.supports`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:43 (GradientStop.from_arrays)`

#### `JaxGradientStop.stop_gradient`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L79-L86`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L79-L86) (8 LOC)

```python
def stop_gradient(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** `GradientStop.stop_gradient` for jax arrays.

**Parameters:**
- `values`: `BackendArray` — Arrays of the backend.

**Returns:** `BackendArray` — The same values, which automatic differentiation treats as constants.

**Implementation Details:**
- Key calls: `jax.lax.stop_gradient`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.GradientStop.stop_gradient) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.GradientStop.stop_gradient`

### Class `TorchGradientStop`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L90-L106`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L90-L106) | **Bases:** `GradientStop` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

The gradient stop of torch tensors.

#### `TorchGradientStop.supports`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L96-L100`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L96-L100) (5 LOC)

```python
@classmethod
def supports(cls, *, namespace: ModuleType) -> bool
```

**Explanation:** `GradientStop.supports` for torch.

**Parameters:**
- `namespace`: `ModuleType` — An Array API namespace.

**Returns:** `bool` — Whether this class stops the gradients of that backend.

**Implementation Details:**
- Key calls: `is_torch_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.GradientStop.supports`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:43 (GradientStop.from_arrays)`

#### `TorchGradientStop.stop_gradient`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:L102-L106`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py#L102-L106) (5 LOC)

```python
def stop_gradient(self, *, values: BackendArray) -> BackendArray
```

**Explanation:** `GradientStop.stop_gradient` for torch tensors, detached from their graph.

**Parameters:**
- `values`: `BackendArray` — Arrays of the backend.

**Returns:** `BackendArray` — The same values, which automatic differentiation treats as constants.

**Implementation Details:**
- Key calls: `values.detach`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.gradient_stop.GradientStop.stop_gradient`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/gradient_stop.py:86 (JaxGradientStop.stop_gradient)`
