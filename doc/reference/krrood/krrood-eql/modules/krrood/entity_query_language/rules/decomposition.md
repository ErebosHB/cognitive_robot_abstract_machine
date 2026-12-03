[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rules.decomposition`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py) (119 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Decomposes a live left-nested chain of `ConclusionSelector` AST nodes back into a structured `DecomposedRuleTree` of `ConclusionSelectorBranch` entries (`from_condition`, `_order_branches_for_reinsertion`, `rule_conditions`). Powers deterministic round-trip Python serialization and positional corner-case indexing for EQL-RDR.

> **Module docstring:** Decomposition of a rule tree, a left-nested chain of `ConclusionSelector` nodes,
into the branches it was built from.

## Contents

- **Classes:** [`ConclusionSelectorBranch`](#class-conclusionselectorbranch) (1 methods), [`DecomposedRuleTree`](#class-decomposedruletree) (3 methods)

## Classes

### Class `ConclusionSelectorBranch`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:L21-L42`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py#L21-L42) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

One branch of a rule tree: the conclusion-selector type that added it and the
condition sub-tree it holds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conclusion_selector_type` | `type[ConclusionSelector]` | *(required)* | The conclusion-selector class that added this branch. |
| `condition` | `SymbolicExpression` | *(required)* | The branch's condition sub-tree, itself possibly wrapped in conclusion selectors. |

#### `ConclusionSelectorBranch.subtree`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:L38-L42`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py#L38-L42) (5 LOC)

```python
@cached_property
def subtree(self) -> DecomposedRuleTree
```

**Explanation:** The rule tree this branch opens, decomposed.

**Returns:** `DecomposedRuleTree` — Returns `DecomposedRuleTree.from_condition(condition=self.condition)`.

**Implementation Details:**
- Key calls: `DecomposedRuleTree.from_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/source_emission.py:291 (BranchSourceEmitter.emit)`

### Class `DecomposedRuleTree`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:L49-L119`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py#L49-L119) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 6 test

A rule tree split into the base condition it is anchored on and its branches, in the
order they have to be added again to rebuild the identical tree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_condition` | `SymbolicExpression` | *(required)* | The condition no conclusion selector wraps. |
| `branches` | `list[ConclusionSelectorBranch]` | *(required)* | The branches, in the order they have to be added again. |

#### `DecomposedRuleTree.from_condition`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:L66-L87`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py#L66-L87) (22 LOC)

```python
@classmethod
def from_condition(cls, *, condition: SymbolicExpression) -> Self
```

**Explanation:** Decompose the rule tree rooted at `condition`.

**Parameters:**
- `condition`: `SymbolicExpression` — The root of the rule tree, possibly a bare condition.

**Returns:** `Self` — The decomposed rule tree.

**Implementation Details:**
- Key calls: `cls`, `cls._order_branches_for_reinsertion`, `isinstance`, `walked_branches.append`, `ConclusionSelectorBranch`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:219 (RippleDownRulesSerializer.to_source)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:42 (ConclusionSelectorBranch.subtree)`
- Test references: `test/krrood_test/test_eql/test_core/test_rule_tree_decomposition.py:67 (test_rule_conditions_keep_sibling_branches_of_each_kind_in_the_order_added)`, `test/krrood_test/test_eql/test_core/test_rule_tree_decomposition.py:86 (test_a_bare_condition_decomposes_into_itself_without_branches)`, `test/krrood_test/test_eql_rdr/test_serialization.py:344 (test_recorded_corner_case_is_embedded_in_the_generated_source)`, `test/krrood_test/test_eql_rdr/test_serialization.py:363 (test_recorded_corner_case_with_an_enum_field_round_trips_through_the_generated_source)`

#### `DecomposedRuleTree._order_branches_for_reinsertion`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:L90-L109`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py#L90-L109) (20 LOC)

```python
@classmethod
def _order_branches_for_reinsertion(cls, *, walked_branches: list[ConclusionSelectorBranch]) -> list[ConclusionSelectorBranch]
```

**Explanation:** Order the branches as walked from the root into the order they were
added: the walk meets inward-growing branches in that order and
outward-growing ones in reverse, so each run of same-direction
branches is ordered on its own.

**Parameters:**
- `walked_branches`: `list[ConclusionSelectorBranch]` — The branches in the order the walk from the root met them.

**Returns:** `list[ConclusionSelectorBranch]` — The branches in the order they have to be added again.

**Implementation Details:**
- Key calls: `itertools.groupby`, `list`, `branches.extend`, `reversed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:84 (DecomposedRuleTree.from_condition)`

#### `DecomposedRuleTree.rule_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py:L111-L119`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/decomposition.py#L111-L119) (9 LOC)

```python
def rule_conditions(self) -> list[SymbolicExpression]
```

**Explanation:** The condition of every rule in this tree, in pre-order: the base condition, then
the rules of each branch in the order the branches have to be added again.

**Returns:** `list[SymbolicExpression]` — Returns `conditions`.

**Implementation Details:**
- Key calls: `conditions.extend`, `branch.subtree.rule_conditions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:270 (RippleDownRulesSerializer._render_corner_cases)`
- Test references: `test/krrood_test/test_eql/test_core/test_rule_tree_decomposition.py:70 (test_rule_conditions_keep_sibling_branches_of_each_kind_in_the_order_added)`, `test/krrood_test/test_eql_rdr/test_serialization.py:344 (test_recorded_corner_case_is_embedded_in_the_generated_source)`, `test/krrood_test/test_eql_rdr/test_serialization.py:363 (test_recorded_corner_case_with_an_enum_field_round_trips_through_the_generated_source)`
