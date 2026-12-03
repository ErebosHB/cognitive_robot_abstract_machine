[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.node_component_supports`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/node_component_supports.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/node_component_supports.py) (33 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `NodeComponentSupports` dataclass pairing a layer's `node` index with the list of support `Event` objects of its mixture components and a `mixes()` predicate (`len(self.supports) > 1`). Used by `LayeredProbabilisticCircuit.mixtures_over` to report support-determinism data to `CausalCircuit`.

> **Module docstring:** The supports of the components of every node of a layered circuit.

## Contents

- **Classes:** [`NodeComponentSupports`](#class-nodecomponentsupports) (1 methods)

## Classes

### Class `NodeComponentSupports`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/node_component_supports.py:L13-L33`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/node_component_supports.py#L13-L33) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

What the components of one node of a layer model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `int` | *(required)* | Which node of the layer it is. |
| `supports` | `list[Event]` | *(required)* | What each of that node's components models, one event per component. |

#### `NodeComponentSupports.mixes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/node_component_supports.py:L28-L33`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/node_component_supports.py#L28-L33) (6 LOC)

```python
def mixes(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the node draws on more than one component, which is what makes it a mixture rather than a node passing one component through.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:962 (LayeredProbabilisticCircuit._mixtures_of_layer_over)`
