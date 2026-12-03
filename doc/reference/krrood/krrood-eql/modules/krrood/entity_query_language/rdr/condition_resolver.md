[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.condition_resolver`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py) (255 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 6 classes, 0 top-level functions, 6 total functions/methods (1 active, 4 test-only, 1 unreferenced)

## Overview

Implements automatic differentiating-condition derivation for EQL-RDR refinements (`ResolutionMode`, `ResolvedCondition`, `ConditionResolver`, `TargetSufficientConditionsBasedResolver`, `CornerCaseKnowledgeResolver`, `ChainConditionResolver`). Leverages backward-inference knowledge to propose guards separating a misclassified case from a firing rule's corner case before falling back to an expert.

> **Module docstring:** Auto-condition resolution for EQL-RDR using backward inference.

When a rule is applied with the wrong conclusion and the expert would normally be asked for
differentiating conditions, a `ConditionResolver` can attempt to derive the
condition automatically from the rule tree's backward-inference knowledge — so the expert
is only consulted when no automatic resolution is possible.

The default built-in strategy, composed as a `ChainConditionResolver`:

* `TargetSufficientConditionsBasedResolver` — find a condition already known for the target
  conclusion that is True for the new case and False for the corner case.
* `CornerCaseKnowledgeResolver` — search non-active paths to the wrong conclusion
  for a positive condition that is True for the new case and False for the corner case.

All strategies are gated on `corner_case is not None` (refinement branch only).

## Contents

- **Classes:** [`ResolutionMode`](#class-resolutionmode) (0 methods), [`ResolvedCondition`](#class-resolvedcondition) (0 methods), [`ConditionResolver`](#class-conditionresolver) (1 methods), [`TargetSufficientConditionsBasedResolver`](#class-targetsufficientconditionsbasedresolver) (1 methods), [`CornerCaseKnowledgeResolver`](#class-cornercaseknowledgeresolver) (2 methods), [`ChainConditionResolver`](#class-chainconditionresolver) (2 methods)

## Classes

### Class `ResolutionMode`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L39-L50`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L39-L50) | **Bases:** `StrEnum` | **Class references:** 0 prod, 3 test

Controls how an auto-resolved condition is applied when fitting a case.

See `krrood.entity_query_language.rdr.single_class.EQLSingleClassRDR.fit_case`.
`AUTOMATIC` preserves the original behaviour (no expert prompt); `HINT`
shows the suggestion to the expert who may accept or overwrite it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ResolvedCondition`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L54-L60`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L54-L60) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 3 test

An automatically derived condition expression and its provenance.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicExpression` | *(required)* | The EQL condition expression to insert as the new rule's condition. |
| `resolver_type` | `type[ConditionResolver]` | *(required)* | The concrete resolver class that produced this condition. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConditionResolver`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L63-L96`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L63-L96) | **Bases:** `ABC` | **Class references:** 5 prod, 3 test

Strategy for automatically deriving a differentiating condition from the rule tree.

Implementations receive the full context needed to attempt resolution. Returning
`None` signals that this resolver cannot find a condition; the caller will try
the next resolver or fall back to the expert.

#### `ConditionResolver.resolve`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L72-L96`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L72-L96) (25 LOC)

```python
@abstractmethod
def resolve(self, *, case: Any, case_variable: Variable, target_conclusion: Any, current_conclusion: Any, corner_case: Any, target_knowledge: ConclusionSufficientConditionSets, current_knowledge: ConclusionSufficientConditionSets, firing_anchor: SymbolicExpression | None=None) -> ResolvedCondition | None
```

**Explanation:** Abstract interface for EQL-RDR automatic differentiating-condition resolvers. Given a misclassified `case`, the shared `case_variable`, `target_conclusion`, `current_conclusion`, the firing rule's `corner_case`, backward-inference knowledge for both conclusions, and optional `firing_anchor`, subclasses attempt to synthesize a `ResolvedCondition` distinguishing `case` from `corner_case` (or return `None`).

**Contract (Docstring):** Attempt to auto-derive a differentiating condition.

**Parameters:**
- `case`: `Any` — The new case being fit (classified as `target_conclusion`).
- `case_variable`: `Variable` — The RDR's shared EQL variable.
- `target_conclusion`: `Any` — The correct conclusion for `case`.
- `current_conclusion`: `Any` — The wrong conclusion returned by the firing rule.
- `corner_case`: `Any` — The case that triggered the firing rule's creation.
- `target_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `target_conclusion`.
- `current_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `current_conclusion`.
- `firing_anchor`: `SymbolicExpression | None` = `None` — Condition expression of the rule that was applied, used to identify the active path without re-evaluating the rule tree.

