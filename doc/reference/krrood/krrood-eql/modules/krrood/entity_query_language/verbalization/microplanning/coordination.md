[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.microplanning.coordination`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py) (901 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 11 classes, 18 top-level functions, 23 total functions/methods (22 active, 1 test-only, 0 unreferenced)

## Overview

Implements conjunction-reduction and coordination microplanning (901 LOC): `ConjunctReducer`, `RangeBoundFold`/`RangeFold` (`'between low and high'`), `CoindexedComparisonFold`/`CoindexedFold` (`'have the same ...'` / `'are ... those of ...'`), `SharedSubjectComparisons`, `SharedSubjectConjunction`, owner grouping (`group_by_owner`, `group_consecutive_by_owner`), and phrase builders (`build_between`, `between_phrase`, `disjunctive_phrase`, `one_of`).

> **Module docstring:** Coordination — the conjunction-reduction (aggregation) microplanning task.

Two stages live here, top to bottom:

* **EQL-level conjunct reduction** — the `ConjunctReducer` pass folds a flat conjunct list
  (e.g. an `AND`'s operands) into one where recognizable groups become first-class fold *artifacts*
  (`RangeFold`, `CoindexedFold`) that the grammar then renders. Each fold is a
  `ConjunctFold` strategy in the reducer's ordered registry — adding a fold is a new strategy,
  nothing else changes (open/closed). This is the *one* place a caller goes to simplify conjuncts.
* **VerbalizationFragment-level coordination builders** — `build_between` and `oxford_comma`
  (re-exported from the fragment layer) assemble already-rendered pieces into a coordinated phrase.

References: :cite:t:`reiter2000building` and :cite:t:`dalianis1999aggregation` — aggregation realised via coordination /
conjunction reduction.

## Contents

- **Top-Level Functions:** [`reduce_conjuncts`](#reduce_conjuncts), [`chain_key`](#chain_key), [`subject_key`](#subject_key), [`_classify`](#_classify), [`fold_range_pairs`](#fold_range_pairs), [`has_pair`](#has_pair), [`_attribute_pair`](#_attribute_pair), [`_terminal_attribute`](#_terminal_attribute), [`coindexed_signature`](#coindexed_signature), [`fold_coindexed_groups`](#fold_coindexed_groups), [`group_by_owner`](#group_by_owner), [`group_consecutive_by_owner`](#group_consecutive_by_owner), [`coindexed_natural_parts`](#coindexed_natural_parts), [`build_between`](#build_between), [`between_phrase`](#between_phrase), [`_between_operator`](#_between_operator), [`disjunctive_phrase`](#disjunctive_phrase), [`one_of`](#one_of)
- **Classes:** [`RangeFold`](#class-rangefold) (0 methods), [`CoindexedFold`](#class-coindexedfold) (0 methods), [`SharedSubjectComparisons`](#class-sharedsubjectcomparisons) (0 methods), [`SharedSubjectConjunction`](#class-sharedsubjectconjunction) (0 methods), [`CoindexedNaturalParts`](#class-coindexednaturalparts) (0 methods), [`ConjunctFold`](#class-conjunctfold) (1 methods), [`RangeBoundFold`](#class-rangeboundfold) (1 methods), [`CoindexedComparisonFold`](#class-coindexedcomparisonfold) (1 methods), [`ConjunctReducer`](#class-conjunctreducer) (1 methods), [`_RangeBound`](#class-_rangebound) (0 methods), [`OwnerGroup`](#class-ownergroup) (0 methods)

## Top-Level Functions

### `reduce_conjuncts`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L296-L308`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L296-L308) (13 LOC)

```python
def reduce_conjuncts(conjuncts: list[SymbolicExpression]) -> ConjunctList
```

**Explanation:** Reduce a flat conjunct list by every coordination fold — the single entry every
conjunct-rendering caller uses, so none has to know a fold exists.

>>> robot = variable(Robot, [])
>>> [type(item).__name__ for item in reduce_conjuncts([robot.battery >= 20, robot.battery <= 80])]
['RangeFold']

**Parameters:**
- `conjuncts`: `list[SymbolicExpression]` — A flat list of conjuncts (e.g. the operands of an `AND`).

**Returns:** `ConjunctList` — The reduced list (raw expressions interleaved with range / co-indexed folds).

**Implementation Details:**
- Key calls: `ConjunctReducer().reduce`, `ConjunctReducer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 9)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:119 (ConditionAssembler.as_statements)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:549 (as_subject_restrictions)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:66 (test_complementary_bounds_fold_to_a_single_range)`, `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:74 (test_bounds_in_reverse_order_still_fold_by_direction_not_position)`, `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:90 (test_bounds_on_distinct_chains_do_not_fold)`, `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:102 (test_three_bounds_fold_one_pair_and_leave_the_remainder)`, `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:119 (test_lone_coindexed_comparison_is_not_folded)` (+4 more)

### `chain_key`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L323-L343`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L323-L343) (21 LOC)

```python
def chain_key(expression: SymbolicExpression) -> ChainKey | None
```

