[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.adapters.rustworkx_tensorized.rustworkx_to_tensorized`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py) (411 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 18 classes, 0 top-level functions, 11 total functions/methods (10 active, 1 test-only, 0 unreferenced)

## Overview

Implements bottom-up conversion of rustworkx `ProbabilisticCircuit` graphs into tensorized `LayeredProbabilisticCircuit` objects via `RustworkxCircuitToLayeredCircuitConverter`, `ConvertedLayer`, `ConvertedCircuit`, and per-unit/leaf converters (`SumUnitsToSumLayerConverter`, `ProductUnitsToProductLayerConverter`, univariate/multivariate leaf converters for Dirac, Uniform, Gaussian, TruncatedGaussian, Symbolic, Integer, Binomial, and MultivariateGaussian distributions). Units at each circuit depth are grouped by exact unit/distribution type and variable scope to form dense or sparse vectorized layers.

> **Module docstring:** Converters of rustworkx circuits into layered circuits, one group of units of a type and
scope per layer.

## Contents

- **Classes:** [`ConvertedLayer`](#class-convertedlayer) (1 methods), [`UnitsToLayerConverter`](#class-unitstolayerconverter) (2 methods), [`SumUnitsToSumLayerConverter`](#class-sumunitstosumlayerconverter) (1 methods), [`ProductUnitsToProductLayerConverter`](#class-productunitstoproductlayerconverter) (1 methods), [`LeavesToInputLayerConverter`](#class-leavestoinputlayerconverter) (1 methods), [`DiracDeltaLeavesToDiracDeltaLayerConverter`](#class-diracdeltaleavestodiracdeltalayerconverter) (0 methods), [`UniformLeavesToUniformLayerConverter`](#class-uniformleavestouniformlayerconverter) (0 methods), [`GaussianLeavesToGaussianLayerConverter`](#class-gaussianleavestogaussianlayerconverter) (0 methods), [`TruncatedGaussianLeavesToTruncatedGaussianLayerConverter`](#class-truncatedgaussianleavestotruncatedgaussianlayerconverter) (0 methods), [`SymbolicLeavesToSymbolicLayerConverter`](#class-symbolicleavestosymboliclayerconverter) (0 methods), [`IntegerLeavesToIntegerLayerConverter`](#class-integerleavestointegerlayerconverter) (0 methods), [`BinomialLeavesToBinomialLayerConverter`](#class-binomialleavestobinomiallayerconverter) (0 methods), [`TruncatedBinomialLeavesToTruncatedBinomialLayerConverter`](#class-truncatedbinomialleavestotruncatedbinomiallayerconverter) (0 methods), [`MultivariateLeavesToLayerConverter`](#class-multivariateleavestolayerconverter) (1 methods), [`MultivariateGaussianLeavesToMultivariateGaussianLayerConverter`](#class-multivariategaussianleavestomultivariategaussianlayerconverter) (0 methods), [`TruncatedMultivariateGaussianLeavesToTruncatedMultivariateGaussianLayerConverter`](#class-truncatedmultivariategaussianleavestotruncatedmultivariategaussianlayerconverter) (0 methods), [`ConvertedCircuit`](#class-convertedcircuit) (1 methods), [`RustworkxCircuitToLayeredCircuitConverter`](#class-rustworkxcircuittolayeredcircuitconverter) (3 methods)

## Classes

### Class `ConvertedLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L95-L124`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L95-L124) | **Decorators:** `@dataclass` | **Class references:** 15 prod, 0 test

A layer created from units of a rustworkx circuit, together with those units.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `Layer` | *(required)* | The created layer. |
| `units` | `list[Unit]` | *(required)* | The units the layer was created from, in the order of its nodes. |
| `node_of_unit` | `dict[int, int]` | *(required)* | A map from the hash of a unit to the index of its node in the layer. |

#### `ConvertedLayer.of_units`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L116-L124`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L116-L124) (9 LOC)

```python
@classmethod
def of_units(cls, layer: Layer, units: list[Unit]) -> ConvertedLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — The layer created from the units.
- `units`: `list[Unit]` — The units, in the order of the nodes of the layer.

**Returns:** `ConvertedLayer` — The converted layer.

**Implementation Details:**
- Key calls: `cls`, `hash`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:187 (SumUnitsToSumLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:222 (ProductUnitsToProductLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:244 (LeavesToInputLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:312 (MultivariateLeavesToLayerConverter.convert)`

