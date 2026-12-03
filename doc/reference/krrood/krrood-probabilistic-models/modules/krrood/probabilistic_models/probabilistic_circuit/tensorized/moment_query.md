[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.moment_query`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py) (64 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `MomentQuery` dataclass packaging vectorized per-variable `order`, `center`, and boolean `requested` masks constructed via `MomentQuery.from_maps`. Passed down `Layer.moment_of_nodes` to compute arbitrary central/raw moments of a `LayeredProbabilisticCircuit` in a single vectorized pass.

> **Module docstring:** Computation of the moments of a layered circuit.

## Contents

- **Classes:** [`MomentQuery`](#class-momentquery) (2 methods)

## Classes

### Class `MomentQuery`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py:L21-L64`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py#L21-L64) | **Decorators:** `@dataclass` | **Class references:** 14 prod, 10 test

The order and center of a moment, per variable of a circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `order` | `VariableValues` | *(required)* | The order of the moment of every variable. |
| `center` | `VariableValues` | *(required)* | The center of the moment of every variable. |
| `requested` | `VariableMask` | *(required)* | Which variables the moment is requested for. |

#### `MomentQuery.from_maps`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py:L42-L60`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py#L42-L60) (19 LOC)

```python
@classmethod
def from_maps(cls, order: OrderType, center: CenterType, variables: SortedSet) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `order`: `OrderType` — The order per requested variable.
- `center`: `CenterType` — The center per variable. Missing variables are centered at 0.
- `variables`: `SortedSet` — The variables of the circuit.

**Returns:** `Self` — The query.

**Implementation Details:**
- Key calls: `cls`, `center.items`, `variables.index`, `order.items`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:453 (LayeredProbabilisticCircuit.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:161 (test_moments_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:150 (MixtureOfProductsCase.moment_query)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:122 (InputLayerQueryCase.moment_query)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1018 (test_moment_query_from_maps)`

#### `MomentQuery.number_of_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py:L63-L64`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/moment_query.py#L63-L64) (2 LOC)

```python
@property
def number_of_variables(self) -> int
```

**Explanation:** Returns the total number of circuit variables covered by this `MomentQuery` via `len(self.order)`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 9, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:283 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:293 (UnivariateInputLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:182 (MultivariateGaussianLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:290 (TruncatedMultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:57 (DependentBits.variables)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:67 (DependentBits.copied_pairs)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:79 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:83 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:94 (DependentBits.every_assignment)` (+5 more)
