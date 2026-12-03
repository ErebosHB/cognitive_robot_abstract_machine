[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.probabilistic_queries`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py) (232 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 3 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ProbabilisticQuery` and its concrete EQL query nodes `Probability` (`probability_of(condition, evidence=...)`) and `Distribution` (`distribution_of(match, marginalize_for=...)`). Under `ProbabilisticBackend`, both resolve analytically via `_resolve_` against a `ModelRegistry`, while `Probability` also supports native empirical-frequency evaluation (`_evaluate_natively_`) by counting matching rows on any enumerable backend.

> **Module docstring:** Entity queries that ask a probabilistic model directly, built by
`krrood.entity_query_language.factories.distribution_of` and
`krrood.entity_query_language.factories.probability_of`.

## Contents

- **Classes:** [`ProbabilisticQuery`](#class-probabilisticquery) (2 methods), [`Probability`](#class-probability) (6 methods), [`Distribution`](#class-distribution) (4 methods)

## Classes

### Class `ProbabilisticQuery`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L43-L64`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L43-L64) | **Bases:** `Evaluable`, `HasExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 6 prod, 0 test

A query that asks a probabilistic model directly rather than selecting or generating
instances.

Only
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend` resolves
one, through `_resolve_`, except `Probability`, which also counts rows.

#### `ProbabilisticQuery._evaluate_natively_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L53-L54`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L53-L54) (2 LOC)

```python
def _evaluate_natively_(self) -> Iterator
```

**Explanation (Inherited from `krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_`):** Produce results by evaluating this object in the current python process.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Iterator` — An iterator over the results.

**Implementation Details:**
- Key calls: `BackendCannotEvaluateProbabilisticQuery`
- Raises: `BackendCannotEvaluateProbabilisticQuery`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_`
- Overridden by: `krrood.parametrization.probabilistic_queries.Probability._evaluate_natively_`
- Test references: `test/krrood_test/test_eql/test_probabilistic_queries/test_native_evaluation_rejected.py:29 (test_distribution_of_native_evaluation_rejected)`

#### `ProbabilisticQuery._resolve_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L57-L64`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L57-L64) (8 LOC)

```python
@abstractmethod
def _resolve_(self, *, model_registry: ModelRegistry) -> Any
```

**Explanation:** Resolve this query against a model obtained from `model_registry`.

**Parameters:**
- `model_registry`: `ModelRegistry` — The registry to resolve a model with.

**Returns:** `Any` — Whatever the underlying `ProbabilisticModel` operation naturally returns -- a plain value, unwrapped.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.parametrization.probabilistic_queries.Probability._resolve_`, `krrood.parametrization.probabilistic_queries.Distribution._resolve_`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:129 (ProbabilisticBackend.evaluate)`

### Class `Probability`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L68-L168`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L68-L168) | **Bases:** `ProbabilisticQuery` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 8 prod, 0 test

The probability of a condition, optionally given evidence, each anything a
`.where(...)` clause accepts.

Resolved exactly from a model by
`_resolve_`, or by counting matching rows under any other backend; see
`/krrood/doc/eql/user/probabilistic_queries`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `SymbolicExpression` | *(required)* | The condition to compute the probability of. |
| `evidence` | `SymbolicExpression \| None` | `None` | The condition the probability is conditioned on, or `None` for the unconditional probability. |

#### `Probability.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L89-L98`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L89-L98) (10 LOC)

```python
def __post_init__(self)
```

**Explanation:** Wrap a plain value given as condition or evidence in a literal.

**Implementation Details:**
- Mutates state: `self.condition`, `self.evidence`
- Key calls: `isinstance`, `Literal`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Probability.condition_and_evidence`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L101-L108`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L101-L108) (8 LOC)

```python
@cached_property
def condition_and_evidence(self) -> SymbolicExpression
```

**Explanation:** Computes and returns the `condition_and_evidence` value via `and_`.

**Returns:** `SymbolicExpression` — The conjunction of `condition` and `evidence`, or just `condition` without evidence.

**Implementation Details:**
- Key calls: `and_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:122 (Probability._evaluate_natively_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:132 (Probability._evaluate_natively_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:147 (Probability._resolve_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:161 (Probability._get_expression_)`

#### `Probability._evaluate_natively_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L110-L140`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L110-L140) (31 LOC)

```python
def _evaluate_natively_(self) -> Iterator[float]
```

**Explanation:** Computes empirical conditional or unconditional probabilities on any enumerable EQL backend without requiring a probabilistic model. Extracts referenced attributes via `WhereExpressionToRandomEventTranslator`, enforces that all attribute chains originate from exactly one root `variable(...)` (raising `JointQueryAcrossClassesNotSupported` otherwise), counts matching rows for `condition_and_evidence` and `evidence` (or all rows if `evidence is None`) using `entity(count(root_variable))`, raises `EvidenceHasZeroProbability` if `evidence_count == 0`, and yields `matching_count / evidence_count`.

**Contract (Docstring):** Counts the rows that satisfy `condition_and_evidence` and divides by the
rows that satisfy `evidence` (all rows without evidence) -- works under
any backend with an enumerable domain.

