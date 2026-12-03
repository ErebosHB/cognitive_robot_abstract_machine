[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.structure_array_copies`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py) (112 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `StructureArrayCopies`, `StructureArrayCopy`, and `DevicePlacement` to lazily cache device-resident copies of host NumPy structural index arrays whenever used with PyTorch tensors (`is_torch_array`). Prevents host-to-device copies inside training loops (enabling CUDA graph capture) and accelerates indexed gathering via `values_at_positions` (`torch.gather` on PyTorch vs `xp.take` on other backends), resetting cleanly on `deepcopy`.

> **Module docstring:** Copies of the numpy arrays of the structure of a circuit on the devices of the torch
tensors they are used with, so that a step of training copies nothing from the host, as
recording it as a CUDA graph requires, and the values at the positions they hold.

## Contents

- **Classes:** [`DevicePlacement`](#class-deviceplacement) (0 methods), [`StructureArrayCopy`](#class-structurearraycopy) (0 methods), [`StructureArrayCopies`](#class-structurearraycopies) (3 methods)

## Classes

### Class `DevicePlacement`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py:L24-L37`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py#L24-L37) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

A numpy array of a structure and the device it is copied to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `array_identity` | `int` | *(required)* | The identity of the numpy array. |
| `device` | `str` | *(required)* | The device of the copy. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StructureArrayCopy`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py:L41-L54`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py#L41-L54) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

A numpy array of a structure and its copy on a device.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `original` | `ArraySelection` | *(required)* | The numpy array, kept so that its identity stays unique while the copy is used. |
| `device_array` | `BackendArray` | *(required)* | The copy of `original` on the device. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StructureArrayCopies`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py:L58-L112`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py#L58-L112) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 8 prod, 3 test

The copies of numpy arrays of a structure on the devices of the torch tensors they
were used with, made the first time an array is used on a device.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `copies` | `dict[DevicePlacement, StructureArrayCopy]` | `field(default_factory=dict, repr=False)` | The copies made so far, by the array they copy and their device. |

#### `StructureArrayCopies.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py:L71-L76`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py#L71-L76) (6 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any]) -> Self
```

**Explanation:** Creates a deep copy of this object.

**Parameters:**
- `memo`: `dict[int, Any]`

**Returns:** `Self` — Copies of no arrays, since a deep copy of a structure has arrays of its own, which no copy made so far is of.

**Implementation Details:**
- Key calls: `type(self)`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StructureArrayCopies.placed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py:L78-L96`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py#L78-L96) (19 LOC)

```python
def placed(self, *, array: ArraySelection, values: BackendArray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `array`: `ArraySelection` — An array of the structure, such as positions that index `values`.
- `values`: `BackendArray` — The array `array` is used with.

**Returns:** `BackendArray` — `array` as a tensor on the device of `values` if that is a torch tensor, `array` itself otherwise.

**Implementation Details:**
- Key calls: `StructureArrayCopy`, `array_namespace(values).asarray`, `array_namespace`, `DevicePlacement`, `id`, `str`, `is_torch_array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:655 (DenseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:164 (UnivariateInputLayer.column_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:129 (DiscreteLayer.float_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py:109 (StructureArrayCopies.values_at_positions)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:40 (test_numpy_and_jax_arrays_are_indexed_with_the_numpy_indices)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:41 (test_numpy_and_jax_arrays_are_indexed_with_the_numpy_indices)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:53 (test_torch_tensors_are_indexed_with_one_copy_on_their_device)`, `test/krrood_probabilistic_models_test/test_tensorized/test_structure_array_copies.py:55 (test_torch_tensors_are_indexed_with_one_copy_on_their_device)`

#### `StructureArrayCopies.values_at_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py:L98-L112`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/structure_array_copies.py#L98-L112) (15 LOC)

```python
def values_at_positions(self, *, values: BackendArray, positions: np.ndarray) -> BackendArray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `BackendArray` — Values along the last axis.
- `positions`: `np.ndarray` — Positions in the last axis, an array of the structure.

**Returns:** `BackendArray` — The values at the positions, flattened in their order, along the last axis.

**Implementation Details:**
- Key calls: `values.gather`, `flat_positions.expand`, `self.placed(array=positions, values=values).reshape`, `self.placed`, `is_torch_array`, `array_namespace(values).take`, `array_namespace`, `positions.reshape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:530 (SparseEdgeMatrix.values_of_columns)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:535 (SparseEdgeMatrix.values_of_rows)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:551 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:571 (SparseEdgeMatrix.reduce_by_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:919 (EdgeBlockStack.block_column_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/edge_matrix.py:1210 (BlockEdgeMatrix.values_of_columns)` (+2 more)