**Returns:** `ResolvedCondition | None` — A `ResolvedCondition`, or `None` if resolution is not possible.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.rdr.condition_resolver.TargetSufficientConditionsBasedResolver.resolve`, `krrood.entity_query_language.rdr.condition_resolver.CornerCaseKnowledgeResolver.resolve`, `krrood.entity_query_language.rdr.condition_resolver.ChainConditionResolver.resolve`

### Class `TargetSufficientConditionsBasedResolver`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L99-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L99-L129) | **Bases:** `ConditionResolver` | **Class references:** 1 prod, 9 test

Primary strategy resolver: use backward inference on the target conclusion.

Searches the sufficient condition sets known for `target` and returns the first
guard that is True for the new case and False for the corner case — guaranteeing
it discriminates between them.

#### `TargetSufficientConditionsBasedResolver.resolve`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L107-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L107-L129) (23 LOC)

```python
def resolve(self, *, case: Any, case_variable: Variable, target_conclusion: Any, current_conclusion: Any, corner_case: Any, target_knowledge: ConclusionSufficientConditionSets, current_knowledge: ConclusionSufficientConditionSets, firing_anchor: SymbolicExpression | None=None) -> ResolvedCondition | None
```

**Explanation (Inherited from `krrood.entity_query_language.rdr.condition_resolver.ConditionResolver.resolve`):** Attempt to auto-derive a differentiating condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `case`: `Any` — The new case being fit (classified as `target_conclusion`).
- `case_variable`: `Variable` — The RDR's shared EQL variable.
- `target_conclusion`: `Any` — The correct conclusion for `case`.
- `current_conclusion`: `Any` — The wrong conclusion returned by the firing rule.
- `corner_case`: `Any` — The case that triggered the firing rule's creation.
- `target_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `target_conclusion`.
- `current_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `current_conclusion`.
- `firing_anchor`: `SymbolicExpression | None` = `None` — Condition expression of the rule that was applied, used to identify the active path without re-evaluating the rule tree.

**Returns:** `ResolvedCondition | None` — A `ResolvedCondition`, or `None` if resolution is not possible.

**Implementation Details:**
- Key calls: `guard.holds_for`, `ResolvedCondition`, `type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.entity_query_language.rdr.condition_resolver.ConditionResolver.resolve`
- Test references: `test/krrood_test/test_eql_rdr/test_condition_resolver.py:120 (test_target_sufficient_conditions_resolver_finds_a_discriminating_guard)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:152 (test_target_sufficient_conditions_resolver_returns_none_when_no_guard_discriminates)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:168 (test_target_sufficient_conditions_resolver_returns_none_with_no_known_paths)`

### Class `CornerCaseKnowledgeResolver`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L132-L203`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L132-L203) | **Bases:** `ConditionResolver` | **Class references:** 1 prod, 7 test

Fallback resolver: search non-active paths to the wrong conclusion for a positive condition.

For each sufficient condition set of the wrong (current) conclusion that is **not** the
active path (the path that caused the misclassification), searches for a guard that:

* holds for the new case — so the new exception rule applies for it, and
* does **not** hold for the corner case — so the original rule is left undisturbed.

The matching guard is returned without negation, producing a stable positive condition
grounded in a different characterisation of the wrong conclusion.

#### `CornerCaseKnowledgeResolver._active_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L145-L168`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L145-L168) (24 LOC)

```python
def _active_path(self, *, firing_anchor: SymbolicExpression | None, current_knowledge: ConclusionSufficientConditionSets) -> SufficientConditionSet | None
```

**Explanation:** positive (non-negated) guard, or `None` if none does.

A `None` anchor yields `None` so every path is treated as non-active.

**Parameters:**
- `firing_anchor`: `SymbolicExpression | None`
- `current_knowledge`: `ConclusionSufficientConditionSets`

**Returns:** `SufficientConditionSet | None` — The sufficient condition set in which `firing_anchor` appears as a

**Implementation Details:**
- Key calls: `next`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:188 (CornerCaseKnowledgeResolver.resolve)`

#### `CornerCaseKnowledgeResolver.resolve`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L170-L203`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L170-L203) (34 LOC)

```python
def resolve(self, *, case: Any, case_variable: Variable, target_conclusion: Any, current_conclusion: Any, corner_case: Any, target_knowledge: ConclusionSufficientConditionSets, current_knowledge: ConclusionSufficientConditionSets, firing_anchor: SymbolicExpression | None=None) -> ResolvedCondition | None
```

**Explanation:** Attempts to auto-derive a differentiating guard for an RDR refinement by scanning non-active sufficient condition paths of `current_knowledge` (skipping the active path identified via `self._active_path(firing_anchor=..., current_knowledge=...)`). Returns the first `GuardCondition` that holds for the new `case` (`guard.holds_for(..., case=case)`) while failing for the stored `corner_case`, wrapped in a `ResolvedCondition`.

