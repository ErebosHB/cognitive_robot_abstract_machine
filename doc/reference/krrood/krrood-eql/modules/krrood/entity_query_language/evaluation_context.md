[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.evaluation_context`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py) (516 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 7 classes, 2 top-level functions, 26 total functions/methods (26 active, 0 test-only, 0 unreferenced)

## Overview

Provides thread- and coroutine-safe `contextvars`-backed evaluation state (`EvaluationContext`, `get_evaluation_context`, `set_evaluation_context`) and the `EvaluationObserver` interface, decoupled from `evaluation.py` to avoid circular imports with `core/base_expressions.py`. Coordinates `ActiveConditionsRoot`, `TruthValueOperatorChildren`, `EvaluatedExpressionIds`, `OutermostQuery`, `SubqueryResultCache`, and `TermReader` scoping across nested evaluations.

> **Module docstring:** Evaluation context and observer protocol for the Entity Query Language.

Extracted into its own module so that `core.base_expressions` can import the
context infrastructure without pulling in the full `evaluation` module and the
circular dependency chain it carries.

## Contents

- **Top-Level Functions:** [`get_evaluation_context`](#get_evaluation_context), [`set_evaluation_context`](#set_evaluation_context)
- **Classes:** [`EvaluationObserver`](#class-evaluationobserver) (4 methods), [`ActiveConditionsRoot`](#class-activeconditionsroot) (2 methods), [`TruthValueOperatorChildren`](#class-truthvalueoperatorchildren) (2 methods), [`EvaluatedExpressionIds`](#class-evaluatedexpressionids) (4 methods), [`OutermostQuery`](#class-outermostquery) (1 methods), [`SubqueryResultCache`](#class-subqueryresultcache) (1 methods), [`EvaluationContext`](#class-evaluationcontext) (10 methods)

## Top-Level Functions

### `get_evaluation_context`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L41-L45`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L41-L45) (5 LOC)

```python
def get_evaluation_context() -> EvaluationContext | None
```

**Explanation:** Returns the `EvaluationContext` currently bound to the module-level `contextvars.ContextVar` (`_evaluation_context_var`), or `None` when invoked outside an active EQL evaluation.

**Returns:** `EvaluationContext | None` — The current `EvaluationContext`, or `None` if called outside an active evaluation.

**Implementation Details:**
- Key calls: `_evaluation_context_var.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 17, dynamic: 0, tests: 11)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:109 (evaluate_with_confidence_guard)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:389 (SymbolicExpression._true_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:605 (SymbolicExpression._evaluate_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:766 (SymbolicExpression._evaluate_conclusions_and_update_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:950 (SymbolicExpression._evaluation_root_query_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:998 (SymbolicExpression._evaluation_scoped_expression_index_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1068 (SymbolicExpression._subtree_contains_)` (+11 more)
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:28 (test_structural_cache_never_strongly_references_expressions.capture_context)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:55 (test_evaluation_releases_its_context_when_it_finishes)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:72 (test_suspended_evaluation_does_not_leave_its_context_set)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:85 (test_resumed_evaluation_sees_its_own_context_on_every_result.capture_context)`, `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:109 (test_interleaved_evaluations_of_one_query_each_keep_their_own_context.capture_context)` (+6 more)

### `set_evaluation_context`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L48-L58`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L48-L58) (11 LOC)

```python
def set_evaluation_context(evaluation_context: EvaluationContext | None)
```

**Explanation:** Binds `evaluation_context` (or `None` to clear it) into `_evaluation_context_var` and returns the `contextvars.Token` needed to restore the previous context cleanly via `_evaluation_context_var.reset(token)`. Used internally and by cross-package custom evaluators managing evaluation scopes.

**Contract (Docstring):** Set or clear the current evaluation context and return the reset token.

**Parameters:**
- `evaluation_context`: `EvaluationContext | None` — The context to set, or `None` to clear.

