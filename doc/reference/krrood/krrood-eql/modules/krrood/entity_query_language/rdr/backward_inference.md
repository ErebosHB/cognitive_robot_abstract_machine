[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.backward_inference`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py) (295 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 4 top-level functions, 8 total functions/methods (4 active, 4 test-only, 0 unreferenced)

## Overview

Implements backward inference over EQL-native Ripple-Down Rules trees (`SufficientConditionSet`, `ConclusionSufficientConditionSets`, `BackwardInferenceIndex`, `get_conclusion_sufficient_conditions_from_a_rule_tree`). Walks `ConclusionSelector` DAGs backwards to decompose sibling branches into leaf `GuardCondition` paths and indexes all sufficient condition sets by concluded value.

> **Module docstring:** Backward inference for EQL-RDR rule trees.

Given a target conclusion value (e.g. `Species.molusc`), traverse the rule-tree (The
rules form a tree, but if you look at the level of the used expressions, it is a
directed acyclic graph) backwards to enumerate every rule path that could produce it.
Each path accumulates *guard conditions* from the
`Refinement`/`Alternative`/`Next` selectors and wraps the result as a
`SufficientConditionSet`. The full answer is the disjunction of all such sets (a
DNF formula).

This is backward chaining — goal-directed reasoning that works backwards through the
rule tree, the inverse of forward evaluation / classification.

## Contents

- **Top-Level Functions:** [`_leaf_guards`](#_leaf_guards), [`_collect_rule_paths`](#_collect_rule_paths), [`_index_conclusions_by_value`](#_index_conclusions_by_value), [`get_conclusion_sufficient_conditions_from_a_rule_tree`](#get_conclusion_sufficient_conditions_from_a_rule_tree)
- **Classes:** [`SufficientConditionSet`](#class-sufficientconditionset) (1 methods), [`ConclusionSufficientConditionSets`](#class-conclusionsufficientconditionsets) (1 methods), [`_RulePath`](#class-_rulepath) (0 methods), [`BackwardInferenceIndex`](#class-backwardinferenceindex) (2 methods)

## Top-Level Functions

### `_leaf_guards`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L121-L153`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L121-L153) (33 LOC)

```python
def _leaf_guards(expression: SymbolicExpression, negated: bool) -> list[GuardCondition]
```

**Explanation:** Decomposes any rule-tree expression into a flat list of atomic, human-readable `GuardCondition` objects capturing whether a sibling branch was taken. Dispatches to `SelectorBranchSemantics.most_specific_for(expression)` when `expression` is a `ConclusionSelector`, pushes negation polarity inward through `Not(ConclusionSelector)` wrappers, and bottoms out on a single `[GuardCondition(original_expression=expression, negated=negated)]` for leaf predicates.

**Contract (Docstring):** Decompose an expression into leaf-level branch-choice predicates.

This is not tree traversal — it is predicate decomposition. It answers the question:
"when this expression appears as a path guard (i.e. a competing sibling branch), what
are the minimal leaf conditions that capture whether that sibling's branch was taken?"

Each selector's own rule lives on its
`krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics`;
handled here are only the two cases that are not selector-specific — pushing a negation
through a wrapped selector, and bottoming out on a leaf predicate.

The result is always leaf-level `GuardCondition` objects, never selectors, so
guards remain human-readable and directly evaluable.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression to decompose into leaf guards.
- `negated`: `bool` — Whether the guard polarity is negated.

**Returns:** `list[GuardCondition]` — The flat list of leaf `GuardCondition` objects.

**Implementation Details:**
- Recursive implementation.
- Key calls: `GuardCondition`, `isinstance`, `_leaf_guards`, `semantics.sibling_guards`, `SelectorBranchSemantics.most_specific_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:185 (_collect_rule_paths)`
- Test references: `test/krrood_test/test_eql_rdr/test_backward_inference.py:455 (test_not_of_refinement_decomposes_to_the_negated_base_condition)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:186 (test_refinement_sibling_guard_is_its_base_condition_only)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:199 (test_refinement_branches_exclude_each_other)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:222 (test_alternative_negated_sibling_guard_is_de_morgan_over_both_sides)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:236 (test_alternative_branches_guard_the_second_against_the_first)` (+3 more)

### `_collect_rule_paths`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L156-L188`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L156-L188) (33 LOC)

```python
def _collect_rule_paths(node: SymbolicExpression, guard: list[GuardCondition]) -> Iterator[_RulePath]
```

**Explanation:** Recursively traverses an EQL-RDR `ConclusionSelector` DAG, accumulating branch-entry `GuardCondition`s and yielding one `_RulePath` for every leaf rule carrying `Add` conclusions. Uses `SelectorBranchSemantics.most_specific_for(expression=node)` to enumerate each selector's child branches and their entry guards; at non-selector leaf nodes, emits a `_RulePath` appending the leaf itself as a positive guard whenever `node.conclusions_of_type(Add)` is non-empty.

