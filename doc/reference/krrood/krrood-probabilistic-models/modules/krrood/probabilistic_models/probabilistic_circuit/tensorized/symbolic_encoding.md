[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.symbolic_encoding`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py) (85 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines `SymbolicEncoding` to translate symbolic variable values between domain-element hashes (used in external event/sample arrays) and compact zero-based domain position indices (used internally by `SymbolicLayer`). Uses sorted hash arrays with `np.searchsorted` for vectorized lookup (mapping unknown hashes to `-1`) and reverse indexing for sample decoding.

> **Module docstring:** Translation of symbolic values between their hashes and their positions in the domain.

## Contents

- **Classes:** [`SymbolicEncoding`](#class-symbolicencoding) (6 methods)

## Classes

### Class `SymbolicEncoding`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:L21-L85`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py#L21-L85) | **Decorators:** `@dataclass` | **Class references:** 13 prod, 10 test

The translation between the two representations of a value of a symbolic variable.

The events and samples of this package hold the hash of a domain element. A symbolic
layer holds the position of the element in the domain instead, a small integer that
it looks up without hashing. The layered circuit encodes its input once per query
and decodes its samples.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Symbolic` | *(required)* | The symbolic variable. |

#### `SymbolicEncoding.elements`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:L37-L44`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py#L37-L44) (8 LOC)

```python
@functools.cached_property
def elements(self) -> tuple[Any, ...]
```

**Explanation:** Cached property returning `tuple((simple_set.element for simple_set in self.variable.domain.simple_sets))`.

**Returns:** `tuple[Any, ...]` — The domain elements of the variable, in the order that defines their positions.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:51 (SymbolicEncoding.hashes)`
- Test references: `test/krrood_test/test_eql/test_probabilistic_queries/test_answer_construction.py:178 (test_domain_elements_that_samples_cannot_tell_apart_are_refused)`

#### `SymbolicEncoding.hashes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:L47-L51`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py#L47-L51) (5 LOC)

```python
@functools.cached_property
def hashes(self) -> SampleColumn
```

**Explanation:** Cached property returning `np.array([hash(element) for element in self.elements], dtype=float)`.

**Returns:** `SampleColumn` — The hash of every domain element, at its position.

**Implementation Details:**
- Key calls: `np.array`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:506 (SymbolicLayer.selected_states)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:60 (SymbolicEncoding.indices_of_hashes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:61 (SymbolicEncoding.indices_of_hashes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:71 (SymbolicEncoding.hashes_of_indices)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:224 (SeparatedCategories.joint_log_likelihoods_of_categories)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:252 (separated_categories)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:336 (test_learned_circuit_has_normalized_parameters)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:370 (test_classification_circuit_predicts_a_distribution_over_the_target)`

#### `SymbolicEncoding.indices_of_hashes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:L53-L64`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py#L53-L64) (12 LOC)

```python
def indices_of_hashes(self, values: SampleColumn) -> StateIndices
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `SampleColumn` — Values of the variable as the events of this package hold them.

**Returns:** `StateIndices` — The position of every value in the domain, or `-1` for a value that is not the hash of a domain element.

**Implementation Details:**
- Key calls: `np.where`, `np.clip`, `np.searchsorted`, `len`, `np.argsort`, `np.asarray(values, dtype=float).reshape`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:321 (CountedParameters.symbolic_probabilities)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/latent_variable_distillation/latent_variable_distillation.py:320 (LatentVariableDistillation.autoencoder_inputs)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:713 (LearnSumProductNetwork.leaf_unit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:85 (SymbolicEncoding.index_of_hash)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1293 (test_encoding_maps_hashes_to_positions_and_back)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1301 (test_a_value_outside_of_the_domain_has_no_position)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1587 (test_symbolic_layer_likelihood)`

#### `SymbolicEncoding.hashes_of_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:L66-L71`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py#L66-L71) (6 LOC)

```python
def hashes_of_indices(self, indices: StateIndices) -> SampleColumn
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `StateIndices` — Positions of domain elements.

**Returns:** `SampleColumn` — The value of every position as the events of this package hold it.

**Implementation Details:**
- Key calls: `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:265 (LayeredProbabilisticCircuit.decoded)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1295 (test_encoding_maps_hashes_to_positions_and_back)`

#### `SymbolicEncoding.index_of_element`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:L73-L78`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py#L73-L78) (6 LOC)

```python
def index_of_element(self, element: Any) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `element`: `Any` — A domain element.

**Returns:** `int` — The position of the element in the domain, or `-1`.

**Implementation Details:**
- Key calls: `self.index_of_hash`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:278 (LayeredProbabilisticCircuit.encoded_point)`

#### `SymbolicEncoding.index_of_hash`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:L80-L85`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py#L80-L85) (6 LOC)

```python
def index_of_hash(self, hash_value: int) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `hash_value`: `int` — The hash of a domain element.

**Returns:** `int` — The position of the element in the domain, or `-1`.

**Implementation Details:**
- Key calls: `int`, `self.indices_of_hashes`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/discrete_layer.py:479 (SymbolicLayer.probabilities_by_state_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/symbolic_encoding.py:78 (SymbolicEncoding.index_of_element)`
