[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rules.conclusion_selector`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py) (560 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 6 classes, 0 top-level functions, 26 total functions/methods (26 active, 0 test-only, 0 unreferenced)

## Overview

Implements the Ripple-Down Rules branching operators (`ConclusionSelector`, `Refinement`, `Alternative`, `Next`, plus `ValueCombination` and `ConcludedValueCombinations`) controlling which branch conclusions fire during rule-tree evaluation. Supports both `with`-block authoring (`create_and_update_rule_tree`) and explicit live DAG splicing (`insert_at`), enforcing exception overriding (`Refinement`), exclusive shared-variable fallback (`Alternative`), and additive union (`Next`).

> **Module docstring:** Conclusion selection operators for the Entity Query Language.

This module provides operators that control which conclusions from operands propagate,
such as ExceptIf, Alternative, and Next.

## Contents

- **Classes:** [`ConclusionSelector`](#class-conclusionselector) (5 methods), [`Refinement`](#class-refinement) (6 methods), [`ValueCombination`](#class-valuecombination) (3 methods), [`ConcludedValueCombinations`](#class-concludedvaluecombinations) (3 methods), [`Alternative`](#class-alternative) (6 methods), [`Next`](#class-next) (3 methods)

## Classes

### Class `ConclusionSelector`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L42-L186`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L42-L186) | **Bases:** `TruthValueOperator`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 17 prod, 3 test

Base class for operators that selects the conclusions to pass through from it's
operands' conclusions.

#### `ConclusionSelector.grows_rule_tree_inward`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L49-L54`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L49-L54) (6 LOC)

```python
@classproperty
def grows_rule_tree_inward(cls) -> bool
```

**Explanation:** Whether adding a branch of this type re-anchors it at a fixed base node, growing
the rule tree inward, rather than wrapping the current root.

**Returns:** `bool` — Returns `False`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.rules.conclusion_selector.Refinement.grows_rule_tree_inward`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:105 (DecomposedRuleTree._order_branches_for_reinsertion)`

#### `ConclusionSelector.create_and_update_rule_tree`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L57-L78`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L57-L78) (22 LOC)

```python
@classmethod
def create_and_update_rule_tree(cls, *conditions: ConditionType) -> SymbolicExpression
```

**Explanation:** Create a new RDR rule (e.g., Refinement, Alternative, Next) and add it to the
current rule tree.

Each provided condition is chained with AND, and the resulting branch is
connected via ElseIf/Next to the current node, representing an alternative/next
path.

The anchor (the node the new branch attaches to) is taken from the enclosing
`with` context. For dynamic growth without a `with` context, use
`insert_at` with an explicit anchor.

**Parameters:**
- `*conditions`: `ConditionType` — Conditions to chain with AND to create the new condition expression.

**Returns:** `SymbolicExpression` — The conditions root after attaching the new condition to the rule tree.

**Implementation Details:**
- Key calls: `cls.insert_at`, `cls._get_current_context_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:612 (refinement)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:625 (alternative)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:638 (next_rule)`

#### `ConclusionSelector.insert_at`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L81-L160`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L81-L160) (80 LOC)

```python
@classmethod
def insert_at(cls, *conditions: ConditionType, anchor: SymbolicExpression) -> SymbolicExpression
```

**Explanation:** Explicit-anchor splice operation that grows a live rule-tree DAG by attaching a `Refinement`, `Alternative`, or `Next` branch onto `anchor`. It detaches any incoming condition that already has a `_parent_` via `_node_for_new_position_`, chains `*conditions` with `AND`, determines `previous_parent` from an active `with` context anchored on `anchor` (or `anchor._parent_outside_(branch=new_condition)` to avoid cycle-inducing internal edges), guards against `SelfReferentialInsertionError`, splices `cls._create_between_two_expressions(...)` into `previous_parent._replace_child_`, updates `anchor_context.owning_parent`, and returns `new_condition`.

**Contract (Docstring):** Attach a new branch to an explicitly given `anchor`.

This is the explicit-anchor counterpart of `create_and_update_rule_tree`,
used to grow a live rule-tree DAG (e.g. when an RDR inserts a refinement or
alternative after observing a misclassification). Conditions are chained with
AND; the new branch is spliced in between `anchor` and the parent the asking
branch reaches it by, which the enclosing `with` context supplies when one
anchors on `anchor` and the structural parent supplies otherwise.