**Explanation:** …))` — or `None``.

>>> robot = variable(Robot, [])
>>> chain_key(robot.battery) == chain_key(robot.battery)
True
>>> chain_key(robot) is None
True

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `ChainKey | None` — The hashable identity of a pure attribute chain — ``(root_id, ((name, owner),

**Implementation Details:**
- Key calls: `tuple`, `isinstance`, `parts.append`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:207 (fold_shared_subject_comparisons)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:357 (subject_key)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:514 (coindexed_signature)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:515 (coindexed_signature)`

### `subject_key`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L346-L362`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L346-L362) (17 LOC)

```python
def subject_key(expression: SymbolicExpression) -> ChainKey | None
```

**Explanation:** attribute chain, or `(variable_id, ())` for a bare variable — so a fold can group bounds on a
bare variable (*"an Integer"*) as readily as on a chain. `None` for anything else.

>>> x = variable(int, [])
>>> subject_key(x) == subject_key(x)
True
>>> subject_key(variable(Robot, []).battery) is not None
True

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `ChainKey | None` — The hashable identity of a comparison's subject — `chain_key` for a pure

**Implementation Details:**
- Key calls: `isinstance`, `chain_key`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:378 (_classify)`

### `_classify`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L365-L385`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L365-L385) (21 LOC)

```python
def _classify(conjunct: SymbolicExpression) -> tuple[ChainKey, _RangeBound] | None
```

**Explanation:** >>> robot = variable(Robot, [])
>>> _classify(robot.battery >= 20)[1] is _RangeBound.LOWER
True
>>> _classify(robot) is None
True

**Parameters:**
- `conjunct`: `SymbolicExpression` — A candidate conjunct.

**Returns:** `tuple[ChainKey, _RangeBound] | None` — `(chain_key, _RangeBound)` when *conjunct* is a bound comparison, else `None`.

**Implementation Details:**
- Key calls: `subject_key`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:411 (fold_range_pairs)`

### `fold_range_pairs`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L388-L437`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L388-L437) (50 LOC)

```python
def fold_range_pairs(conjuncts: list[SymbolicExpression]) -> list[SymbolicExpression | RangeFold]
```

**Explanation:** Greedily pairs complementary lower (`>`/`>=`) and upper (`<`/`<=`) bound comparators on the same attribute `ChainKey` into `RangeFold` nodes while preserving the order of all other conjuncts. Uses bound direction rather than syntactic order so `x <= 10` before `x >= 1` still produces `RangeFold(lower=1, upper=10)`, placing the fold at `min(i, j)` and marking `max(i, j)` dropped.

**Contract (Docstring):** Fold complementary lower/upper bound comparisons on the same chain into range items,
preserving the order of everything else.

Direction (not position) decides which operand is the lower vs upper bound, so `t.x <= high`
written before `t.x >= low` still yields `between low and high`. Folding is greedy: the first
unfolded bound in one direction pairs with the first arriving opposite-direction bound on the
same chain.

The fold surfaces as a *"between … and …"* rendering:

>>> transaction = variable(BankTransaction, [])
>>> verbalize_expression(an(entity(transaction).where(
...     transaction.booking_date >= datetime.datetime(2026, 5, 15),
...     transaction.booking_date <= datetime.datetime(2026, 5, 30))))
'Find a BankTransaction whose booking_date is between May 15, 2026 and May 30, 2026'

**Parameters:**
- `conjuncts`: `list[SymbolicExpression]` — A flat list of conjuncts (e.g. the operands of an `AND`).

**Returns:** `list[SymbolicExpression | RangeFold]` — A list whose items are either the original expressions or range folds.

**Implementation Details:**
- Key calls: `enumerate`, `awaiting.setdefault`, `queue.pop`, `min`, `RangeFold`, `max`, `queue.append`, `len`, `list`, `_classify`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:262 (fold_shared_subject_conjunction)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:240 (RangeBoundFold.apply)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:451 (has_pair)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:246 (test_reduce_conjuncts_is_a_no_op_without_a_co_indexed_group)`, `test/krrood_test/test_eql/test_verbalization/test_restriction_placement.py:64 (test_range_fold_selects_the_whose_range_form)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2728 (test_fold_range_pairs_is_position_independent)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2733 (test_fold_range_pairs_is_position_independent)`

### `has_pair`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L440-L451`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L440-L451) (12 LOC)

```python
def has_pair(conjuncts: list[SymbolicExpression]) -> bool
```

**Explanation:** >>> robot = variable(Robot, [])
>>> has_pair([robot.battery >= 20, robot.battery <= 80])
True
>>> has_pair([robot.battery >= 20])
False

**Parameters:**
- `conjuncts`: `list[SymbolicExpression]` — A flat list of conjuncts.

**Returns:** `bool` — `True` when range folding would produce at least one range fold.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `fold_range_pairs`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:160 (test_has_pair_false_without_complementary_bounds)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:161 (test_has_pair_false_without_complementary_bounds)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2730 (test_fold_range_pairs_is_position_independent)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2748 (test_fold_range_pairs_ignores_unrelated_bounds)`

### `_attribute_pair`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L457-L466`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L457-L466) (10 LOC)

