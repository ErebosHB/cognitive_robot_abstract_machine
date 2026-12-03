[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.query`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py) (1262 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 5 classes, 1 top-level functions, 66 total functions/methods (65 active, 1 test-only, 0 unreferenced)

## Overview

Core query compilation and evaluation module (1,262 LOC) defining `Query`, `Entity`, `SetOf`, `MatchedEntity`, `CachedResultStream`, and `@modifies_query_structure`. Handles declarative clause recording (`where`, `grouped_by`, `having`, `ordered_by`, `distinct`, `limit`), self-reference chain re-rooting, single-path independent compilation (`_compile_`), nested subquery isolation with cached replay, and post-processing pipelines.

> **Module docstring:** Query abstractions for the Entity Query Language.

This module implements query composition and evaluation, including
selection, filtering, grouping, ordering, distinct handling, and
quantification over symbolic expressions.

## Contents

- **Top-Level Functions:** [`modifies_query_structure`](#modifies_query_structure)
- **Classes:** [`CachedResultStream`](#class-cachedresultstream) (1 methods), [`Query`](#class-query) (51 methods), [`SetOf`](#class-setof) (4 methods), [`Entity`](#class-entity) (5 methods), [`MatchedEntity`](#class-matchedentity) (2 methods)

## Top-Level Functions

### `modifies_query_structure`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L171-L189`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L171-L189) (19 LOC)

```python
def modifies_query_structure(modifier: Callable[Concatenate[ModifiedQuery, ModifierParameters], ModifierResult]) -> Callable[Concatenate[ModifiedQuery, ModifierParameters], ModifierResult]
```

**Explanation:** Mark a query modifier so the query is flagged dirty once the modifier has updated its builders,
causing the next `build` to recompile the product.

**Parameters:**
- `modifier`: `Callable[Concatenate[ModifiedQuery, ModifierParameters], ModifierResult]`

**Returns:** `Callable[Concatenate[ModifiedQuery, ModifierParameters], ModifierResult]` — Returns `wrapper`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:449 (Query.where)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:466 (Query.having)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:483 (Query.ordered_by)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:506 (Query.distinct)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:524 (Query.grouped_by)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:538 (Query.limit)` (+1 more)

#### `modifies_query_structure.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L180-L187`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L180-L187) (8 LOC)

```python
@wraps(modifier)
def wrapper(self: ModifiedQuery, *args: ModifierParameters.args, **kwargs: ModifierParameters.kwargs) -> ModifierResult
```

**Explanation:** Decorator wrapper applied to structural query modifiers (`where`, `grouped_by`, `having`, `ordered_by`, `distinct`, `limit`, etc.) that invokes `modifier(self, *args, **kwargs)` and then calls `self._mark_dirty_()` so any previously compiled query product is invalidated before the next evaluation.

**Parameters:**
- `*args`: `ModifierParameters.args`
- `**kwargs`: `ModifierParameters.kwargs`

**Returns:** `ModifierResult`

**Implementation Details:**
- Key calls: `self._mark_dirty_`, `modifier`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `modifies_query_structure` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `CachedResultStream`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L106-L152`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L106-L152) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

A lazily-filled, replayable view over a source iterator.

The source is advanced on demand and each produced item is buffered, so the stream can be
iterated many times — once per outer row that reaches an uncorrelated subquery — while the
underlying computation runs at most once. Filling lazily preserves short-circuiting for callers
that stop early.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_source` | `Iterator[OperationResult]` | *(required)* | The underlying result iterator, advanced at most once per produced item. |
| `_buffer` | `list[OperationResult]` | `field(default_factory=list)` | The results produced so far, replayed to every iterator. |
| `_exhausted` | `bool` | `field(default=False)` | Whether the source has been fully consumed. |

#### `CachedResultStream.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L129-L152`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L129-L152) (24 LOC)

```python
def __iter__(self) -> Iterator[OperationResult]
```

**Explanation:** Implements lazy, replayable buffering over an underlying iterator `self._source` so a nested subquery's result stream can be replayed across every outer row without re-evaluating it. Yields already buffered items from `self._buffer` first, then advances `next(self._source, stream_exhausted)` using a unique sentinel (complying with PEP 479 so `StopIteration` inside a generator cannot become a `RuntimeError`), appends each new item to `self._buffer`, and marks `self._exhausted = True` once drained.

**Returns:** `Iterator[OperationResult]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self._exhausted`
- Key calls: `len`, `next`, `self._buffer.append`, `object`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Query`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L194-L1098`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L194-L1098) | **Bases:** `Evaluable`, `HasQueryModifiers[T]`, `MultiArityExpressionThatPerformsACartesianProduct`, `CanBehaveLikeAVariable[T]`, `ABC` | **Decorators:** `@monitored`, `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 11 test

Describes the queried object(s), could be a query over a single variable or
a set of variables, also describes the condition(s)/properties of the
queried object(s).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_selected_variables_` | `tuple[Selectable, ...]` | `field(default_factory=tuple, kw_only=True)` | The variables that are selected by the query.  Read through `_as_operand_`, so a value that only stands for an expression - a match, whose query carries its pattern - selects that expression rather than itself, which nothing binds a row to. |
| `_distinct_on` | `tuple[Selectable, ...]` | `field(default_factory=tuple, init=False)` | Parameters for distinct results of the query. |
| `_results_mapping` | `list[ResultMapping]` | `field(init=False, default_factory=list)` | Mapping functions that map the results of the query to a new set of results. |
| `_seen_results` | `SeenSet \| None` | `field(init=False, default=None)` | A set of seen results, used when distinct is called in the query. |
| `_where_builder_` | `WhereBuilder \| None` | `field(init=False, default=None)` | The builder for the `Where` expression of the query. |
| `_grouped_by_builder_` | `GroupedByBuilder \| None` | `field(init=False, default=None)` | The builder for the `GroupedBy` expression of the query. |
| `_having_builder_` | `HavingBuilder \| None` | `field(init=False, default=None)` | The builder for the `Having` expression of the query. |
| `_ordered_by_builder_` | `OrderedByBuilder \| None` | `field(default=None, init=False)` | The ordering specification applied as a pipeline stage, if the query is ordered. |
| `_quantifier_builder_` | `QuantifierBuilder \| None` | `field(default=None, init=False)` | The quantification specification applied as a pipeline stage. Defaults to `An`, which accepts all results. |
| `_dirty_` | `bool` | `field(default=True, init=False)` | Whether anything needs (re)building. Any modifier method marks the query dirty; `build` is a no-op while clean and otherwise applies only the parts flagged below. The query is never frozen, so it can always be modified, even after being built or embedded as a child. |
| `_building_` | `bool` | `field(default=False, init=False)` | Re-entrancy guard set while `build` wires the compiled product, so that parenting the query to its product does not recursively trigger another build. |
| `_is_compiled_product_` | `bool` | `field(default=False, init=False)` | Whether this instance is a compiled product (wired as the cartesian-product node) rather than a specification. A specification delegates evaluation to the product it compiles, so that the specification behaves like its product while never being the mutated, embedded node itself. |

#### `Query.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L277-L287`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L277-L287) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes a `Query` (`Entity` or `SetOf`) by promoting every entry in `self._selected_variables_` via `_as_operand_`, wiring them as `_operation_children_` via `MultiArityExpressionThatPerformsACartesianProduct.__post_init__`, anchoring `self._var_ = self` through `Selectable.__post_init__`, and attaching a default `QuantifierBuilder(query=self)`.

**Implementation Details:**
- Mutates state: `self._operation_children_`, `self._quantifier_builder_`, `self._selected_variables_`, `self._var_`
- Key calls: `QuantifierBuilder`, `Selectable.__post_init__`, `MultiArityExpressionThatPerformsACartesianProduct.__post_init__`, `tuple`, `self._as_operand_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.MultiArityExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__, krrood.entity_query_language.core.base_expressions.Selectable.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.MultiArityExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `Query._mark_dirty_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L289-L299`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L289-L299) (11 LOC)

