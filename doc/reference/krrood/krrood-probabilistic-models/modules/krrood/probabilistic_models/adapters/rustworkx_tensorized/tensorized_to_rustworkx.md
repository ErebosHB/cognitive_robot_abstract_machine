[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.adapters.rustworkx_tensorized.tensorized_to_rustworkx`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py) (176 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 6 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements top-down memoized conversion from a tensorized `LayeredProbabilisticCircuit` back into a graph-based rustworkx `ProbabilisticCircuit` via `LayeredCircuitToRustworkxCircuitConverter`, `RustworkxCircuitBuilder`, and layer converters (`SumLayerToSumUnitsConverter`, `ProductLayerToProductUnitsConverter`, `UnivariateInputLayerToLeavesConverter`, `MultivariateGaussianLayerToLeavesConverter`). Each layer is converted at most once and indexed by `id(layer)` so DAG sharing is preserved.

> **Module docstring:** Conversion of a layered circuit into a rustworkx circuit, one unit per node of every
layer.

## Contents

- **Classes:** [`RustworkxCircuitBuilder`](#class-rustworkxcircuitbuilder) (1 methods), [`SumLayerToSumUnitsConverter`](#class-sumlayertosumunitsconverter) (1 methods), [`ProductLayerToProductUnitsConverter`](#class-productlayertoproductunitsconverter) (1 methods), [`UnivariateInputLayerToLeavesConverter`](#class-univariateinputlayertoleavesconverter) (2 methods), [`MultivariateGaussianLayerToLeavesConverter`](#class-multivariategaussianlayertoleavesconverter) (2 methods), [`LayeredCircuitToRustworkxCircuitConverter`](#class-layeredcircuittorustworkxcircuitconverter) (1 methods)

## Classes

### Class `RustworkxCircuitBuilder`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L44-L74`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L44-L74) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

The state of converting the layers of one layered circuit into one rustworkx
circuit, which converts every layer once.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `SortedSet` | *(required)* | The variables of the circuit, in the order the layers index them. |
| `circuit` | `ProbabilisticCircuit` | `field(default_factory=ProbabilisticCircuit)` | The circuit the units are created in. |
| `units_by_layer` | `dict[int, list[Unit]]` | `field(default_factory=dict)` | The units created for every layer converted so far, keyed by the id of the layer. |

#### `RustworkxCircuitBuilder.units_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L65-L74`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L65-L74) (10 LOC)