```python
def _attribute_pair(node: SymbolicExpression) -> tuple[str, type] | None
```

**Explanation:** >>> terminal, _ = walk_chain(variable(LoveBirds, []).bird_1.name)
>>> _attribute_pair(terminal[-1]) == ("name", Bird)
True

**Parameters:**
- `node`: `SymbolicExpression`

**Returns:** `tuple[str, type] | None` — `(name, owner)` when *node* is an `Attribute` hop, else `None`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:734 (coindexed_natural_parts)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:735 (coindexed_natural_parts)`

### `_terminal_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L469-L479`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L469-L479) (11 LOC)

```python
def _terminal_attribute(expression: SymbolicExpression) -> Attribute | None
```

**Explanation:** `p.begin.month`), or `None` when the chain does not end in an attribute.

>>> _terminal_attribute(variable(LoveBirds, []).bird_1.name)._attribute_name_
'name'

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `Attribute | None` — The leaf `Attribute` of a `MappedVariable` chain (e.g. `month` of

**Implementation Details:**
- Key calls: `isinstance`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:507 (coindexed_signature)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:508 (coindexed_signature)`

### `coindexed_signature`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L482-L518`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L482-L518) (37 LOC)

```python
def coindexed_signature(conjunct: SymbolicExpression) -> tuple[tuple, tuple[str, type]] | None
```

**Explanation:** Checks whether a candidate `conjunct` is a foldable co-indexed comparison (e.g., `p.begin.month == p.end.month`) whose operator belongs to `COINDEXED_OPERATORS`, whose two sides are pure attribute chains terminating in the identical `(attribute_name, owner_class)` leaf, and whose prefixes have valid `chain_key`s. Returns `((operation, left_prefix_key, right_prefix_key), leaf)` for grouping, or `None` when any guard fails.

**Contract (Docstring):** Recognise a co-indexed comparison — a comparator whose two sides compare the *same* leaf
attribute across two attribute-chain prefixes (`p.begin.month == p.end.month`).

The guard is strict: it only fires on a foldable operator, on two pure attribute chains with an
identical terminal attribute on both sides, and on prefixes that are themselves pure attribute
chains. Anything else returns `None` (→ no fold).

>>> lovebirds = variable(LoveBirds, [])
>>> coindexed_signature(lovebirds.bird_1.name == lovebirds.bird_2.name)[1] == ("name", Bird)
True
>>> coindexed_signature(lovebirds.bird_1.name != lovebirds.bird_2.name) is None
True

**Parameters:**
- `conjunct`: `SymbolicExpression` — A candidate conjunct.

**Returns:** `tuple[tuple, tuple[str, type]] | None` — `((operation, left_prefix_key, right_prefix_key), (terminal_name, terminal_owner))` — the grouping signature and the co-indexed leaf — or `None`.

**Implementation Details:**
- Key calls: `chain_key`, `_terminal_attribute`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:215 (_lone_coindexed_fold)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:552 (fold_coindexed_groups)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:197 (test_coindexed_signature_groups_same_prefixes_and_operator)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:198 (test_coindexed_signature_groups_same_prefixes_and_operator)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:205 (test_coindexed_signature_rejects_non_foldable_and_mismatches)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:206 (test_coindexed_signature_rejects_non_foldable_and_mismatches)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:207 (test_coindexed_signature_rejects_non_foldable_and_mismatches)`

### `fold_coindexed_groups`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L521-L577`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L521-L577) (57 LOC)

```python
def fold_coindexed_groups(items: list[SymbolicExpression | RangeFold]) -> list[SymbolicExpression | RangeFold | CoindexedFold]
```

**Explanation:** Reduces groups of two or more co-indexed comparators sharing the same `(operation, left_prefix_key, right_prefix_key)` signature into a single `CoindexedFold` placed at the group's earliest position while preserving the order of all other items and skipping existing `RangeFold`/`CoindexedFold` entries. Deduplicates repeated leaves via `dict.fromkeys` so comparing the same attribute twice does not emit redundant names.

**Contract (Docstring):** Fold groups of co-indexed comparators (`p.begin.X == p.end.X` for several `X`) on the same
prefixes and operator into one `CoindexedFold`, preserving the order of everything else.

Runs over the already range-folded list (range folds and prior co-indexed folds pass through
untouched), so the two reductions compose without interfering. A group of fewer than two
comparators is never folded, and a leaf compared more than once across the same prefixes is one
co-indexed attribute (its terminal is listed once).

>>> import dataclasses
>>> Span = dataclasses.make_dataclass("Span", [("low", int), ("high", int)])
>>> Pair = dataclasses.make_dataclass("Pair", [("left", Span), ("right", Span)])
>>> pair = variable(Pair, [])
>>> [term[0] for term in fold_coindexed_groups(
...     [pair.left.low == pair.right.low, pair.left.high == pair.right.high])[0].terminals]
['low', 'high']
>>> [term[0] for term in fold_coindexed_groups(  # a repeated leaf collapses to one terminal
...     [pair.left.low == pair.right.low, pair.left.low == pair.right.low])[0].terminals]
['low']

