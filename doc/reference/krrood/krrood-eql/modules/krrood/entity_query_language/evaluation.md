[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.evaluation`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py) (351 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 2 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements the aspect-oriented evaluation observer layer and standalone condition diagnostics: `EvaluationTracker` (recording visited expression IDs), `SatisfiedConditionTracker` (computing satisfied condition IDs via `is_condition_participant`), `InferenceRecorder` (registering provenance explanations for newly constructed `Symbol` instances), `ConditionEvaluation` (splitting satisfied vs falsified atomic statements), and the authoritative `create_default_evaluation_context` factory.

> **Module docstring:** Evaluation context and observer system for the Entity Query Language.

This module provides an aspect-oriented mechanism for hooking into the evaluation
pipeline without polluting the core evaluation methods.

## Contents

- **Top-Level Functions:** [`is_condition_participant`](#is_condition_participant), [`create_default_evaluation_context`](#create_default_evaluation_context)
- **Classes:** [`EvaluationTracker`](#class-evaluationtracker) (2 methods), [`SatisfiedConditionTracker`](#class-satisfiedconditiontracker) (3 methods), [`InferenceRecorder`](#class-inferencerecorder) (1 methods), [`ConditionEvaluation`](#class-conditionevaluation) (4 methods)

## Top-Level Functions

### `is_condition_participant`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L46-L75`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L46-L75) (30 LOC)

```python
def is_condition_participant(expression: SymbolicExpression, parent: SymbolicExpression | None=None) -> bool
```

**Explanation:** Determines whether `expression` participates in boolean condition evaluation for explanation and satisfaction tracking. Returns `True` immediately for `Comparator`, `Predicate`, or `LogicalOperator` nodes; otherwise checks whether an explicit `parent` (taking precedence during graph walks), the active `EvaluationContext`'s `truth_value_operator_children` set, or the structural `expression._parent_` is a `TruthValueOperator`.

**Contract (Docstring):** Check whether the expression participates in condition evaluation.

**Parameters:**
- `expression`: `SymbolicExpression` — The symbolic expression to test.
- `parent`: `SymbolicExpression | None` = `None` — The parent relevant to the caller's own traversal, when the caller already knows it (for example a graph walk that reached *expression* through one of its own children edges). Takes precedence over both of the fallbacks below.

**Returns:** `bool` — `True` if *expression* is a `krrood.entity_query_language.operators.comparator.Comparator`, `krrood.entity_query_language.predicate.Predicate`, or `krrood.entity_query_language.operators.core_logical_operators.LogicalOperator`, or if it was evaluated (or, per *parent*, reached) as a direct child of a `krrood.entity_query_language.core.base_expressions.TruthValueOperator`.

**Implementation Details:**
- Key calls: `isinstance`, `evaluation_context.is_child_of_truth_value_operator`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:371 (monitoring_target_functions)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:173 (SatisfiedConditionTracker.on_conclusions_processed)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:57 (_is_faded_gate)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:891 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:958 (test_query_graph_satisfaction_colors_all_satisfied)`

### `create_default_evaluation_context`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L327-L351`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L327-L351) (25 LOC)

```python
def create_default_evaluation_context() -> EvaluationContext
```

**Explanation:** Authoritative factory constructing a standard `EvaluationContext` equipped with the three default observers: `EvaluationTracker`, `SatisfiedConditionTracker`, and `InferenceRecorder`. If another `EvaluationContext` is already active in the current `contextvars` scope, it inherits `current_context.term_reader` so nested evaluations read ground terms from the same state snapshot.

**Contract (Docstring):** Create an `EvaluationContext` populated with the standard set of observers.

This is the authoritative factory for evaluation contexts used during normal query
evaluation.  Callers that need custom observer configurations should construct an
`EvaluationContext` directly rather than calling this function.

**Returns:** `EvaluationContext` — A new `EvaluationContext` with `EvaluationTracker`, `SatisfiedConditionTracker`, and `InferenceRecorder` observers attached. It reads ground terms with the current context's `EvaluationContext.term_reader`, so an evaluation started from inside another one reads the same values.

