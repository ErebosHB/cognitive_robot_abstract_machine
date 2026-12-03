[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.layer_with_depth`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layer_with_depth.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layer_with_depth.py) (31 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the lightweight `LayerWithDepth` dataclass pairing a `Layer` reference with its integer `depth` from the circuit root. Used when traversing or inspecting layers alongside their hierarchical depth.

> **Module docstring:** A layer of a layered circuit with its depth from the root.

## Contents

- **Classes:** [`LayerWithDepth`](#class-layerwithdepth) (0 methods)

## Classes

### Class `LayerWithDepth`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layer_with_depth.py:L18-L31`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layer_with_depth.py#L18-L31) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

A layer of a circuit together with its distance from the root.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth` | `int` | *(required)* | The number of layers between the root layer and this layer. |
| `layer` | `Layer` | *(required)* | The layer at that depth. |

*No methods defined directly on this class (pure data/enum/marker class).*