Any condition already in a tree (has a `_parent_`) is replaced with the node from
`krrood.entity_query_language.core.base_expressions.SymbolicExpression._node_for_new_position_`
so splicing it in cannot corrupt the original's `_parent_`. The anchor is
cleaned the same way, by
`krrood.entity_query_language.core.base_expressions.SymbolicExpression._parent_outside_`:
a node can be one rule's whole condition and part of what another rule's
condition is written over, and the parent it has inside the incoming branch is
not an edge this splice may re-point.

**Parameters:**
- `*conditions`: `ConditionType` — Conditions to chain with AND into the new branch.
- `anchor`: `SymbolicExpression` — The existing condition node the new branch connects to.

**Returns:** `SymbolicExpression` — The newly created condition node (attach conclusions to it via `with`).

**Implementation Details:**
- Key calls: `previous_parent._replace_child_`, `cls._create_between_two_expressions`, `SelfReferentialInsertionError`, `anchor._parent_outside_`, `SymbolicExpression._rule_tree_context_anchored_on_`, `isinstance`, `new_condition._node_for_new_position_`, `chained_logic`, `condition._node_for_new_position_`, `cleaned_conditions.append`
- Raises: `SelfReferentialInsertionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:78 (ConclusionSelector.create_and_update_rule_tree)`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:184 (test_conditions_root_resolves_after_insert_at_clones_an_already_parented_condition)`, `test/krrood_test/test_eql/test_core/test_rules.py:228 (test_splicing_beside_a_condition_the_new_branch_wraps_leaves_the_branch_alone)`, `test/krrood_test/test_eql/test_core/test_rules.py:261 (test_a_rule_whose_condition_the_next_rule_wraps_is_still_answered)`

#### `ConclusionSelector._get_current_context_condition`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L164-L170`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L164-L170) (7 LOC)

```python
@classmethod
@abstractmethod
def _get_current_context_condition(cls) -> SymbolicExpression
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `SymbolicExpression` — The condition that will be connected to the new condition via this ConclusionSelector.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.rules.conclusion_selector.Refinement._get_current_context_condition`, `krrood.entity_query_language.rules.conclusion_selector.Alternative._get_current_context_condition`, `krrood.entity_query_language.rules.conclusion_selector.Next._get_current_context_condition`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:78 (ConclusionSelector.create_and_update_rule_tree)`

#### `ConclusionSelector._create_between_two_expressions`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L174-L186`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L174-L186) (13 LOC)

```python
@classmethod
@abstractmethod
def _create_between_two_expressions(cls, *, current_condition: SymbolicExpression, new_condition: SymbolicExpression) -> Self
```

**Explanation:** Connects the new condition by a ConclusionSelector to the current condition.

**Parameters:**
- `current_condition`: `SymbolicExpression` — The current condition in the expression tree.
- `new_condition`: `SymbolicExpression` — The new condition to be added to the rule tree.

**Returns:** `Self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.rules.conclusion_selector.Refinement._create_between_two_expressions`, `krrood.entity_query_language.rules.conclusion_selector.Alternative._create_between_two_expressions`, `krrood.entity_query_language.rules.conclusion_selector.Next._create_between_two_expressions`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:148 (ConclusionSelector.insert_at)`

### Class `Refinement`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L190-L286`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L190-L286) | **Bases:** `LogicalBinaryOperator`, `ConclusionSelector` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 12 prod, 10 test

Conditional branch that yields left unless the right side produces values.

This encodes an "except if" behavior: when the right condition matches, the left
branch's conclusions/outputs are excluded; otherwise, left flows through.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `right_yielded` | `bool` | `False` | Whether the right branch has yielded any True results. |

#### `Refinement.grows_rule_tree_inward`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L204-L209`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L204-L209) (6 LOC)

```python
@classproperty
def grows_rule_tree_inward(cls) -> bool
```

**Explanation:** Like `ConclusionSelector.grows_rule_tree_inward`, but true: a refinement
is anchored at the rule it refines.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector.grows_rule_tree_inward`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:105 (DecomposedRuleTree._order_branches_for_reinsertion)`