**Parameters:**
- `items`: `list[SymbolicExpression | RangeFold]` — A list of conjuncts, possibly already containing `RangeFold` items.

**Returns:** `list[SymbolicExpression | RangeFold | CoindexedFold]` — The list with each co-indexed group reduced to a single fold at the group's first position.

**Implementation Details:**
- Key calls: `enumerate`, `groups.items`, `len`, `CoindexedFold`, `list`, `dict.fromkeys`, `groups.setdefault(signature[0], []).append`, `groups.setdefault`, `isinstance`, `coindexed_signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:261 (CoindexedComparisonFold.apply)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:139 (test_repeated_coindexed_leaf_is_listed_once)`, `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:149 (test_distinct_coindexed_leaves_are_all_kept)`, `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:161 (test_repeated_leaf_collapses_while_distinct_ones_remain)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:213 (test_fold_coindexed_groups_reduces_group_to_one_fold)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:224 (test_fold_coindexed_groups_preserves_order_of_unrelated_conjuncts)` (+3 more)

### `group_by_owner`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L611-L647`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L611-L647) (37 LOC)

```python
def group_by_owner(items: list[_Item], classify: OwnerClassifier) -> tuple[list[OwnerGroup], list[_Item]]
```

**Explanation:** Partitions `items` using `classify(item) -> (owner, payload) | None`, grouping all classified payloads under their `owner._id_` in first-seen owner order into `OwnerGroup` objects and collecting unclassified entries in `ungrouped`. Used by `MatchPlanner` to aggregate single-hop equalities per sub-object while keeping multi-hop or non-equality conditions separate.

**Contract (Docstring):** Group *items* by their owner's id — all items of one owner together, owners in first-seen order
— partitioning out the items that do not classify.

Used by the match planner: a construction pattern's single-hop equalities aggregate per object
(`position.x/y/z` group under `position`), while multi-hop / non-equality conditions fall to
the ungrouped remainder.

>>> employee = variable(Employee, [])
>>> groups, ungrouped = group_by_owner(["department", "salary"], lambda item: (employee, item))
>>> groups[0].items, ungrouped
(['department', 'salary'], [])

**Parameters:**
- `items`: `list[_Item]` — The sibling items to group.
- `classify`: `OwnerClassifier` — Maps an item to `(owner, payload)` or `None` (does not group).

**Returns:** `tuple[list[OwnerGroup], list[_Item]]` — `(groups, ungrouped)` — the owner groups and the items that did not classify.

**Implementation Details:**
- Key calls: `OwnerGroup`, `classify`, `ungrouped.append`, `order.append`, `builders[owner._id_][1].append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/planner.py:156 (MatchPlanner.plan)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_coordination_grouping.py:33 (test_group_by_owner_collects_all_same_owner_in_first_seen_order)`, `test/krrood_test/test_eql/test_verbalization/test_coordination_grouping.py:42 (test_group_by_owner_returns_unclassified_items_separately)`

### `group_consecutive_by_owner`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L650-L701`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L650-L701) (52 LOC)

```python
def group_consecutive_by_owner(items: list[_Item], classify: OwnerClassifier) -> list[OwnerGroup | _Item]
```

**Explanation:** Order-preserving run-length grouper that collapses each maximal contiguous run of `>= 2` items sharing the same `owner._id_` (via `classify`) into an `OwnerGroup`, leaving singleton runs and unclassified items in place. Used by `SelectionAssembler._folded` to merge adjacent attributes of one variable into a shared genitive phrase.

**Contract (Docstring):** Replace each maximal *consecutive* run of two-or-more items sharing one owner with a single
`OwnerGroup`, leaving every other item (a lone item, or one that does not classify) in
place — the order-preserving analogue of `reduce_conjuncts` for owner aggregation.

Used by the `set_of` selection grouping: a contiguous run of attributes on one owner folds
into a shared genitive (*"the department and salary of an Employee"*), while a run of one, or a
relational terminal, is said on its own.

>>> employee = variable(Employee, [])
>>> folded = group_consecutive_by_owner(["department", "salary"], lambda item: (employee, item))
>>> folded[0].items
['department', 'salary']

**Parameters:**
- `items`: `list[_Item]` — The sibling items, in order.
- `classify`: `OwnerClassifier` — Maps an item to `(owner, payload)` or `None` (not foldable).

**Returns:** `list[OwnerGroup | _Item]` — The items with each consecutive same-owner run of length ≥ 2 replaced by an `OwnerGroup`; everything else passes through unchanged.

