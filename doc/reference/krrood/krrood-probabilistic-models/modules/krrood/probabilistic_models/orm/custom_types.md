[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.orm.custom_types`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py) (39 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides `BackendArrayType` (a SQLAlchemy `TypeDecorator` subclassing `krrood.ormatic.custom_types.NumpyArrayType`) so parameter arrays belonging to any backend or device (NumPy, JAX, PyTorch CPU/GPU) are transparently copied to host memory via `HasParameterArrays.host_copy` and serialized in `.npy` binary format when persisted via ORMatic.

> **Module docstring:** Column types for the values of probabilistic models that SQLAlchemy cannot store by
itself.

## Contents

- **Classes:** [`BackendArrayType`](#class-backendarraytype) (1 methods)

## Classes

### Class `BackendArrayType`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py:L22-L39`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py#L22-L39) | **Bases:** `NumpyArrayType` | **Class references:** 2 prod, 0 test

Column type for arrays of any backend and device, stored as their values on the host
in the `.npy` format and loaded as numpy arrays.

#### `BackendArrayType.process_bind_param`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py:L30-L39`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py#L30-L39) (10 LOC)

```python
def process_bind_param(self, value: BackendArray | None, dialect: Dialect) -> bytes | None
```

**Explanation:** `NumpyArrayType.process_bind_param` of the host copy of the value, which
may be an array of any backend and device.

**Parameters:**
- `value`: `BackendArray | None`
- `dialect`: `Dialect`

**Returns:** `bytes | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().process_bind_param`, `super`, `HasParameterArrays.host_copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.custom_types.NumpyArrayType.process_bind_param) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.custom_types.NumpyArrayType.process_bind_param`
