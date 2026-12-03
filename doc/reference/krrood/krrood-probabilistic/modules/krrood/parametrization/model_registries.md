[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.model_registries`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py) (230 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 6 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `ModelRegistry` abstraction and five concrete implementations (`FullyFactorizedRegistry`, `UniformPriorRegistry`, `DictRegistry`, `RelationalCircuitRegistry`, and `CausalCircuitRegistry`) that resolve `ModelQueryParameters` into a `ProbabilisticModel` or verified `CausalCircuit`. Acts as the pluggable model-lookup strategy for `ProbabilisticBackend` and `ProbabilisticQuery._resolve_` across `coraplex`, `experiments`, and `trials`.

> **Module docstring:** Registries that provide the probabilistic model of each parametrized class.

## Contents

- **Classes:** [`ModelRegistry`](#class-modelregistry) (1 methods), [`FullyFactorizedRegistry`](#class-fullyfactorizedregistry) (1 methods), [`UniformPriorRegistry`](#class-uniformpriorregistry) (1 methods), [`DictRegistry`](#class-dictregistry) (1 methods), [`RelationalCircuitRegistry`](#class-relationalcircuitregistry) (3 methods), [`CausalCircuitRegistry`](#class-causalcircuitregistry) (1 methods)

## Classes

### Class `ModelRegistry`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L47-L58`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L47-L58) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 21 prod, 0 test

A registry that selects probabilistic models for given underspecified parameters of
match-queries (or other probabilistic queries).

#### `ModelRegistry.get_model`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L54-L58`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L54-L58) (5 LOC)

```python
@abstractmethod
def get_model(self, *, parameters: ModelQueryParameters) -> ProbabilisticModel
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `parameters`: `ModelQueryParameters` — The parameters to get a model for.

**Returns:** `ProbabilisticModel` — A probabilistic model that can be used to generate answers for the given expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Overridden by: `krrood.parametrization.model_registries.FullyFactorizedRegistry.get_model`, `krrood.parametrization.model_registries.UniformPriorRegistry.get_model`, `krrood.parametrization.model_registries.DictRegistry.get_model`, `krrood.parametrization.model_registries.RelationalCircuitRegistry.get_model`, `krrood.parametrization.model_registries.CausalCircuitRegistry.get_model`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:183 (ProbabilisticBackend._resolve_average)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:271 (ProbabilisticBackend._resolve_model_to_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:564 (ProbabilisticBackend.interventional_range)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:820 (ProbabilisticBackend.rank_causes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:148 (Probability._resolve_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:207 (Distribution._resolve_)`

### Class `FullyFactorizedRegistry`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L62-L68`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L62-L68) | **Bases:** `ModelRegistry` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 9 test

A registry that always returns a fully factorized model.

#### `FullyFactorizedRegistry.get_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L67-L68`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L67-L68) (2 LOC)

```python
def get_model(self, *, parameters: ModelQueryParameters) -> ProbabilisticModel
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `ModelQueryParameters` — The parameters to get a model for.

**Returns:** `ProbabilisticModel` — A probabilistic model that can be used to generate answers for the given expression.

**Implementation Details:**
- Key calls: `fully_factorized`, `parameters.variables.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.model_registries.ModelRegistry.get_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.parametrization.model_registries.ModelRegistry.get_model`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:194 (test_model_sample_from_bindings_inverts_bindings_from_model_samples)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:211 (test_model_sample_from_bindings_rejects_an_unbound_model_variable)`, `test/krrood_test/test_underspecified_knowledge/test_underspecified_parameters.py:264 (test_model_sample_from_bindings_derives_the_features_of_a_bound_domain_object)`

### Class `UniformPriorRegistry`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L72-L106`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L72-L106) | **Bases:** `ModelRegistry` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 11 test

A registry that knows nothing but what a statement allows: every parameter is drawn
uniformly from where the statement's `where` conditions permit it.

The model is the uniform measure of the values the conditions allow, also when they
form several separate regions.

#### `UniformPriorRegistry.get_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L81-L106`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L81-L106) (26 LOC)

```python
def get_model(self, *, parameters: ModelQueryParameters) -> LayeredProbabilisticCircuit
```

**Explanation:** Builds a `LayeredProbabilisticCircuit` representing the uniform measure over the region permitted by a `Match` statement's `where` conditions. Verifies that `parameters` is an `UnderspecifiedParameters` with non-`None` `truncation_assignments_from_where_conditions` and that every query variable appears in that event, raising `UnboundedParameterError` otherwise; then delegates to `uniform_measure_of_event(allowed)` and translates any `UnboundedEventError` into `UnboundedParameterError`.