**Implementation Details:**
- Key calls: `flush`, `classify`, `run_items.append`, `run_payloads.append`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:174 (SelectionAssembler._folded)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_coordination_grouping.py:50 (test_group_consecutive_only_folds_adjacent_same_owner_runs)`, `test/krrood_test/test_eql/test_verbalization/test_coordination_grouping.py:59 (test_group_consecutive_passes_a_lone_item_through_unchanged)`

#### `group_consecutive_by_owner.<locals>.flush`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L677-L681`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L677-L681) (5 LOC)

```python
def flush() -> None
```

**Explanation:** Nested closure inside `group_consecutive_by_owner` that emits an `OwnerGroup(owner=run_owner, items=list(run_payloads))` when the current same-owner run holds two or more items, or restores the original `run_items` verbatim when the run length is 0 or 1.

**Returns:** `None`

**Implementation Details:**
- Key calls: `len`, `result.append`, `OwnerGroup`, `list`, `result.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `group_consecutive_by_owner` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `coindexed_natural_parts`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L704-L744`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L704-L744) (41 LOC)

```python
def coindexed_natural_parts(fold: CoindexedFold) -> CoindexedNaturalParts | None
```

**Explanation:** Determines whether a `CoindexedFold` qualifies for the natural sibling-prefix phrasing (`'the <hop1> and <hop2> of <shared> have the same ...'`) rather than the faithful `'... are <op> those of ...'` form. Requires `fold.operation is operator.eq`, matching `Variable` roots (`left_root._id_ == right_root._id_`), equal-length pure attribute chains sharing every hop except their final attribute, and returns `CoindexedNaturalParts(shared_prefix_expression, left_hop, right_hop)` or `None`.

**Contract (Docstring):** The pieces for the natural *"the <a> and <b> of <shared> have the same …"* rendering, or
`None` when the fold should use the faithful *"… are <op> those of …"* form instead.

The natural form applies only to an equality fold whose two prefixes are *siblings* — rooted at
the same variable and identical in every hop but the last (`p.begin` vs `p.end`), so the
shared structure (`p`) factors out and the differing final hops coordinate.

>>> import dataclasses
>>> Span = dataclasses.make_dataclass("Span", [("low", int), ("high", int)])
>>> Pair = dataclasses.make_dataclass("Pair", [("left", Span), ("right", Span)])
>>> pair = variable(Pair, [])
>>> [fold] = fold_coindexed_groups([pair.left.low == pair.right.low, pair.left.high == pair.right.high])
>>> coindexed_natural_parts(fold).left_hop[0], coindexed_natural_parts(fold).right_hop[0]
('left', 'right')

**Parameters:**
- `fold`: `CoindexedFold` — The co-indexed fold.

**Returns:** `CoindexedNaturalParts | None` — The natural-form pieces, or `None` for the faithful fallback.

**Implementation Details:**
- Key calls: `CoindexedNaturalParts`, `_attribute_pair`, `len`, `isinstance`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:256 (CoindexedEqualityTransform.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:223 (CoindexedFoldRule.build)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:254 (test_coindexed_natural_parts_for_sibling_equality)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:262 (test_coindexed_natural_parts_none_for_non_sibling_prefixes)`

### `build_between`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L750-L783`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L750-L783) (34 LOC)

```python
def build_between(left_fragment: VerbalizationFragment, lower_fragment: VerbalizationFragment, upper_fragment: VerbalizationFragment, *, compact: bool, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Constructs a flat `PhraseFragment` for `'<left> is/are between <low> and <high>'` (or copula-less when `compact=True`) by combining `left_fragment` with the unpacked parts of `between_phrase(lower_fragment, upper_fragment, compact=compact, number=number)`. Keeping the phrase flat exposes the copula leaf directly to downstream coreference subject-verb agreement.

**Contract (Docstring):** Build *"<left> is between <low> and <high>"* (or copula-less *"<left> between …"*
when *compact*).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text, WordFragment
>>> flatten_fragment_to_plain_text(build_between(WordFragment(text="x"), WordFragment(text="1"), WordFragment(text="10"), compact=False))
'x is between 1 and 10'

**Parameters:**
- `left_fragment`: `VerbalizationFragment` — The already-rendered left side (a full chain, or a bare attribute).
- `lower_fragment`: `VerbalizationFragment` — Rendered lower-bound value.
- `upper_fragment`: `VerbalizationFragment` — Rendered upper-bound value.
- `compact`: `bool` — Drop the copula (for HAVING / post-nominal contexts).
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The number the copula agrees with — *"are between"* for a plural subject.

**Returns:** `VerbalizationFragment` — The range phrase fragment.

**Implementation Details:**
- Key calls: `PhraseFragment`, `between_phrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:254 (ConditionAssembler.range_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:179 (RangeFoldRule.build)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:146 (test_build_between_standard_and_compact_forms)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:152 (test_build_between_standard_and_compact_forms)`

### `between_phrase`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L786-L816`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L786-L816) (31 LOC)

