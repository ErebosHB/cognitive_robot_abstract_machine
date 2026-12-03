[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.probabilistic_backend`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py) (897 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 1 classes, 0 top-level functions, 21 total functions/methods (18 active, 3 test-only, 0 unreferenced)

## Overview

Implements `ProbabilisticBackend` (subclass of EQL's `GenerativeBackend`), which answers `Match` queries by sampling and ranking bindings by log-likelihood, resolves `ProbabilisticQuery` (`distribution_of`, `probability_of`) and bare `average(...)` in closed form, computes sample log-likelihoods, and executes Pearl backdoor-adjusted causal search (`_resolve_primary_intervention`, `rank_causes`, `interventional_range`, `choose_adjustment_sets`) using registered `LearnedCausalStructure` graphs and `CausalCircuit` models.

> **Module docstring:** The backend that answers entity queries from a tractable probabilistic model.

## Contents

- **Classes:** [`ProbabilisticBackend`](#class-probabilisticbackend) (21 methods)

## Classes

### Class `ProbabilisticBackend`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L82-L897`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L82-L897) | **Bases:** `GenerativeBackend` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 50 test

A backend that samples instances from a tractable probabilistic model.

A sample contradicting the match where the model does not cover it, such as in a
property, is rejected, so fewer than `number_of_samples` may be generated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model_registry` | `ModelRegistry` | `field(default_factory=FullyFactorizedRegistry)` | A model registry that can be used to resolve match statements to probabilistic models. |
| `number_of_samples` | `int` | `field(kw_only=True, default=50)` | The number of samples to generate.  This is only used if the query does not specify a limit. |
| `causal_structures` | `dict[type, LearnedCausalStructure]` | `field(kw_only=True, default_factory=dict)` | The causal structure learned for each class.  It chooses the variables each cause of a query about the class adjusts for, or checks those marked `confounder`, which a class without one uses unchecked. |
| `declared_adjustment_policy` | `DeclaredAdjustmentPolicy` | `field(kw_only=True, default_factory=InvalidDeclaredAdjustmentRefusal)` | What a causal query about a class in `causal_structures` does with the variables marked `confounder` when the learned structure finds them invalid. |

#### `ProbabilisticBackend.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L121-L135`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L121-L135) (15 LOC)

```python
def evaluate(self, *, expression: Evaluable) -> Iterable[T]
```

**Explanation:** Top-level query execution entry point of `ProbabilisticBackend`, overriding `GenerativeBackend.evaluate`. Dispatches `ProbabilisticQuery` instances (`Distribution`, `Probability`) directly to `expression._resolve_(model_registry=self.model_registry)`, detects bare closed-form `average(...)` selections via `_bare_average_selection` and resolves them analytically with `_resolve_average`, and delegates all other EQL queries (including `Match`) to `super().evaluate`, which invokes `_evaluate`. Called cross-package in `experiments/confidence_aware_eql/data_generation.py`.

**Contract (Docstring):** Unlike
`krrood.entity_query_language.backends.GenerativeBackend.evaluate`, also
answers a probabilistic query and a bare `average(...)` selection, each with
its single resolved value.

**Parameters:**
- `expression`: `Evaluable` — The expression to generate answers for.

**Returns:** `Iterable[T]` — An iterable of answers.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Delegates partially to `super()`.
- Key calls: `super().evaluate`, `super`, `self._resolve_average`, `self._bare_average_selection`, `isinstance`, `expression._resolve_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 3, tests: 47)
- Overrides: `krrood.entity_query_language.backends.GenerativeBackend.evaluate`, `krrood.entity_query_language.backends.QueryBackend.evaluate`
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/data_generation.py:68 (MassDistribution.generate_objects)`
- Test references: `test/krrood_test/test_eql/test_backends.py:146 (test_selective_query_multiple_backends)`, `test/krrood_test/test_eql/test_backends.py:149 (test_selective_query_multiple_backends)`, `test/krrood_test/test_eql/test_backends.py:169 (test_the_collections_of_objects_the_database_backend_returns_stay_readable)`, `test/krrood_test/test_eql/test_backends.py:248 (test_enum_value_as_literal)`, `test/krrood_test/test_eql/test_backends.py:261 (test_probabilistic_query_backend)` (+42 more)

#### `ProbabilisticBackend._bare_average_selection`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L138-L170`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L138-L170) (33 LOC)

```python
@staticmethod
def _bare_average_selection(*, expression: Evaluable) -> Average | None
```