**Returns:** A `contextvars.Token` that can be passed to `contextvars.ContextVar.reset` to restore the previous value.

**Implementation Details:**
- Key calls: `_evaluation_context_var.set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:115 (evaluate_with_confidence_guard)`, `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:119 (evaluate_with_confidence_guard)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:248 (apply_monitoring_level)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:394 (EvaluationContext.as_current)`

## Classes

### Class `EvaluationObserver`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L61-L90`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L61-L90) | **Bases:** `ABC` | **Class references:** 7 prod, 0 test

Observer for evaluation events in the EQL evaluation pipeline.

#### `EvaluationObserver.on_evaluate_enter`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L66-L71`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L66-L71) (6 LOC)

```python
def on_evaluate_enter(self, *, expression: SymbolicExpression, sources: OperationResult | None=None) -> None
```

**Explanation:** Called when entering an expression's _evaluate_ method.

**Parameters:**
- `expression`: `SymbolicExpression`
- `sources`: `OperationResult | None` = `None`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.evaluation.EvaluationTracker.on_evaluate_enter`, `krrood.entity_query_language.evaluation.SatisfiedConditionTracker.on_evaluate_enter`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:477 (EvaluationContext.on_evaluate_enter)`

#### `EvaluationObserver.on_evaluate_exit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L73-L76`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L73-L76) (4 LOC)

```python
def on_evaluate_exit(self, *, expression: SymbolicExpression) -> None
```

**Explanation:** Called when exiting an expression's _evaluate_ method.

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:486 (EvaluationContext.on_evaluate_exit)`

#### `EvaluationObserver.on_result_yielded`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L78-L83`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L78-L83) (6 LOC)

```python
def on_result_yielded(self, *, expression: SymbolicExpression, result: OperationResult) -> None
```

**Explanation:** Called for each OperationResult yielded from _evaluate_.

**Parameters:**
- `expression`: `SymbolicExpression`
- `result`: `OperationResult`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.evaluation.EvaluationTracker.on_result_yielded`, `krrood.entity_query_language.evaluation.SatisfiedConditionTracker.on_result_yielded`, `krrood.entity_query_language.evaluation.InferenceRecorder.on_result_yielded`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:501 (EvaluationContext.on_result_yielded)`

#### `EvaluationObserver.on_conclusions_processed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L85-L90`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L85-L90) (6 LOC)

```python
def on_conclusions_processed(self, *, expression: SymbolicExpression, result: OperationResult) -> None
```

**Explanation:** Called after _evaluate_conclusions_and_update_bindings_ completes.

**Parameters:**
- `expression`: `SymbolicExpression`
- `result`: `OperationResult`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `experiments.confidence_aware_eql.confidence_guard.ConfidenceGuardObserver.on_conclusions_processed`, `krrood.entity_query_language.evaluation.SatisfiedConditionTracker.on_conclusions_processed`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:516 (EvaluationContext.on_conclusions_processed)`

### Class `ActiveConditionsRoot`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L94-L134`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L94-L134) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Tracks which node is the active conditions root for the current evaluation pass.

A node reused as the condition of more than one `Filter` has no single correct
"root" — the right answer depends on which evaluation is currently running, not on
the node's construction history. The first node to set this during a pass wins;
nested evaluations within the same pass never reassign it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_root_id` | `uuid.UUID \| None` | `field(default=None, init=False)` | Identifier of the active root, or `None` before one has been set this pass. |
| `has_condition` | `bool` | `field(default=False, init=False)` | Whether the active root came from a genuine `Filter`, rather than the Filter-less fallback to the evaluation's own starting expression. |

#### `ActiveConditionsRoot.set_active_root_if_not_set`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L115-L130`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L115-L130) (16 LOC)

```python
def set_active_root_if_not_set(self, *, root: SymbolicExpression, has_condition: bool) -> None
```

