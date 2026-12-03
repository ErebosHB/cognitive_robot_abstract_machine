[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.core.expression_structure`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py) (134 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 7 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Provides pure structural and semantic tree queries over EQL expression ASTs without constructing new nodes or touching rendering concerns: `walk_chain`, `chain_root`, `root_variable_ids`, `boolean_terminal_attribute`, `chain_ends_in_boolean_terminal`, `is_date_type`, and `is_temporal`. Shared across query compilation, causal analysis, and verbalization.

> **Module docstring:** Pure structural and semantic queries over EQL expression trees.

These helpers answer questions about an expression's *shape* — its navigation chain,
its chain root, whether it reaches a boolean, whether it denotes a temporal value —
without building anything or touching any rendering concern. They live in the core (next
to the expression classes) because the facts they expose are domain knowledge of the
query algebra, usable by any consumer (evaluation, optimization, verbalization, …),
and they delegate to the existing `MappedVariable` access-path properties rather
than re- walking the tree.

## Contents

- **Top-Level Functions:** [`walk_chain`](#walk_chain), [`chain_root`](#chain_root), [`root_variable_ids`](#root_variable_ids), [`boolean_terminal_attribute`](#boolean_terminal_attribute), [`chain_ends_in_boolean_terminal`](#chain_ends_in_boolean_terminal), [`is_date_type`](#is_date_type), [`is_temporal`](#is_temporal)

## Top-Level Functions

### `walk_chain`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:L29-L45`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py#L29-L45) (17 LOC)

```python
def walk_chain(expression: SymbolicExpression) -> tuple[list[MappedVariable], SymbolicExpression]
```

**Explanation:** Walk a `MappedVariable` chain outward-first.

Example: for `robot.arm.joint` the chain is
`[Attribute('joint'), Attribute('arm')]` and root is the `robot` variable.

**Parameters:**
- `expression`: `SymbolicExpression` — Any expression; non-`MappedVariable` expressions return an empty chain with *expression* as the root.

**Returns:** `tuple[list[MappedVariable], SymbolicExpression]` — Tuple `(chain, root)` — the access path (root-adjacent first, terminal last) and the chain base.

**Implementation Details:**
- Key calls: `isinstance`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (20 sites) (cross-pkg: 0, intra-pkg: 20, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:132 (is_temporal)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:105 (ChainPlanner.plan)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:73 (single_hop_attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:173 (is_boolean_attribute_chain)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:169 (_relational_binding)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:181 (_single_relational_hop)` (+14 more)
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:41 (test_walk_chain_on_plain_variable_is_empty_with_self_root)`, `test/krrood_test/test_eql/test_expression_structure.py:51 (test_walk_chain_on_attribute_yields_chain_and_variable_root)`, `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:64 (<module>)`, `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:68 (<module>)`, `test/krrood_test/test_eql/test_verbalization/test_method_call_chains.py:68 (test_a_call_names_no_hop_of_its_own)` (+2 more)

### `chain_root`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:L48-L59`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py#L48-L59) (12 LOC)

```python
def chain_root(expression: SymbolicExpression) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — Any expression.

**Returns:** `SymbolicExpression` — The non-`MappedVariable` root of *expression* (the deepest non-`MappedVariable` node, or *expression* itself when it is not a `MappedVariable`), found without building the full chain list.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:71 (root_variable_ids)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1230 (Entity.aggregated_selections)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:157 (references)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:215 (fold_shared_subject_comparisons)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:304 (superlative_aggregation)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:427 (InferencePlanner._condition_left_owner_id)` (+1 more)
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:58 (test_chain_root_of_attribute_is_the_base_variable)`, `test/krrood_test/test_eql/test_expression_structure.py:59 (test_chain_root_of_attribute_is_the_base_variable)`

### `root_variable_ids`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:L62-L73`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py#L62-L73) (12 LOC)

```python
def root_variable_ids(expressions: Iterable[SymbolicExpression]) -> set[uuid.UUID]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expressions`: `Iterable[SymbolicExpression]` — Any expressions.

**Returns:** `set[uuid.UUID]` — The ids of the distinct `Variable` chain-roots among *expressions* (e.g. for `employee.department` the root is the `employee` variable). Expressions whose root is not a `Variable` contribute nothing.

**Implementation Details:**
- Key calls: `chain_root`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:282 (GroupedBy.group_key_root_ids)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:429 (QueryPlanner._discourse_root)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:69 (test_root_variable_ids_collects_distinct_variable_roots)`, `test/krrood_test/test_eql/test_expression_structure.py:70 (test_root_variable_ids_collects_distinct_variable_roots)`, `test/krrood_test/test_eql/test_expression_structure.py:71 (test_root_variable_ids_collects_distinct_variable_roots)`

### `boolean_terminal_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:L76-L98`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py#L76-L98) (23 LOC)

```python
def boolean_terminal_attribute(chain: list[MappedVariable]) -> Attribute | None
```

**Explanation:** A method that returns a `bool` is read as such an attribute too: the call adds
nothing a reader can name, so `body.has_collision()` reaches its `bool` through
`has_collision` exactly as a `bool` field would.

**Parameters:**
- `chain`: `list[MappedVariable]` — A walked chain (root-adjacent first).

**Returns:** `Attribute | None` — The attribute the walked *chain* reaches a `bool` through, or `None` when the chain reaches something else.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:107 (chain_ends_in_boolean_terminal)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:179 (ChainAssembler._boolean_navigation)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_method_call_chains.py:94 (test_a_boolean_method_is_the_chains_boolean_terminal)`, `test/krrood_test/test_eql/test_verbalization/test_method_call_chains.py:116 (test_a_value_returning_method_is_no_boolean_terminal)`

### `chain_ends_in_boolean_terminal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:L101-L107`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py#L101-L107) (7 LOC)

```python
def chain_ends_in_boolean_terminal(chain: list[MappedVariable]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `chain`: `list[MappedVariable]` — A walked chain (root-adjacent first).

**Returns:** `bool` — `True` when the walked *chain* reaches a `bool` (the predicative *"<navigation> is <attribute>"* form).

**Implementation Details:**
- Key calls: `boolean_terminal_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:110 (ChainPlanner.plan)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:174 (is_boolean_attribute_chain)`

### `is_date_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:L110-L117`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py#L110-L117) (8 LOC)

```python
def is_date_type(type_: object) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `object` — Any value, typically an expression's `_type_` (which may be `None` or a non-type callable).

**Returns:** `bool` — `True` when *type_* is `datetime.date` or a subclass (`datetime.datetime` included, since it derives from `date`).

**Implementation Details:**
- Key calls: `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:130 (is_temporal)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:133 (is_temporal)`

### `is_temporal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py:L120-L134`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/expression_structure.py#L120-L134) (15 LOC)

```python
def is_temporal(expression: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — Any EQL expression.

**Returns:** `bool` — `True` when *expression* denotes a date or datetime value or variable. Date-only fields count: `datetime` derives from `date`, and the temporal comparators (*"before"*, *"no later than"*) read naturally for both.

**Implementation Details:**
- Key calls: `isinstance`, `walk_chain`, `bool`, `is_date_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:444 (comparator_operator)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:117 (test_is_temporal_recognizes_datetime_value_and_attribute)`, `test/krrood_test/test_eql/test_expression_structure.py:118 (test_is_temporal_recognizes_datetime_value_and_attribute)`, `test/krrood_test/test_eql/test_expression_structure.py:128 (test_is_temporal_recognizes_date_value_and_attribute)`, `test/krrood_test/test_eql/test_expression_structure.py:129 (test_is_temporal_recognizes_date_value_and_attribute)`, `test/krrood_test/test_eql/test_expression_structure.py:137 (test_is_temporal_is_false_for_non_temporal_value_and_attribute)` (+1 more)
