[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.array_types`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py) (296 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines the semantic array type vocabulary for tensorized probabilistic circuits, separating backend-agnostic `BackendArray` aliases (any Python Array API or DLPack array such as NumPy, JAX, or PyTorch) from host-only NumPy structural aliases (`NodeIndices`, `NodeMask`, `VariableMask`, `DenseEdgeValues`, `NodeScopeMatrices`, etc.). Also provides `BackendArray`'s virtual `__subclasshook__` and `BackendArrayJSONSerializer`, which converts non-NumPy backend parameter arrays to host NumPy arrays via `HasParameterArrays.host_copy` for backend-independent JSON persistence.

> **Module docstring:** Names for the kinds of arrays that the layers of a layered circuit pass around.

They tell the reader what an array holds and which shape it has. The values numeric
queries take and return may be arrays of any backend; structure, and the values of the
parts that compute on numpy only, are numpy arrays on the host.

## Contents

- **Classes:** [`BackendArray`](#class-backendarray) (1 methods), [`BackendArrayJSONSerializer`](#class-backendarrayjsonserializer) (2 methods)

## Classes

### Class `BackendArray`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:L30-L51`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py#L30-L51) | **Bases:** `ABC` | **Class references:** 50 prod, 6 test

An array of any backend that implements the Python Array API standard, such as a
`numpy.ndarray`, a `jax.Array` or a `torch.Tensor`.

The standard defines no class such arrays derive from, so every class that names the
Array API namespace of its arrays, or exchanges them through DLPack, is a virtual
subclass.

#### `BackendArray.__subclasshook__`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:L41-L51`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py#L41-L51) (11 LOC)

```python
@classmethod
def __subclasshook__(cls, subclass: type) -> bool | NotImplementedType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `subclass`: `type` — The class to decide on.

**Returns:** `bool | NotImplementedType` — True if the class has `__array_namespace__` or `__dlpack__`, else the usual subclass check decides.

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `BackendArrayJSONSerializer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:L55-L81`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py#L55-L81) | **Bases:** `ExternalClassJSONSerializer[BackendArray]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

JSON serializer for the arrays of a backend other than numpy, which writes their
values on the host as a numpy array, so that they are read back as one.

#### `BackendArrayJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:L62-L69`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py#L62-L69) (8 LOC)

```python
@classmethod
def to_json(cls, *, instance: BackendArray, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** `NumpyNDarrayJSONSerializer.to_json` of the host copy of the array, so the
JSON names `numpy.ndarray` as its type.

**Parameters:**
- `instance`: `BackendArray` — The object to convert.
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `NumpyNDarrayJSONSerializer.to_json`, `HasParameterArrays.host_copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `BackendArrayJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py:L72-L81`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/array_types.py#L72-L81) (10 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[BackendArray], **kwargs: Any) -> np.ndarray
```

**Explanation:** `NumpyNDarrayJSONSerializer.from_json`, which reads the array as a numpy
array whatever backend it was written from.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[BackendArray]` — The class type to instantiate.
- `**kwargs`: `Any` — Additional keyword arguments for instantiation.

**Returns:** `np.ndarray` — The instantiated class object.

**Implementation Details:**
- Key calls: `NumpyNDarrayJSONSerializer.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