```python
def _mark_dirty_(self) -> None
```

**Explanation:** Flag the compiled expression as stale and drop caches that depend on modifier state, so the
next `build` recomputes them. Called by every modifier method.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._dirty_`
- Key calls: `self.__dict__.pop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:186 (modifies_query_structure.wrapper)`

#### `Query.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L301-L317`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L301-L317) (17 LOC)

```python
def evaluate(self, *, backend: QueryBackend | None=None, state: TermReader | None=None) -> Iterator
```

**Explanation:** Public evaluation entry point on `Query` that eagerly invokes idempotent `self.build()` before delegating to `super().evaluate(backend=backend, state=state)`. Building eagerly guarantees the query is marked built and compiled even if the caller delays consuming the returned iterator.

**Contract (Docstring):** Evaluate the query using the given backend, returning an iterator over
the results.

Builds the query eagerly so that `evaluate` consistently marks it as built regardless of
when the returned iterator is consumed; `build` is idempotent.

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — The query backend to evaluate with. Defaults to the `EntityQueryLanguageBackend` (native python evaluation).
- `state`: `TermReader | None` = `None` — Forwarded to `Evaluable.evaluate`.

**Returns:** `Iterator` — An iterator over the results.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().evaluate`, `super`, `self.build`
- Raises: `BackendCannotReadState` (If a state is given to a backend that cannot read one.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 1, tests: 28)
- Overrides: `krrood.entity_query_language.evaluable.Evaluable.evaluate`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.evaluate`
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:200 (_workload_inference)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:135 (goal_surface_of_object)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:89 (Aggregator.evaluate)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:112 (RippleDownRulesMatchParser.filtered_cases)`, `krrood/krrood-planning/src/krrood/planning/state.py:157 (State._changes_of_effect_)`
- Test references: `test/krrood_test/dataset/query_evaluated_during_another_evaluation.py:71 (KindConcludedOnIteration.__iter__)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:557 (test_set_of_with_an_exists_does_not_expose_the_local_variable)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:569 (test_set_of_with_an_exists_yields_one_row_per_outer_binding)`, `test/krrood_test/test_eql/test_core/test_correlated_quantifiers.py:590 (test_correlated_exists_with_a_selected_variable_inside_the_body)`, `test/krrood_test/test_eql/test_core/test_operation_result_truth.py:313 (test_query_yields_only_its_true_results_to_callers)` (+23 more)

#### `Query._evaluate_natively_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L319-L328`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L319-L328) (10 LOC)

```python
def _evaluate_natively_(self) -> Iterator
```

**Explanation:** Evaluate the query in this python process, returning an iterator over its results (ordered
and quantified by the result pipeline). This is the engine used by the
`EntityQueryLanguageBackend`.

**Returns:** `Iterator` — An iterator over the results.

**Implementation Details:**
- Key calls: `MultiArityExpressionThatPerformsACartesianProduct.evaluate`, `self._expression_.evaluate`, `self.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.evaluable.Evaluable._evaluate_natively_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:207 (EntityQueryLanguageGenerativeBackend._evaluate)`, `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:269 (EntityQueryLanguageGenerativeBackend._enumerate_bindings)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:533 (Match._evaluate_natively_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:193 (ProbabilisticBackend._evaluate)`

#### `Query._reroot_conditions_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L330-L348`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L330-L348) (19 LOC)

```python
def _reroot_conditions_(self, *conditions: ConditionType) -> tuple[ConditionType, ...]
```

**Explanation:** Re-root the attribute chains that this query's own conditions take from the query
itself onto the variable it selects.

Such a chain names an attribute of the row the query yields, so within the query's
own conditions it has to follow the row being filtered. Left rooted at the query it
would instead range over the query's results, which passes every row that any result
satisfies.

**Parameters:**
- `*conditions`: `ConditionType` — The conditions being attached to this query.

**Returns:** `tuple[ConditionType, ...]` — The conditions, with every chain rooted at this query re-rooted onto its selection.

**Implementation Details:**
- Key calls: `tuple`, `self._reroot_condition_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:459 (Query.where)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:476 (Query.having)`

#### `Query._reroot_condition_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L350-L384`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L350-L384) (35 LOC)

```python
def _reroot_condition_(self, *, condition: ConditionType) -> ConditionType
```

**Explanation:** Rewrites any attribute chain or self-reference inside a `condition` AST that is rooted at `self` (the query itself) onto the query's underlying selected variable (`_rerooted_on_selection_` / `_selection_standing_for_self_`). Performs an iterative DAG walk using a `visited` UUID set, leaves non-`SymbolicExpression` values untouched for `FilterBuilder` validation, and halts at nested `Query` boundaries so inner subqueries preserve their own scopes.

**Contract (Docstring):** Re-root every attribute chain that one condition takes from this query.

A nested subquery is a scope of its own, so chains inside one are left alone. A
condition that is not a symbolic expression is left to the filter builder, which
reports it.

**Parameters:**
- `condition`: `ConditionType` — The condition being attached to this query.

**Returns:** `ConditionType` — The condition, with its chains rooted at this query re-rooted.