### Class `UnitsToLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L127-L148`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L127-L148) | **Bases:** `RustworkxToTensorizedConverter[InputType, OutputType]` | **Class references:** 5 prod, 0 test

Base class for converters of a group of units of one type and scope into one layer.

The input type is the unit class, or the distribution class for leaves.

#### `UnitsToLayerConverter.type_of_unit`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L135-L140`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L135-L140) (6 LOC)

```python
@staticmethod
def type_of_unit(unit: Unit) -> type
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `unit`: `Unit` — A unit of a rustworkx circuit.

**Returns:** `type` — The distribution class of a leaf, or the class of any other unit.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:147 (UnitsToLayerConverter.can_convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:409 (RustworkxCircuitToLayeredCircuitConverter.groups_of_level)`

#### `UnitsToLayerConverter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L143-L148`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L143-L148) (6 LOC)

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
- Key calls: `isinstance`, `len`, `cls.type_of_unit`, `cls.input_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.can_convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.can_convert`

### Class `SumUnitsToSumLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L151-L187`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L151-L187) | **Bases:** `UnitsToLayerConverter[SumUnit, SumLayer]` | **Class references:** 0 prod, 0 test

#### `SumUnitsToSumLayerConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L153-L187`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L153-L187) (35 LOC)

```python
@classmethod
def convert(cls, data: list[SumUnit], converted_layers: list[ConvertedLayer]) -> ConvertedLayer
```

**Explanation:** Converts a homogeneous list of same-scope rustworkx `SumUnit` instances (`data`) into a tensorized `SumLayer` wrapped in a `ConvertedLayer`. It resolves the variable indices from `data[0].probabilistic_circuit.variables`, scans previously converted layers with matching variable arrays to locate each unit's `log_weighted_subcircuits` by `hash(subcircuit)`, accumulates sparse `(row, column, log_weight)` coordinates offset by child layer widths, and builds the layer via `SumLayer.from_entries` with `SparseEntries`.

**Inherited Contract (`krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

**Parameters:**
- `data`: `list[SumUnit]` — The object to convert.
- `converted_layers`: `list[ConvertedLayer]`

**Returns:** `ConvertedLayer` — The converted object.

**Implementation Details:**
- Key calls: `ConvertedLayer.of_units`, `SumLayer.from_entries`, `SparseEntries`, `np.array`, `len`, `np.array_equal`, `sum`, `enumerate`, `hash`, `rows.append` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `ProductUnitsToProductLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L190-L222`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L190-L222) | **Bases:** `UnitsToLayerConverter[ProductUnit, ProductLayer]` | **Class references:** 0 prod, 0 test

#### `ProductUnitsToProductLayerConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L194-L222`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L194-L222) (29 LOC)

```python
@classmethod
def convert(cls, data: list[ProductUnit], converted_layers: list[ConvertedLayer]) -> ConvertedLayer
```

**Explanation:** Converts a homogeneous list of same-scope rustworkx `ProductUnit` instances (`data`) into a tensorized `ProductLayer` wrapped in a `ConvertedLayer`. For each unit, it collects the hashes of its `subcircuits`, searches `converted_layers` to map each referenced layer to a compact local index in `used_layers`, records `(unit_index, child_layer_row, child_node_index)` triples into `InnerLayerEdges`, and constructs the layer via `ProductLayer.from_edges`.

**Inherited Contract (`krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

**Parameters:**
- `data`: `list[ProductUnit]` — The object to convert.
- `converted_layers`: `list[ConvertedLayer]`

**Returns:** `ConvertedLayer` — The converted object.

**Implementation Details:**
- Key calls: `ConvertedLayer.of_units`, `ProductLayer.from_edges`, `len`, `InnerLayerEdges`, `np.array`, `enumerate`, `hash`, `used_layers.append`, `rows.append`, `columns.append` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `LeavesToInputLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L225-L244`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L225-L244) | **Bases:** `UnitsToLayerConverter[InputType, OutputType]` | **Class references:** 8 prod, 0 test

Base class for converters of leaves whose distributions are of one class into the
input layer that holds that class.

