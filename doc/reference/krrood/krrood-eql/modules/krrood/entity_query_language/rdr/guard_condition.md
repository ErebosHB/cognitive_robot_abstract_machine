[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.guard_condition`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py) (78 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the immutable `GuardCondition` value object shared by backward inference and selector branch semantics. Wraps a leaf `original_expression` with a boolean `negated` polarity flag, exposes `as_expression` (applying symbolic negation when `negated=True`), and implements `holds_for(shared_variable=..., case=...)` to test a concrete case directly against the guard.

> **Module docstring:** The leaf-level guard value object shared by backward inference and its branch semantics.

## Contents

- **Classes:** [`GuardCondition`](#class-guardcondition) (2 methods)

## Classes

### Class `GuardCondition`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py:L20-L78`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py#L20-L78) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 15 prod, 5 test

A condition that must be satisfied for a rule to be applied.

Each guard is one leaf-level predicate extracted from the rule tree's conclusion
selectors. `negated=True` means the rule applies only when the condition is False.

`original_expression` is always a leaf-level EQL node (e.g. a `Comparator`),
never a `ConclusionSelector`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `original_expression` | `SymbolicExpression` | *(required)* | The leaf-level EQL predicate to evaluate (e.g. a `Comparator`). |
| `negated` | `bool` | `False` | When `True` the guard is satisfied only if `original_expression` is False.  Polarity is carried here rather than applied to `original_expression`, because negating an expression reparents it and `original_expression` belongs to the live rule tree. |

#### `GuardCondition.holds_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py:L45-L66`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py#L45-L66) (22 LOC)

```python
def holds_for(self, *, shared_variable: Variable, case: Any) -> bool
```

**Explanation:** Evaluate this guard against *case* bound to *shared_variable*.

Respects `negated`: a negated guard must evaluate to `False` for the
result to be `True`.

**Parameters:**
- `shared_variable`: `Variable` — The EQL variable the conditions range over.
- `case`: `Any` — The concrete case object to evaluate against.

**Returns:** `bool` — `True` if the guard is satisfied.

**Implementation Details:**
- Key calls: `any`, `bool`, `self.original_expression.evaluate`, `shared_variable._update_domain_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 8)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:71 (SufficientConditionSet.evaluate_against)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:123 (TargetSufficientConditionsBasedResolver.resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:121 (TargetSufficientConditionsBasedResolver.resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:197 (CornerCaseKnowledgeResolver.resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:195 (CornerCaseKnowledgeResolver.resolve)`
- Test references: `test/krrood_test/test_eql_rdr/test_backward_inference.py:59 (test_guard_condition_holds_for_a_true_case)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:63 (test_guard_condition_holds_for_a_true_case)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:75 (test_guard_condition_negated_inverts_the_result)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:79 (test_guard_condition_negated_inverts_the_result)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:409 (test_guard_condition_holds_for_a_not_wrapped_expression)` (+3 more)

#### `GuardCondition.as_expression`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py:L69-L78`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/guard_condition.py#L69-L78) (10 LOC)

```python
@cached_property
def as_expression(self) -> SymbolicExpression
```

**Explanation:** Produce the EQL expression with the negation applied for a negated guard.

A negated guard is wrapped with `not_` so the produced condition expression is
satisfied when the guard's expression is False.

**Returns:** `SymbolicExpression` — Returns `not_(self.original_expression) if self.negated else self.original_expression`.

**Implementation Details:**
- Key calls: `not_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:127 (TargetSufficientConditionsBasedResolver.resolve)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/condition_resolver.py:201 (CornerCaseKnowledgeResolver.resolve)`
- Test references: `test/krrood_test/test_eql_rdr/test_condition_resolver.py:80 (test_guard_expression_returns_the_bare_expression_when_not_negated)`, `test/krrood_test/test_eql_rdr/test_condition_resolver.py:87 (test_guard_expression_wraps_a_negated_guard_in_not)`