**Implementation Details:**
- Key calls: `get_evaluation_context`, `EvaluationContext`, `EvaluationTracker`, `SatisfiedConditionTracker`, `InferenceRecorder`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:110 (evaluate_with_confidence_guard)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:634 (SymbolicExpression._create_new_context_and_evaluate_)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:252 (ConditionEvaluation.from_condition)`

## Classes

### Class `EvaluationTracker`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L78-L111`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L78-L111) | **Bases:** `EvaluationObserver` | **Class references:** 5 prod, 0 test

Observer that tracks which expressions were evaluated and stamps the cumulative set
on each OperationResult.

Maintains a cumulative set of expression IDs in the evaluation context, adding each
expression's ID on `on_evaluate_enter`. On `on_result_yielded`,
snapshots the current set onto the result as `evaluated_expression_ids`.

This tracking is the foundation for distinguishing evaluated-from-skipped logical
operators (for example, short-circuited OR/AND branches) in inference explanations.

#### `EvaluationTracker.on_evaluate_enter`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L91-L102`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L91-L102) (12 LOC)

```python
def on_evaluate_enter(self, *, expression, sources)
```

**Explanation:** Evaluation-context observer hook called whenever an expression starts evaluating. If an `EvaluationContext` is active, it records `expression._id_` in `evaluation_context.evaluated_expression_ids` and merges any previously evaluated expression IDs carried forward in `sources.evaluated_expression_ids`.

**Inherited Contract (`krrood.entity_query_language.evaluation_context.EvaluationObserver.on_evaluate_enter`):** Called when entering an expression's _evaluate_ method.

**Parameters:**
- `expression`
- `sources`

**Implementation Details:**
- Key calls: `isinstance`, `evaluation_context.evaluated_expression_ids.merge`, `evaluation_context.evaluated_expression_ids.record`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.evaluation_context.EvaluationObserver.on_evaluate_enter`
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:364 (monitoring_target_functions)`

#### `EvaluationTracker.on_result_yielded`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L104-L111`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L104-L111) (8 LOC)

```python
def on_result_yielded(self, *, expression, result)
```

**Explanation:** Evaluation-context observer hook called each time an expression yields an `OperationResult`. When `result.evaluated_expression_ids` has not yet been populated, it attaches an immutable snapshot of `evaluation_context.evaluated_expression_ids` so downstream explanations know which AST nodes executed to produce the result.

**Inherited Contract (`krrood.entity_query_language.evaluation_context.EvaluationObserver.on_result_yielded`):** Called for each OperationResult yielded from _evaluate_.

**Parameters:**
- `expression`
- `result`

**Implementation Details:**
- Key calls: `evaluation_context.evaluated_expression_ids.snapshot`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.evaluation_context.EvaluationObserver.on_result_yielded`
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:365 (monitoring_target_functions)`

### Class `SatisfiedConditionTracker`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L114-L179`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L114-L179) | **Bases:** `EvaluationObserver` | **Class references:** 5 prod, 0 test

Observer that tracks which condition expressions were satisfied during a single
evaluation pass.

Records truth values on `on_result_yielded` and populates
`result.satisfied_condition_ids` at the conditions root after all conditions have
been evaluated.

#### `SatisfiedConditionTracker.on_evaluate_enter`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L124-L133`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L124-L133) (10 LOC)

```python
def on_evaluate_enter(self, *, expression, sources)
```

**Explanation:** Observer hook that restores `evaluation_context.satisfied_condition_ids` from `sources.satisfied_condition_ids` when entering an expression with an incoming `OperationResult` that already carries satisfied-condition provenance from an upstream branch.

**Inherited Contract (`krrood.entity_query_language.evaluation_context.EvaluationObserver.on_evaluate_enter`):** Called when entering an expression's _evaluate_ method.

**Parameters:**
- `expression`
- `sources`

**Implementation Details:**
- Key calls: `isinstance`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.evaluation_context.EvaluationObserver.on_evaluate_enter`
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:367 (monitoring_target_functions)`

