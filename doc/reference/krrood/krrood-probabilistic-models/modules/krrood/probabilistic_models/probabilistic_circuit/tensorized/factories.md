[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.factories`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py) (180 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Constructs `LayeredProbabilisticCircuit` instances representing uniform probability measures over composite (`uniform_measure_of_event`) or simple (`uniform_measure_of_simple_event`) events. Dispatches per-variable assignments through `uniform_layer_of_assignment` to create `SymbolicLayer`, `IntegerLayer`, or normalized `SumLayer` mixtures over `DiracDeltaLayer` or `UniformLayer` pieces, enforcing boundedness (`UnboundedEventError`) and rejecting mixed point/interval continuous assignments (`EventMixesPointsAndIntervalsError`).

> **Module docstring:** Layered circuits of the uniform measure over an event.

## Contents

- **Top-Level Functions:** [`uniform_measure_of_event`](#uniform_measure_of_event), [`uniform_measure_of_simple_event`](#uniform_measure_of_simple_event), [`uniform_layer_of_assignment`](#uniform_layer_of_assignment)

## Top-Level Functions

### `uniform_measure_of_event`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:L56-L67`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py#L56-L67) (12 LOC)

```python
def uniform_measure_of_event(event: Event) -> LayeredProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `event`: `Event` — The event to spread the measure over.

**Returns:** `LayeredProbabilisticCircuit` — The circuit that is uniform over the event.

**Implementation Details:**
- Key calls: `uniform_measure.log_truncated_in_place`, `uniform_measure_of_simple_event`, `event.bounding_box`
- Raises: `EventMixesPointsAndIntervalsError` (If a continuous variable takes points and intervals in the box bounding the event.); `UnboundedEventError` (If the event does not bound a continuous variable from below and above.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:104 (UniformPriorRegistry.get_model)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_uniform_measure.py:35 (test_the_uniform_measure_of_a_box_has_its_volume_as_inverse_density)`, `test/krrood_probabilistic_models_test/test_tensorized/test_uniform_measure.py:53 (test_the_uniform_measure_of_separate_regions_samples_inside_them)`, `test/krrood_probabilistic_models_test/test_tensorized/test_uniform_measure.py:65 (test_pieces_are_drawn_in_proportion_to_their_width)`, `test/krrood_probabilistic_models_test/test_tensorized/test_uniform_measure.py:75 (test_a_variable_without_an_upper_bound_is_rejected)`, `test/krrood_probabilistic_models_test/test_tensorized/test_uniform_measure.py:90 (test_the_uniform_measure_of_an_event_with_points_samples_inside_it)` (+5 more)

### `uniform_measure_of_simple_event`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:L70-L96`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py#L70-L96) (27 LOC)

```python
def uniform_measure_of_simple_event(simple_event: SimpleEvent) -> LayeredProbabilisticCircuit
```

**Explanation:** Constructs a `LayeredProbabilisticCircuit` representing the uniform measure over a single `SimpleEvent`. Validates via `event_compatible_for_truncation_with_singletons` that no continuous variable mixes points and intervals (`EventMixesPointsAndIntervalsError`), extracts the sorted variable set, builds one single-node layer per variable via `uniform_layer_of_assignment`, and combines them under a `ProductLayer.product_of` root.

**Parameters:**
- `simple_event`: `SimpleEvent` — The simple event to spread the measure over.

**Returns:** `LayeredProbabilisticCircuit` — The circuit that is uniform over the simple event.

**Implementation Details:**
- Key calls: `LayeredProbabilisticCircuit`, `ProductLayer.product_of`, `uniform_layer_of_assignment`, `variables.index`, `simple_event.items`, `SortedSet`, `simple_event.keys`, `event_compatible_for_truncation_with_singletons`, `simple_event.as_composite_set`, `EventMixesPointsAndIntervalsError`
- Raises: `EventMixesPointsAndIntervalsError` (If a continuous variable takes points and intervals.); `UnboundedEventError` (If the simple event does not bound a continuous variable from below and above.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:65 (uniform_measure_of_event)`

### `uniform_layer_of_assignment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:L99-L180`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py#L99-L180) (82 LOC)

```python
def uniform_layer_of_assignment(variable_index: int, variable: Variable, assignment: AbstractCompositeSet) -> Layer
```

**Explanation:** Builds a single-node uniform `Layer` for one variable assignment: returns a `SymbolicLayer` or `IntegerLayer` with equal state probabilities for discrete variables, or for continuous variables verifies finite lower/upper bounds (`UnboundedEventError`), constructs either a `DiracDeltaLayer` (all singleton pieces, zero log-weights) or a `UniformLayer` (interval pieces weighted by `log(upper - lower)`), and wraps the pieces in a normalized single-node `SumLayer`.

**Parameters:**
- `variable_index`: `int` — The index of the variable in the circuit.
- `variable`: `Variable` — The variable.
- `assignment`: `AbstractCompositeSet` — The values the variable may take.

**Returns:** `Layer` — A layer with one node that is uniform over the values.

**Implementation Details:**
- Key calls: `mixture.normalize_own`, `SumLayer.from_edges`, `InnerLayerEdges`, `np.zeros`, `np.arange`, `len`, `all`, `piece.is_singleton`, `DiracDeltaLayer.from_distributions`, `DiracDeltaDistribution` (+13 more)
- Raises: `UnboundedEventError` (If the variable is continuous and the values are not bounded from below and above.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:90 (uniform_measure_of_simple_event)`
