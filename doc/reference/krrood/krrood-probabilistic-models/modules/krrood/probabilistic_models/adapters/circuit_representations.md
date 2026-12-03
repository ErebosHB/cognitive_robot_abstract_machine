[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.adapters.circuit_representations`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py) (82 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides `CircuitRepresentations`, a shortest-path representation router that converts any probabilistic circuit instance into any target representation class without direct coupling between backends. It discovers converter chains via breadth-first search over registered whole-circuit `Converter` subclasses and is actively used across `experiments/circuit_learning/methods.py` to move between rustworkx and tensorized representations.

> **Module docstring:** The conversion of a circuit into any other representation of circuits, through every
representation in between.

## Contents

- **Classes:** [`CircuitRepresentations`](#class-circuitrepresentations) (2 methods)

## Classes

### Class `CircuitRepresentations`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py:L26-L82`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py#L26-L82) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 9 test

The representations of circuits and the converters of whole circuits between them.

A circuit converts into every representation that a chain of these converters
reaches, for instance a rustworkx circuit into a layered circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `converters` | `list[type[Converter]]` | `field(default_factory=lambda: [RustworkxCircuitToLayeredCircuitConverter, LayeredCircuitToRustworkxCircuitConverter])` | The converters of whole circuits from one representation into another. |

#### `CircuitRepresentations.converters_between`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py:L44-L69`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py#L44-L69) (26 LOC)

```python
def converters_between(self, circuit_type: type, representation: type) -> list[type[Converter]]
```

**Explanation:** Finds the shortest sequence of whole-circuit `Converter` subclasses that transforms `circuit_type` into a target `representation` (or any subclass thereof). It runs a breadth-first search starting from `circuit_type`, matching each registered converter via `issubclass(current, converter.input_type())` and tracking visited output types in `chains`, returning an empty list if `circuit_type` already conforms to `representation` or raising `NoConversionPathError` if unreachable.

**Parameters:**
- `circuit_type`: `type` — The representation to convert from. A subclass of a representation, such as a learned rustworkx circuit, converts like it.
- `representation`: `type` — The representation to convert into.

**Returns:** `list[type[Converter]]` — The shortest chain of converters from one representation into the other, empty if the circuit already has the representation.

**Implementation Details:**
- Key calls: `NoConversionPathError`, `unvisited.popleft`, `issubclass`, `converter.input_type`, `converter.output_type`, `unvisited.append`, `deque`
- Raises: `NoConversionPathError` (If no chain of converters connects them.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py:80 (CircuitRepresentations.convert)`
- Test references: `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:84 (test_rustworkx_reaches_layered_in_one_step)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:90 (test_layered_reaches_rustworkx_in_one_step)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:96 (test_subclass_of_a_representation_converts_like_it)`

#### `CircuitRepresentations.convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py:L71-L82`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/circuit_representations.py#L71-L82) (12 LOC)

```python
def convert(self, circuit: Any, representation: type[Representation]) -> Representation
```

**Explanation:** Converts any probabilistic `circuit` instance into the requested `representation` type by looking up the shortest converter chain via `converters_between(type(circuit), representation)` and sequentially applying `converter.convert(circuit)`. If `circuit` already matches `representation`, the loop is empty and the original instance is returned unchanged; this method is actively used across `experiments/circuit_learning/methods.py` to bridge rustworkx and tensorized circuits.

**Parameters:**
- `circuit`: `Any` — A circuit in any representation.
- `representation`: `type[Representation]` — The representation to convert the circuit into.

**Returns:** `Representation` — The circuit in that representation, the circuit itself if it already has it.

**Implementation Details:**
- Key calls: `self.converters_between`, `type`, `converter.convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 8)
- Cross-package callers: `experiments/src/experiments/circuit_learning/methods.py:555 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:572 (RandomTensorizedSumProductNetworkByExpectationMaximization.learn)`, `experiments/src/experiments/circuit_learning/methods.py:648 (JointProbabilityTreeBaseline.learn)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/learn_sum_product_network/learn_sum_product_network.py:617 (LearnSumProductNetwork.build_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:105 (test_unreachable_representation_is_refused)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:117 (test_rustworkx_circuit_converts_into_the_same_layered_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:143 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:157 (test_circuit_in_the_requested_representation_is_returned_as_it_is)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:341 (test_learned_circuit_has_normalized_parameters)` (+3 more)