**Implementation Details:**
- Key calls: `pending.pop`, `visited.add`, `tuple`, `self._is_attribute_of_self_`, `expression._replace_child_`, `self._rerooted_on_selection_`, `self._is_self_`, `self._selection_standing_for_self_`, `isinstance`, `pending.append` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:347 (Query._reroot_conditions_)`

#### `Query._is_self_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L386-L393`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L386-L393) (8 LOC)

```python
def _is_self_(self, *, expression: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — An expression appearing in this query's conditions.

**Returns:** `bool` — Whether the expression is this query itself, rather than a nested subquery that is a scope of its own. Matched by identifier for the reason `_is_attribute_of_self_` records.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:378 (Query._reroot_condition_)`

#### `Query._selection_standing_for_self_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L395-L404`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L395-L404) (10 LOC)

```python
def _selection_standing_for_self_(self) -> Selectable
```

**Explanation:** Implementation defined in source.

**Returns:** `Selectable` — The variable this query stands for where its own conditions use the query as a value, as `a(Robot) == some_robot` does.

**Implementation Details:**
- Key calls: `len`, `AmbiguousQuerySubject`
- Raises: `AmbiguousQuerySubject` (If the query selects several variables, so it stands for no single one.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:380 (Query._reroot_condition_)`

#### `Query._is_attribute_of_self_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L406-L419`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L406-L419) (14 LOC)

```python
def _is_attribute_of_self_(self, *, expression: SymbolicExpression) -> bool
```

**Explanation:** > **Note:**
    Attaching a chain to a query, and compiling a query into its product, both copy
    the query node while preserving its identifier, so a chain is matched by
    identifier rather than by object identity.

**Parameters:**
- `expression`: `SymbolicExpression` — An expression appearing in this query's conditions.

**Returns:** `bool` — Whether the expression is a mapping chain based on this query.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:363 (Query._reroot_condition_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:373 (Query._reroot_condition_)`

#### `Query._rerooted_on_selection_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L421-L437`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L421-L437) (17 LOC)

```python
def _rerooted_on_selection_(self, *, chain: MappedVariable) -> CanBehaveLikeAVariable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `chain`: `MappedVariable` — A mapping chain based on this expression.

**Returns:** `CanBehaveLikeAVariable` — The same chain rebuilt on the variable it takes its subject from.

**Implementation Details:**
- Key calls: `chain._reroot_on_`, `len`, `AmbiguousQueryAttribute`, `self._selection_indexed_by_`
- Raises: `AmbiguousQueryAttribute` (If the chain neither names one of the selected variables nor belongs to a query that selects a single one, so it has no subject to follow.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._rerooted_on_selection_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:364 (Query._reroot_condition_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:376 (Query._reroot_condition_)`

#### `Query._selection_indexed_by_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L439-L447`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L439-L447) (9 LOC)

```python
def _selection_indexed_by_(self, *, step: MappedVariable) -> Selectable | None
```

**Explanation:** A query stands for the value its selection takes, so indexing it indexes that
value rather than naming a variable.

**Parameters:**
- `step`: `MappedVariable` — The first mapping a chain applies to this query.

**Returns:** `Selectable | None` — `None`, since no index of this query names one of its variables.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.SetOf._selection_indexed_by_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:432 (Query._rerooted_on_selection_)`

#### `Query.where`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L450-L464`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L450-L464) (15 LOC)

```python
@modifies_query_structure
def where(self, *conditions: ConditionType) -> Self
```

**Explanation:** Primary fluent filtering modifier on `Query` (24 cross-package production calls, 148 inferred calls across `experiments`, `semantic_digital_twin`, and `coraplex`) that attaches one or more conjunctive filter `*conditions`. Re-roots self-referencing attribute chains via `_reroot_conditions_` and either instantiates `WhereBuilder(conditions=conditions, query=self)` or appends to the existing `self._where_builder_.conditions` tuple (automatically marking the query dirty via `@modifies_query_structure`).

**Contract (Docstring):** Set the conditions that describe the query object.

The conditions are chained using AND.

**Parameters:**
- `*conditions`: `ConditionType` — The conditions that describe the query object.

**Returns:** `Self` — This query.

**Implementation Details:**
- Mutates state: `self._where_builder_`
- Key calls: `WhereBuilder`, `self._reroot_conditions_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (24 sites) (cross-pkg: 24, intra-pkg: 13, dynamic: 148, tests: 515)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.where`
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:175 (MutagenesisMoleculeAggregations.chlorine_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:189 (MutagenesisMoleculeAggregations.branching_atom_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:202 (MutagenesisMoleculeAggregations.double_bond_count)`, `experiments/src/experiments/causal_reasoning/mutagenesis/domain.py:215 (MutagenesisMoleculeAggregations.aromatic_bond_count)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:171 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:182 (_workload_multi_source)` (+18 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:511 (InferenceExplanation.get_satisfied_condition_expressions_for_the_instance)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:536 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:552 (InferenceExplanation.get_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:569 (InferenceExplanation.get_satisfied_comparator_conditions)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:583 (InferenceExplanation.get_satisfied_comparator_conditions_between_attributes)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:614 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)` (+7 more)
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:147 (graspable_annotation)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:85 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:303 (test_one_cluster_without_independence_factorizes_fully)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:357 (test_training_with_weight_decay_keeps_zero_probability_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:103 (test_log_probabilities_of_states)` (+510 more)

#### `Query.having`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L467-L481`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L467-L481) (15 LOC)

```python
@modifies_query_structure
def having(self, *conditions: ConditionType) -> Self
```

**Explanation:** Set the conditions that describe the query object.

The conditions are chained using AND.

**Parameters:**
- `*conditions`: `ConditionType` — The conditions that describe the query object.

**Returns:** `Self` — This query.

**Implementation Details:**
- Mutates state: `self._having_builder_`
- Key calls: `HavingBuilder`, `self._reroot_conditions_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 37)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.having`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:749 (Match.having)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:215 (test_having_with_max)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:453 (test_average_with_condition)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:475 (test_multiple_aggregations_per_group_on_different_variables)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:494 (test_multiple_aggregations_per_group_on_same_variable)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:519 (test_having_node_hierarchy)` (+32 more)

#### `Query.ordered_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L484-L504`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L484-L504) (21 LOC)

```python
@modifies_query_structure
def ordered_by(self, *, variable: Selectable[T] | Any, descending: bool=False, key: Callable | None=None) -> Self
```

**Explanation:** Fluent sorting modifier on `Query` that stores an `OrderedByBuilder(query=self, variable=variable, descending=descending, key=key)` on `self._ordered_by_builder_` and returns `self` for chaining. Actively used across packages (e.g., sorting grasps by closeness in `coraplex` and sorting annotations by volume in `semantic_digital_twin`).

**Contract (Docstring):** Order the results by the given variable, using the given key function
in descending or ascending order.

**Parameters:**
- `variable`: `Selectable[T] | Any` — The variable to order by.
- `descending`: `bool` = `False` — Whether to order the results in descending order.
- `key`: `Callable | None` = `None` — A function to extract the key from the variable value.

**Returns:** `Self` — The receiver.

**Implementation Details:**
- Mutates state: `self._ordered_by_builder_`
- Key calls: `OrderedByBuilder`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 11, tests: 52)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.ordered_by`
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:79 (get_next_object_using_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:125 (goal_surface_of_object)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:222 (sort_annotations_by_volume)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:767 (Match.ordered_by)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:603 (test_order_by_aggregation)`, `test/krrood_test/test_eql/test_core/test_queries.py:974 (test_order_by)`, `test/krrood_test/test_eql/test_core/test_queries.py:1056 (test_order_by_key)`, `test/krrood_test/test_eql/test_core/test_queries.py:1070 (test_distinct_with_order_by)`, `test/krrood_test/test_eql/test_core/test_queries.py:1281 (test_order_by_not_evaluated_variable)` (+47 more)

#### `Query.distinct`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L507-L522`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L507-L522) (16 LOC)

```python
@modifies_query_structure
def distinct(self, *on: Selectable | Any) -> Self | T
```

**Explanation:** Apply distinctness constraint to the query results.

**Parameters:**
- `*on`: `Selectable | Any` — The variables to be used for distinctness.

**Returns:** `Self | T` — This query.

**Implementation Details:**
- Mutates state: `self._distinct_on`, `self._seen_results`
- Key calls: `self._results_mapping.append`, `self._get_distinct_results_`, `SeenSet`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 4, tests: 16)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.distinct`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:511 (InferenceExplanation.get_satisfied_condition_expressions_for_the_instance)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:536 (InferenceExplanation.get_values_of_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:552 (InferenceExplanation.get_variable_nodes_of_given_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:569 (InferenceExplanation.get_satisfied_comparator_conditions)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:583 (InferenceExplanation.get_satisfied_comparator_conditions_between_attributes)`, `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:614 (InferenceExplanation.get_conditions_that_relate_the_variables_of_type)` (+4 more)
- Test references: `test/krrood_test/test_eql/test_core/test_queries.py:998 (distinct_test)`, `test/krrood_test/test_eql/test_core/test_queries.py:1026 (test_distinct_set_of)`, `test/krrood_test/test_eql/test_core/test_queries.py:1042 (test_distinct_on)`, `test/krrood_test/test_eql/test_core/test_queries.py:1070 (test_distinct_with_order_by)`, `test/krrood_test/test_eql/test_core/test_queries.py:1132 (test_two_indexings_by_one_key_variable_follow_the_same_element)` (+11 more)

#### `Query.grouped_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L525-L536`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L525-L536) (12 LOC)

```python
@modifies_query_structure
def grouped_by(self, *variables_to_group_by: Selectable | Any) -> Self | T
```

**Explanation:** Specify the variables to group the results by.

**Parameters:**
- `*variables_to_group_by`: `Selectable | Any` — The variables to group the results by.

**Returns:** `Self | T` — This query.

**Implementation Details:**
- Mutates state: `self._grouped_by_builder_`
- Key calls: `GroupedByBuilder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 85)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.grouped_by`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:99 (Aggregator.grouped_by)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:790 (Match.grouped_by)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:92 (test_grouping_already_grouped_by_object_attribute)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:103 (test_distinct_sum)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:137 (test_non_aggregated_selectables_with_aggregated_ones)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:151 (test_non_aggregated_selectables_without_aggregation_and_with_grouped_by)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:167 (test_non_aggregated_conditions_with_aggregated_ones)` (+80 more)

#### `Query.limit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L539-L549`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L539-L549) (11 LOC)

```python
@modifies_query_structure
def limit(self, *, n: int) -> Self
```

**Explanation:** Limit the number of results to n.

**Parameters:**
- `n`: `int` — The maximum number of results to return.

**Returns:** `Self` — This query.

**Implementation Details:**
- Mutates state: `self._limit_`
- Key calls: `isinstance`, `NonPositiveLimitValue`
- Raises: `NonPositiveLimitValue`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 47)
- Overrides: `krrood.entity_query_language.query.query_modifiers.HasQueryModifiers.limit`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:800 (Match.limit)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:724 (test_a_step_keeps_its_own_limit_over_the_contexts)`, `test/cramph_test/test_statechart/test_statement_node.py:186 (test_the_limit_of_a_statement_outranks_the_default_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:982 (test_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:983 (test_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:984 (test_limit)` (+42 more)

#### `Query._quantify_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L552-L572`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L552-L572) (21 LOC)

```python
@modifies_query_structure
def _quantify_(self, *, quantifier_type: type[ResultQuantifier]=An, quantification_constraint: ResultQuantificationConstraint | None=None) -> Self
```

**Explanation:** Specify the quantifier type and constraint for the query results, also
build the query.

**Parameters:**
- `quantifier_type`: `type[ResultQuantifier]` = `An` — The type of the quantifier to be used.
- `quantification_constraint`: `ResultQuantificationConstraint | None` = `None` — The constraint to apply to the quantifier.

**Returns:** `Self` — This query.

**Implementation Details:**
- Mutates state: `self._quantifier_builder_`
- Key calls: `QuantifierBuilder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/backends.py:207 (EntityQueryLanguageGenerativeBackend._evaluate)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:397 (Match._symbolic_expression_)`

#### `Query.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L574-L584`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L574-L584) (11 LOC)

```python
def __enter__(self)
```

**Explanation:** Make sure the query is built before entering the context manager for
rule trees.

**Returns:** Returns `expression`.

**Implementation Details:**
- Key calls: `SymbolicExpression._symbolic_expression_stack_.append`, `expression._rule_tree_context_`, `self.build`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__enter__`

#### `Query.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L586-L603`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L586-L603) (18 LOC)

```python
def build(self) -> Self
```

**Explanation:** Build (or rebuild) the query, caching a freshly compiled product expression.

This query is a stable specification: it holds the modifiers and a stable identity that derived
references and rules point at, but it is never itself the evaluated node. Each build compiles
a fresh product tree from the current specification via `_compile_` and stores it in
`_expression_`; the specification is never frozen, so any modifier marks it dirty and the next
build produces a new product. Because every build yields a new tree (rather than mutating the
previous one in place), a product already embedded elsewhere stays frozen against later edits.

**Returns:** `Self` — This query.

**Implementation Details:**
- Mutates state: `self._dirty_`, `self._expression_`
- Key calls: `self._compile_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 5, tests: 39)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:316 (Query.evaluate)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:325 (Query._evaluate_natively_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:579 (Query.__enter__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:714 (Query._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:814 (Query._result_stages_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1014 (Query._as_embeddable_child_)` (+7 more)
- Test references: `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:48 (test_inner_var_reachable_without_intermediate_query)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:84 (test_inner_var_reachable_through_query_wrapper_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:87 (test_inner_var_reachable_through_query_wrapper_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:120 (test_slim_query_binding_and_deep_binding_after_fix)`, `test/krrood_test/test_eql/test_core/test_inference_binding_loss.py:123 (test_slim_query_binding_and_deep_binding_after_fix)` (+34 more)

#### `Query._compile_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L605-L645`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L605-L645) (41 LOC)

```python
def _compile_(self) -> SymbolicExpression
```

**Explanation:** Single compilation path that lowers a declarative `Query` specification into an independent, executable product graph. Instantiates a fresh `type(self)` sharing `self._id_` and `self._selected_variables_`, replays all configured builders (`where`, `grouped_by`, `having`, `ordered_by`, `distinct`, `limit`, and quantifier settings), and calls `product._wire_in_place_()` so subsequent edits to the specification cannot corrupt an already-compiled evaluation plan.

**Contract (Docstring):** Compile a fresh, independent product expression from this specification — the single compile path.

The product is a separate node graph that shares this query's identifier and selected
variables, so it evaluates identically and co-references the same variables, while later
edits that rebuild the specification cannot reach it. It is produced by replaying the specification's modifiers
onto a fresh instance and wiring that instance as the cartesian-product node, rather than by
cloning a live graph, so grouping, distinct, and self-referential ordering all compile
correctly.

**Returns:** `SymbolicExpression` — The compiled inner product node (its ordering/quantification wrappers are reachable through its `_expression_`).

**Implementation Details:**
- Key calls: `product._wire_in_place_`, `product._quantify_`, `product.limit`, `product.distinct`, `product.ordered_by`, `product.having`, `product.grouped_by`, `product.where`, `type(self)`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:601 (Query.build)`

#### `Query._wire_in_place_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L647-L661`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L647-L661) (15 LOC)

```python
def _wire_in_place_(self) -> Self
```

**Explanation:** Wire this instance as the cartesian-product node: build the data-source chain (Where /
GroupedBy / Having) and selected variables as its children. Ordering and quantification are
applied as result-pipeline stages during evaluation, so the product is its own compiled
expression. Called once on a freshly compiled product instance.

**Returns:** `Self` — This instance.

**Implementation Details:**
- Mutates state: `self._building_`, `self._dirty_`, `self._is_compiled_product_`
- Key calls: `self._rewire_data_source_chain_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:644 (Query._compile_)`

#### `Query._rewire_data_source_chain_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L663-L674`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L663-L674) (12 LOC)

```python
def _rewire_data_source_chain_(self) -> None
```

**Explanation:** Wire the data-source chain (Where / GroupedBy / Having) and the selected variables as the
children of this product node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_children`, `self._data_source_chain_head_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:658 (Query._wire_in_place_)`

#### `Query._data_source_chain_head_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L676-L694`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L676-L694) (19 LOC)

```python
def _data_source_chain_head_(self) -> SymbolicExpression | None
```

**Explanation:** Build the head of the data-source chain that feeds the selected variables. At most one of
Having / GroupedBy / Where heads the chain, with precedence `Having > GroupedBy > Where`
since each already incorporates the previous one.

**Returns:** `SymbolicExpression | None` — The chain head, or `None` if the query is unfiltered/ungrouped.

**Implementation Details:**
- Mutates state: `self._grouped_by_builder_`
- Key calls: `GroupedByBuilder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:668 (Query._rewire_data_source_chain_)`

#### `Query._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L696-L727`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L696-L727) (32 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Core query evaluation dispatcher handling three cases: uncompiled specifications lazily call `self.build()` and delegate to `self._expression_._evaluate__`; compiled top-level queries stream results from `self._produce_results_(sources=sources)`; and compiled queries executing inside an outer evaluation (`_is_nested_subquery_`) delegate to `_evaluate_as_nested_subquery_`, isolating them from outer bindings and caching their result stream across outer rows.

**Contract (Docstring):** Evaluate the query by constraining values, updating conclusions,
and selecting variables.

A specification delegates to its compiled product so that evaluating the specification as an expression behaves
exactly like evaluating the product; only the compiled product runs the real evaluation.

This query is the scope that isolates a nested subquery: evaluated as a subquery (nested
inside another query's evaluation) it ignores the surrounding bindings and ranges over its own
domain, and its result is cached so it is computed once and replayed to every outer row.
Evaluated directly (as the outermost query) it threads the incoming sources unchanged.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_as_nested_subquery_`, `self._is_nested_subquery_`, `self._produce_results_`, `get_evaluation_context`, `self.build`, `self._expression_._evaluate__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Test references: `test/krrood_test/test_eql/test_subquery_scoping_characterization.py:55 (test_isolation_is_owned_by_the_query_scope_not_the_quantifier)`

#### `Query._evaluate_as_nested_subquery_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L729-L746`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L729-L746) (18 LOC)

```python
def _evaluate_as_nested_subquery_(self, *, sources: OperationResult, evaluation_context: EvaluationContext) -> Iterator[OperationResult]
```

**Explanation:** Evaluate this query nested inside another query's evaluation, as a scope of its
own: it ignores *sources*, and its results are computed once per evaluation and
replayed to every outer row.

**Parameters:**
- `sources`: `OperationResult` — The bindings of the enclosing query.
- `evaluation_context`: `EvaluationContext` — The active evaluation context.

**Returns:** `Iterator[OperationResult]` — This query's results for the enclosing row.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `evaluation_context.subquery_result_cache.get_or_create`, `CachedResultStream`, `self._produce_results_`, `OperationResult`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.MatchedEntity._evaluate_as_nested_subquery_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:725 (Query._evaluate__)`

#### `Query._is_nested_subquery_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L748-L755`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L748-L755) (8 LOC)

```python
def _is_nested_subquery_(self, *, evaluation_context) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `evaluation_context` — The active evaluation context.

**Returns:** `bool` — Whether this compiled query is evaluating as a nested subquery rather than as the outermost query of the current evaluation. The first compiled query to evaluate claims the outermost role; any other is nested.

**Implementation Details:**
- Key calls: `evaluation_context.outermost_query.is_nested`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:719 (Query._evaluate__)`

#### `Query._produce_results_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L757-L777`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L757-L777) (21 LOC)

```python
def _produce_results_(self, *, sources: OperationResult) -> Iterator[OperationResult]
```

**Explanation:** Produce this product's results: the projected, result-mapped rows of its cartesian product.

**Parameters:**
- `sources`: `OperationResult` — The current bindings.

**Returns:** `Iterator[OperationResult]` — An iterator over the query's result rows.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._seen_results.clear`, `transformer.transform`, `self._get_operation_result_`, `self._apply_results_mapping_`, `self._evaluate_product_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:722 (Query._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:744 (Query._evaluate_as_nested_subquery_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1251 (MatchedEntity._evaluate_as_nested_subquery_)`

#### `Query._result_transformers_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L780-L805`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L780-L805) (26 LOC)

```python
@cached_property
def _result_transformers_(self) -> list[ResultTransformer]
```

**Explanation:** Cached property assembling the ordered post-processing pipeline (`list[ResultTransformer]`) applied to a query's produced rows. Prepends an `Ordering` transformer when `self._ordered_by_builder_` is configured and always appends a `Quantification` transformer configured with the quantifier type's explicit or default cardinality constraint.

**Returns:** `list[ResultTransformer]` — The ordered result-pipeline stages applied to this query's produced rows: ordering (when configured), then quantification. Inspectable as `_result_stages_`.

**Implementation Details:**
- Key calls: `transformers.append`, `Quantification`, `quantifier.type._default_constraint_`, `Ordering`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:772 (Query._produce_results_)`

#### `Query._result_stages_`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L808-L815`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L808-L815) (8 LOC)

```python
@property
def _result_stages_(self) -> list[ResultTransformer]
```

**Explanation:** Read-only property returning `self._expression_._result_transformers_`.

**Returns:** `list[ResultTransformer]` — The result-pipeline stages of this query's compiled product (ordering, quantification), so an inspector can identify how results are ordered and quantified without traversing or evaluating.

**Implementation Details:**
- Key calls: `self.build`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_eql/test_result_transformers.py:26 (test_result_stages_reports_the_quantifier_kind)`, `test/krrood_test/test_eql/test_result_transformers.py:32 (test_result_stages_reports_the_quantifier_kind)`, `test/krrood_test/test_eql/test_result_transformers.py:48 (test_result_stages_includes_an_ordering_stage_when_ordered)`, `test/krrood_test/test_eql/test_result_transformers.py:59 (test_result_stages_has_no_ordering_stage_when_unordered)`

#### `Query._result_is_false_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L817-L826`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L817-L826) (10 LOC)

```python
def _result_is_false_(self, *, result: OperationResult) -> bool
```

**Explanation:** A query's own binding is its selection rather than a truth claim, so selecting a
falsy value says nothing about whether the query was satisfied. A query applies
its conditions internally and yields only the results that satisfied them.

**Parameters:**
- `result`: `OperationResult` — A result this query produced.

**Returns:** `bool` — `False` always.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._result_is_false_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._result_is_false_`

#### `Query._get_operation_result_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L828-L839`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L828-L839) (12 LOC)

```python
def _get_operation_result_(self, *, child_result: OperationResult) -> OperationResult
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_result`: `OperationResult` — The child result to construct the operation result from.

**Returns:** `OperationResult` — The operation result.

**Implementation Details:**
- Key calls: `OperationResult`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.query.SetOf._get_operation_result_`, `krrood.entity_query_language.query.query.Entity._get_operation_result_`, `krrood.entity_query_language.query.query.MatchedEntity._get_operation_result_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:767 (Query._produce_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1154 (SetOf._get_operation_result_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1175 (Entity._get_operation_result_)`

#### `Query._where_expression_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L842-L846`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L842-L846) (5 LOC)

```python
@property
def _where_expression_(self) -> Where | None
```

**Explanation:** The built `Where` expression.

**Returns:** `Where | None` — Returns `self._where_builder_.expression if self._where_builder_ else None`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:234 (GroupedByBuilder.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:918 (Query.is_constrained_or_grouped)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:946 (QueryAssembler.inline_noun)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:872 (EQLTranslator._extract_dao_from_where_clause)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:875 (EQLTranslator._extract_dao_from_where_clause)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:916 (EQLTranslator._apply_clauses)` (+1 more)

#### `Query._having_expression_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L849-L853`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L849-L853) (5 LOC)

```python
@property
def _having_expression_(self) -> Having | None
```

**Explanation:** The built `Having` expression.

**Returns:** `Having | None` — Returns `self._having_builder_.expression if self._having_builder_ else None`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:920 (Query.is_constrained_or_grouped)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:203 (HavingAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:213 (HavingAssembler.clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:591 (QueryAssembler._for_each_header)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:524 (test_having_node_hierarchy)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:525 (test_having_node_hierarchy)`

#### `Query._grouped_by_expression_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L856-L862`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L856-L862) (7 LOC)

```python
@property
def _grouped_by_expression_(self) -> GroupedBy | None
```

**Explanation:** The built `GroupedDataSource` expression.

**Returns:** `GroupedBy | None` — Returns `self._grouped_by_builder_.expression if self._grouped_by_builder_ else None`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:922 (Query.is_constrained_or_grouped)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:81 (test_group_key_root_ids_are_the_keys_chain_roots)`, `test/krrood_test/test_eql/test_expression_structure.py:94 (test_aggregated_selections_excludes_group_keys)`

#### `Query._distinct_on_ids_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L865-L869`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L865-L869) (5 LOC)

```python
@cached_property
def _distinct_on_ids_(self) -> tuple[int, ...]
```

**Explanation:** Get the IDs of variables used for distinctness.

**Returns:** `tuple[int, ...]` — Returns `tuple((k._id_ for k in self._distinct_on))`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:895 (Query._update_res_with_distinct_on_variables_)`

#### `Query._get_distinct_results_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L871-L886`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L871-L886) (16 LOC)

```python
def _get_distinct_results_(self, *, results_gen: Iterator[OperationResult]) -> Iterator[OperationResult]
```

**Explanation:** Apply distinctness constraint to the query results.

**Parameters:**
- `results_gen`: `Iterator[OperationResult]` — Generator of results.

**Returns:** `Iterator[OperationResult]` — Generator of distinct results.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `copy`, `self._update_res_with_distinct_on_variables_`, `self._seen_results.check`, `self._seen_results.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:520 (Query.distinct)`

#### `Query._update_res_with_distinct_on_variables_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L888-L901`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L888-L901) (14 LOC)

```python
def _update_res_with_distinct_on_variables_(self, *, res: dict[int, Any])
```

**Explanation:** Update the result dictionary with values from distinct-on variables if
not already present.

**Parameters:**
- `res`: `dict[int, Any]` — The result dictionary to update.

**Implementation Details:**
- Key calls: `enumerate`, `self._distinct_on[i]._evaluate_`, `OperationResult`, `copy`, `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:882 (Query._get_distinct_results_)`

#### `Query._group_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L904-L910`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L904-L910) (7 LOC)

```python
@cached_property
def _group_(self) -> bool
```

**Explanation:** Cached property returning `len(self._aggregators_and_non_aggregators_in_selection_[0]) > 0 or self._grouped_by_builder_ is not None`.

**Returns:** `bool` — Whether the results should be grouped or not. Is true when an aggregator is selected.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:684 (Query._data_source_chain_head_)`

#### `Query.is_constrained_or_grouped`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L913-L923`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L913-L923) (11 LOC)

```python
@property
def is_constrained_or_grouped(self) -> bool
```

**Explanation:** Computes and returns the `is_constrained_or_grouped` value via `bool`.

**Returns:** `bool` — `True` when this query carries a `WHERE`, `HAVING`, or non-empty `GROUP BY` clause (i.e. it filters beyond its selection or groups results).

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:74 (is_collapsible_aggregation_subquery)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:76 (AggregationValueAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:382 (QueryPlanner._aggregation_data)`

#### `Query._aggregators_and_non_aggregators_in_selection_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L926-L959`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L926-L959) (34 LOC)

```python
@cached_property
def _aggregators_and_non_aggregators_in_selection_(self) -> tuple[list[Aggregator], list[Selectable]]
```

**Explanation:** Cached property that inspects `self._selected_variables_` recursively to separate `Aggregator` nodes from non-aggregated `Selectable` nodes. Traverses into `InstantiatedVariable._operation_children_`, skips `ExternallySetVariable` nodes whose `_domain_source_` is `DomainSource.DEDUCTION`, and returns `(aggregated_variables, non_aggregated_variables)` for `GROUP BY` validation and column projection.

**Returns:** `tuple[list[Aggregator], list[Selectable]]` — The aggregated and non-aggregated variables from the selected variables.

**Implementation Details:**
- Key calls: `_update_aggregated_and_non_aggregated_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:254 (GroupedByBuilder.assert_correct_selected_variables)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:317 (GroupedByBuilder.aggregators_and_non_aggregators)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:908 (Query._group_)`

##### `Query._aggregators_and_non_aggregators_in_selection_.<locals>._update_aggregated_and_non_aggregated_variables`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L935-L955`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L935-L955) (21 LOC)

```python
def _update_aggregated_and_non_aggregated_variables(variable_: SymbolicExpression)
```

**Explanation:** Update the aggregated and non-aggregated variable collections based
on the given variable.

**Parameters:**
- `variable_`: `SymbolicExpression` — The variable to check.

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `aggregated_variables.append`, `_update_aggregated_and_non_aggregated_variables`, `non_aggregated_variables.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_aggregators_and_non_aggregators_in_selection_` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Query.aggregated_selections`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L961-L974`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L961-L974) (14 LOC)

```python
def aggregated_selections(self, *, group_key_root_ids: set[uuid.UUID]) -> list[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `group_key_root_ids`: `set[uuid.UUID]` — The chain-root variable ids of the GROUP BY keys (see `krrood.entity_query_language.query.operations.GroupedBy.group_key_root_ids`).

**Returns:** `list[SymbolicExpression]` — The selected expressions aggregated over those keys — i.e. the selections that are not themselves group keys.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Overridden by: `krrood.entity_query_language.query.query.Entity.aggregated_selections`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1232 (Entity.aggregated_selections)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:95 (test_aggregated_selections_excludes_group_keys)`

#### `Query._apply_results_mapping_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L976-L994`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L976-L994) (19 LOC)

```python
def _apply_results_mapping_(self, *, results: Iterator[OperationResult]) -> Iterable[OperationResult]
```

**Explanation:** Process and transform an iterable of results based on predefined
mappings and ordering.

This method applies a sequence of result transformations defined
in the instance, using a series of mappings to modify the
results.

**Parameters:**
- `results`: `Iterator[OperationResult]` — An iterable containing dictionaries that represent the initial result set to be transformed.

**Returns:** `Iterable[OperationResult]` — An iterable containing dictionaries that represent the transformed data.

**Implementation Details:**
- Key calls: `result_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:768 (Query._produce_results_)`

#### `Query._as_embeddable_child_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L996-L1015`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L996-L1015) (20 LOC)

```python
def _as_embeddable_child_(self, *, parent: SymbolicExpression) -> SymbolicExpression
```

**Explanation:** Embed this query's compiled product when it becomes an operand of another expression.

The product is captured as it stands at embed time; because each rebuild produces a new
product rather than mutating the previous one, a later edit to this query cannot change the
already-embedded copy. The product shares this query's identifier, so a derived reference
(`query.name`) embedded over it resolves against the query's own results. While the product
is wiring itself during `_wire_in_place_` (`_building_`), its own in-place node is
returned.

**Parameters:**
- `parent`: `SymbolicExpression` — The expression about to take this query as a child.

**Returns:** `SymbolicExpression` — The compiled product to embed (or the in-place node during self-wiring).

**Implementation Details:**
- Key calls: `self.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._as_embeddable_child_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:471 (SymbolicExpression._update_children_)`

#### `Query._root_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1018-L1032`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1018-L1032) (15 LOC)

```python
@property
def _root_(self) -> SymbolicExpression
```

**Explanation:** Resolve the root through the compiled product.

A specification and its compiled product are different objects, so root-relative
resolution — `_conditions_root_`'s Filter-less fallback among it — must reach the
tree that is actually evaluated, the same delegation `_all_expressions_` and
`_descendants_` make.

**Returns:** `SymbolicExpression` — The root of the compiled product's tree.

**Implementation Details:**
- Key calls: `SymbolicExpression._root_.fget`, `self.build`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._root_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._root_`
- Test references: `test/krrood_test/test_eql/test_explanation.py:234 (test_query_root_resolves_to_the_evaluating_query_for_a_variable_reused_across_two_queries)`, `test/krrood_test/test_eql/test_explanation.py:302 (test_robust_monitoring_check.NonMonitoredVariable.__init__)`

#### `Query._conditions_root_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1035-L1045`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1035-L1045) (11 LOC)

```python
@property
def _conditions_root_(self) -> SymbolicExpression
```

**Explanation:** Resolve the conditions root within the compiled product, so rule definition (`__enter__`)
and conclusions attach to the node that is actually evaluated.

**Returns:** `SymbolicExpression` — The conditions root of the compiled product.

**Implementation Details:**
- Key calls: `SymbolicExpression._conditions_root_.fget`, `self.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 26)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._conditions_root_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:580 (Query.__enter__)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:680 (EQLTranslator.root_condition)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:526 (test_having_node_hierarchy)`, `test/krrood_test/test_eql/test_core/test_rule_tree_decomposition.py:67 (test_rule_conditions_keep_sibling_branches_of_each_kind_in_the_order_added)`, `test/krrood_test/test_eql/test_core/test_rules.py:68 (test_generate_drawers_from_direct_condition)`, `test/krrood_test/test_eql/test_core/test_rules.py:100 (test_conditions_root_resolves_for_a_condition_shared_by_two_queries)`, `test/krrood_test/test_eql/test_core/test_rules.py:125 (test_conditions_root_resolves_for_a_subexpression_shared_by_two_compound_conditions)` (+21 more)

#### `Query._all_expressions_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1048-L1060`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1048-L1060) (13 LOC)

```python
@property
def _all_expressions_(self) -> Iterator[SymbolicExpression]
```

**Explanation:** Traverse the whole node tree through the compiled product.

A specification holds only its selected variables and modifiers; the `where` / `having`
conditions (and the variables they introduce) live in the compiled product. Delegating the
traversal keeps the specification behaving like its product, so consumers that scan every node — for
example verbalization's referent disambiguation — also see condition-only referents.

**Returns:** `Iterator[SymbolicExpression]` — All nodes in the symbolic expression tree.

**Implementation Details:**
- Key calls: `SymbolicExpression._all_expressions_.fget`, `self.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._all_expressions_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:429 (QueryPlanner._discourse_root)`

#### `Query._descendants_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1063-L1077`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1063-L1077) (15 LOC)

```python
@property
def _descendants_(self) -> Iterator[SymbolicExpression]
```

**Explanation:** Traverse descendants through the compiled product.

A selected variable's own `_all_expressions_`/`_conditions_root_` reach this query
only indirectly, via `self._root_._descendants_` on the base class. Without this override
that walk sees only the specification's structural children (its selected variables), never the
`where` / `having` conditions, which live in the compiled product — so callers reaching
this query as a root through a plain child, rather than through the query object itself,
must get the same delegation as `_all_expressions_` and `_conditions_root_`.

**Returns:** `Iterator[SymbolicExpression]` — All descendants of this symbolic expression in children first, then depth-first by subtree order.

**Implementation Details:**
- Key calls: `SymbolicExpression._descendants_.fget`, `self.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._descendants_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:270 (ConditionEvaluation.from_condition)`

#### `Query._parent_[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1080-L1091`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1080-L1091) (12 LOC)

```python
@UnaryExpression._parent_.setter
def _parent_(self, parent: SymbolicExpression)
```

**Explanation:** Route parenting to the compiled product rather than to the specification node, building it first. The
`_building_` re-entrancy guard prevents recursion while a product instance wires itself
during `_wire_in_place_`.

**Parameters:**
- `parent`: `SymbolicExpression`

**Returns:** The parent symbolic expression of this expression.

**Implementation Details:**
- Key calls: `UnaryExpression._parent_.__set__`, `self.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 13, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._parent_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._parent_[setter]`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:474 (SymbolicExpression._update_children_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:190 (AbstractMatchExpression._root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:189 (AbstractMatchExpression._root_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:498 (Match._update_fields_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:965 (AttributeMatch.attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:992 (AttributeMatch._name_)` (+7 more)

#### `Query._invert_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1093-L1094`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1093-L1094) (2 LOC)

```python
def _invert_(self)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._invert_`):** Invert the symbolic expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `UnsupportedNegation`
- Raises: `UnsupportedNegation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._invert_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:294 (not_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:365 (ForAll._invert_)`

#### `Query._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1097-L1098`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1097-L1098) (2 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Read-only property returning `f"({', '.join((var._name_ for var in self._selected_variables_))})"`.

**Returns:** `str` — The name of this symbolic expression.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 5)
- Overrides: `krrood.entity_query_language.core.base_expressions.MultiArityExpression._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:418 (UnselectedQueryVariable.suggest_correction)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:1041 (AttributeMatch.name_from_variable_access_path)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:215 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:200 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:198 (QueryGraph.get_expression_name)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:335 (_get_satisfied_names)`, `test/krrood_test/test_eql/test_explanation.py:883 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:878 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:918 (test_query_graph_faded_subtree_propagation)`, `test/krrood_test/test_eql/test_explanation.py:982 (test_explanation_condition_graph_and_visualize)`

### Class `SetOf`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1102-L1160`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1102-L1160) | **Bases:** `Query` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 24 prod, 0 test

A query over a set of variables.

#### `SetOf.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1107-L1117`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1107-L1117) (11 LOC)

```python
def __getitem__(self, key: Any) -> CanBehaveLikeAVariable
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `key`: `Any` — The selected variable to name.

**Returns:** `CanBehaveLikeAVariable` — A symbolic reference to what a row of this query binds that variable to.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__getitem__`, `super`, `self._selection_named_by_`, `UnselectedQueryVariable`
- Raises: `UnselectedQueryVariable` (If the key is not one of the selected variables, since a row holds nothing else.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations.__getitem__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.mapped_variable.HasSymbolicOperations.__getitem__`

#### `SetOf._selection_indexed_by_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1119-L1130`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1119-L1130) (12 LOC)

```python
def _selection_indexed_by_(self, *, step: MappedVariable) -> Selectable | None
```

**Explanation:** Indexing a query over several variables by one of them names that variable, the
same way indexing one of the query's results does.

**Parameters:**
- `step`: `MappedVariable` — The first mapping a chain applies to this query.

**Returns:** `Selectable | None` — The selected variable that step indexes this query by, or `None` if the step is not an index.

**Implementation Details:**
- Key calls: `self._selection_named_by_`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.query.Query._selection_indexed_by_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.query.Query._selection_indexed_by_`

#### `SetOf._selection_named_by_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1132-L1146`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1132-L1146) (15 LOC)

```python
def _selection_named_by_(self, *, key: Any) -> Selectable | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `Any` — Something this query was indexed by.

**Returns:** `Selectable | None` — The selected variable it names, or `None` if it names none of them.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1115 (SetOf.__getitem__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1130 (SetOf._selection_indexed_by_)`

#### `SetOf._get_operation_result_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1148-L1160`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1148-L1160) (13 LOC)

```python
def _get_operation_result_(self, *, child_result: OperationResult) -> OperationResult
```

**Explanation:** Update the result bindings with this operation's bindings.

**Parameters:**
- `child_result`: `OperationResult` — The child result to construct the operation result from.

**Returns:** `OperationResult` — The operation result.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `UnificationDict`, `super()._get_operation_result_`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.query.Query._get_operation_result_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.query.Query._get_operation_result_`

### Class `Entity`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1164-L1232`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1164-L1232) | **Bases:** `Query[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 9 test

A query over a single variable.

#### `Entity._get_operation_result_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1169-L1179`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1169-L1179) (11 LOC)

```python
def _get_operation_result_(self, *, child_result: OperationResult) -> OperationResult
```

**Explanation:** Update the result bindings with this operation's bindings.

**Parameters:**
- `child_result`: `OperationResult` — The child result to construct the operation result from.

**Returns:** `OperationResult` — The operation result.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._get_operation_result_`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.query.Query._get_operation_result_`
- Overridden by: `krrood.entity_query_language.query.query.MatchedEntity._get_operation_result_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1260 (MatchedEntity._get_operation_result_)`

#### `Entity.selected_variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1182-L1183`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1182-L1183) (2 LOC)

```python
@property
def selected_variable(self)
```

**Explanation:** Convenience property returning the single selected expression `self._selected_variables_[0]` of an `Entity` query, or `None` if `_selected_variables_` is empty.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 12, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1177 (Entity._get_operation_result_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1199 (Entity._type__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1210 (Entity.selected_aggregator)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1225 (Entity.aggregated_selections)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:172 (InferencePlanner.can_handle)`

#### `Entity._type__`

- **Kind:** `cached_property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1186-L1202`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1186-L1202) (17 LOC)

```python
@cached_property
def _type__(self) -> type[T] | None
```

**Explanation:** A query over one variable stands for the value that variable takes, so it is of
that variable's type.

> **Note:** An `Attribute` reads its owning class off its child, so this is also
    what lets a chain taken from the query resolve its own type.

> **Warning:** A selection that is not a `Selectable` — a `Comparator`, an
    `Aggregator` — declares no `_type_`, and reading one off it would be
    captured as a symbolic attribute instead of raising, which reaches back into
    this query while it is still being built.

**Returns:** `type[T] | None`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.Selectable._type__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Selectable._type__`

#### `Entity.selected_aggregator`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1205-L1211`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1205-L1211) (7 LOC)

```python
@property
def selected_aggregator(self) -> Aggregator | None
```

**Explanation:** Read-only property returning `var if isinstance(var, Aggregator) else None`.

**Returns:** `Aggregator | None` — The `krrood.entity_query_language.operators.aggregators.Aggregator` this entity selects, or `None` when its selection is not an aggregator.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:42 (selected_aggregator)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:152 (ProbabilisticBackend._bare_average_selection)`

#### `Entity.aggregated_selections`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1213-L1232`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1213-L1232) (20 LOC)

```python
def aggregated_selections(self, *, group_key_root_ids: set[uuid.UUID]) -> list[SymbolicExpression]
```

**Explanation:** When the selection is an `InstantiatedVariable`, its aggregated
fields are the child variables not rooted in a group key; otherwise the
generic per-selection rule applies.

**Parameters:**
- `group_key_root_ids`: `set[uuid.UUID]` — The chain-root variable ids of the GROUP BY keys.

**Returns:** `list[SymbolicExpression]` — The selected expressions aggregated over those keys.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().aggregated_selections`, `super`, `isinstance`, `selected._child_variables_.values`, `chain_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.entity_query_language.query.query.Query.aggregated_selections`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:78 (GroupedByPlanner.plan)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:95 (test_aggregated_selections_excludes_group_keys)`, `test/krrood_test/test_eql/test_expression_structure.py:109 (test_entity_aggregated_selections_falls_back_to_generic_for_plain_selection)`

### Class `MatchedEntity`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1236-L1262`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1236-L1262) | **Bases:** `Entity[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 0 test

The query a `krrood.entity_query_language.query.match.Match` stands for.
Nested in another query, it is evaluated under that query's bindings and passes its
own on, so a variable that occurs both inside and outside of it takes one value per
row.

#### `MatchedEntity._evaluate_as_nested_subquery_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1244-L1251`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1244-L1251) (8 LOC)

```python
def _evaluate_as_nested_subquery_(self, *, sources: OperationResult, evaluation_context: EvaluationContext) -> Iterator[OperationResult]
```

**Explanation:** Evaluate this query under *sources*, unlike
`Query._evaluate_as_nested_subquery_`.

**Parameters:**
- `sources`: `OperationResult` — The bindings of the enclosing query.
- `evaluation_context`: `EvaluationContext` — The active evaluation context.

**Returns:** `Iterator[OperationResult]` — This query's results for the enclosing row.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._produce_results_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.query.Query._evaluate_as_nested_subquery_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.query.Query._evaluate_as_nested_subquery_`

#### `MatchedEntity._get_operation_result_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:L1253-L1262`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query.py#L1253-L1262) (10 LOC)

```python
def _get_operation_result_(self, *, child_result: OperationResult) -> OperationResult
```

**Explanation:** Keep every binding of *child_result* besides the one
`Entity._get_operation_result_` gives.

**Parameters:**
- `child_result`: `OperationResult`

**Returns:** `OperationResult` — Returns `operation_result`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._get_operation_result_`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.query.Entity._get_operation_result_, krrood.entity_query_language.query.query.Query._get_operation_result_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.query.Entity._get_operation_result_`, `krrood.entity_query_language.query.query.Query._get_operation_result_`