**Explanation:** Records `root._id_` and its `has_condition` boolean on the active evaluation pass if no root has been latched yet (`self._root_id is None`). Latching the root once at evaluation entry resolves ambiguity when a shared condition node belongs to multiple `Filter` graphs, ensuring conclusions and satisfaction tracking fire strictly for the outer running query.

**Contract (Docstring):** Set *root* as the active conditions root for this pass, unless one is already
set.

**Parameters:**
- `root`: `SymbolicExpression` — The node to set, normally `originating_expression._conditions_root_`.
- `has_condition`: `bool` — Whether *root* came from a genuine `Filter`, recorded so that it need not be recomputed later in the pass from a node that may itself be shared and structurally ambiguous.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._root_id`, `self.has_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_guard.py:112 (evaluate_with_confidence_guard)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:651 (SymbolicExpression._evaluate_in_new_context_)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context.py:36 (test_active_conditions_root_keeps_the_first_node_set_and_ignores_later_ones)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:37 (test_active_conditions_root_keeps_the_first_node_set_and_ignores_later_ones)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:54 (test_active_conditions_root_resolves_by_what_was_set_not_by_construction_order)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:62 (test_active_conditions_root_has_condition_when_set_with_a_genuine_filter)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:76 (test_active_conditions_root_has_no_condition_when_set_without_a_filter)`

#### `ActiveConditionsRoot.is_active_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L132-L134`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L132-L134) (3 LOC)

```python
def is_active_root(self, *, node: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `SymbolicExpression`

**Returns:** `bool` — `True` if *node* is the active conditions root for this pass.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:735 (SymbolicExpression._results_with_conclusion_variables_bound_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:768 (SymbolicExpression._evaluate_conclusions_and_update_bindings_)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context.py:39 (test_active_conditions_root_keeps_the_first_node_set_and_ignores_later_ones)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:40 (test_active_conditions_root_keeps_the_first_node_set_and_ignores_later_ones)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:51 (test_active_conditions_root_resolves_by_what_was_set_not_by_construction_order)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:55 (test_active_conditions_root_resolves_by_what_was_set_not_by_construction_order)`

### Class `TruthValueOperatorChildren`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L138-L167`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L138-L167) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Tracks which nodes were evaluated as a direct child of a
`krrood.entity_query_language.core.base_expressions.TruthValueOperator` during
the current evaluation pass.

Whether a node counts as a condition participant depends on which parent evaluated it
in this pass, not on the node's construction history: a node reused elsewhere in the
`krrood.entity_query_language.core.base_expressions.SymbolicExpression`'s own
directed acyclic graph of parents keeps a structural parent per position, but only
the first-ever attachment is its primary `_parent_`, which may belong to an
unrelated position. Recording the dynamic, per-pass parent here instead of reading
the node's primary `_parent_` avoids that ambiguity.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_ids` | `set[uuid.UUID]` | `field(default_factory=set, init=False)` | Identifiers of the nodes evaluated as a direct child of a `TruthValueOperator` so far this pass. |

#### `TruthValueOperatorChildren.record`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L159-L164`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L159-L164) (6 LOC)

```python
def record(self, *, expression_id: uuid.UUID) -> None
```

**Explanation:** Record *expression_id* as evaluated as a direct child of a
`TruthValueOperator` during the current pass.

**Parameters:**
- `expression_id`: `uuid.UUID`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._ids.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:1416 (TruthValueOperator._evaluate_child_as_condition_)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:126 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:143 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:92 (test_is_child_of_truth_value_operator_reflects_only_recorded_nodes)`, `test/living_worlds.py:209 (LivingWorlds.create_and_record)`

#### `TruthValueOperatorChildren.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L166-L167`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L166-L167) (2 LOC)

```python
def __contains__(self, expression_id: uuid.UUID) -> bool
```

**Explanation:** Implements `expression_id in tracker` membership checks against `self._ids`. Used by `EvaluationContext.is_child_of_truth_value_operator` to identify expressions evaluated in a boolean condition slot.

**Parameters:**
- `expression_id`: `uuid.UUID`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `EvaluatedExpressionIds`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L171-L214`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L171-L214) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Tracks every expression id evaluated so far during the current evaluation pass.