```python
def between_phrase(lower_fragment: VerbalizationFragment, upper_fragment: VerbalizationFragment, *, compact: bool, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Builds the subject-less range predicate `'is/are between <low> and <high>'` (or `'between <low> and <high>'` when `compact=True`) by pairing `_between_operator(compact, number)` with `oxford_comma([lower_fragment, upper_fragment], Conjunctions.AND.as_fragment())`. Shared by `build_between` and `SharedSubjectConjunctionRule._tail`.

**Contract (Docstring):** Build the subject-less range predicate *"is between <low> and <high>"* (or the
copula-less *"between <low> and <high>"* when *compact*) — the part of a *between*
clause after the subject, shared by `build_between` and the shared-subject
conjunction's range tail.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text, WordFragment
>>> flatten_fragment_to_plain_text(between_phrase(WordFragment(text="1"), WordFragment(text="10"), compact=False))
'is between 1 and 10'

**Parameters:**
- `lower_fragment`: `VerbalizationFragment` — Rendered lower-bound value.
- `upper_fragment`: `VerbalizationFragment` — Rendered upper-bound value.
- `compact`: `bool` — Drop the copula (a coordinated / post-nominal tail).
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The number the copula agrees with — *"are between"* for a plural subject.

**Returns:** `VerbalizationFragment` — The range-predicate fragment.

**Implementation Details:**
- Key calls: `PhraseFragment`, `_between_operator`, `oxford_comma`, `Conjunctions.AND.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:375 (SharedSubjectConjunctionRule._tail)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:779 (build_between)`

### `_between_operator`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L819-L833`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L819-L833) (15 LOC)

```python
def _between_operator(compact: bool, number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** agreeing copula plus *"between"* (*"is between"* / *"are between"*).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> flatten_fragment_to_plain_text(_between_operator(True, GrammaticalNumber.SINGULAR))
'between'
>>> flatten_fragment_to_plain_text(_between_operator(False, GrammaticalNumber.SINGULAR))
'is between'

**Parameters:**
- `compact`: `bool`
- `number`: `GrammaticalNumber`

**Returns:** `VerbalizationFragment` — the *between* operator fragment — the copula-less core when *compact*, else an

**Implementation Details:**
- Key calls: `copula_with`, `RangePhrases.BETWEEN.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:811 (between_phrase)`

### `disjunctive_phrase`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L841-L865`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L841-L865) (25 LOC)

```python
def disjunctive_phrase(members: list[VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation:** Joins a list of already-rendered `members` with `'or'` via `oxford_comma(members, Conjunctions.OR.as_fragment())`, returning `members[0]` unchanged for a singleton. Kept at the microplanning base layer so both vocabulary and grammar modules can share disjunctive coordination without circular imports.

**Contract (Docstring):** Join already-rendered *members* as a bare disjunction (*"A, B, or C"*), or return the lone
member unchanged for a singleton.

The low-level coordination primitive behind a bare *"or"*-joined disjunctive head — kept here,
at the base of the vocabulary/microplanning layering, so a caller on either side of that
boundary can depend on it without depending on the other side.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text, RoleFragment,
... )
>>> members = [RoleFragment.for_literal(value=value) for value in ("a", "b", "c")]
>>> flatten_fragment_to_plain_text(disjunctive_phrase(members))
"'a', 'b', or 'c'"

**Parameters:**
- `members`: `list[VerbalizationFragment]` — The already-rendered fragments to join (a caller lexicalises each member itself, e.g. via `RoleFragment.for_value`).

**Returns:** `VerbalizationFragment` — The joined disjunction, or the lone member for a singleton.

**Implementation Details:**
- Key calls: `oxford_comma`, `Conjunctions.OR.as_fragment`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:188 (disjunctive_type_head)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:319 (DisjunctivePhrase.as_fragment)`

### `one_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L868-L901`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L868-L901) (34 LOC)

```python
def one_of(candidates: list[VerbalizationFragment]) -> VerbalizationFragment | None
```

**Explanation:** Renders a bounded set of candidate fragments as `'one of A, B, or C'` (or the lone candidate when `len(candidates) == 1`). Returns `None` if `candidates` is empty or exceeds `MAX_SET_MEMBERS`, signaling callers (`VariableRule._domain_choice` and type-tuple renderers) to fall back to generic noun phrases.

**Contract (Docstring):** Render a small, bounded candidate set as a membership phrase — the shared *"one of A, B, or C"*
surface used both for a domain-constrained variable's candidate values and for a tuple of
admissible types.

The candidates are already-rendered fragments, so each caller decides how a candidate is
lexicalised (a value via `RoleFragment.for_literal`, a type via
`RoleFragment.for_type`) and only the coordination is shared here.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text, RoleFragment,
... )
>>> options = [RoleFragment.for_literal(value=value) for value in ("a", "b", "c")]
>>> flatten_fragment_to_plain_text(one_of(options))
"one of 'a', 'b', or 'c'"
>>> one_of([]) is None
True

**Parameters:**
- `candidates`: `list[VerbalizationFragment]` — The rendered candidate fragments (the caller materialises at most `MAX_SET_MEMBERS` `+ 1` so an over-cap set is detectable).

