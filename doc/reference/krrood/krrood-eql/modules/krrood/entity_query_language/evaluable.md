[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.evaluable`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py) (89 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the shared `Evaluable` abstract base class unifying `Query` and `Match` behind a consistent `evaluate(backend=..., state=...)`, `tolist(...)`, and `first(...)` API. Handles defaulting `backend` to `EntityQueryLanguageBackend`, validating `backend.reads_state` when an explicit `TermReader` `state` is supplied, and entering `EvaluationContext.iterate_reading_from`.

> **Module docstring:** Shared evaluation interface for the Entity Query Language.

Both queries (which select existing data) and structural matches (which can generate new
instances) are evaluable. Defining a single interface lets backends treat them uniformly
and gives them a consistent `evaluate`/`tolist`/`first` surface.

## Contents

- **Classes:** [`Evaluable`](#class-evaluable) (4 methods)

## Classes

### Class `Evaluable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:L24-L89`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py#L24-L89) | **Bases:** `ABC` | **Class references:** 16 prod, 0 test

Interface for objects that can be evaluated to produce results.

Implementations provide `_evaluate_natively_`, the in-process (backend-free)
evaluation strategy. The public `evaluate` dispatches to a chosen backend,
which by default is the native `EntityQueryLanguageBackend`.

#### `Evaluable._evaluate_natively_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:L34-L40`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py#L34-L40) (7 LOC)

```python
@abstractmethod
def _evaluate_natively_(self) -> Iterator
```

**Explanation:** Produce results by evaluating this object in the current python process.

**Returns:** `Iterator` — An iterator over the results.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.match.Match._evaluate_natively_`, `krrood.entity_query_language.query.query.Query._evaluate_natively_`, `krrood.parametrization.probabilistic_queries.ProbabilisticQuery._evaluate_natively_`, `krrood.parametrization.probabilistic_queries.Probability._evaluate_natively_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:166 (EntityQueryLanguageBackend._evaluate)`

#### `Evaluable.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:L42-L64`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py#L42-L64) (23 LOC)

```python
def evaluate(self, *, backend: QueryBackend | None=None, state: TermReader | None=None) -> Iterator
```

**Explanation:** Standard evaluation entry point on the `Evaluable` mixin used by `Query`, `Match`, and result quantifiers. When `backend` is omitted, it lazily instantiates `EntityQueryLanguageBackend`; if a `TermReader` `state` is supplied to a backend with `reads_state=False`, it raises `BackendCannotReadState`. Otherwise it wraps `backend.evaluate(expression=self)` inside `EvaluationContext.iterate_reading_from(term_reader=state, results=...)` and returns the result iterator.

**Contract (Docstring):** Evaluate using the given backend, returning an iterator over the results.

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — The query backend to evaluate with. Defaults to the `EntityQueryLanguageBackend` (native in-process evaluation / generation).
- `state`: `TermReader | None` = `None` — What the evaluation reads the values of attributes, indexes, calls and predicates from; their live values when omitted.

**Returns:** `Iterator` — An iterator over the results.

**Implementation Details:**
- Key calls: `EvaluationContext.iterate_reading_from`, `backend.evaluate`, `BackendCannotReadState`, `type`, `EntityQueryLanguageBackend`
- Raises: `BackendCannotReadState` (If a state is given to a backend that cannot read one.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.Query.evaluate`
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:159 (draw_grasps)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:76 (Evaluable.tolist)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:89 (Evaluable.first)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:317 (Query.evaluate)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/parameter_spaces.py:129 (ParameterSpace.drawn_parameters)`

#### `Evaluable.tolist`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:L66-L76`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py#L66-L76) (11 LOC)

```python
def tolist(self, *, backend: QueryBackend | None=None, state: TermReader | None=None) -> list
```

**Explanation:** Eagerly materializes all results produced by `self.evaluate(backend=backend, state=state)` into a Python `list` via `make_list(...)`. Widely called across packages (e.g., `experiments` aggregations and `coraplex`/`semantic_digital_twin` queries) when callers need a concrete list instead of a lazy iterator.

**Contract (Docstring):** Evaluate and return the results as a list.

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — The query backend to evaluate with; forwarded to `evaluate`.
- `state`: `TermReader | None` = `None` — Forwarded to `evaluate`.

**Returns:** `list`

**Implementation Details:**
- Key calls: `make_list`, `self.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 0, dynamic: 0, tests: 53)
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:163 (MutagenesisMoleculeAggregations.atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:175 (MutagenesisMoleculeAggregations.chlorine_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:189 (MutagenesisMoleculeAggregations.branching_atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:202 (MutagenesisMoleculeAggregations.double_bond_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:215 (MutagenesisMoleculeAggregations.aromatic_bond_count)`, `experiments/src/experiments/network_limits.py:240 (LargeMessageReceiver.check_messages_can_arrive)` (+7 more)
- Test references: `test/experiments_test/test_network_limits.py:108 (test_values_past_each_requirement_on_its_safe_side_leave_nothing_unmet)`, `test/experiments_test/test_network_limits.py:115 (test_a_setting_one_below_its_required_value_is_unmet)`, `test/experiments_test/test_network_limits.py:124 (test_a_fragment_lifetime_one_above_its_required_value_is_unmet)`, `test/experiments_test/test_network_limits.py:158 (test_stock_limits_are_reported_as_unmet)`, `test/experiments_test/test_network_limits.py:170 (test_tuned_limits_leave_nothing_unmet)` (+48 more)

#### `Evaluable.first`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:L78-L89`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py#L78-L89) (12 LOC)

```python
def first(self, *, backend: QueryBackend | None=None, state: TermReader | None=None)
```

**Explanation:** Evaluate and return the first result.

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — The query backend to evaluate with; forwarded to `evaluate`.
- `state`: `TermReader | None` = `None` — Forwarded to `evaluate`.

**Returns:** Returns `next(self.evaluate(backend=backend, state=state))`.

**Implementation Details:**
- Key calls: `next`, `self.evaluate`
- Raises: `StopIteration` (If no results are found.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 21, tests: 47)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:132 (Probability._evaluate_natively_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:137 (Probability._evaluate_natively_)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:146 (graspable_annotation)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:753 (test_nearest_object_type)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:32 (test_structural_cache_never_strongly_references_expressions)`, `test/krrood_test/test_eql/test_core/test_queries.py:1496 (test_first)`, `test/krrood_test/test_eql/test_core/test_queries.py:1498 (test_first)` (+42 more)