**Contract (Docstring):** Search non-active paths for a guard that holds for `case` but not `corner_case`.

The active path, identified via `firing_anchor`, is skipped.

**Parameters:**
- `case`: `Any` — The new case being fit (classified as `target_conclusion`).
- `case_variable`: `Variable` — The RDR's shared EQL variable.
- `target_conclusion`: `Any` — The correct conclusion for `case`.
- `current_conclusion`: `Any` — The wrong conclusion returned by the firing rule.
- `corner_case`: `Any` — The case that triggered the firing rule's creation.
- `target_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `target_conclusion`.
- `current_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `current_conclusion`.
- `firing_anchor`: `SymbolicExpression | None` = `None` — Condition expression of the rule that was applied, used to identify the active path without re-evaluating the rule tree.

**Returns:** `ResolvedCondition | None` — A `ResolvedCondition`, or `None` if no discriminating guard is found.

**Implementation Details:**
- Key calls: `guard.holds_for`, `ResolvedCondition`, `type`, `self._active_path`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.entity_query_language.rdr.condition_resolver.ConditionResolver.resolve`
- Test references: `test/krrood_test/test_eql_rdr/test_condition_resolver.py:220 (test_corner_case_resolver_skips_the_active_path_via_firing_anchor)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:243 (test_corner_case_resolver_finds_a_discriminating_guard_on_a_non_active_path)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:270 (test_corner_case_resolver_searches_every_path_when_firing_anchor_is_none)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:294 (test_corner_case_resolver_returns_none_when_no_path_discriminates)`

### Class `ChainConditionResolver`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L207-L255`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L207-L255) | **Bases:** `ConditionResolver` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 5 test

A Chain-of-Responsibility that tries each resolver in order, returning the first match.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `resolvers` | `list[ConditionResolver]` | `field(default_factory=list)` | Ordered list of `ConditionResolver` strategies to try, in priority order. |

#### `ChainConditionResolver.resolve`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L213-L243`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L213-L243) (31 LOC)

```python
def resolve(self, *, case: Any, case_variable: Variable, target_conclusion: Any, current_conclusion: Any, corner_case: Any, target_knowledge: ConclusionSufficientConditionSets, current_knowledge: ConclusionSufficientConditionSets, firing_anchor: SymbolicExpression | None=None) -> ResolvedCondition | None
```

**Explanation:** Composite `ConditionResolver` that iterates sequentially through `self.resolvers`, forwarding all case, knowledge, and anchor parameters to each resolver and returning the first non-`None` `ResolvedCondition` produced (or `None` if all strategies fail).

**Contract (Docstring):** Try each resolver in `resolvers` in order, returning the first non-`None` result.

**Parameters:**
- `case`: `Any` — The new case being fit (classified as `target_conclusion`).
- `case_variable`: `Variable` — The RDR's shared EQL variable.
- `target_conclusion`: `Any` — The correct conclusion for `case`.
- `current_conclusion`: `Any` — The wrong conclusion returned by the firing rule.
- `corner_case`: `Any` — The case that triggered the firing rule's creation.
- `target_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `target_conclusion`.
- `current_knowledge`: `ConclusionSufficientConditionSets` — Backward-inference knowledge for `current_conclusion`.
- `firing_anchor`: `SymbolicExpression | None` = `None` — Condition expression of the rule that was applied, used to identify the active path without re-evaluating the rule tree.

**Returns:** `ResolvedCondition | None` — The first `ResolvedCondition` produced by a resolver, or `None` if every resolver returns `None`.

**Implementation Details:**
- Key calls: `resolver.resolve`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.entity_query_language.rdr.condition_resolver.ConditionResolver.resolve`
- Test references: `test/krrood_test/test_eql_rdr/test_condition_resolver.py:334 (test_chain_resolver_returns_the_first_non_none_result)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:355 (test_chain_resolver_returns_none_when_every_resolver_fails)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:396 (test_chain_resolver_default_prefers_target_knowledge_over_corner_case)`

#### `ChainConditionResolver.backward_inference_default`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:L246-L255`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py#L246-L255) (10 LOC)

```python
@classmethod
def backward_inference_default(cls) -> ChainConditionResolver
```

**Explanation:** Return the standard chain: `TargetSufficientConditionsBasedResolver` then
`CornerCaseKnowledgeResolver`, in priority order.

**Returns:** `ChainConditionResolver` — Returns `cls(resolvers=[TargetSufficientConditionsBasedResolver(), CornerCaseKnowledgeResolver()])`.

**Implementation Details:**
- Key calls: `cls`, `TargetSufficientConditionsBasedResolver`, `CornerCaseKnowledgeResolver`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql_rdr/test_condition_resolver.py:369 (test_chain_resolver_default_order_is_target_then_corner_case)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:396 (test_chain_resolver_default_prefers_target_knowledge_over_corner_case)`