**Explanation:** Detects whether `expression` is a bare `Entity` query wrapping an `Average` aggregator over a plain attribute chain (`aggregator._leaf_attribute_ is not None`) with no `distinct`, `where`, `grouped_by`, `having`, or `ordered_by` clauses. Returns the `Average` node when eligible so `evaluate` can compute its exact analytical expectation via `ProbabilisticModel.expectation` instead of Monte-Carlo sampling; returns `None` otherwise.

**Parameters:**
- `expression`: `Evaluable` — The expression being evaluated.

**Returns:** `Average | None` — The `krrood.entity_query_language.operators.aggregators.Average` `expression` selects, if it is an otherwise-untouched `krrood.entity_query_language.query.query.Entity` selecting one (i.e. what `average(x.A).evaluate(...)` builds -- see `krrood.entity_query_language.operators.aggregators.Aggregator.evaluate`) over an attribute chain, so it can be answered in closed form. `None` otherwise, e.g. when the average is grouped, filtered, or over something other than an attribute.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:131 (ProbabilisticBackend.evaluate)`

#### `ProbabilisticBackend._resolve_average`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L172-L185`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L172-L185) (14 LOC)

```python
def _resolve_average(self, *, average: Average) -> float
```

**Explanation:** Resolve a bare `average(...)` selection to the exact expectation of its
attribute, via `ProbabilisticModel.expectation`, instead of sampling and
averaging rows.

**Parameters:**
- `average`: `Average` — The average aggregator to resolve.

**Returns:** `float` — The expectation of the averaged attribute.

**Implementation Details:**
- Key calls: `model.expectation`, `parameters.variables.values`, `self.model_registry.get_model`, `SelectedAttributesParameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:133 (ProbabilisticBackend.evaluate)`

#### `ProbabilisticBackend._evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L187-L195`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L187-L195) (9 LOC)

```python
def _evaluate(self, *, expression: Match[T]) -> Iterable[T]
```

**Explanation:** Implements `GenerativeBackend._evaluate` for `Match[T]` queries by streaming bindings from `sample_bindings(expression=expression)`, constructing candidate domain objects via `expression._construct_instance_from_bindings_`, and filtering them natively with `expression._select_satisfying_(instances=instances)._evaluate_natively_()`. This final rejection pass enforces Python-level predicates or properties that the probabilistic model cannot directly constrain.

**Parameters:**
- `expression`: `Match[T]`

**Returns:** `Iterable[T]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `expression._select_satisfying_(instances=instances)._evaluate_natively_`, `expression._select_satisfying_`, `expression._construct_instance_from_bindings_`, `self.sample_bindings`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.backends.GenerativeBackend._evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.backends.GenerativeBackend._evaluate`

#### `ProbabilisticBackend.sample_bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L197-L229`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L197-L229) (33 LOC)

```python
def sample_bindings(self, *, expression: Match[T]) -> Iterator[ProbabilisticOperationResult]
```

**Explanation:** Samples variable assignments for a `Match[T]` query from its resolved probabilistic model and yields `ProbabilisticOperationResult` objects ordered from highest to lowest log-likelihood. Extracts `UnderspecifiedParameters`, resolves the conditioned/truncated/interventional model via `_resolve_model_to_sample`, draws `expression._get_expression_()._limit_ or self.number_of_samples` samples, evaluates `model.log_likelihood`, sorts descending by `argsort()[::-1]`, and decodes rows via `parameters.bindings_from_model_samples`.

**Contract (Docstring):** Sample values for the variables of a match's pattern from the model the match
resolves to.

**Parameters:**
- `expression`: `Match[T]` — The match whose pattern variables to sample.