**Parameters:**
- `parameters`: `ModelQueryParameters` — The parameters of the statement. Only a `Match` brings `where` conditions; the bare selection of `average(...)` and the condition of `probability_of(...)` bring none.

**Returns:** `LayeredProbabilisticCircuit` — A probabilistic model that can be used to generate answers for the given expression.

**Implementation Details:**
- Key calls: `uniform_measure_of_event`, `UnboundedParameterError`, `parameters.variables.items`, `', '.join`, `isinstance`
- Raises: `UnboundedParameterError` (If the conditions leave a parameter without a lower or an upper bound, which they always do when there are none.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.model_registries.ModelRegistry.get_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.model_registries.ModelRegistry.get_model`

### Class `DictRegistry`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L110-L121`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L110-L121) | **Bases:** `ModelRegistry` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 30 test

A registry that uses a dictionary to keep all models.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `models` | `dict[type, ProbabilisticModel]` | *(required)* | A dictionary that maps classes to probabilistic models. |

#### `DictRegistry.get_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L120-L121`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L120-L121) (2 LOC)

```python
def get_model(self, *, parameters: ModelQueryParameters) -> ProbabilisticModel
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `ModelQueryParameters` — The parameters to get a model for.

**Returns:** `ProbabilisticModel` — A probabilistic model that can be used to generate answers for the given expression.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.model_registries.ModelRegistry.get_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.model_registries.ModelRegistry.get_model`

### Class `RelationalCircuitRegistry`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L125-L210`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L125-L210) | **Bases:** `ModelRegistry` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 22 test

A registry that grounds a relational circuit for the queried statement, with
`grounding_mode`, in the circuit type it was fitted in.

A query marking a cause gets
a verified `krrood.probabilistic_models.probabilistic_circuit.causal.causal_circuit.CausalCircuit`.
It resolves only `krrood.parametrization.parameterizer.UnderspecifiedParameters`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relational_probabilistic_circuit` | `RelationalProbabilisticCircuit` | *(required)* | The trained relational probabilistic circuit to ground. |
| `grounding_mode` | `GroundingMode` | `GroundingMode.SAMPLED` | How undetermined aggregation latents are represented during grounding.  See `krrood.probabilistic_models.probabilistic_circuit.relational.relational_probabilistic_circuit.GroundingMode`. |

#### `RelationalCircuitRegistry.get_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L148-L154`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L148-L154) (7 LOC)

```python
def get_model(self, *, parameters: ModelQueryParameters) -> ProbabilisticModel
```

**Explanation:** Resolves a grounded probabilistic model from `self.relational_probabilistic_circuit` for a `Match` query, raising `RelationalCircuitRegistryRequiresMatch` if `parameters` is not an `UnderspecifiedParameters`. First calls `_ground_and_rename` to ground the circuit under `self.grounding_mode` and align variable names to the query's qualified naming convention; if the query declares no `search_cause_variables`, returns the grounded circuit directly, otherwise wraps and trims it into a verified `CausalCircuit` via `_as_causal_circuit`. Used cross-package in `experiments/causal_reasoning/mutagenesis` (`BranchingAtomCountCausalQuery.run` and `MutagenesisDoQuery._grounded_against`).

**Parameters:**
- `parameters`: `ModelQueryParameters` — The parameters to get a model for.

**Returns:** `ProbabilisticModel` — A probabilistic model that can be used to generate answers for the given expression.

**Implementation Details:**
- Key calls: `self._as_causal_circuit`, `self._ground_and_rename`, `isinstance`, `RelationalCircuitRegistryRequiresMatch`
- Raises: `RelationalCircuitRegistryRequiresMatch`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `krrood.parametrization.model_registries.ModelRegistry.get_model`
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:213 (BranchingAtomCountCausalQuery.run)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:548 (MutagenesisDoQuery._grounded_against)`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:112 (causal_circuit_over)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:441 (test_derived_count_survives_the_relational_trim)`, `test/krrood_test/test_eql/test_causal/test_relational_circuit_registry_causal.py:64 (test_registry_returns_a_causal_circuit_for_a_cause_query)`, `test/krrood_test/test_eql/test_causal/test_relational_circuit_registry_causal.py:78 (test_registered_causal_circuit_has_the_queried_cause_and_effect_variables)`, `test/krrood_test/test_eql/test_causal/test_relational_circuit_registry_causal.py:93 (test_registered_causal_circuit_supports_backdoor_adjustment)` (+4 more)

#### `RelationalCircuitRegistry._ground_and_rename`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L156-L178`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L156-L178) (23 LOC)