**Contract (Docstring):** Recursively walk the selector DAG, yielding a path for every leaf rule.

Which children a selector is descended into, and what entering each one contributes to
the accumulated *guard*, is the selector's own
`krrood.entity_query_language.rdr.branch_semantics.SelectorBranchSemantics`.
A node with no such semantics is a leaf rule: it guards itself positively and
terminates the path.

**Parameters:**
- `node`: `SymbolicExpression` — The rule-tree node to walk.
- `guard`: `list[GuardCondition]` — The guard conditions accumulated on the way to *node*.

**Returns:** `Iterator[_RulePath]` — One `_RulePath` per leaf rule reachable from *node*.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `semantics.branches`, `_collect_rule_paths`, `list`, `node.conclusions_of_type`, `_RulePath`, `tuple`, `GuardCondition`, `SelectorBranchSemantics.most_specific_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:206 (_index_conclusions_by_value)`
- Test references: `test/krrood_test/test_eql_rdr/test_branch_semantics.py:313 (test_a_new_selector_directs_the_path_walk_without_editing_the_traversal)`

### `_index_conclusions_by_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L195-L220`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L195-L220) (26 LOC)

```python
def _index_conclusions_by_value(conditions_root: SymbolicExpression) -> dict[Any, ConclusionSufficientConditionSets]
```

**Explanation:** Performs a single pass over `_collect_rule_paths(conditions_root, [])` to invert a rule tree from rules to conclusion values. Buckets every unique `add_node.unwrapped_value` per path into `SufficientConditionSet(conditions=path.conditions)` and returns a dictionary mapping each conclusion value to its `ConclusionSufficientConditionSets` for backward inference and auto-condition resolution.

**Contract (Docstring):** One full traversal of the rule tree; buckets every conclusion value once.

**Parameters:**
- `conditions_root`: `SymbolicExpression` — The root of the rule tree's condition DAG.

**Returns:** `dict[Any, ConclusionSufficientConditionSets]` — A dict mapping each conclusion value to its `ConclusionSufficientConditionSets`.

**Implementation Details:**
- Key calls: `ConclusionSufficientConditionSets`, `tuple`, `buckets.items`, `_collect_rule_paths`, `set`, `buckets[value].append`, `SufficientConditionSet`, `seen.add`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:261 (BackwardInferenceIndex.query)`

### `get_conclusion_sufficient_conditions_from_a_rule_tree`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L274-L295`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L274-L295) (22 LOC)

```python
def get_conclusion_sufficient_conditions_from_a_rule_tree(expression: SymbolicExpression | None, conclusion_value: Any) -> ConclusionSufficientConditionSets
```

**Explanation:** Inspect the rule tree for every rule path that produces *conclusion_value*.

Each discovered path yields one `SufficientConditionSet` containing the
complete set of conditions (including guards from `Refinement` and `Alternative`
selectors) that must be true for the path to be traversed.

When no path exists, returns a `ConclusionSufficientConditionSets` with
`is_satisfiable() == False`.

**Parameters:**
- `expression`: `SymbolicExpression | None` — Any node belonging to the rule tree, or `None` for an empty tree. The condition DAG's root is resolved from it via `_conditions_root_`.
- `conclusion_value`: `Any` — The target value to search for.

**Returns:** `ConclusionSufficientConditionSets` — The backward-inference knowledge.

**Implementation Details:**
- Key calls: `BackwardInferenceIndex().query`, `BackwardInferenceIndex`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (19 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 19)
- Test references: `test/krrood_test/test_eql_rdr/test_backward_inference.py:134 (test_backward_inference_resolves_conditions_root_from_any_tree_node)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:137 (test_backward_inference_resolves_conditions_root_from_any_tree_node)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:147 (test_conclusion_knowledge_is_satisfiable_only_with_at_least_one_path)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:156 (test_conclusion_knowledge_is_satisfiable_only_with_at_least_one_path)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:171 (test_bare_condition_rule_is_its_own_sufficient_guard)` (+14 more)

## Classes

### Class `SufficientConditionSet`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L39-L73`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L39-L73) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 5 prod, 8 test

One rule path's complete conditions to conclude a specific conclusion value.

The conditions are stored as `GuardCondition` tuples. Use
`evaluate_against` to check them against a concrete case without mutating the
original rule tree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditions` | `tuple[GuardCondition, ...]` | *(required)* | The conditions that all must hold to conclude a specific conclusion value. |

#### `SufficientConditionSet.evaluate_against`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L53-L73`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L53-L73) (21 LOC)

```python
def evaluate_against(self, *, shared_variable: Variable, case: Any) -> bool
```