**Returns:** `VerbalizationFragment | None` — the lone candidate for a singleton, *"one of …, or …"* for two-to-`MAX_SET_MEMBERS` candidates, or `None` when the set is empty or exceeds the cap (the caller then falls back).

**Implementation Details:**
- Key calls: `PhraseFragment`, `SetMembership.ONE_OF.as_fragment`, `oxford_comma`, `Conjunctions.OR.as_fragment`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:136 (VariableRule._domain_choice)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:262 (OneOf.as_fragment)`

## Classes

### Class `RangeFold`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L65-L83`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L65-L83) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 22 prod, 8 test

A folded lower/upper bound pair on one attribute chain.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `chain_expression` | `SymbolicExpression` | *(required)* | The shared attribute chain (e.g. `t.booking_date`). |
| `lower_expression` | `SymbolicExpression` | *(required)* | The lower-bound value expression (the `>=` / `>` right operand). |
| `upper_expression` | `SymbolicExpression` | *(required)* | The upper-bound value expression (the `<=` / `<` right operand). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoindexedFold`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L87-L120`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L87-L120) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 6 test

A group of comparators that compare the *same* leaf attributes across two shared
prefixes — e.g. `p.begin.month == p.end.month` and `p.begin.year == p.end.year`
— reduced to one node.

This is conjunction reduction over co-indexed comparisons: the two prefixes (`p.begin` /
`p.end`) and the operator are shared, and only the terminal attribute varies, so the shared
structure is said once (*"the begin and end of its period have the same month and year"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `operation` | `Callable` | *(required)* | The shared comparison operator (e.g. `operator.eq`). |
| `terminals` | `list[tuple[str, type]]` | *(required)* | The *distinct* co-indexed terminal attributes `(name, owner)`, in first-occurrence order — the *"month and year"* the comparators range over.  A leaf compared more than once is one attribute, so it is listed once (*"have the same name"*, never *"… name and name"*). |
| `left_prefix_expression` | `SymbolicExpression` | *(required)* | An exemplar of the left chain minus its terminal hop (e.g. `p.begin`). |
| `right_prefix_expression` | `SymbolicExpression` | *(required)* | An exemplar of the right chain minus its terminal hop (e.g. `p.end`). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SharedSubjectComparisons`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L124-L146`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L124-L146) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Two or more value comparators on the *same* subject chain, factored so the subject
and its copula are said once and only the predicate tails are coordinated — *"the
battery of a Robot is greater than 50 or less than 10"* instead of repeating *"the
battery of … is …"* per disjunct.

This is coordination reduction over a shared subject: the disjunctive analogue of
`RangeFold` (which is itself the special case of two complementary bounds folded to
*"between"*), generalised to any comparison operators.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subject_expression` | `SymbolicExpression` | *(required)* | The shared left-hand attribute chain (e.g. `robot.battery`), rendered once via the normal recursion. |
| `comparators` | `list[Comparator]` | *(required)* | The comparators in source order; each contributes its operator-and-value tail (*"greater than 50"*), coordinated under the shared subject. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SharedSubjectConjunction`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L150-L172`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L150-L172) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

The conjunctive analogue of `SharedSubjectComparisons`: two or more value
comparisons on the *same bare variable*, said once as one shared-subject main clause
— *"an Integer is between 1 and 10 and not 5"* — rather than repeating the subject
per conjunct.

Scoped to a *bare variable* subject (not an attribute chain), so the shared subject
and copula lead a single clause; an attribute-chain conjunction (*"the battery of a
Robot"*) names a different subject per conjunct and so keeps its per-clause surface.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subject_expression` | `SymbolicExpression` | *(required)* | The shared bare variable, rendered once via the normal recursion (*"an Integer"*). |
| `tails` | `list[Comparator \| RangeFold]` | *(required)* | The predicate tails in source order — a value `Comparator` (its operator-and- value tail, *"not 5"*) or a folded `RangeFold` (a *"between low and high"* tail), so a complementary bound pair reads *"between 1 and 10"* within the clause. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoindexedNaturalParts`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L176-L195`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L176-L195) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

The pieces of the natural *"the <a> and <b> of <shared> have the same …"* rendering.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shared_prefix_expression` | `SymbolicExpression` | *(required)* | The chain the two prefixes share (e.g. `p.period`), rendered via the normal recursion. |
| `left_hop` | `tuple[str, type]` | *(required)* | The left prefix's distinguishing final hop `(name, owner)` (e.g. `begin`). |
| `right_hop` | `tuple[str, type]` | *(required)* | The right prefix's distinguishing final hop `(name, owner)` (e.g. `end`). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConjunctFold`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L210-L224`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L210-L224) | **Bases:** `ABC` | **Class references:** 3 prod, 0 test

One coordination fold: recognise a foldable group within a list of sibling conjuncts
and collapse it to a single fold artifact, leaving everything else (and its order)
intact.

A fold is order-preserving and idempotent on already-folded items, so the reducer
can apply its folds in sequence without interference.

#### `ConjunctFold.apply`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L221-L224`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L221-L224) (4 LOC)