Used to distinguish evaluated-from-skipped logical operators (for example, short-
circuited OR/AND branches) when building inference explanations.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_ids` | `OrderedSet` | `field(default_factory=OrderedSet, init=False)` | The expression ids recorded as evaluated so far this pass. |
| `_snapshot` | `tuple[int, OrderedSet] \| None` | `field(default=None, init=False)` | Cached `(length, snapshot)` pair.  The id set is append-only, so its length is a valid version key: a snapshot taken while the set has a given length is reused instead of copying the whole set again. |

#### `EvaluatedExpressionIds.record`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L192-L196`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L192-L196) (5 LOC)

```python
def record(self, *, expression_id: uuid.UUID) -> None
```

**Explanation:** Record *expression_id* as evaluated during the current pass.

**Parameters:**
- `expression_id`: `uuid.UUID`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._ids.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:95 (EvaluationTracker.on_evaluate_enter)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:126 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_probabilistic_models_test/test_tensorized/test_recorded_training_steps.py:143 (test_recording_a_step_survives_a_collection_that_frees_another_recorded_step)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:128 (test_evaluated_expression_ids_records_and_iterates)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:129 (test_evaluated_expression_ids_records_and_iterates)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:136 (test_evaluated_expression_ids_merges_ids_from_another_set)` (+5 more)

#### `EvaluatedExpressionIds.merge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L198-L203`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L198-L203) (6 LOC)

```python
def merge(self, *, other: OrderedSet) -> None
```

**Explanation:** Merge *other* into the recorded ids (for example, ids evaluated by an earlier
stage of the same result chain).

**Parameters:**
- `other`: `OrderedSet`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._ids.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:100 (EvaluationTracker.on_evaluate_enter)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context.py:139 (test_evaluated_expression_ids_merges_ids_from_another_set)`

#### `EvaluatedExpressionIds.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L205-L206`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L205-L206) (2 LOC)

```python
def __iter__(self) -> Iterator[uuid.UUID]
```

**Explanation:** Returns an iterator over the recorded `uuid.UUID` expression identifiers in `self._ids`, preserving evaluation order for `SatisfiedConditionTracker` and trace inspection.

**Returns:** `Iterator[uuid.UUID]`

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EvaluatedExpressionIds.snapshot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L208-L214`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L208-L214) (7 LOC)

```python
def snapshot(self) -> OrderedSet
```

**Explanation:** when the set has not grown since it was last taken.

**Returns:** `OrderedSet` — An immutable snapshot of the ids recorded so far, reusing the cached one

**Implementation Details:**
- Mutates state: `self._snapshot`
- Key calls: `OrderedSet`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:110 (EvaluationTracker.on_result_yielded)`
- Test references: `test/cramph_test/test_statechart/test_state_history_observers.py:491 (test_a_state_snapshot_reads_its_values_against_the_same_statechart)`, `test/cramph_test/test_statechart/test_state_history_observers.py:504 (test_a_state_snapshot_keeps_its_values_when_the_state_changes)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:149 (test_evaluated_expression_ids_snapshot_reflects_recorded_ids)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:162 (test_evaluated_expression_ids_snapshot_is_reused_while_set_is_unchanged)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:163 (test_evaluated_expression_ids_snapshot_is_reused_while_set_is_unchanged)` (+2 more)

### Class `OutermostQuery`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L218-L246`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L218-L246) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 4 test

Tracks which compiled query node is the outermost query for the current evaluation
pass.

A query node is the scope that isolates a nested subquery from its surrounding
bindings. The first compiled query node to evaluate during a pass is the outermost
one; any other compiled query node that evaluates during the same pass is nested
inside it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `SymbolicExpression \| None` | `field(default=None, init=False)` | The compiled query node holding the outermost role, or `None` before any node takes it. |