**Explanation:** Evaluate every condition against *case* bound to *shared_variable*.

Delegates per-guard evaluation to `GuardCondition.holds_for`. All
conditions must hold for the result to be `True`.

**Parameters:**
- `shared_variable`: `Variable` — The EQL variable the conditions range over (the rule tree's `case_variable`).
- `case`: `Any` — The concrete case object to evaluate against.

**Returns:** `bool` — `True` if every guard condition is satisfied.

**Implementation Details:**
- Key calls: `all`, `guard.holds_for`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (23 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 23)
- Test references: `test/krrood_test/test_eql_rdr/test_backward_inference.py:96 (test_sufficient_condition_set_requires_every_guard_to_hold)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:102 (test_sufficient_condition_set_requires_every_guard_to_hold)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:108 (test_sufficient_condition_set_requires_every_guard_to_hold)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:178 (test_bare_condition_rule_is_its_own_sufficient_guard)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:184 (test_bare_condition_rule_is_its_own_sufficient_guard)` (+18 more)

### Class `ConclusionSufficientConditionSets`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L77-L97`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L77-L97) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 17 prod, 6 test

The rule tree's complete backward-inference knowledge about one conclusion value.

In other words, it is the known sets of sufficient conditions any of which if
satisfied implies the conclusion value

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conclusion_value` | `Any` | *(required)* | The queried conclusion value (e.g. `Species.molusc`). |
| `sufficient_condition_sets` | `tuple[SufficientConditionSet, ...]` | *(required)* | Every rule path that can produce this conclusion, as sufficient condition sets. |

#### `ConclusionSufficientConditionSets.is_satisfiable`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L95-L97`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L95-L97) (3 LOC)

```python
def is_satisfiable(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — `True` when at least one rule path exists for this value.

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Test references: `test/krrood_test/test_eql_rdr/test_backward_inference.py:142 (test_backward_inference_resolves_conditions_root_from_any_tree_node)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:150 (test_conclusion_knowledge_is_satisfiable_only_with_at_least_one_path)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:159 (test_conclusion_knowledge_is_satisfiable_only_with_at_least_one_path)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:201 (test_conclusion_value_with_no_rule_path_is_unsatisfiable)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:489 (test_index_builds_once_and_serves_every_conclusion_value_from_cache)` (+3 more)

### Class `_RulePath`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L105-L118`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L105-L118) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

An internal value object for one discovered rule path during traversal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditions` | `tuple[GuardCondition, ...]` | *(required)* | Guard conditions accumulated along the path to these add nodes. |
| `add_nodes` | `tuple[Add, ...]` | *(required)* | Conclusion nodes at the leaf of this rule path. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BackwardInferenceIndex`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L224-L267`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L224-L267) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

Lazy cache of the rule tree's backward-inference results.

On first query after construction (or after `invalidate`), one full traversal
builds the entire index for all conclusion values in a single pass. Subsequent
queries for any value are O(1) dict lookups.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_cache` | `dict[Any, ConclusionSufficientConditionSets] \| None` | `field(default=None, init=False)` | The full index of all conclusion values, or `None` if the index is not built. |

#### `BackwardInferenceIndex.invalidate`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L240-L242`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L240-L242) (3 LOC)

```python
def invalidate(self) -> None
```

**Explanation:** Implementation defined in source.

**Returns:** `None` — None. Marks the cache stale so the next query rebuilds.

**Implementation Details:**
- Mutates state: `self._cache`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_eql_rdr/test_backward_inference.py:503 (test_invalidate_forces_the_next_query_to_rebuild)`

#### `BackwardInferenceIndex.query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:L244-L267`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py#L244-L267) (24 LOC)

```python
def query(self, *, expression: SymbolicExpression | None, conclusion_value: Any) -> ConclusionSufficientConditionSets
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression | None` — Any node belonging to the rule tree, or `None` for an empty tree. The condition DAG's root is resolved from it via `_conditions_root_`.
- `conclusion_value`: `Any` — The target value to search for.

**Returns:** `ConclusionSufficientConditionSets` — The backward-inference knowledge for *conclusion_value*.

**Implementation Details:**
- Mutates state: `self._cache`
- Key calls: `self._cache.get`, `ConclusionSufficientConditionSets`, `_index_conclusions_by_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:293 (get_conclusion_sufficient_conditions_from_a_rule_tree)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1293 (test_sharded_object_pass_keeps_shelf_contents_regardless_of_shard)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:242 (test_theme_dominant_type_survives_a_database_round_trip)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:476 (test_index_builds_once_and_serves_every_conclusion_value_from_cache)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:482 (test_index_builds_once_and_serves_every_conclusion_value_from_cache)`, `test/krrood_test/test_eql_rdr/test_backward_inference.py:500 (test_invalidate_forces_the_next_query_to_rebuild)`
