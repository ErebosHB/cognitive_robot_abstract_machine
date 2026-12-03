[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.branch_semantics`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py) (279 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 5 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Encapsulates open-closed per-selector branch semantics (`SelectorBranchSemantics`, `GuardedBranch`, `RefinementBranchSemantics`, `AlternativeBranchSemantics`, `NextBranchSemantics`) dispatched by `most_specific_for` (`mro_depth` specificity ranking). Defines how each `ConclusionSelector` type yields child branches with entry guards and competing sibling guards during backward inference.

> **Module docstring:** Per-selector branch semantics for backward inference over EQL-RDR rule trees.

Each `krrood.entity_query_language.rules.conclusion_selector.ConclusionSelector`
answers two questions when a rule tree is traversed backwards, and this module holds one
class per selector answering both:

* *As a competing sibling branch, what leaf predicates capture whether that branch was
  taken?* — `SelectorBranchSemantics.sibling_guards`.
* *Descending into this selector, which children continue the walk and what does entering
  each one add to the accumulated guards?* — `SelectorBranchSemantics.branches`.

Keeping both on one class per selector is what makes them impossible to change apart, and
lets a new selector participate by defining a class here rather than by editing the
traversal.

## Contents

- **Classes:** [`GuardedBranch`](#class-guardedbranch) (0 methods), [`SelectorBranchSemantics`](#class-selectorbranchsemantics) (4 methods), [`RefinementBranchSemantics`](#class-refinementbranchsemantics) (2 methods), [`AlternativeBranchSemantics`](#class-alternativebranchsemantics) (2 methods), [`NextBranchSemantics`](#class-nextbranchsemantics) (2 methods)

## Classes

### Class `GuardedBranch`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L55-L69`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L55-L69) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 9 prod, 6 test

One child of a conclusion selector, paired with what entering it implies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `child_expression` | `SymbolicExpression` | *(required)* | The child expression the traversal continues into. |
| `entry_guards` | `tuple[GuardCondition, ...]` | *(required)* | The guards that reaching `child_expression` through this selector adds to the path. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SelectorBranchSemantics`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L76-L162`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L76-L162) | **Bases:** `Generic[SelectorType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 10 test

One conclusion selector's branch-choice semantics, as seen by backward inference.

A concrete subclass binds `SelectorType` to the selector it handles and
implements both halves; it is discovered automatically, so adding a selector needs no
edit to the traversal.

> **Note:** Every method is a classmethod — the semantics carry no state, so the
    traversal dispatches to the class itself and never constructs one.

#### `SelectorBranchSemantics.selector_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L89-L91`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L89-L91) (3 LOC)

```python
@classmethod
def selector_type(cls) -> type[ConclusionSelector]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[ConclusionSelector]` — The conclusion-selector class this semantics handles.

**Implementation Details:**
- Key calls: `cls.get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:113 (SelectorBranchSemantics.most_specific_for)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:117 (SelectorBranchSemantics.most_specific_for)`

#### `SelectorBranchSemantics.most_specific_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L94-L121`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L94-L121) (28 LOC)

```python
@classmethod
def most_specific_for(cls, *, expression: SymbolicExpression) -> type[SelectorBranchSemantics] | None
```

**Explanation:** Open-closed specificity dispatcher that locates the `SelectorBranchSemantics` subclass governing a rule-tree `expression`. Filters `concrete_subclasses(cls)` by `isinstance(expression, candidate.selector_type())` and picks the unique `mro_depth`-maximum winner via `sole_maximum`, raising `AmbiguousBranchSemanticsError` on ties or returning `None` for non-selector leaf conditions.

**Contract (Docstring):** Find the semantics governing *expression*.

Ranks by the specificity of each candidate's `selector_type`, so a
semantics for a subclass of some selector outranks the one it refines.

**Parameters:**
- `expression`: `SymbolicExpression` — Any rule-tree node.

**Returns:** `type[SelectorBranchSemantics] | None` — The matching semantics class, or `None` when *expression* is not a conclusion selector.

**Implementation Details:**
- Key calls: `sole_maximum`, `mro_depth`, `candidate.selector_type`, `AmbiguousBranchSemanticsError`, `concrete_subclasses`, `isinstance`
- Raises: `AmbiguousBranchSemanticsError` (Two candidates are equally specific.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:144 (_leaf_guards)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:173 (_collect_rule_paths)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:146 (test_each_production_selector_resolves_to_its_own_semantics)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:152 (test_each_production_selector_resolves_to_its_own_semantics)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:158 (test_each_production_selector_resolves_to_its_own_semantics)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:171 (test_a_non_selector_expression_has_no_branch_semantics)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:328 (test_a_more_specific_selector_outranks_the_semantics_it_refines)` (+1 more)