#### `OutermostQuery.is_nested`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L235-L246`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L235-L246) (12 LOC)

```python
def is_nested(self, *, query: SymbolicExpression) -> bool
```

**Explanation:** Record *query* as the outermost query if none is recorded yet, then report
whether *query* is nested inside some other, already-recorded outermost query.

**Parameters:**
- `query`: `SymbolicExpression` — The compiled query node.

**Returns:** `bool` — Whether *query* is a nested subquery (`True`) or the outermost query (`False`).

**Implementation Details:**
- Mutates state: `self.node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:755 (Query._is_nested_subquery_)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context.py:105 (test_outermost_query_keeps_the_first_query_and_reports_it_as_not_nested)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:114 (test_outermost_query_reports_a_later_different_query_as_nested)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:116 (test_outermost_query_reports_a_later_different_query_as_nested)`

### Class `SubqueryResultCache`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L250-L276`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L250-L276) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Caches an uncorrelated subquery's result stream per query node for one evaluation
pass.

So a subquery reached from many outer rows is computed once and its cached stream is
replayed to each of them, instead of recomputing it on every outer row.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_streams` | `dict[uuid.UUID, Any]` | `field(default_factory=dict, init=False)` | Cached result stream keyed by the compiled query node's identifier. |

#### `SubqueryResultCache.get_or_create`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L264-L276`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L264-L276) (13 LOC)

```python
def get_or_create(self, *, query_id: uuid.UUID, factory: Callable[[], Any]) -> Any
```

**Explanation:** Return the cached stream for *query_id*, creating it via *factory* if not
already cached.

**Parameters:**
- `query_id`: `uuid.UUID` — The compiled query node's identifier.
- `factory`: `Callable[[], Any]` — Called at most once to build the stream if it isn't already cached.

**Returns:** `Any` — The cached stream for *query_id*.

**Implementation Details:**
- Key calls: `factory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:741 (Query._evaluate_as_nested_subquery_)`

### Class `EvaluationContext`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L280-L516`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L280-L516) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 26 prod, 5 test

Carries observer state through the evaluation pipeline.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `observers` | `list[EvaluationObserver]` | `field(default_factory=list)` | List of observers to notify of evaluation events. |
| `subtree_containment_cache` | `dict[tuple[uuid.UUID, type[SymbolicExpression]], bool]` | `field(default_factory=dict)` | Memoizes, per `(node id, expression type)`, whether a node's subtree contains a descendant of that type — a structural fact constant for the duration of an evaluation, so the hot path answers it once instead of re-walking the subtree on every step. |
| `expression_index_cache` | `dict[uuid.UUID, weakref.WeakValueDictionary[uuid.UUID, SymbolicExpression]]` | `field(default_factory=dict)` | Memoizes, per tree-root id, an `id -> node` index built once per evaluation and reused for every lookup instead of re-scanning the tree.  > **Warning:** The index holds nodes only through weak references. A context can be captured past     its evaluation (for example by an inference explanation); strong references here would pin     the whole query tree and its variables' domains. |
| `active_conditions_root` | `ActiveConditionsRoot` | `field(default_factory=ActiveConditionsRoot)` | Tracks which node is the active conditions root for the current evaluation pass. |
| `truth_value_operator_children` | `TruthValueOperatorChildren` | `field(default_factory=TruthValueOperatorChildren)` | Tracks which nodes were evaluated as a direct child of a `TruthValueOperator` during the current evaluation pass. |
| `evaluated_expression_ids` | `EvaluatedExpressionIds` | `field(default_factory=EvaluatedExpressionIds)` | Tracks every expression id evaluated so far during the current evaluation pass. |
| `satisfied_condition_ids` | `OrderedSet \| None` | `field(default=None)` | The satisfied condition-expression ids for the current evaluation iteration, or `None` if unset. |
| `outermost_query` | `OutermostQuery` | `field(default_factory=OutermostQuery)` | Tracks which compiled query node is the outermost query for the current evaluation pass. |
| `subquery_result_cache` | `SubqueryResultCache` | `field(default_factory=SubqueryResultCache)` | Caches each nested subquery's result stream for the current evaluation pass. |
| `term_reader` | `TermReader` | `field(default_factory=LiveTermReader)` | Reads the value of every attribute, index, call and symbolic function application the evaluation reaches. |
| `has_running_evaluation` | `bool` | `field(default=False, init=False)` | Whether an evaluation is running in this context, from its first result until it is exhausted or closed. |
| `outer_visible_variables_cache` | `dict[uuid.UUID, tuple[weakref.ref[SymbolicExpression], ...]]` | `field(default_factory=dict)` | Memoizes, per quantifier id, the variables of that quantifier that also occur elsewhere in the query being evaluated. They depend on the query around the quantifier, so they are fixed during one evaluation but can differ once the query is rebuilt.  > **Warning:** Held through weak references, for the same reason as     `expression_index_cache`. |