#### `SatisfiedConditionTracker.on_result_yielded`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L135-L141`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L135-L141) (7 LOC)

```python
def on_result_yielded(self, *, expression, result)
```

**Explanation:** Observer hook that copies the active `evaluation_context.satisfied_condition_ids` onto `result.satisfied_condition_ids` whenever the context has recorded satisfied conditions and the yielded `OperationResult` does not already carry its own set.

**Inherited Contract (`krrood.entity_query_language.evaluation_context.EvaluationObserver.on_result_yielded`):** Called for each OperationResult yielded from _evaluate_.

**Parameters:**
- `expression`
- `result`

**Implementation Details:**
- Key calls: `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.evaluation_context.EvaluationObserver.on_result_yielded`
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:368 (monitoring_target_functions)`

#### `SatisfiedConditionTracker.on_conclusions_processed`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L143-L179`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L143-L179) (37 LOC)

```python
def on_conclusions_processed(self, *, expression, result)
```

**Explanation:** Computes and stores the `OrderedSet` of satisfied condition node IDs once evaluation completes at the active conditions root. It short-circuits if the active pass has no condition (`not has_condition`) or if `result.is_false`, then iterates over `evaluation_context.evaluated_expression_ids`, resolves each node via `expression._get_expression_by_id_`, filters to `is_condition_participant(...)`, and records those whose bound value in `result.bindings` is truthy (short-circuited branches have no binding and are excluded).

**Contract (Docstring):** Record on *result* which of this pass's conditions were satisfied.

**Parameters:**
- `expression` — The pass's active conditions root.
- `result` — The result whose conclusions were just processed.

**Implementation Details:**
- Key calls: `expression._get_expression_by_id_`, `is_condition_participant`, `result.bindings.get`, `satisfied.add`, `OrderedSet`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.evaluation_context.EvaluationObserver.on_conclusions_processed`
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:369 (monitoring_target_functions)`

### Class `InferenceRecorder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L182-L212`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L182-L212) | **Bases:** `EvaluationObserver` | **Class references:** 3 prod, 0 test

Observer that records inferred instances for later explanation.

Attaches an `krrood.entity_query_language.explanation.explanation.InferenceExplanation`
to each newly inferred `krrood.symbol_graph.symbol_graph.Symbol` instance so that
callers can retrieve it via
`krrood.entity_query_language.explanation.explanation.explain_inference`.

#### `InferenceRecorder.on_result_yielded`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L192-L212`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L192-L212) (21 LOC)

```python
def on_result_yielded(self, *, expression, result)
```

**Explanation:** Observer hook that captures inference provenance whenever a monitored `InstantiatedVariable` (excluding `Query` subclasses like `Entity` and `SetOf`, which only project bindings) yields a newly constructed instance bound under `expression._id_`. Lazily imports and calls `register_inference(result.bindings[expression._id_], expression, result)` to avoid a load-time import cycle with `explanation.py` and `query_graph.py`.

**Inherited Contract (`krrood.entity_query_language.evaluation_context.EvaluationObserver.on_result_yielded`):** Called for each OperationResult yielded from _evaluate_.

**Parameters:**
- `expression`
- `result`

**Implementation Details:**
- Key calls: `register_inference`, `isinstance`, `monitored.is_monitored`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.evaluation_context.EvaluationObserver.on_result_yielded`
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:370 (monitoring_target_functions)`

### Class `ConditionEvaluation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L216-L324`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L216-L324) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 7 test

One evaluation of a condition: whether it holds, and which of its statements hold.

The statements of a condition are the condition itself and every condition evaluated
within it, except conjunctions, disjunctions and anything inside a negation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `SymbolicExpression` | *(required)* | The evaluated condition. |
| `results` | `list[OperationResult]` | *(required)* | The results the condition yielded. |
| `statement_results` | `list[OperationResult]` | *(required)* | The results of the statements of `condition`, in the order they were evaluated. |

#### `ConditionEvaluation.from_condition`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L241-L288`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L241-L288) (48 LOC)