#### `SelectorBranchSemantics.sibling_guards`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L125-L146`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L125-L146) (22 LOC)

```python
@classmethod
@abstractmethod
def sibling_guards(cls, *, selector: ConclusionSelector, negated: bool, decompose: LeafGuardDecomposition) -> list[GuardCondition]
```

**Explanation:** Decompose *selector*, standing as a competing sibling branch, into leaf guards.

The result is always leaf-level, never a selector, so guards stay readable and
directly evaluable.

> **Note:** The returned guards are conjoined by the caller, so a selector whose
    positive reading is a disjunction cannot be represented exactly; see
    `AlternativeBranchSemantics`.

**Parameters:**
- `selector`: `ConclusionSelector` — The selector node to decompose.
- `negated`: `bool` — Whether the guard polarity is negated.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardCondition]` — The flat list of leaf guards.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.rdr.branch_semantics.RefinementBranchSemantics.sibling_guards`, `krrood.entity_query_language.rdr.branch_semantics.AlternativeBranchSemantics.sibling_guards`, `krrood.entity_query_language.rdr.branch_semantics.NextBranchSemantics.sibling_guards`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:146 (_leaf_guards)`

#### `SelectorBranchSemantics.branches`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L150-L162`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L150-L162) (13 LOC)

```python
@classmethod
@abstractmethod
def branches(cls, *, selector: ConclusionSelector, decompose: LeafGuardDecomposition) -> list[GuardedBranch]
```

**Explanation:** Enumerate the children the traversal continues into, with their entry guards.

**Parameters:**
- `selector`: `ConclusionSelector` — The selector node being descended into.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardedBranch]` — One `GuardedBranch` per child, in traversal order.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.rdr.branch_semantics.RefinementBranchSemantics.branches`, `krrood.entity_query_language.rdr.branch_semantics.AlternativeBranchSemantics.branches`, `krrood.entity_query_language.rdr.branch_semantics.NextBranchSemantics.branches`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:185 (_collect_rule_paths)`

### Class `RefinementBranchSemantics`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L169-L204`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L169-L204) | **Bases:** `SelectorBranchSemantics[Refinement]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

`Refinement(left, right)` — *right* refines *left*, overriding it when it
applies.

As a sibling, the refinement branch was taken exactly when *left* passed; *right* is
a separate rule subtree rather than a condition on *left* having been reached.

#### `RefinementBranchSemantics.sibling_guards`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L179-L186`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L179-L186) (8 LOC)

```python
@classmethod
def sibling_guards(cls, *, selector: Refinement, negated: bool, decompose: LeafGuardDecomposition) -> list[GuardCondition]
```

**Explanation (Inherited from `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.sibling_guards`):** Decompose *selector*, standing as a competing sibling branch, into leaf guards.

The result is always leaf-level, never a selector, so guards stay readable and
directly evaluable.

> **Note:** The returned guards are conjoined by the caller, so a selector whose
    positive reading is a disjunction cannot be represented exactly; see
    `AlternativeBranchSemantics`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `selector`: `Refinement` — The selector node to decompose.
- `negated`: `bool` — Whether the guard polarity is negated.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardCondition]` — The flat list of leaf guards.

**Implementation Details:**
- Key calls: `decompose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.sibling_guards`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:146 (_leaf_guards)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:185 (test_refinement_sibling_guard_is_its_base_condition_only)`

#### `RefinementBranchSemantics.branches`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L189-L204`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L189-L204) (16 LOC)

```python
@classmethod
def branches(cls, *, selector: Refinement, decompose: LeafGuardDecomposition) -> list[GuardedBranch]
```

**Explanation (Inherited from `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.branches`):** Enumerate the children the traversal continues into, with their entry guards.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `selector`: `Refinement` — The selector node being descended into.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardedBranch]` — One `GuardedBranch` per child, in traversal order.

**Implementation Details:**
- Key calls: `GuardedBranch`, `tuple`, `decompose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.branches`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:185 (_collect_rule_paths)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:198 (test_refinement_branches_exclude_each_other)`