```python
def _ground_and_rename(self, *, parameters: UnderspecifiedParameters) -> GroundableCircuit
```

**Explanation:** Ground the relational circuit for `parameters.statement` and align its
variable names to the `UnderspecifiedParameters` convention.

**Parameters:**
- `parameters`: `UnderspecifiedParameters` — The parameters extracted from the queried statement.

**Returns:** `GroundableCircuit` — The grounded, renamed circuit.

**Implementation Details:**
- Key calls: `grounded.update_variables`, `get_class_and_attribute_name`, `self.relational_probabilistic_circuit.ground`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:151 (RelationalCircuitRegistry.get_model)`

#### `RelationalCircuitRegistry._as_causal_circuit`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L181-L210`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L181-L210) (30 LOC)

```python
@staticmethod
def _as_causal_circuit(*, grounded: RepresentationType, parameters: UnderspecifiedParameters) -> CausalCircuit[RepresentationType]
```

**Explanation:** Wraps an already-grounded and renamed circuit into a verified, support-deterministic `CausalCircuit` by calling `RelationalCausalCircuit().from_grounded_circuit` with `parameters.search_cause_variables`, `parameters.effect_variables_from_causes_effect`, and `adjustment_variables=parameters.adjustment_variables`. Passes `trim_to_registered_variables=True` so unrelated scalar and exchangeable variables are pruned before `verify_support_determinism`, keeping causal verification tractable while retaining all declared or structure-derived adjustment variables for downstream `backdoor_adjustment` calls.

**Contract (Docstring):** Wrap an already-grounded, already-renamed circuit as a verified
`CausalCircuit` registering the query's declared cause, effect and confounder
variables, trimmed down to just those.

Trimming matters for cost, not correctness (see
`RelationalCausalCircuit.from_grounded_circuit`): a class circuit fitted
over many unrelated scalar and exchangeable variables otherwise makes
`verify_support_determinism` compute over all of them, not just the ones
this query actually declared. The variables adjusted for, marked `confounder`
or chosen by a learned causal structure, are trimmed in alongside the cause and
effect, not just registered later, so a caller's own
`backdoor_adjustment(..., adjustment_variables=...)` call still finds them
on the returned circuit.

**Parameters:**
- `grounded`: `RepresentationType` — The grounded, renamed circuit to wrap.
- `parameters`: `UnderspecifiedParameters` — The parameters extracted from the queried statement, carrying the declared cause, effect and confounder variables.

**Returns:** `CausalCircuit[RepresentationType]` — A verified, support-deterministic `CausalCircuit`.

**Implementation Details:**
- Key calls: `RelationalCausalCircuit().from_grounded_circuit`, `RelationalCausalCircuit`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:154 (RelationalCircuitRegistry.get_model)`

### Class `CausalCircuitRegistry`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L214-L230`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L214-L230) | **Bases:** `ModelRegistry` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 24 test

A registry that maps target classes directly to pre-built causal circuits, so a
`cause`/`causes_effect()` query can be routed through that circuit's
`backdoor_adjustment` method.

See
`krrood.probabilistic_models.probabilistic_circuit.causal.causal_circuit.CausalCircuit`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuits` | `dict[type, CausalCircuit]` | *(required)* | A dictionary that maps classes to pre-built causal circuits. |

#### `CausalCircuitRegistry.get_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py:L229-L230`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/model_registries.py#L229-L230) (2 LOC)

```python
def get_model(self, *, parameters: ModelQueryParameters) -> ProbabilisticModel
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `ModelQueryParameters` — The parameters to get a model for.

**Returns:** `ProbabilisticModel` — A probabilistic model that can be used to generate answers for the given expression.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.model_registries.ModelRegistry.get_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.parametrization.model_registries.ModelRegistry.get_model`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_circuit_registry.py:65 (test_registry_resolves_the_circuit_registered_for_the_queried_class)`, `test/krrood_test/test_eql/test_causal/test_causal_circuit_registry.py:78 (test_registry_distinguishes_between_multiple_registered_classes)`