#### `Refinement._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L211-L232`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L211-L232) (22 LOC)

```python
def _evaluate__(self, *, sources: OperationResult | None=None) -> Iterable[OperationResult]
```

**Explanation:** Evaluate the ExceptIf condition and yield the results.

**Parameters:**
- `sources`: `OperationResult | None` = `None` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_child_as_condition_`, `self.get_operation_result_and_clear_conclusion`, `self.evaluate_right`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:960 (test_conclusions_fire_without_an_active_evaluation_context)`

#### `Refinement.evaluate_right`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L234-L253`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L234-L253) (20 LOC)

```python
def evaluate_right(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluate the right branch of the ExceptIf condition and yield the results.

In addition, update the right_yielded flag and the conclusion if the right
branch is True.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult to use during evaluation.

**Returns:** `Iterable[OperationResult]` — The results of evaluating the right branch.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self.right_yielded`
- Key calls: `self._evaluate_child_as_condition_`, `self.get_operation_result_and_clear_conclusion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.core_logical_operators.LogicalBinaryOperator.evaluate_right`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:227 (Refinement._evaluate__)`

#### `Refinement.get_operation_result_and_clear_conclusion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L255-L264`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L255-L264) (10 LOC)

```python
def get_operation_result_and_clear_conclusion(self, *, result: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Transfers conclusions from a true `Refinement` branch (`result.operand._conclusions_`) temporarily onto `self._conclusions_`, yields an `OperationResult` whose truth is `not (result.operand is self.left and result.is_false)`, and immediately clears `self._conclusions_` afterwards so conclusions from one yielded result do not leak to subsequent evaluations.

**Parameters:**
- `result`: `OperationResult`

**Returns:** `Iterable[OperationResult]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._conclusions_.clear`, `self._build_operation_result_with_truth_`, `self._conclusions_.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:230 (Refinement._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:223 (Refinement._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:251 (Refinement.evaluate_right)`

#### `Refinement._get_current_context_condition`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L267-L270`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L267-L270) (4 LOC)

```python
@classmethod
def _get_current_context_condition(cls) -> ConditionType
```

**Explanation:** Implementation defined in source.

**Returns:** `ConditionType` — The condition that will be connected to the new condition via this ConclusionSelector.

**Implementation Details:**
- Key calls: `SymbolicExpression._current_parent_in_context_stack_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._get_current_context_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._get_current_context_condition`

#### `Refinement._create_between_two_expressions`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L273-L286`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L273-L286) (14 LOC)

```python
@classmethod
def _create_between_two_expressions(cls, *, current_condition: SymbolicExpression, new_condition: LogicalOperator) -> Self
```

**Explanation:** Constructs a new rule from the provided rule type and the current conditions
root.

**Parameters:**
- `current_condition`: `SymbolicExpression` — The current conditions root in the expression tree.
- `new_condition`: `LogicalOperator` — The new condition to be added to the rule tree.

**Returns:** `Self` — Returns `cls(left=current_condition, right=new_condition)`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions`

### Class `ValueCombination`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L290-L322`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L290-L322) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 4 test

One value for each of several variables, equal to another combination only when it
holds the very same objects in the same order, since a variable ranges over the
objects of its domain and two equal objects are still two values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `values` | `tuple[Any, ...]` | *(required)* | The value of each variable, in the order of the variables. |

#### `ValueCombination.identities`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L303-L308`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L303-L308) (6 LOC)

```python
@property
def identities(self) -> tuple[int, ...]
```

**Explanation:** The identities of `values`, which holding the values keeps from being
reused.

**Returns:** `tuple[int, ...]` — Returns `tuple((id(value) for value in self.values))`.

**Implementation Details:**
- Key calls: `tuple`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:314 (ValueCombination.__hash__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:321 (ValueCombination.__eq__)`

#### `ValueCombination.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L310-L314`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L310-L314) (5 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** `int` — A hash of `identities`.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ValueCombination.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L316-L322`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L316-L322) (7 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Checks value/structural equality against another object.

**Parameters:**
- `other`: `object`

**Returns:** `bool` — Whether *other* holds the very same objects in the same order.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ConcludedValueCombinations`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L326-L363`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L326-L363) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The combinations of values of `Alternative._variables_shared_by_conclusions_`
that one branch of an `Alternative` already concluded for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `tuple[Variable, ...]` | *(required)* | The variables whose values make up a combination. |
| `combinations` | `set[ValueCombination]` | `field(default_factory=set)` | The combinations concluded for so far. |