#### `LeavesToInputLayerConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L232-L244`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L232-L244) (13 LOC)

```python
@classmethod
def convert(cls, data: list[Unit], converted_layers: list[ConvertedLayer]) -> ConvertedLayer
```

**Explanation (Inherited from `krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `list[Unit]` — The object to convert.
- `converted_layers`: `list[ConvertedLayer]`

**Returns:** `ConvertedLayer` — The input layer of the distributions of the leaves, one node per leaf.

**Implementation Details:**
- Key calls: `ConvertedLayer.of_units`, `cls.output_type().from_distributions`, `cls.output_type`, `data[0].probabilistic_circuit.variables.index`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `DiracDeltaLeavesToDiracDeltaLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L247-L249`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L247-L249) | **Bases:** `LeavesToInputLayerConverter[DiracDeltaDistribution, DiracDeltaLayer]` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UniformLeavesToUniformLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L252-L254`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L252-L254) | **Bases:** `LeavesToInputLayerConverter[UniformDistribution, UniformLayer]` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GaussianLeavesToGaussianLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L257-L259`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L257-L259) | **Bases:** `LeavesToInputLayerConverter[GaussianDistribution, GaussianLayer]` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TruncatedGaussianLeavesToTruncatedGaussianLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L262-L264`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L262-L264) | **Bases:** `LeavesToInputLayerConverter[TruncatedGaussianDistribution, TruncatedGaussianLayer]` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SymbolicLeavesToSymbolicLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L267-L269`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L267-L269) | **Bases:** `LeavesToInputLayerConverter[SymbolicDistribution, SymbolicLayer]` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IntegerLeavesToIntegerLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L272-L274`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L272-L274) | **Bases:** `LeavesToInputLayerConverter[IntegerDistribution, IntegerLayer]` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BinomialLeavesToBinomialLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L277-L282`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L277-L282) | **Bases:** `LeavesToInputLayerConverter[BinomialDistribution, BinomialLayer]` | **Class references:** 0 prod, 0 test

Converts leaves of binomial distributions into a `BinomialLayer`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TruncatedBinomialLeavesToTruncatedBinomialLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L285-L291`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L285-L291) | **Bases:** `LeavesToInputLayerConverter[TruncatedBinomialDistribution, TruncatedBinomialLayer]` | **Class references:** 0 prod, 0 test

Converts leaves of truncated binomial distributions into a
`TruncatedBinomialLayer`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MultivariateLeavesToLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L294-L312`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L294-L312) | **Bases:** `UnitsToLayerConverter[InputType, OutputType]` | **Class references:** 2 prod, 0 test

Base class for converters of leaves whose distributions are over several variables
at once into the layer that holds their class.

#### `MultivariateLeavesToLayerConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L301-L312`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L301-L312) (12 LOC)

```python
@classmethod
def convert(cls, data: list[Unit], converted_layers: list[ConvertedLayer]) -> ConvertedLayer
```

**Explanation (Inherited from `krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `list[Unit]` — The object to convert.
- `converted_layers`: `list[ConvertedLayer]`

**Returns:** `ConvertedLayer` — The input layer of the distributions of the leaves over the variables of the circuit, one node per leaf.

**Implementation Details:**
- Key calls: `ConvertedLayer.of_units`, `cls.output_type().from_distributions`, `cls.output_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.adapters.converter.Converter.convert) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`

### Class `MultivariateGaussianLeavesToMultivariateGaussianLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L315-L319`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L315-L319) | **Bases:** `MultivariateLeavesToLayerConverter[MultivariateGaussianDistribution, MultivariateGaussianLayer]` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TruncatedMultivariateGaussianLeavesToTruncatedMultivariateGaussianLayerConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L322-L331`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L322-L331) | **Bases:** `MultivariateLeavesToLayerConverter[TruncatedMultivariateGaussianDistribution, TruncatedMultivariateGaussianLayer]` | **Class references:** 0 prod, 0 test

> **Note:**
    A layer has one burn-in period length and one way to integrate moments for all
    of its nodes. Both are taken from the first leaf.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConvertedCircuit`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L335-L361`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L335-L361) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A layered circuit created from a rustworkx circuit, together with the layers its
