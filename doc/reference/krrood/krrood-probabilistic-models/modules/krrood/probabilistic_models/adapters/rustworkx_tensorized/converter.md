[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.adapters.rustworkx_tensorized.converter`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/converter.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/converter.py) (26 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Declares the two directional abstract converter bases `RustworkxToTensorizedConverter` and `TensorizedToRustworkxConverter`, partitioning automatic `Converter` subclass discovery between graph-based `rx` circuits and array-backed `tensorized` layered circuits.

> **Module docstring:** The base classes of the conversion between the circuits of the `rx` package and the
layered circuits of the `tensorized` package.

## Contents

- **Classes:** [`RustworkxToTensorizedConverter`](#class-rustworkxtotensorizedconverter) (0 methods), [`TensorizedToRustworkxConverter`](#class-tensorizedtorustworkxconverter) (0 methods)

## Classes

### Class `RustworkxToTensorizedConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/converter.py:L17-L20`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/converter.py#L17-L20) | **Bases:** `Converter[InputType, OutputType]`, `ABC` | **Class references:** 4 prod, 0 test

Base class for converters from the `rx` package to the `tensorized` package.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TensorizedToRustworkxConverter`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/converter.py:L23-L26`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/converter.py#L23-L26) | **Bases:** `Converter[InputType, OutputType]`, `ABC` | **Class references:** 7 prod, 0 test

Base class for converters from the `tensorized` package to the `rx` package.

*No methods defined directly on this class (pure data/enum/marker class).*