```python
@classmethod
def from_condition(cls, *, condition: ConditionType, state: TermReader | None=None) -> Self
```

**Explanation:** Evaluates a standalone `condition` (promoting plain booleans via `SymbolicExpression._as_operand_`) inside a fresh default `EvaluationContext` (with optional custom `state` `TermReader`) and builds a `ConditionEvaluation` trace. It flattens every `result.result_chain` into evaluation `steps`, identifies all descendants inside `Not` subtrees (`negated_ids`), and filters `statement_results` to atomic non-`AND`/`OR` statements outside negations that are either the condition root or direct children of truth-value operators.

**Parameters:**
- `condition`: `ConditionType` — The condition to evaluate; a plain boolean is evaluated as the literal it stands for.
- `state`: `TermReader | None` = `None` — What the evaluation reads ground terms with; as the current evaluation does when omitted.

**Returns:** `Self` — The evaluation of *condition*.

**Implementation Details:**
- Key calls: `cls`, `isinstance`, `evaluation_context.is_child_of_truth_value_operator`, `list`, `symbolic_condition._evaluate_in_new_context_`, `create_default_evaluation_context`, `SymbolicExpression._as_operand_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:871 (get_false_statements)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:886 (get_true_statements)`, `krrood/krrood-planning/src/krrood/planning/state.py:189 (State.apply_action)`
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:237 (test_a_conjunction_whose_conjunct_fails_is_not_satisfied)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:256 (test_a_disjunction_with_a_false_disjunct_is_satisfied)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:276 (test_a_condition_is_evaluated_in_the_given_state)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:275 (test_a_condition_is_evaluated_in_the_given_state)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:311 (test_a_boolean_condition_is_satisfied_when_it_is_true)` (+1 more)

#### `ConditionEvaluation.is_satisfied`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L291-L296`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L291-L296) (6 LOC)

```python
@cached_property
def is_satisfied(self) -> bool
```

**Explanation:** Cached property returning `any((result.is_true for result in self.results))`.

**Returns:** `bool` — Whether `condition` held for at least one of the values it was evaluated on.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 27)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/state.py:192 (State.apply_action)`
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:239 (test_a_conjunction_whose_conjunct_fails_is_not_satisfied)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:258 (test_a_disjunction_with_a_false_disjunct_is_satisfied)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:276 (test_a_condition_is_evaluated_in_the_given_state)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:275 (test_a_condition_is_evaluated_in_the_given_state)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:311 (test_a_boolean_condition_is_satisfied_when_it_is_true)` (+22 more)

#### `ConditionEvaluation.true_statements`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L299-L309`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L299-L309) (11 LOC)

```python
@cached_property
def true_statements(self) -> list[SymbolicExpression]
```

**Explanation:** Cached property returning `list(held.values())`.

**Returns:** `list[SymbolicExpression]` — The statements that held for at least one of the values they were evaluated on.

**Implementation Details:**
- Key calls: `list`, `held.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:318 (ConditionEvaluation.false_statements)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:886 (get_true_statements)`
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:243 (test_a_conjunction_whose_conjunct_fails_is_not_satisfied)`

#### `ConditionEvaluation.false_statements`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:L312-L324`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py#L312-L324) (13 LOC)

```python
@cached_property
def false_statements(self) -> list[SymbolicExpression]
```

**Explanation:** Cached property returning `list(never_held.values())`.

**Returns:** `list[SymbolicExpression]` — The statements that held for none of the values they were evaluated on. In a conjunction that is the first conjunct that could not hold together with the conjuncts before it.

**Implementation Details:**
- Key calls: `list`, `never_held.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:871 (get_false_statements)`, `krrood/krrood-planning/src/krrood/planning/state.py:194 (State.apply_action)`
- Test references: `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:240 (test_a_conjunction_whose_conjunct_fails_is_not_satisfied)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:259 (test_a_disjunction_with_a_false_disjunct_is_satisfied)`, `test/krrood_test/test_eql/test_core/test_conditioned_statements.py:321 (test_a_false_boolean_condition_is_its_own_false_statement)`