units became.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit` | `LayeredProbabilisticCircuit` | *(required)* | The created circuit. |
| `converted_layers` | `list[ConvertedLayer]` | *(required)* | Every layer of the circuit, with the units it was created from. |

#### `ConvertedCircuit.node_of`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L351-L361`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L351-L361) (11 LOC)

```python
def node_of(self, unit: Unit) -> LayerNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `unit`: `Unit` — A unit of the rustworkx circuit.

**Returns:** `LayerNode` — The layer and node that the unit became.

**Implementation Details:**
- Key calls: `UnitNotConvertedError`, `converted_layer.node_of_unit.get`, `hash`, `LayerNode`
- Raises: `UnitNotConvertedError` (If no layer was created from the unit.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:384 (test_the_product_units_of_a_level_become_the_nodes_of_one_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:400 (test_a_unit_of_another_circuit_was_not_converted)`

### Class `RustworkxCircuitToLayeredCircuitConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L364-L411`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L364-L411) | **Bases:** `RustworkxToTensorizedConverter[ProbabilisticCircuit, LayeredProbabilisticCircuit]` | **Class references:** 8 prod, 50 test

Convert a rustworkx circuit into a layered circuit, one level of the rustworkx
circuit at a time from the leaves up.

#### `RustworkxCircuitToLayeredCircuitConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L373-L374`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L373-L374) (2 LOC)

```python
@classmethod
def convert(cls, data: ProbabilisticCircuit) -> LayeredProbabilisticCircuit
```

**Explanation:** Public classmethod entry point that translates a graph-based rustworkx `ProbabilisticCircuit` (`data`) into a vectorized `LayeredProbabilisticCircuit`. It delegates full bottom-up layer conversion and root verification to `convert_with_layers(data)` and extracts the resulting `.circuit`, and is heavily invoked in both tests and cross-package speed benchmarks (`gaussian_mixture_speed.py`, `layered_circuit_speed.py`).

**Inherited Contract (`krrood.probabilistic_models.adapters.converter.Converter.convert`):** Convert an object with the converter that handles it.

**Parameters:**
- `data`: `ProbabilisticCircuit` — The object to convert.

**Returns:** `LayeredProbabilisticCircuit` — The converted object.

**Implementation Details:**
- Key calls: `cls.convert_with_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 1, tests: 132)
- Overrides: `krrood.probabilistic_models.adapters.converter.Converter.convert`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:452 (main)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:605 (main)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/learning_method.py:120 (LayeredLearning.fit)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:23 (benchmark)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:34 (layered)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:105 (test_unreachable_representation_is_refused)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:117 (test_rustworkx_circuit_converts_into_the_same_layered_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:143 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)` (+127 more)

#### `RustworkxCircuitToLayeredCircuitConverter.convert_with_layers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L377-L399`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L377-L399) (23 LOC)

```python
@classmethod
def convert_with_layers(cls, data: ProbabilisticCircuit) -> ConvertedCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `ProbabilisticCircuit` — The rustworkx circuit.

**Returns:** `ConvertedCircuit` — The layered circuit, and which layer and node every unit became.

**Implementation Details:**
- Key calls: `ConvertedCircuit`, `LayeredProbabilisticCircuit`, `SortedSet`, `len`, `NotExactlyOneRootError`, `reversed`, `list`, `RustworkxToTensorizedConverter.convert`, `cls.groups_of_level`
- Raises: `NotExactlyOneRootError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:374 (RustworkxCircuitToLayeredCircuitConverter.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:380 (test_the_product_units_of_a_level_become_the_nodes_of_one_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:396 (test_a_unit_of_another_circuit_was_not_converted)`

#### `RustworkxCircuitToLayeredCircuitConverter.groups_of_level`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:L402-L411`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py#L402-L411) (10 LOC)

```python
@staticmethod
def groups_of_level(units: list[Unit]) -> list[list[Unit]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `units`: `list[Unit]` — The units of one level of a rustworkx circuit.

**Returns:** `list[list[Unit]]` — The units grouped by exact type and scope, one group per layer.

**Implementation Details:**
- Key calls: `list`, `groups.values`, `UnitsToLayerConverter.type_of_unit`, `tuple`, `groups.setdefault(key, []).append`, `groups.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:386 (RustworkxCircuitToLayeredCircuitConverter.convert_with_layers)`