#### `ConcludedValueCombinations._combination_in_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L342-L349`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L342-L349) (8 LOC)

```python
def _combination_in_(self, *, bindings: Bindings) -> ValueCombination
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bindings`: `Bindings` — Bindings holding a value for every one of `variables`.

**Returns:** `ValueCombination` — The combination of those values.

**Implementation Details:**
- Key calls: `ValueCombination`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:356 (ConcludedValueCombinations.add)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:363 (ConcludedValueCombinations.contains)`

#### `ConcludedValueCombinations.add`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L351-L356`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L351-L356) (6 LOC)

```python
def add(self, *, bindings: Bindings) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bindings`: `Bindings` — Bindings holding a value for every one of `variables`, whose combination is now concluded for.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.combinations.add`, `self._combination_in_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:400 (Alternative._evaluate__)`

#### `ConcludedValueCombinations.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L358-L363`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L358-L363) (6 LOC)

```python
def contains(self, *, bindings: Bindings) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bindings`: `Bindings` — Bindings holding a value for every one of `variables`.

**Returns:** `bool` — Whether their combination was already concluded for.

**Implementation Details:**
- Key calls: `self._combination_in_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:415 (Alternative._evaluate__)`

### Class `Alternative`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L367-L509`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L367-L509) | **Bases:** `OR`, `ConclusionSelector` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 10 prod, 11 test

A conditional branch that behaves like an "else if" clause where the left branch is
selected if it is true, otherwise the right branch is selected if it is true else
none of the branches are selected.

#### `Alternative._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L374-L419`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L374-L419) (46 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluates a Ripple-Down Rules `Alternative` (`else if`) node across `sources` so the right branch concludes only for combinations of `_variables_shared_by_conclusions_` that were not already concluded by the left branch. When branches share no conclusion variables, it falls back to `_evaluate_for_every_failing_binding_`; otherwise it evaluates `self.left` first, records every satisfied shared-variable binding tuple in `ConcludedValueCombinations` while yielding left conclusions, and then evaluates `self.right`, skipping any shared-variable tuple already present in `concluded`.

**Contract (Docstring):** Overrides `OR._evaluate__`: the right branch concludes only for the values
of `_variables_shared_by_conclusions_` that the left branch holds for none
of, whatever else either branch binds.

Branches whose conclusions share no variable fall back to
`_evaluate_for_every_failing_binding_`.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult to use for evaluation.