```python
@abstractmethod
def apply(self, *, conjuncts: ConjunctList) -> ConjunctList
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `conjuncts`: `ConjunctList` — The (possibly already partly-folded) conjunct list.

**Returns:** `ConjunctList` — The list with every group this fold recognises collapsed to its artifact.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.microplanning.coordination.RangeBoundFold.apply`, `krrood.entity_query_language.verbalization.microplanning.coordination.CoindexedComparisonFold.apply`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:292 (ConjunctReducer.reduce)`

### Class `RangeBoundFold`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L227-L240`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L227-L240) | **Bases:** `ConjunctFold` | **Class references:** 1 prod, 2 test

Fold a complementary lower/upper bound pair on one chain into a `RangeFold`
(*"x is between low and high"*).

#### `RangeBoundFold.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L233-L240`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L233-L240) (8 LOC)

```python
def apply(self, *, conjuncts: ConjunctList) -> ConjunctList
```

**Explanation:** >>> robot = variable(Robot, [])
>>> isinstance(RangeBoundFold().apply(conjuncts=[robot.battery >= 20, robot.battery <= 80])[0], RangeFold)
True

**Parameters:**
- `conjuncts`: `ConjunctList` — The (possibly already partly-folded) conjunct list.

**Returns:** `ConjunctList` — *conjuncts* with each complementary bound pair folded to a `RangeFold`.

**Implementation Details:**
- Key calls: `fold_range_pairs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.microplanning.coordination.ConjunctFold.apply`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:292 (ConjunctReducer.reduce)`

### Class `CoindexedComparisonFold`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L243-L261`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L243-L261) | **Bases:** `ConjunctFold` | **Class references:** 1 prod, 3 test

Fold a group of co-indexed comparisons across two shared prefixes into a
`CoindexedFold` (*"the begin and end … have the same month and year"*).

#### `CoindexedComparisonFold.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L249-L261`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L249-L261) (13 LOC)

```python
def apply(self, *, conjuncts: ConjunctList) -> ConjunctList
```

**Explanation:** `CoindexedFold`.

>>> import dataclasses
>>> Span = dataclasses.make_dataclass("Span", [("low", int), ("high", int)])
>>> Pair = dataclasses.make_dataclass("Pair", [("left", Span), ("right", Span)])
>>> pair = variable(Pair, [])
>>> folded = CoindexedComparisonFold().apply(conjuncts=[pair.left.low == pair.right.low, pair.left.high == pair.right.high])
>>> isinstance(folded[0], CoindexedFold)
True

**Parameters:**
- `conjuncts`: `ConjunctList` — The (possibly already partly-folded) conjunct list.

**Returns:** `ConjunctList` — *conjuncts* with each co-indexed comparison group folded to a

**Implementation Details:**
- Key calls: `fold_coindexed_groups`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.microplanning.coordination.ConjunctFold.apply`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:292 (ConjunctReducer.reduce)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conjunct_reduction.py:118 (test_lone_coindexed_comparison_is_not_folded)`

### Class `ConjunctReducer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L265-L293`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L265-L293) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

The single home of WHERE-conjunct simplification: applies its ordered
`ConjunctFold` registry to a flat conjunct list.

The default registry folds range pairs, then co-indexed groups; the two operate on
disjoint patterns, so the order only fixes a stable result.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `folds` | `list[ConjunctFold]` | `field(default_factory=lambda: [RangeBoundFold(), CoindexedComparisonFold()])` | The folds applied, in order — the open/closed registry (append a strategy to extend). |

#### `ConjunctReducer.reduce`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L282-L293`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L282-L293) (12 LOC)

```python
def reduce(self, *, conjuncts: list[SymbolicExpression]) -> ConjunctList
```

**Explanation:** >>> robot = variable(Robot, [])
>>> len(ConjunctReducer().reduce(conjuncts=[robot.battery >= 20, robot.battery <= 80]))
1

**Parameters:**
- `conjuncts`: `list[SymbolicExpression]` — A flat conjunct list (e.g. an `AND`'s operands).

**Returns:** `ConjunctList` — The list with each fold's recognised groups reduced to artifacts.

**Implementation Details:**
- Key calls: `fold.apply`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:308 (reduce_conjuncts)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:238 (events_over)`, `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1194 (events_over_discrete_variables)`

### Class `_RangeBound`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L314-L320`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L314-L320) | **Bases:** `Enum` | **Class references:** 4 prod, 0 test

Internal marker for the direction of a bound comparison in range folding.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OwnerGroup`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:L593-L608`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py#L593-L608) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 2 test

A group of sibling items that share one owner — the unit of owner-based aggregation,
shared by the match construction-pattern grouping (a position's x/y/z) and the
`set_of` selection grouping (the department and salary of one Employee).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner` | `SymbolicExpression` | *(required)* | The shared owner expression (the position, the selected variable). |
| `items` | `list[object]` | *(required)* | The grouped payloads, in source order (attribute assignments, terminal hops, …). |

*No methods defined directly on this class (pure data/enum/marker class).*