**Returns:** `Iterator[ProbabilisticOperationResult]` — The bindings of the pattern variables, one row per sample, each with its log-likelihood under the model, most likely first.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `zip`, `parameters.bindings_from_model_samples`, `ProbabilisticOperationResult`, `OperationResult`, `float`, `log_likelihoods.argsort`, `model.log_likelihood`, `model.sample`, `expression._get_expression_`, `self._resolve_model_to_sample` (+1 more)
- Raises: `NoSolutionFound` (If the match's conditions leave the model no solution.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:191 (ProbabilisticBackend._evaluate)`
- Test references: `test/krrood_test/test_eql/test_backends.py:624 (test_probabilistic_backend_samples_bindings_with_their_log_likelihood)`, `test/krrood_test/test_eql/test_backends.py:663 (test_a_sampled_row_is_a_role_of_the_operation_result_of_its_bindings)`

#### `ProbabilisticBackend.compute_log_likelihood`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L231-L258`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L231-L258) (28 LOC)

```python
def compute_log_likelihood(self, *, expression: Match[T], bindings: Bindings) -> ProbabilisticOperationResult
```

**Explanation:** Evaluates the log-likelihood of concrete EQL `bindings` for a `Match[T]` query under the exact same resolved model that `sample_bindings` draws from. Builds `UnderspecifiedParameters`, resolves the model via `_resolve_model_to_sample`, encodes `bindings` into a 1-row sample matrix with `parameters.model_sample_from_bindings`, calls `model.log_likelihood`, and wraps the scalar result in a `ProbabilisticOperationResult`. Currently exercised in tests (`TEST_ONLY`).

**Contract (Docstring):** Compute the log-likelihood of values for the variables of a match's pattern
under the model `sample_bindings` samples them from.

**Parameters:**
- `expression`: `Match[T]` — The match whose pattern variables the bindings bind.
- `bindings`: `Bindings` — The values of the pattern's variables, keyed by the identifier of the variable assigned to each attribute.

**Returns:** `ProbabilisticOperationResult` — The bindings with their log-likelihood.

**Implementation Details:**
- Key calls: `ProbabilisticOperationResult`, `OperationResult`, `float`, `model.log_likelihood`, `parameters.model_sample_from_bindings`, `self._resolve_model_to_sample`, `UnderspecifiedParameters`
- Raises: `NoSolutionFound` (If the match's conditions leave the model no solution.); `ValueOutsideVariableDomain` (If a value the bindings give is outside the domain of a variable of the model.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_backends.py:642 (test_probabilistic_backend_computes_the_log_likelihood_of_given_bindings)`, `test/krrood_test/test_eql/test_backends.py:653 (test_bindings_the_model_cannot_produce_have_no_likelihood)`

#### `ProbabilisticBackend._resolve_model_to_sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L260-L297`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L260-L297) (38 LOC)

```python
def _resolve_model_to_sample(self, *, parameters: UnderspecifiedParameters, expression: Match[T]) -> ProbabilisticModel
```

**Explanation:** Central model resolution pipeline for `sample_bindings` and `compute_log_likelihood`. Invokes `choose_adjustment_sets` to populate learned backdoor adjustment sets if a causal structure is registered, fetches the class model from `self.model_registry.get_model`, and branches on `parameters.search_cause_variables`: causal queries verify `isinstance(model, CausalCircuit)` (raising `DoRequiresCausalCircuitModel`), run `_resolve_primary_intervention`, and apply `apply_krrood_variable_truncation`; non-causal queries call `parameters.resolve_conditioned_and_truncated_model`. Raises `NoSolutionFound` if the resulting model is `None`.

**Parameters:**
- `parameters`: `UnderspecifiedParameters` — The parameters extracted from *expression*.
- `expression`: `Match[T]` — The match being evaluated.

**Returns:** `ProbabilisticModel` — The model of the match's class, conditioned and truncated on the match, and narrowed to the region of its primary cause if it searches one.

**Implementation Details:**
- Key calls: `NoSolutionFound`, `expression._get_expression_`, `self._resolve_cause_and_effect_variables`, `isinstance`, `DoRequiresCausalCircuitModel`, `self._resolve_primary_intervention`, `parameters.apply_krrood_variable_truncation`, `parameters.resolve_conditioned_and_truncated_model`, `self.model_registry.get_model`, `self.choose_adjustment_sets`
- Raises: `DoRequiresCausalCircuitModel`; `NoSolutionFound` (If the match's conditions leave the model no solution.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:210 (ProbabilisticBackend.sample_bindings)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:247 (ProbabilisticBackend.compute_log_likelihood)`

#### `ProbabilisticBackend._resolve_cause_and_effect_variables`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L300-L333`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L300-L333) (34 LOC)

```python
@staticmethod
def _resolve_cause_and_effect_variables(*, parameters: UnderspecifiedParameters, expression: Match[T]) -> CauseEffectVariables
```

**Explanation:** Validates and packages the cause candidates, single effect variable, and per-cause adjustment sets for a causal query into a `CauseEffectVariables` dataclass. Raises `NoCausesEffectConditionForCause` when `effect_variables_from_causes_effect` is empty and `MultipleEffectVariablesNotSupported` when more than one effect variable is declared, then maps each candidate in `search_cause_variables` to `parameters.adjustment_variables_of(cause_variable=...)`.

**Contract (Docstring):** Resolve the cause candidates and the single effect variable a `cause` search
optimizes for.

**Parameters:**
- `parameters`: `UnderspecifiedParameters` — The parameters extracted from *expression*.
- `expression`: `Match[T]` — The match being evaluated.

**Returns:** `CauseEffectVariables` — The resolved cause candidates and effect variable.

**Implementation Details:**
- Key calls: `CauseEffectVariables`, `parameters.adjustment_variables_of`, `len`, `MultipleEffectVariablesNotSupported`, `NoCausesEffectConditionForCause`, `expression._get_expression_`
- Raises: `MultipleEffectVariablesNotSupported` (If more than one effect variable was found.); `NoCausesEffectConditionForCause` (If no `causes_effect(...)` condition declared an effect.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:274 (ProbabilisticBackend._resolve_model_to_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:362 (ProbabilisticBackend.choose_adjustment_sets)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:399 (ProbabilisticBackend.possible_causes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:537 (ProbabilisticBackend.interventional_range)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:823 (ProbabilisticBackend.rank_causes)`

#### `ProbabilisticBackend.choose_adjustment_sets`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L335-L386`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L335-L386) (52 LOC)

```python
def choose_adjustment_sets(self, *, parameters: UnderspecifiedParameters, expression: Match[T]) -> None
```

**Explanation:** Queries the `LearnedCausalStructure` registered in `self.causal_structures` for `parameters.queried_class` to compute and store the backdoor adjustment variable list in `parameters.derived_adjustment_variables` for every cause candidate. Returns immediately when no structure is registered or no cause variables exist; otherwise calls `adjustment_candidates` per cause, raises `EffectNotIdentified` if `candidates.identification.is_identified` is false (directing callers to `interventional_range` for partial identification), and records the first valid adjustment set.

**Contract (Docstring):** Let the causal structure learned for the queried class choose the variables each
cause candidate adjusts for, or settle those marked `confounder`.

Does nothing for a class without a structure or a query without a cause.

**Parameters:**
- `parameters`: `UnderspecifiedParameters` — The parameters extracted from *expression*, which record the chosen variables.
- `expression`: `Match[T]` — The match being evaluated.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.adjustment_candidates`, `self._selector_for`, `EffectNotIdentified`, `self._resolve_cause_and_effect_variables`, `self.causal_structures.get`
- Raises: `EffectNotIdentified` (If the learned graph identifies the effect by no set of the variables the query names; `interventional_range` answers an effect it identifies up to a few candidate sets.); `InvalidAdjustmentSet` (If the variables marked `confounder` fail the adjustment criterion in the learned graph and `declared_adjustment_policy` refuses them.); `QuerySpansSeveralParts` (If a cause, the effect and the variables marked `confounder` reach two parts, for a structure learned one graph per collection.); `VariableNotInCausalGraph` (If the cause or the effect has no node in the learned graph.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:270 (ProbabilisticBackend._resolve_model_to_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:819 (ProbabilisticBackend.rank_causes)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:285 (adjustment_names)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:253 (test_backend_without_a_structure_for_the_class_chooses_nothing)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:270 (test_each_cause_candidate_gets_its_own_adjustment_set)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:299 (test_declared_invalid_confounder_is_refused)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:317 (repaired_adjustment_names)` (+2 more)

#### `ProbabilisticBackend.possible_causes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L388-L415`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L388-L415) (28 LOC)

```python
def possible_causes(self, *, parameters: UnderspecifiedParameters, expression: Match[T]) -> list[krrood.random_events.variable.Variable]
```

**Explanation:** Discovers candidate cause variables automatically from the learned causal graph when `rank_causes` is called on a query that specifies `causes_effect(...)` without explicit `cause` markers. Locates the effect variable's node and scope graph via `selector_covering`, computes `graph.possible_ancestors(node=effect.node)`, and returns all query variables whose graph reference is a possible ancestor within the class level (`part_index is None`) or the same collection part as the effect.

**Parameters:**
- `parameters`: `UnderspecifiedParameters` — The parameters of a query about a class with a learned structure, with a `causes_effect(...)` condition and no `cause`.
- `expression`: `Match[T]` — The query.

**Returns:** `list[krrood.random_events.variable.Variable]` — The variables the query names whose node is a possible ancestor of the effect's in the structure learned for the queried class, in the graph of the effect's scope, as the cause candidates to rank.

**Implementation Details:**
- Key calls: `parameters.variables.items`, `graph.reference_of`, `graph.possible_ancestors`, `self._reference_in`, `self.causal_structures[parameters.queried_class].selector_covering`, `self._resolve_cause_and_effect_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:815 (ProbabilisticBackend.rank_causes)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:383 (test_every_possible_ancestor_of_the_effect_is_a_possible_cause)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:444 (test_a_cause_linked_to_the_effect_only_by_a_hidden_confounder_is_no_possible_cause)`

#### `ProbabilisticBackend._selector_for`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L418-L441`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L418-L441) (24 LOC)

```python
@staticmethod
def _selector_for(*, structure: LearnedCausalStructure, parameters: UnderspecifiedParameters, cause_variable: krrood.random_events.variable.Variable, effect_variable: krrood.random_events.variable.Variable) -> AdjustmentSelector
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `structure`: `LearnedCausalStructure` — The structure learned for the queried class.
- `parameters`: `UnderspecifiedParameters` — The query's parameters.
- `cause_variable`: `krrood.random_events.variable.Variable` — One cause.
- `effect_variable`: `krrood.random_events.variable.Variable` — The effect.

**Returns:** `AdjustmentSelector` — The structure's selector of the scope the cause, the effect and the variables marked `confounder` fall in.

**Implementation Details:**
- Key calls: `structure.selector_covering`
- Raises: `QuerySpansSeveralParts` (If they reach two collections, or two parts of one, of a structure learned one graph per collection.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:369 (ProbabilisticBackend.choose_adjustment_sets)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:545 (ProbabilisticBackend.interventional_range)`

#### `ProbabilisticBackend.adjustment_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L443-L511`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L443-L511) (69 LOC)

```python
def adjustment_candidates(self, *, parameters: UnderspecifiedParameters, structure: LearnedCausalStructure, selector: AdjustmentSelector, cause_variable: krrood.random_events.variable.Variable, effect_variable: krrood.random_events.variable.Variable) -> AdjustmentCandidates
```

**Explanation:** Computes all valid or partially-identified backdoor adjustment sets for a `(cause_variable, effect_variable)` pair using a learned causal graph `selector`. Collects eligible adjustment nodes via `_eligible_references` (query variables in the same scope plus all `AGGREGATION_STATISTIC` nodes), delegates to `declared_adjustment_policy.identify` when explicit `confounder` markers are present or `selector.identify` otherwise, registers any newly selected aggregation variables into `parameters.variables`, and returns an `AdjustmentCandidates` bundle.

**Contract (Docstring):** Ask the learned structure what intervening on one cause adjusts for, among the
variables the query names and the aggregation statistics a relational grounding
keeps. Variables marked `confounder` are settled by
`declared_adjustment_policy`; a chosen statistic the query lacks is added.

**Parameters:**
- `parameters`: `UnderspecifiedParameters` — The query's parameters.
- `structure`: `LearnedCausalStructure` — The structure learned for the queried class.
- `selector`: `AdjustmentSelector` — The structure's selector, built from its causal relations as they are now.
- `cause_variable`: `krrood.random_events.variable.Variable` — The cause.
- `effect_variable`: `krrood.random_events.variable.Variable` — The effect.

**Returns:** `AdjustmentCandidates` — What the structure says, with the variables of every candidate set.

**Implementation Details:**
- Key calls: `AdjustmentCandidates`, `CandidateAdjustment`, `parameters.variables.setdefault`, `sorted`, `self.declared_adjustment_policy.identify`, `set`, `selector.identify`, `AdjustmentSet`, `frozenset`, `self._reference_in` (+1 more)
- Raises: `VariableNotInCausalGraph` (If the cause, the effect or a variable marked `confounder` has no node in the learned graph.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:366 (ProbabilisticBackend.choose_adjustment_sets)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:542 (ProbabilisticBackend.interventional_range)`

#### `ProbabilisticBackend.interventional_range`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L513-L576`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L513-L576) (64 LOC)

```python
def interventional_range(self, *, expression: Match[T]) -> list[InterventionalRange]
```

**Explanation:** Computes Maathuis–Kalisch–Bühlmann (IDA) partial-identification probability bounds for every cause variable when a learned causal structure identifies an effect only up to multiple candidate adjustment sets (e.g., a Markov equivalence class / PAG). Validates the presence of a `LearnedCausalStructure` (raising `NoLearnedCausalStructure`), collects `adjustment_candidates` for every cause (raising `EffectNotIdentified` if none exist), resolves the `CausalCircuit` (raising `DoRequiresCausalCircuitModel` otherwise), and returns one `InterventionalRange` per cause via `_range_of`. Currently exercised in tests (`TEST_ONLY`).

**Contract (Docstring):** Answer a causal query whose effect the learned causal structure identifies only
up to a few candidate adjustment sets: for every cause, the lowest and highest
probability of the effect per region of the cause across the candidates
(Maathuis, Kalisch and Bühlmann, 2009), a single value for an identified effect.

**Parameters:**
- `expression`: `Match[T]` — A match with `cause` fields and a `causes_effect(...)` condition.

**Returns:** `list[InterventionalRange]` — The range of every cause.

**Implementation Details:**
- Key calls: `self._range_of`, `isinstance`, `DoRequiresCausalCircuitModel`, `self.model_registry.get_model`, `self.adjustment_candidates`, `self._selector_for`, `EffectNotIdentified`, `candidates_by_cause.append`, `self._resolve_cause_and_effect_variables`, `NoLearnedCausalStructure` (+3 more)
- Raises: `DoRequiresCausalCircuitModel`; `EffectNotIdentified` (If the structure leaves the effect of a cause unidentified, with no candidate sets.); `NoLearnedCausalStructure` (If `causal_structures` has no structure for the queried class.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:321 (test_adjusting_for_the_recorded_confounder_gives_the_interventional_answer)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:426 (test_the_range_of_an_effect_a_hidden_confounder_may_confound_is_refused)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:482 (test_range_spans_the_answers_of_each_candidate)`

#### `ProbabilisticBackend._range_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L579-L628`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L579-L628) (50 LOC)

```python
@classmethod
def _range_of(cls, *, model: CausalCircuit, candidates: AdjustmentCandidates, effect_variable: krrood.random_events.variable.Variable, effect_event: Event) -> InterventionalRange
```

**Explanation:** Constructs an `InterventionalRange` for a single cause across all candidate adjustment sets in `candidates.adjustments`. Computes one `backdoor_adjustment` interventional circuit per adjustment set plus the observational effect probability (included when `identification.includes_no_effect` is true), iterates over every disjoint cause region returned by `model._extract_disjoint_regions_for_variable`, evaluates `_probability_within` across all candidate circuits, and records the `[min, max]` probability interval in a `RegionRange`.

**Parameters:**
- `model`: `CausalCircuit` — The causal circuit.
- `candidates`: `AdjustmentCandidates` — One cause and its candidate adjustment sets.
- `effect_variable`: `krrood.random_events.variable.Variable` — The effect.
- `effect_event`: `Event` — The effect's condition.

**Returns:** `InterventionalRange` — The cause's range per region.

**Implementation Details:**
- Key calls: `InterventionalRange`, `model._extract_disjoint_regions_for_variable`, `cls._probability_within`, `regions.append`, `RegionRange`, `min`, `max`, `model.backdoor_adjustment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:569 (ProbabilisticBackend.interventional_range)`

#### `ProbabilisticBackend._probability_within`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L631-L650`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L631-L650) (20 LOC)

```python
@staticmethod
def _probability_within(*, circuit: ProbabilisticModel, region: Event | None, effect_event: Event) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circuit`: `ProbabilisticModel` — A joint circuit over the cause and the effect.
- `region`: `Event | None` — The cause region to restrict to, or `None` for none.
- `effect_event`: `Event` — The effect's condition.

**Returns:** `float` — The effect condition's probability within the region.

**Implementation Details:**
- Key calls: `float`, `circuit.probability`, `effect_event.fill_missing_variables_pure`, `circuit.truncated`, `region.fill_missing_variables_pure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:601 (ProbabilisticBackend._range_of)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:609 (ProbabilisticBackend._range_of)`

#### `ProbabilisticBackend._eligible_references`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L653-L676`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L653-L676) (24 LOC)

```python
@staticmethod
def _eligible_references(*, graph: EdgeMarkedGraph, parameters: UnderspecifiedParameters, part_index: int | None) -> dict[GraphNode, NodeReference]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graph`: `EdgeMarkedGraph` — A learned causal graph.
- `parameters`: `UnderspecifiedParameters` — The parameters of a causal query.
- `part_index`: `int | None` — The position of the part the cause, or else the effect, sits on; `None` if neither is a part attribute.

**Returns:** `dict[GraphNode, NodeReference]` — Per node a cause may adjust for, what it stands for: the variables the query names, of no part or of that part, and every aggregation statistic.

**Implementation Details:**
- Key calls: `graph.nodes`, `eligible.setdefault`, `NodeReference`, `graph.reference_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:470 (ProbabilisticBackend.adjustment_candidates)`

#### `ProbabilisticBackend._reference_in`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L679-L691`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L679-L691) (13 LOC)

```python
@staticmethod
def _reference_in(*, graph: EdgeMarkedGraph, variable: krrood.random_events.variable.Variable) -> NodeReference
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graph`: `EdgeMarkedGraph` — A learned causal graph.
- `variable`: `krrood.random_events.variable.Variable` — A query variable.

**Returns:** `NodeReference` — The node it stands for.

**Implementation Details:**
- Key calls: `VariableNotInCausalGraph`, `graph.reference_of`
- Raises: `VariableNotInCausalGraph` (If the graph has no node for it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:407 (ProbabilisticBackend.possible_causes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:468 (ProbabilisticBackend.adjustment_candidates)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:469 (ProbabilisticBackend.adjustment_candidates)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:479 (ProbabilisticBackend.adjustment_candidates)`

#### `ProbabilisticBackend._resolve_primary_intervention`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L694-L736`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L694-L736) (43 LOC)

```python
@classmethod
def _resolve_primary_intervention(cls, *, model: CausalCircuit, cause_variables: list[krrood.random_events.variable.Variable], effect_variable: krrood.random_events.variable.Variable, effect_truncation_event: Event | None, expression: Match[T], adjustment_variables_by_cause: dict[krrood.random_events.variable.Variable, list[krrood.random_events.variable.Variable]] | None=None) -> ScoredIntervention
```

**Explanation:** Selects the single best cause candidate for a causal `Match` query by calling `_score_all_interventions` across all `cause_variables` and returning the highest-scoring `ScoredIntervention` (`scored_interventions[0]`). Raises `NoSolutionFound` if no candidate yields a region with positive interventional probability for the effect.

**Contract (Docstring):** Search every candidate cause variable independently for the region whose
intervention best explains the effect, and return the highest-scoring candidate
as the primary cause. `rank_causes` gives every candidate's score.

**Parameters:**
- `model`: `CausalCircuit` — The causal circuit to search.
- `cause_variables`: `list[krrood.random_events.variable.Variable]` — The candidate cause variables, one or more.
- `effect_variable`: `krrood.random_events.variable.Variable` — The declared effect variable.
- `effect_truncation_event`: `Event | None` — The event the declared effect condition translates to, used to narrow each candidate's interventional joint to the effect before ranking its regions.
- `expression`: `Match[T]` — The match being evaluated, for error reporting.
- `adjustment_variables_by_cause`: `dict[krrood.random_events.variable.Variable, list[krrood.random_events.variable.Variable]] | None` = `None` — Per candidate, the variables passed to `backdoor_adjustment` as its adjustment set; none if not given.

**Returns:** `ScoredIntervention` — The highest-scoring candidate.

**Implementation Details:**
- Key calls: `NoSolutionFound`, `expression._get_expression_`, `cls._score_all_interventions`
- Raises: `NoSolutionFound` (If no candidate has a region with positive probability.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:280 (ProbabilisticBackend._resolve_model_to_sample)`
- Test references: `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:339 (test_multiple_cause_candidates_selects_the_decisive_one_as_primary)`

#### `ProbabilisticBackend._score_all_interventions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L739-L789`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L739-L789) (51 LOC)

```python
@classmethod
def _score_all_interventions(cls, *, model: CausalCircuit, cause_variables: list[krrood.random_events.variable.Variable], effect_variable: krrood.random_events.variable.Variable, effect_truncation_event: Event | None, adjustment_variables_by_cause: dict[krrood.random_events.variable.Variable, list[krrood.random_events.variable.Variable]] | None=None) -> list[ScoredIntervention]
```

**Explanation:** Independently evaluates every candidate in `cause_variables` using `_score_intervention` with its per-cause adjustment set from `adjustment_variables_by_cause`, filtering out candidates that return `None`. Sorts the resulting `ScoredIntervention` list in descending order of `effect_probability_given_region` so the strongest causal explanation appears first.

**Contract (Docstring):** Score every candidate cause variable independently, one at a time, for the
region whose intervention best explains the effect.

**Parameters:**
- `model`: `CausalCircuit` — The causal circuit to search.
- `cause_variables`: `list[krrood.random_events.variable.Variable]` — The candidate cause variables, one or more.
- `effect_variable`: `krrood.random_events.variable.Variable` — The declared effect variable.
- `effect_truncation_event`: `Event | None` — The event the declared effect condition translates to, used to narrow each candidate's interventional joint to the effect before ranking its regions.
- `adjustment_variables_by_cause`: `dict[krrood.random_events.variable.Variable, list[krrood.random_events.variable.Variable]] | None` = `None` — Per candidate, the variables passed to `backdoor_adjustment` as its adjustment set; none if not given.

**Returns:** `list[ScoredIntervention]` — Every candidate with a region of positive probability and a positive effect probability within it, highest-scoring first.

**Implementation Details:**
- Key calls: `scored_interventions.sort`, `cls._score_intervention`, `(adjustment_variables_by_cause or {}).get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:727 (ProbabilisticBackend._resolve_primary_intervention)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:826 (ProbabilisticBackend.rank_causes)`

#### `ProbabilisticBackend.rank_causes`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L791-L832`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L791-L832) (42 LOC)

```python
def rank_causes(self, *, expression: Match[T]) -> list[ScoredIntervention]
```

**Explanation:** Ranks all cause candidates in a causal `Match[T]` query by how strongly intervening on each candidate's best region explains the `causes_effect(...)` condition. If no `cause` markers are explicitly present and a learned causal structure exists for `queried_class`, auto-populates `search_cause_variables` via `possible_causes` (raising `NoCauseVariablesForRanking` if still empty); then selects adjustment sets, retrieves and verifies a `CausalCircuit`, and returns the descending-sorted list from `_score_all_interventions`. Currently exercised in tests (`TEST_ONLY`).

**Contract (Docstring):** Rank every `cause` candidate in *expression* by how well its intervention
explains the declared effect, with the same per-candidate search
`_evaluate` picks its primary cause with. Each search adjusts for the
candidate's own set (see `choose_adjustment_sets`).

**Parameters:**
- `expression`: `Match[T]` — A match with one or more `cause` fields and a `causes_effect(...)` condition.

**Returns:** `list[ScoredIntervention]` — Every scoreable candidate, ranked highest-scoring first.

**Implementation Details:**
- Key calls: `self._score_all_interventions`, `self._resolve_cause_and_effect_variables`, `isinstance`, `DoRequiresCausalCircuitModel`, `self.model_registry.get_model`, `self.choose_adjustment_sets`, `NoCauseVariablesForRanking`, `expression._get_expression_`, `parameters.search_cause_variables.extend`, `self.possible_causes` (+1 more)
- Raises: `DoRequiresCausalCircuitModel` (If the resolved model is not a `krrood.probabilistic_models.probabilistic_circuit.causal.causal_circuit.CausalCircuit`.); `MultipleEffectVariablesNotSupported` (If more than one effect variable was found.); `NoCauseVariablesForRanking` (If *expression* has no `cause` fields.); `NoCausesEffectConditionForCause` (If no `causes_effect(...)` condition declared an effect.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (15 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 15)
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:162 (rankings_with_the_same_samples)`, `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:169 (rankings_with_the_same_samples)`, `test/krrood_test/test_eql/test_causal/test_causal_queries_over_layered_circuits.py:200 (test_a_layered_fit_narrows_a_ranked_candidate_to_a_layered_circuit)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:235 (test_learned_graph_supplies_the_confounder)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:239 (test_learned_graph_supplies_the_confounder)` (+10 more)

#### `ProbabilisticBackend._score_intervention`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:L835-L897`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py#L835-L897) (63 LOC)

```python
@staticmethod
def _score_intervention(*, model: CausalCircuit, cause_variable: krrood.random_events.variable.Variable, effect_variable: krrood.random_events.variable.Variable, effect_truncation_event: Event | None, adjustment_variables: Iterable[krrood.random_events.variable.Variable]=()) -> ScoredIntervention | None
```

**Explanation:** Evaluates a single candidate cause variable by computing the backdoor-adjusted interventional circuit `model.backdoor_adjustment(cause_variable, effect_variable, list(adjustment_variables))`, deep-copying and truncating it to `effect_truncation_event` (since `.truncated()` mutates events), and locating the best disjoint cause region via `model._best_disjoint_region`. Restricts the interventional joint to that region alone (returning `None` if zero-probability), re-truncates to `effect_truncation_event` (or scores `1.0` if unconstrained), and returns a `ScoredIntervention` carrying the normalized `P(effect | do(cause in best_region))` and narrowed circuit.

**Contract (Docstring):** Find `cause_variable`'s best region, searched on the effect-truncated circuit,
and score it by `P(effect | do(cause_variable in best_region))` on the
interventional joint restricted to that region alone, so the score is comparable
across candidates whatever share of their domain the region covers.

**Parameters:**
- `model`: `CausalCircuit` — The causal circuit to search.
- `cause_variable`: `krrood.random_events.variable.Variable` — The candidate cause variable.
- `effect_variable`: `krrood.random_events.variable.Variable` — The declared effect variable.
- `effect_truncation_event`: `Event | None` — The event the declared effect condition translates to.
- `adjustment_variables`: `Iterable[krrood.random_events.variable.Variable]` = `()` — The variables passed to `backdoor_adjustment` as its adjustment set.

**Returns:** `ScoredIntervention | None` — The scored candidate, or `None` if it has no region with positive probability, or the effect has zero probability within that region.

**Implementation Details:**
- Key calls: `ScoredIntervention`, `float`, `region.distribution.truncated`, `copy.deepcopy`, `interventional.truncated`, `best_region.fill_missing_variables_pure`, `model._best_disjoint_region`, `model.backdoor_adjustment`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:773 (ProbabilisticBackend._score_all_interventions)`
- Test references: `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:300 (test_pipeline_reproduces_directly_computed_backdoor_adjustment_and_best_region)`, `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:360 (test_the_uninformative_candidate_scores_lower_than_the_decisive_one)`, `test/krrood_test/test_eql/test_causal/test_probabilistic_backend_causal.py:366 (test_the_uninformative_candidate_scores_lower_than_the_decisive_one)`