```python
def units_of(self, layer: Layer) -> list[Unit]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — A layer of the circuit.

**Returns:** `list[Unit]` — One unit per node of the layer, in the order of its nodes.

**Implementation Details:**
- Key calls: `id`, `TensorizedToRustworkxConverter.convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:87 (SumLayerToSumUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:110 (ProductLayerToProductUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:175 (LayeredCircuitToRustworkxCircuitConverter.convert)`

### Class `SumLayerToSumUnitsConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L77-L95`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L77-L95) | **Bases:** `TensorizedToRustworkxConverter[SumLayer, List[SumUnit]]` | **Class references:** 0 prod, 0 test

#### `SumLayerToSumUnitsConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L81-L95`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L81-L95) (15 LOC)

```python
@classmethod
def convert(cls, data: SumLayer, builder: RustworkxCircuitBuilder) -> list[SumUnit]
```

**Explanation (Inherited from `krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `SumLayer` — The object to convert.
- `builder`: `RustworkxCircuitBuilder`

**Returns:** `list[SumUnit]` — The converted object.

**Implementation Details:**
- Key calls: `unit.normalize`, `zip`, `data.iterate_edges`, `units[edge.node].add_subcircuit`, `float`, `builder.units_of`, `SumUnit`, `range`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `ProductLayerToProductUnitsConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L98-L116`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L98-L116) | **Bases:** `TensorizedToRustworkxConverter[ProductLayer, List[ProductUnit]]` | **Class references:** 0 prod, 0 test

#### `ProductLayerToProductUnitsConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L102-L116`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L102-L116) (15 LOC)

```python
@classmethod
def convert(cls, data: ProductLayer, builder: RustworkxCircuitBuilder) -> list[ProductUnit]
```

**Explanation (Inherited from `krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `ProductLayer` — The object to convert.
- `builder`: `RustworkxCircuitBuilder`

**Returns:** `list[ProductUnit]` — The converted object.

**Implementation Details:**
- Key calls: `data.iterate_edges`, `units[edge.node].add_subcircuit`, `builder.units_of`, `ProductUnit`, `range`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `UnivariateInputLayerToLeavesConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L119-L141`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L119-L141) | **Bases:** `TensorizedToRustworkxConverter[UnivariateInputLayer, List[Unit]]` | **Class references:** 0 prod, 0 test

Convert any univariate input layer into one leaf per node, through the distributions
of its nodes.

#### `UnivariateInputLayerToLeavesConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L128-L129`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L128-L129) (2 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation (Inherited from `krrood.probabilistic_models.adapters.converter.Converter.can_convert`):** Override this to customize which objects this converter handles.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Any` — The object to convert.

**Returns:** `bool` — Whether this converter handles the object.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.can_convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.can_convert`

#### `UnivariateInputLayerToLeavesConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L132-L141`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L132-L141) (10 LOC)

```python
@classmethod
def convert(cls, data: UnivariateInputLayer, builder: RustworkxCircuitBuilder) -> list[Unit]
```

**Explanation:** Convert a layer into one leaf per node, see `Converter.convert`.

**Parameters:**
- `data`: `UnivariateInputLayer` — The object to convert.
- `builder`: `RustworkxCircuitBuilder`

**Returns:** `list[Unit]` — The converted object.

**Implementation Details:**
- Key calls: `leaf`, `data.node_distributions`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `MultivariateGaussianLayerToLeavesConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L144-L166`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L144-L166) | **Bases:** `TensorizedToRustworkxConverter[AbstractMultivariateGaussianLayer, List[Unit]]` | **Class references:** 0 prod, 0 test

Convert either multivariate Gaussian layer into one leaf per node, through the
distributions of its nodes.

#### `MultivariateGaussianLayerToLeavesConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L153-L154`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L153-L154) (2 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation (Inherited from `krrood.probabilistic_models.adapters.converter.Converter.can_convert`):** Override this to customize which objects this converter handles.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `Any` — The object to convert.

**Returns:** `bool` — Whether this converter handles the object.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.can_convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.can_convert`

#### `MultivariateGaussianLayerToLeavesConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L157-L166`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L157-L166) (10 LOC)

```python
@classmethod
def convert(cls, data: AbstractMultivariateGaussianLayer, builder: RustworkxCircuitBuilder) -> list[Unit]
```

**Explanation:** Convert a layer into one leaf per node, see `Converter.convert`.

**Parameters:**
- `data`: `AbstractMultivariateGaussianLayer` — The object to convert.
- `builder`: `RustworkxCircuitBuilder`

**Returns:** `list[Unit]` — The converted object.

**Implementation Details:**
- Key calls: `leaf`, `data.node_distributions`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `LayeredCircuitToRustworkxCircuitConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L169-L176`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L169-L176) | **Bases:** `TensorizedToRustworkxConverter[LayeredProbabilisticCircuit, ProbabilisticCircuit]` | **Class references:** 2 prod, 9 test

#### `LayeredCircuitToRustworkxCircuitConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:L173-L176`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py#L173-L176) (4 LOC)

```python
@classmethod
def convert(cls, data: LayeredProbabilisticCircuit) -> ProbabilisticCircuit
```

**Explanation (Inherited from `krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `LayeredProbabilisticCircuit` — The object to convert.

**Returns:** `ProbabilisticCircuit` — The converted object.

**Implementation Details:**
- Key calls: `builder.units_of`, `RustworkxCircuitBuilder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 8)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py:81 (CircuitRepresentations.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:105 (test_unreachable_representation_is_refused)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:117 (test_rustworkx_circuit_converts_into_the_same_layered_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:143 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:157 (test_circuit_in_the_requested_representation_is_returned_as_it_is)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:475 (test_round_trip_through_rustworkx_keeps_the_likelihood)` (+3 more)
