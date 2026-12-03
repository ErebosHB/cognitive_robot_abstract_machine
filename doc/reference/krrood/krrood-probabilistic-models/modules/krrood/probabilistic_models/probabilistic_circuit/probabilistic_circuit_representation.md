[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.probabilistic_circuit_representation`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py) (207 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ProbabilisticCircuitRepresentation[NodeType]`, the shared abstract superclass of rustworkx `ProbabilisticCircuit` and tensorized `LayeredProbabilisticCircuit`, along with generic `NodeType` and `RepresentationType` type variables and mixture inspection records `UnnormalizedMixture` and `MixtureOverVariable`. Centralizes structural validation (`validate_mixture` for smoothness, `validate_product` for decomposability) and requires concrete representations to implement `mixture_of`, `product_of`, `unnormalized_mixtures`, and `mixtures_over` so higher-level consumers like `CausalCircuit` stay representation-agnostic.

> **Module docstring:** The interface every representation of a probabilistic circuit offers.

## Contents

- **Classes:** [`UnnormalizedMixture`](#class-unnormalizedmixture) (0 methods), [`MixtureOverVariable`](#class-mixtureovervariable) (0 methods), [`ProbabilisticCircuitRepresentation`](#class-probabilisticcircuitrepresentation) (6 methods)

## Classes

### Class `UnnormalizedMixture`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L41-L54`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L41-L54) | **Bases:** `Generic[NodeType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 0 test

A mixture of a circuit whose component weights do not sum to one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mixture` | `NodeType` | *(required)* | The mixture, as the representation it was read from refers to its nodes. |
| `log_weight_sum` | `float` | *(required)* | What the logarithmic weights of its components sum to, instead of zero. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MixtureOverVariable`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L58-L76`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L58-L76) | **Bases:** `Generic[NodeType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 0 test

One mixture of a circuit, seen through one variable it models.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mixture` | `NodeType` | *(required)* | The mixture, as the representation it was read from refers to its nodes. |
| `variable` | `Variable` | *(required)* | The variable the supports are restricted to. |
| `component_supports` | `list[Event]` | *(required)* | What every component of the mixture models of the variable. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ProbabilisticCircuitRepresentation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L83-L207`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L83-L207) | **Bases:** `ProbabilisticModel`, `Generic[NodeType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 12 prod, 15 test

A way of representing a probabilistic circuit, which composes circuits of its own
kind.

A circuit can be held as a graph of units or as layers of arrays. Both answer the
same queries and both can be mixed and multiplied, so what they have in common is
declared here and a composition answers in the representation it was given.

#### `ProbabilisticCircuitRepresentation.validate_mixture`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L96-L121`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L96-L121) (26 LOC)

```python
@staticmethod
def validate_mixture(components: list[ProbabilisticCircuitRepresentation], log_weights: list[float]) -> None
```

**Explanation:** Validates smoothness preconditions shared by all circuit representations before constructing a mixture via `mixture_of`. Rejects empty `components` (`EmptyCompositionError`), mismatched lengths between `log_weights` and `components` (`NumberOfWeightsMismatchError`), and components whose variable lists do not match the first component's variables (`MixtureOverDifferentVariablesError`).

**Contract (Docstring):** Check that circuits and weights make up a smooth mixture.

**Parameters:**
- `components`: `list[ProbabilisticCircuitRepresentation]` — The components to mix.
- `log_weights`: `list[float]` — The logarithmic weight of every component.

**Returns:** `None`

**Implementation Details:**
- Key calls: `any`, `MixtureOverDifferentVariablesError`, `list`, `len`, `NumberOfWeightsMismatchError`, `EmptyCompositionError`
- Raises: `EmptyCompositionError` (If there is no component.); `MixtureOverDifferentVariablesError` (If the components are not over the same variables.); `NumberOfWeightsMismatchError` (If there is not one weight per component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1790 (ProbabilisticCircuit.mixture_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:986 (LayeredProbabilisticCircuit.mixture_of)`

#### `ProbabilisticCircuitRepresentation.validate_product`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L124-L143`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L124-L143) (20 LOC)

```python
@staticmethod
def validate_product(factors: list[ProbabilisticCircuitRepresentation]) -> None
```

**Explanation:** Check that circuits make up a decomposable product.

**Parameters:**
- `factors`: `list[ProbabilisticCircuitRepresentation]` — The factors to multiply.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ProductOverSharedVariablesError`, `list`, `SortedSet`, `EmptyCompositionError`
- Raises: `EmptyCompositionError` (If there is no factor.); `ProductOverSharedVariablesError` (If several factors are over one variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1800 (ProbabilisticCircuit.product_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:994 (LayeredProbabilisticCircuit.product_of)`

#### `ProbabilisticCircuitRepresentation.mixture_of`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L147-L161`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L147-L161) (15 LOC)

```python
@classmethod
@abstractmethod
def mixture_of(cls, components: list[Self], log_weights: Iterable[float]) -> Self
```

**Explanation:** Mix copies of circuits over the same variables, normalized.

The components stay as they are.

**Parameters:**
- `components`: `list[Self]` — The components to mix, at least one.
- `log_weights`: `Iterable[float]` — The logarithmic weight of every component.

**Returns:** `Self` — The mixture.

**Implementation Details:**
- Raises: `EmptyCompositionError` (If there is no component.); `MixtureOverDifferentVariablesError` (If the components are not over the same variables.); `NotImplementedError`; `NumberOfWeightsMismatchError` (If there is not one weight per component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 9)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.mixture_of`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.mixture_of`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:111 (ProbabilisticCircuitRepresentation.validate_mixture)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:106 (test_a_mixture_weights_every_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:114 (test_a_mixture_normalizes_weights_that_do_not_sum_to_one)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:126 (test_a_mixture_is_over_the_variables_of_its_components)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:132 (test_a_mixture_of_one_component_is_that_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:141 (test_a_mixture_leaves_its_components_as_they_are)` (+4 more)

#### `ProbabilisticCircuitRepresentation.product_of`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L165-L177`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L165-L177) (13 LOC)

```python
@classmethod
@abstractmethod
def product_of(cls, factors: list[Self]) -> Self
```

**Explanation:** Multiply copies of circuits over disjoint variables.

The factors stay as they are.

**Parameters:**
- `factors`: `list[Self]` — The factors to multiply, at least one.

**Returns:** `Self` — The product.

**Implementation Details:**
- Raises: `EmptyCompositionError` (If there is no factor.); `NotImplementedError`; `ProductOverSharedVariablesError` (If several factors are over one variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 8)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.product_of`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.product_of`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:136 (ProbabilisticCircuitRepresentation.validate_product)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:176 (test_a_product_multiplies_the_probabilities_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:184 (test_a_product_is_over_the_variables_of_all_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:192 (test_a_product_of_one_factor_is_that_factor)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:201 (test_a_product_leaves_its_factors_as_they_are)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:208 (test_a_product_of_no_factor_raises)` (+3 more)

#### `ProbabilisticCircuitRepresentation.unnormalized_mixtures`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L182-L194`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L182-L194) (13 LOC)

```python
@abstractmethod
def unnormalized_mixtures(self, tolerance: float=1e-06) -> list[UnnormalizedMixture[NodeType]]
```

**Explanation:** Find the mixtures whose component weights do not sum to one.

A mixture of no component counts as normalized.

**Parameters:**
- `tolerance`: `float` = `1e-06` — How far the logarithmic weights of a mixture may sum away from zero.

**Returns:** `list[UnnormalizedMixture[NodeType]]` — Every mixture of the circuit that is not normalized.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.unnormalized_mixtures`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.unnormalized_mixtures`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:382 (CausalCircuit._check_mixtures_normalized)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:95 (test_a_normalized_circuit_reports_no_unnormalized_mixture)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:103 (test_an_unnormalized_mixture_is_reported_with_what_its_weights_sum_to)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:110 (test_a_mixture_within_the_tolerance_is_not_reported)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:116 (test_a_circuit_of_one_leaf_has_no_mixture_to_report)`

#### `ProbabilisticCircuitRepresentation.mixtures_over`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py:L197-L207`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/probabilistic_circuit_representation.py#L197-L207) (11 LOC)

```python
@abstractmethod
def mixtures_over(self, variables: SortedSet[Variable]) -> list[MixtureOverVariable[NodeType]]
```

**Explanation:** Read what every component of every mixture models of some variables.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables to read the mixtures through.

**Returns:** `list[MixtureOverVariable[NodeType]]` — Every mixture of the circuit that mixes at least two components, once per variable it models.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overridden by: `krrood.probabilistic_models.probabilistic_circuit.rx.probabilistic_circuit.ProbabilisticCircuit.mixtures_over`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_probabilistic_circuit.LayeredProbabilisticCircuit.mixtures_over`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:453 (CausalCircuit._check_support_disjointness)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:133 (supports_per_variable)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:161 (test_a_mixture_of_one_component_is_not_reported)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:168 (test_a_variable_the_circuit_does_not_model_reports_nothing)`
