[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.adapters.converter`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py) (116 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines the generic `Converter[InputType, OutputType]` base class (inheriting `SubClassSafeGeneric`) and `LayerConversion` memoization helper for lossless, decoupled translation between circuit representations. Subclasses bind concrete input and output generic parameters and are discovered automatically via `recursive_subclasses`, eliminating manual registries while preserving shared layer identity by `id(layer)`.

> **Module docstring:** The base class of the conversions between the circuit representations.

The representations do not know about each other; every conversion lives in a converter
class in a subpackage of this package. A converter handles one input type and is found
by the base class it derives from, so adding a conversion is subclassing a base class,
without any registration.

## Contents

- **Classes:** [`Converter`](#class-converter) (5 methods), [`LayerConversion`](#class-layerconversion) (1 methods)

## Classes

### Class `Converter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L28-L82`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L28-L82) | **Bases:** `Generic[InputType, OutputType]`, `SubClassSafeGeneric`, `ABC` | **Class references:** 8 prod, 0 test

Base class for converters from one representation to another.

A concrete converter binds the input and output type and overrides `convert`.

#### `Converter.input_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L36-L40`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L36-L40) (5 LOC)

```python
@classmethod
def input_type(cls) -> type[InputType]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[InputType]` — The type this converter converts.

**Implementation Details:**
- Key calls: `cls.get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:57 (Converter.can_convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:147 (UnitsToLayerConverter.can_convert)`

#### `Converter.output_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L43-L47`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L43-L47) (5 LOC)

```python
@classmethod
def output_type(cls) -> type[OutputType]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[OutputType]` — The type this converter converts into.

**Implementation Details:**
- Key calls: `cls.get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:238 (LeavesToInputLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:308 (MultivariateLeavesToLayerConverter.convert)`

#### `Converter.can_convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L50-L57`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L50-L57) (8 LOC)

```python
@classmethod
def can_convert(cls, data: Any) -> bool
```

**Explanation:** Override this to customize which objects this converter handles.

**Parameters:**
- `data`: `Any` — The object to convert.

**Returns:** `bool` — Whether this converter handles the object.

**Implementation Details:**
- Key calls: `type`, `cls.input_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.adapters.rustworkx_tensorized.rustworkx_to_tensorized.UnitsToLayerConverter.can_convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.tensorized_to_rustworkx.UnivariateInputLayerToLeavesConverter.can_convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.tensorized_to_rustworkx.MultivariateGaussianLayerToLeavesConverter.can_convert`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:69 (Converter.converter_for)`

#### `Converter.converter_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L60-L71`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L60-L71) (12 LOC)

```python
@classmethod
def converter_for(cls, data: Any) -> type[Converter]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `data`: `Any` — The object to convert.

**Returns:** `type[Converter]` — The subclass of this class that handles the object.

**Implementation Details:**
- Key calls: `CannotConvertError`, `type`, `recursive_subclasses`, `isinstance`, `converter.input_type`, `converter.can_convert`
- Raises: `CannotConvertError` (If no subclass handles it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:82 (Converter.convert)`

#### `Converter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L74-L82`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L74-L82) (9 LOC)

```python
@classmethod
def convert(cls, data: InputType, *context: Any) -> OutputType
```

**Explanation:** Convert an object with the converter that handles it.

**Parameters:**
- `data`: `InputType` — The object to convert.
- `*context`: `Any` — The state of the conversion the object is part of.

**Returns:** `OutputType` — The converted object.

**Implementation Details:**
- Key calls: `cls.converter_for(data).convert`, `cls.converter_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Overridden by: `krrood.probabilistic_models.adapters.rustworkx_tensorized.rustworkx_to_tensorized.SumUnitsToSumLayerConverter.convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.rustworkx_to_tensorized.ProductUnitsToProductLayerConverter.convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.rustworkx_to_tensorized.LeavesToInputLayerConverter.convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.rustworkx_to_tensorized.MultivariateLeavesToLayerConverter.convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.rustworkx_to_tensorized.RustworkxCircuitToLayeredCircuitConverter.convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.tensorized_to_rustworkx.SumLayerToSumUnitsConverter.convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.tensorized_to_rustworkx.ProductLayerToProductUnitsConverter.convert`, `krrood.probabilistic_models.adapters.rustworkx_tensorized.tensorized_to_rustworkx.UnivariateInputLayerToLeavesConverter.convert` (+2 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:385 (RustworkxCircuitToLayeredCircuitConverter.convert_with_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:71 (RustworkxCircuitBuilder.units_of)`

### Class `LayerConversion`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L86-L116`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L86-L116) | **Bases:** `Generic[InputType, OutputType]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

The conversion of the layers of one circuit into the layers of another
representation, which converts every layer once, so that a layer shared by several
parents stays shared.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `converter` | `type[Converter[InputType, OutputType]]` | *(required)* | The base class of the converters of the layers, which finds the converter of every layer. |
| `variables` | `SortedSet` | *(required)* | The variables of the circuit, in the order the layers index them. |
| `converted_layers` | `dict[int, OutputType]` | `field(default_factory=dict)` | The result of every layer converted so far, keyed by the id of the layer. |

#### `LayerConversion.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:L109-L116`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py#L109-L116) (8 LOC)

```python
def convert(self, layer: InputType) -> OutputType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `InputType` — A layer of the circuit.

**Returns:** `OutputType` — The layer of the other representation with the same nodes.

**Implementation Details:**
- Key calls: `id`, `self.converter.convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/converter.py:82 (Converter.convert)`