**Returns:** `Iterable[OperationResult]` — The new bindings after evaluating the left operand (and possibly right operand).

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_child_as_condition_`, `self._build_operation_result_with_truth_`, `cartesian_product_while_passing_the_bindings_around`, `concluded.contains`, `self._result_with_conclusions_of_`, `concluded.add`, `ConcludedValueCombinations`, `self._evaluate_for_every_failing_binding_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.core_logical_operators.OR._evaluate__, krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.operators.core_logical_operators.OR._evaluate__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:960 (test_conclusions_fire_without_an_active_evaluation_context)`

#### `Alternative._evaluate_for_every_failing_binding_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L421-L437`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L421-L437) (17 LOC)

```python
def _evaluate_for_every_failing_binding_(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluate as an `OR`, with the right branch tried for every result of the
left branch that fails, from the bindings that result holds.

**Parameters:**
- `sources`: `OperationResult` — The current bindings.

**Returns:** `Iterable[OperationResult]` — The results, carrying the conclusions of the branch that holds.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `OR._evaluate__`, `self._conclusions_.update`, `self._conclusions_.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:389 (Alternative._evaluate__)`

#### `Alternative._variables_shared_by_conclusions_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L440-L465`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L440-L465) (26 LOC)

```python
@property
def _variables_shared_by_conclusions_(self) -> tuple[Variable, ...]
```

**Explanation:** Computes the ordered tuple of `Variable` nodes appearing in `variables_in_concluded_value` across every `Conclusion` reachable in `self` and `self._descendants_`. Preserves the variable order declared by the first conclusion and defines the exact key tuple on which left and right `Alternative` branches compete exclusively.

**Contract (Docstring):** The variables in the concluded value of every conclusion of either branch, for
whose values the branches are alternatives to each other, in the order the first
conclusion's value names them.

**Returns:** `tuple[Variable, ...]`

**Implementation Details:**
- Key calls: `tuple`, `all`, `itertools.chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:387 (Alternative._evaluate__)`

#### `Alternative._result_with_conclusions_of_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L467-L480`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L467-L480) (14 LOC)

```python
def _result_with_conclusions_of_(self, *, branch_result: OperationResult, bindings: Bindings) -> Iterable[OperationResult]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `branch_result`: `OperationResult` — A result of one of the two branches that holds.
- `bindings`: `Bindings` — The bindings of that result, extended by the values of `_variables_shared_by_conclusions_`.

**Returns:** `Iterable[OperationResult]` — This alternative's result for it, carrying the branch's conclusions.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._conclusions_.clear`, `self._build_operation_result_with_truth_`, `self._conclusions_.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:401 (Alternative._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:417 (Alternative._evaluate__)`

#### `Alternative._get_current_context_condition`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L483-L500`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L483-L500) (18 LOC)

```python
@classmethod
def _get_current_context_condition(cls) -> ConditionType
```

**Explanation:** Implementation defined in source.

**Returns:** `ConditionType` — The refinement branch the current context belongs to, together with the alternatives and refinements already attached to it, or the conditions root outside of one.

**Implementation Details:**
- Key calls: `isinstance`, `SymbolicExpression._current_parent_in_context_stack_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._get_current_context_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._get_current_context_condition`

#### `Alternative._create_between_two_expressions`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L503-L509`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L503-L509) (7 LOC)

```python
@classmethod
def _create_between_two_expressions(cls, *, current_condition: SymbolicExpression, new_condition: LogicalOperator) -> Self
```

**Explanation (Inherited from `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions`):** Connects the new condition by a ConclusionSelector to the current condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `current_condition`: `SymbolicExpression` — The current condition in the expression tree.
- `new_condition`: `LogicalOperator` — The new condition to be added to the rule tree.

**Returns:** `Self` — Returns `cls(left=current_condition, right=new_condition)`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions`

### Class `Next`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L513-L560`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L513-L560) | **Bases:** `EQLUnion`, `ConclusionSelector` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 10 prod, 6 test

A Union conclusion selector that always evaluates all its operands and combines
their results.

#### `Next._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L519-L536`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L519-L536) (18 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`):** Evaluate the symbolic expression and set the operands bindings in the result
according to the evaluation logic of this expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_child_as_condition_`, `self._build_operation_result_with_truth_`, `self._conclusions_.update`, `self._conclusions_.clear`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__, krrood.entity_query_language.operators.set_operations.EvaluatesChildrenInSequence._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`, `krrood.entity_query_language.operators.set_operations.EvaluatesChildrenInSequence._evaluate__`

#### `Next._get_current_context_condition`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L539-L543`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L539-L543) (5 LOC)

```python
@classmethod
def _get_current_context_condition(cls) -> ConditionType
```

**Explanation:** Implementation defined in source.

**Returns:** `ConditionType` — The condition that will be connected to the new condition via this ConclusionSelector.

**Implementation Details:**
- Key calls: `SymbolicExpression._current_parent_in_context_stack_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._get_current_context_condition) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._get_current_context_condition`

#### `Next._create_between_two_expressions`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:L546-L560`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py#L546-L560) (15 LOC)

```python
@classmethod
def _create_between_two_expressions(cls, *, current_condition: SymbolicExpression, new_condition: SymbolicExpression) -> Self
```

**Explanation (Inherited from `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions`):** Connects the new condition by a ConclusionSelector to the current condition.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `current_condition`: `SymbolicExpression` — The current condition in the expression tree.
- `new_condition`: `SymbolicExpression` — The new condition to be added to the rule tree.

**Returns:** `Self` — Returns `new_conditions_root`.

**Implementation Details:**
- Key calls: `current_condition.add_child`, `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector._create_between_two_expressions`