**Returns:** `Iterator[float]` — An iterator over the results.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `EvidenceHasZeroProbability`, `evidence_query.first`, `evidence_query.where`, `entity`, `count`, `entity(count(root_variable)).where(self.condition_and_evidence).first`, `entity(count(root_variable)).where`, `len`, `JointQueryAcrossClassesNotSupported`, `WhereExpressionToRandomEventTranslator(conditions_root=self.condition_and_evidence).variables.keys` (+1 more)
- Raises: `EvidenceHasZeroProbability` (If no row satisfies the evidence.); `JointQueryAcrossClassesNotSupported` (If the condition and evidence reference attributes reached from more than one `variable(...)` root, or none.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.probabilistic_queries.ProbabilisticQuery._evaluate_natively_`, `krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_`

#### `Probability._resolve_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L142-L158`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L142-L158) (17 LOC)

```python
def _resolve_(self, *, model_registry: ModelRegistry) -> float
```

**Explanation (Inherited from `krrood.parametrization.probabilistic_queries.ProbabilisticQuery._resolve_`):** Resolve this query against a model obtained from `model_registry`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `model_registry`: `ModelRegistry` — The registry to resolve a model with.

**Returns:** `float` — Whatever the underlying `ProbabilisticModel` operation naturally returns -- a plain value, unwrapped.

**Implementation Details:**
- Key calls: `EvidenceHasZeroProbability`, `model.probability`, `ConditionParameters`, `model_registry.get_model`
- Raises: `EvidenceHasZeroProbability` (If the model assigns the evidence zero probability.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.parametrization.probabilistic_queries.ProbabilisticQuery._resolve_`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:129 (ProbabilisticBackend.evaluate)`

#### `Probability._get_expression_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L160-L161`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L160-L161) (2 LOC)

```python
def _get_expression_(self) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Returns:** `SymbolicExpression` — The `SymbolicExpression` this object represents or wraps.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.HasExpression._get_expression_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.core.base_expressions.HasExpression._get_expression_`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:58 (test_new_underspecified_with_factory)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:289 (test_constrain_to_free_space_adds_a_where_condition)`

#### `Probability.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L163-L168`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L163-L168) (6 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns an unambiguous developer-oriented string representation of the instance.

**Returns:** `str` — The `krrood.entity_query_language.factories.probability_of` call that builds this query.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Distribution`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L172-L232`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L172-L232) | **Bases:** `ProbabilisticQuery` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 6 prod, 0 test

The distribution a `krrood.entity_query_language.query.match.Match`'s
conditions describe: literal-valued keyword arguments condition the model,
`.where(...)` conditions truncate it, and underspecified (`...`) fields are its
free variables, e.g. `distribution_of(a(Pick)(arm=0.3, outcome=...))`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `match` | `Match` | *(required)* | The match whose conditions describe the distribution. |
| `marginalize_for` | `tuple[Attribute, ...]` | `field(default_factory=tuple)` | The match's variables to narrow the result to; empty keeps every free variable. |

#### `Distribution.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L190-L203`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L190-L203) (14 LOC)

```python
def __post_init__(self)
```

**Explanation:** Reroot each of `marginalize_for` that is an attribute of the match's query
on the query's selection.

**Implementation Details:**
- Mutates state: `self.marginalize_for`
- Key calls: `tuple`, `query._is_attribute_of_self_`, `query._rerooted_on_selection_`, `self.match._get_expression_`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Distribution._resolve_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L205-L218`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L205-L218) (14 LOC)

```python
def _resolve_(self, *, model_registry: ModelRegistry) -> Any
```

**Explanation (Inherited from `krrood.parametrization.probabilistic_queries.ProbabilisticQuery._resolve_`):** Resolve this query against a model obtained from `model_registry`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `model_registry`: `ModelRegistry` — The registry to resolve a model with.

**Returns:** `Any` — Whatever the underlying `ProbabilisticModel` operation naturally returns -- a plain value, unwrapped.

**Implementation Details:**
- Key calls: `result.marginal`, `NoSolutionFound`, `parameters.resolve_conditioned_and_truncated_model`, `model_registry.get_model`, `UnderspecifiedParameters`
- Raises: `NoSolutionFound`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.parametrization.probabilistic_queries.ProbabilisticQuery._resolve_`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:129 (ProbabilisticBackend.evaluate)`

#### `Distribution._get_expression_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L220-L221`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L220-L221) (2 LOC)

```python
def _get_expression_(self) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Returns:** `SymbolicExpression` — The `SymbolicExpression` this object represents or wraps.

**Implementation Details:**
- Key calls: `self.match._get_expression_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.HasExpression._get_expression_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.core.base_expressions.HasExpression._get_expression_`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_probable_variable.py:58 (test_new_underspecified_with_factory)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:289 (test_constrain_to_free_space_adds_a_where_condition)`

#### `Distribution.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:L223-L232`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py#L223-L232) (10 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns an unambiguous developer-oriented string representation of the instance.

**Returns:** `str` — The `krrood.entity_query_language.factories.distribution_of` call that builds this query.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