#### `EvaluationContext.is_child_of_truth_value_operator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L378-L386`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L378-L386) (9 LOC)

```python
def is_child_of_truth_value_operator(self, *, expression: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — The symbolic expression to test.

**Returns:** `bool` — `True` if *expression* was evaluated as a direct child of a `TruthValueOperator` during the current evaluation pass.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:69 (is_condition_participant)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluation.py:279 (ConditionEvaluation.from_condition)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context.py:94 (test_is_child_of_truth_value_operator_reflects_only_recorded_nodes)`, `test/krrood_test/test_eql/test_core/test_evaluation_context.py:95 (test_is_child_of_truth_value_operator_reflects_only_recorded_nodes)`

#### `EvaluationContext.as_current`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L389-L398`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L389-L398) (10 LOC)

```python
@contextmanager
def as_current(self) -> Iterator[None]
```

**Explanation:** Make this context the current evaluation context for the duration of the block,
restoring the previous one afterwards.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `_evaluation_context_var.reset`, `set_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:459 (EvaluationContext.iterate_as_current)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:453 (EvaluationContext.iterate_as_current)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:170 (test_evaluation_runs_in_the_context_set_before_it_starts)`

#### `EvaluationContext.current_term_reader`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L401-L410`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L401-L410) (10 LOC)

```python
@classmethod
def current_term_reader(cls) -> TermReader
```

**Explanation:** Implementation defined in source.

**Returns:** `TermReader` — The current evaluation context's `term_reader`, or a `krrood.entity_query_language.ground_term.LiveTermReader` outside an evaluation.

**Implementation Details:**
- Key calls: `LiveTermReader`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:139 (ExistingValues.__iter__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:169 (InstancesOfType.__iter__)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:418 (EvaluationContext.current_value_of_term)`

#### `EvaluationContext.current_value_of_term`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L413-L418`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L413-L418) (6 LOC)

```python
@classmethod
def current_value_of_term(cls, *, term: GroundTerm) -> TermValue | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `term`: `GroundTerm` — The ground term to read.

**Returns:** `TermValue | None` — The value of *term* as `current_term_reader` reads it.

**Implementation Details:**
- Key calls: `cls.current_term_reader().value_of_term`, `cls.current_term_reader`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:760 (SingleValueMapping._apply_mapping_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:939 (IndexByExpression._apply_mapping_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1097 (CallWithExpressionArguments._values_returned_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:525 (InstantiatedVariable._instantiate_using_child_variables_and_yield_results_)`

#### `EvaluationContext.iterate_reading_from`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L421-L433`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L421-L433) (13 LOC)