### Class `AlternativeBranchSemantics`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L208-L246`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L208-L246) | **Bases:** `SelectorBranchSemantics[Alternative]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

`Alternative(left, right)` — an "else if": *right* applies only when *left* did
not.

Negated, the branch was not taken when neither side passed, which De Morgan turns into
the conjunction `NOT(left) AND NOT(right)` the caller expects.

> **Warning:** Positively, the branch was taken when `left OR right` passed, which the
    caller's conjunction cannot express. The traversal never asks for that reading — a
    positive decomposition is only requested for a `Refinement`'s left child, and an
    `Alternative` is always spliced above the conditions root rather than under a
    refinement — so the two sides are returned unchanged rather than approximated.

#### `AlternativeBranchSemantics.sibling_guards`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L224-L231`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L224-L231) (8 LOC)

```python
@classmethod
def sibling_guards(cls, *, selector: Alternative, negated: bool, decompose: LeafGuardDecomposition) -> list[GuardCondition]
```

**Explanation (Inherited from `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.sibling_guards`):** Decompose *selector*, standing as a competing sibling branch, into leaf guards.

The result is always leaf-level, never a selector, so guards stay readable and
directly evaluable.

> **Note:** The returned guards are conjoined by the caller, so a selector whose
    positive reading is a disjunction cannot be represented exactly; see
    `AlternativeBranchSemantics`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `selector`: `Alternative` — The selector node to decompose.
- `negated`: `bool` — Whether the guard polarity is negated.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardCondition]` — The flat list of leaf guards.

**Implementation Details:**
- Key calls: `decompose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.sibling_guards`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:146 (_leaf_guards)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:221 (test_alternative_negated_sibling_guard_is_de_morgan_over_both_sides)`

#### `AlternativeBranchSemantics.branches`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L234-L246`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L234-L246) (13 LOC)

```python
@classmethod
def branches(cls, *, selector: Alternative, decompose: LeafGuardDecomposition) -> list[GuardedBranch]
```

**Explanation (Inherited from `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.branches`):** Enumerate the children the traversal continues into, with their entry guards.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `selector`: `Alternative` — The selector node being descended into.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardedBranch]` — One `GuardedBranch` per child, in traversal order.

**Implementation Details:**
- Key calls: `GuardedBranch`, `tuple`, `decompose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.branches`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:185 (_collect_rule_paths)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:235 (test_alternative_branches_guard_the_second_against_the_first)`

### Class `NextBranchSemantics`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L250-L279`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L250-L279) | **Bases:** `SelectorBranchSemantics[Next]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

`Next(...)` — independent rules at the same depth, evaluated without cross-
guards.

#### `NextBranchSemantics.sibling_guards`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L257-L267`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L257-L267) (11 LOC)

```python
@classmethod
def sibling_guards(cls, *, selector: Next, negated: bool, decompose: LeafGuardDecomposition) -> list[GuardCondition]
```

**Explanation (Inherited from `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.sibling_guards`):** Decompose *selector*, standing as a competing sibling branch, into leaf guards.

The result is always leaf-level, never a selector, so guards stay readable and
directly evaluable.

> **Note:** The returned guards are conjoined by the caller, so a selector whose
    positive reading is a disjunction cannot be represented exactly; see
    `AlternativeBranchSemantics`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `selector`: `Next` — The selector node to decompose.
- `negated`: `bool` — Whether the guard polarity is negated.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardCondition]` — The flat list of leaf guards.

**Implementation Details:**
- Key calls: `guards.extend`, `decompose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.sibling_guards`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:146 (_leaf_guards)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:270 (test_next_sibling_guard_covers_every_child_at_the_requested_polarity)`

#### `NextBranchSemantics.branches`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py:L270-L279`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/branch_semantics.py#L270-L279) (10 LOC)

```python
@classmethod
def branches(cls, *, selector: Next, decompose: LeafGuardDecomposition) -> list[GuardedBranch]
```

**Explanation (Inherited from `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.branches`):** Enumerate the children the traversal continues into, with their entry guards.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `selector`: `Next` — The selector node being descended into.
- `decompose`: `LeafGuardDecomposition` — The recursion continuation for child expressions.

**Returns:** `list[GuardedBranch]` — One `GuardedBranch` per child, in traversal order.

**Implementation Details:**
- Key calls: `GuardedBranch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics.branches`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:185 (_collect_rule_paths)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:256 (test_next_branches_are_independent_and_carry_no_cross_guards)`