```python
@classmethod
def iterate_reading_from(cls, *, term_reader: TermReader | None, results: Iterator[ResultType]) -> Iterator[ResultType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `term_reader`: `TermReader | None` — What the evaluation producing *results* reads ground terms with, or `None` to read them as the current evaluation context does.
- `results`: `Iterator[ResultType]` — The results of an evaluation that has not started yet.

**Returns:** `Iterator[ResultType]` — The same results. The evaluation, and every evaluation it starts, reads ground terms with *term_reader*.

**Implementation Details:**
- Key calls: `cls(term_reader=term_reader).iterate_as_current`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:365 (SymbolicExpression.evaluate)`, `krrood/krrood-eql/src/krrood/entity_query_language/evaluable.py:62 (Evaluable.evaluate)`

#### `EvaluationContext.iterate_as_current`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L435-L461`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L435-L461) (27 LOC)

```python
def iterate_as_current(self, *, results: Iterator[ResultType]) -> Iterator[ResultType]
```

**Explanation:** Generator wrapper that activates `self` via `with self.as_current():` strictly while advancing `next(results, results_exhausted)` and while closing `results` in its `finally` block, leaving the context unset while yielding control back to the caller. Sets `self.has_running_evaluation` during iteration and guarantees `results.close()` runs inside the context even if the consumer breaks out early.

**Contract (Docstring):** Iterate the given results with this context as the current evaluation context
while each of them is produced, and while they are closed.

The context is current only while the results advance or are closed, never while
the caller holds a result, so a caller that stops iterating part way does not
leave it set.

**Parameters:**
- `results`: `Iterator[ResultType]` — The results of an evaluation this context belongs to.

**Returns:** `Iterator[ResultType]` — The same results.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self.has_running_evaluation`
- Key calls: `self.as_current`, `next`, `results.close`, `object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:393 (SymbolicExpression._true_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:654 (SymbolicExpression._evaluate_in_new_context_)`
- Test references: `test/krrood_test/test_eql/test_core/test_evaluation_context_lifecycle.py:190 (test_closing_suspended_results_keeps_their_context_current_for_the_cleanup)`

#### `EvaluationContext.on_evaluate_enter`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L463-L477`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L463-L477) (15 LOC)

```python
def on_evaluate_enter(self, *, expression: SymbolicExpression, sources: OperationResult | None=None) -> None
```

**Explanation:** Notify all observers that evaluation of *expression* is about to begin.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression being entered.
- `sources`: `OperationResult | None` = `None` — The incoming `OperationResult` carrying bindings, or `None`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `observer.on_evaluate_enter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:677 (SymbolicExpression._evaluate_within_)`

#### `EvaluationContext.on_evaluate_exit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L479-L486`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L479-L486) (8 LOC)

```python
def on_evaluate_exit(self, *, expression: SymbolicExpression) -> None
```

**Explanation:** Notify all observers that evaluation of *expression* has finished.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression that just finished evaluating.

**Returns:** `None`

**Implementation Details:**
- Key calls: `observer.on_evaluate_exit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:711 (SymbolicExpression._evaluate_within_)`

#### `EvaluationContext.on_result_yielded`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L488-L501`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L488-L501) (14 LOC)

```python
def on_result_yielded(self, *, expression: SymbolicExpression, result: OperationResult) -> None
```

**Explanation:** Notify all observers that *expression* has yielded *result*.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression that produced the result.
- `result`: `OperationResult` — The `OperationResult` that was yielded.

**Returns:** `None`

**Implementation Details:**
- Key calls: `observer.on_result_yielded`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:706 (SymbolicExpression._evaluate_within_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:693 (SymbolicExpression._evaluate_within_)`

#### `EvaluationContext.on_conclusions_processed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:L503-L516`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py#L503-L516) (14 LOC)

```python
def on_conclusions_processed(self, *, expression: SymbolicExpression, result: OperationResult) -> None
```

**Explanation:** Notify all observers that conclusions have been processed for *expression*.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression whose conclusions were processed.
- `result`: `OperationResult` — The `OperationResult` after conclusion processing.

**Returns:** `None`

**Implementation Details:**
- Key calls: `observer.on_conclusions_processed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:785 (SymbolicExpression._evaluate_conclusions_and_update_bindings_)`
