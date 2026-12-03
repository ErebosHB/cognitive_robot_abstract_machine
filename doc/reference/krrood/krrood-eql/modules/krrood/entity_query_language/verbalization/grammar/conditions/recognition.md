[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.conditions.recognition`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py) (322 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 10 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Provides structural pattern recognizers over condition expressions (`SuperlativeFold`, `attribute_names`, `single_hop_attribute`, `is_none_literal`, `is_concrete_object_literal`, `is_atomic_value`, `references`, `is_boolean_attribute_chain`, `fold_shared_subject_comparisons`, `fold_shared_subject_conjunction`, `superlative_aggregation`) guiding condition folding and placement.

## Contents

- **Top-Level Functions:** [`attribute_names`](#attribute_names), [`single_hop_attribute`](#single_hop_attribute), [`is_none_literal`](#is_none_literal), [`is_concrete_object_literal`](#is_concrete_object_literal), [`is_atomic_value`](#is_atomic_value), [`references`](#references), [`is_boolean_attribute_chain`](#is_boolean_attribute_chain), [`fold_shared_subject_comparisons`](#fold_shared_subject_comparisons), [`fold_shared_subject_conjunction`](#fold_shared_subject_conjunction), [`superlative_aggregation`](#superlative_aggregation)
- **Classes:** [`SuperlativeFold`](#class-superlativefold) (0 methods)

## Top-Level Functions

### `attribute_names`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L36-L52`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L36-L52) (17 LOC)

```python
def attribute_names(left: SymbolicExpression) -> list[str]
```

**Explanation:** >>> attribute_names(variable(BankTransaction, []).amount_details.amount)
['amount', 'amount_details']
>>> attribute_names(variable(Robot, []))
[]

**Parameters:**
- `left`: `SymbolicExpression` — A `MappedVariable` chain (or any expression).

**Returns:** `list[str]` — The attribute names along the chain, outermost (last-accessed) first (`[]` if none).

**Implementation Details:**
- Key calls: `isinstance`, `names.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:320 (superlative_aggregation)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:110 (test_attribute_names_walks_the_chain)`

### `single_hop_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L55-L78`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L55-L78) (24 LOC)

```python
def single_hop_attribute(expression: SymbolicExpression, subject_variable: Variable | None) -> Attribute | None
```

**Explanation:** >>> robot = variable(Robot, [])
>>> single_hop_attribute(robot.battery, robot)._attribute_name_
'battery'
>>> transaction = variable(BankTransaction, [])
>>> single_hop_attribute(transaction.amount_details.amount, transaction) is None
True

**Parameters:**
- `expression`: `SymbolicExpression` — Candidate expression.
- `subject_variable`: `Variable | None` — The variable the attribute must be on.

**Returns:** `Attribute | None` — The attribute node when *expression* is exactly `subject_variable.<attribute>`, else `None`.

**Implementation Details:**
- Key calls: `len`, `isinstance`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:146 (ConditionAssembler.attribute_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:179 (ConditionAssembler.with_attribute_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:248 (ConditionAssembler.range_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:269 (WhoseRangeForm.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:310 (WhosePredicateForm.applies)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:58 (test_single_hop_attr_recognizes_subject_attribute)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:65 (test_single_hop_attr_rejects_multi_hop_and_other_subject)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:66 (test_single_hop_attr_rejects_multi_hop_and_other_subject)`

### `is_none_literal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L81-L93`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L81-L93) (13 LOC)

```python
def is_none_literal(expression: SymbolicExpression) -> bool
```

**Explanation:** >>> is_none_literal((variable(Robot, []).name == None).right)
True
>>> is_none_literal((variable(Robot, []).battery > 50).right)
False

**Parameters:**
- `expression`: `SymbolicExpression` — Candidate expression (typically a comparator's right side).

**Returns:** `bool` — `True` when *expression* is a literal whose value is `None` — the marker for an absence comparison (`<chain> == None`) rendered as *"has no <attribute>"* / *"does not exist"* rather than a value predicate.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:313 (WhosePredicateForm.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:359 (AbsenceForm.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:194 (AbsenceTransform.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:214 (fold_shared_subject_comparisons)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:259 (fold_shared_subject_conjunction)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:205 (MatchAssembler._concrete_points)` (+1 more)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:167 (test_is_none_literal_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:168 (test_is_none_literal_recognizer)`

### `is_concrete_object_literal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L96-L115`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L96-L115) (20 LOC)

```python
def is_concrete_object_literal(expression: SymbolicExpression) -> bool
```

**Explanation:** >>> robot = variable(Robot, [])
>>> is_concrete_object_literal((robot == Robot(name="R2D2", battery=80, operational=True)).right)
True
>>> is_concrete_object_literal((robot.battery > 50).right)
False

**Parameters:**
- `expression`: `SymbolicExpression` — Candidate expression.

**Returns:** `bool` — `True` when *expression* is a literal holding a concrete domain-object instance (a dataclass or `Symbol` instance) — rendered by identity (*"a specific Body"*) rather than its (possibly huge) `repr`. A class object, primitive, `enum` member, `datetime`, or `None` is not.

**Implementation Details:**
- Key calls: `dataclasses.is_dataclass`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:135 (is_atomic_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:179 (LiteralRule.build)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:79 (test_is_concrete_object_literal_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:80 (test_is_concrete_object_literal_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:82 (test_is_concrete_object_literal_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:84 (test_is_concrete_object_literal_recognizer)`

### `is_atomic_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L118-L135`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L118-L135) (18 LOC)

```python
def is_atomic_value(expression: SymbolicExpression) -> bool
```

**Explanation:** >>> is_atomic_value((variable(Robot, []).battery > 50).right)
True
>>> is_atomic_value((variable(Robot, []).name == None).right)
False

**Parameters:**
- `expression`: `SymbolicExpression` — Candidate value expression (a comparator right side / assignment value).

**Returns:** `bool` — `True` when the value renders as a single short token — a plain scalar / `enum` / type-object literal — so it may sit in a *"… are X, Y, and Z respectively"* coordination. A concrete-object literal (*"a specific Body"*), a domain-listing variable (*"one of …"*), a sub-query, or a range each renders as a phrase and is *not* atomic, so it is said on its own.

**Implementation Details:**
- Key calls: `is_concrete_object_literal`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:228 (MatchAssembler._split_groupable)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:230 (MatchAssembler._split_groupable)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:96 (test_is_atomic_value_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:97 (test_is_atomic_value_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:98 (test_is_atomic_value_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:99 (test_is_atomic_value_recognizer)`

### `references`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L138-L157`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L138-L157) (20 LOC)

```python
def references(expression: SymbolicExpression, subject_variable: Variable) -> bool
```

**Explanation:** >>> robot = variable(Robot, [])
>>> references(robot.battery, robot)
True
>>> references(robot.battery, variable(Robot, []))
False

**Parameters:**
- `expression`: `SymbolicExpression` — Candidate expression.
- `subject_variable`: `Variable` — The variable to look for.

**Returns:** `bool` — `True` when *expression* mentions *subject_variable* (so it is not a clean right-hand side value).

**Implementation Details:**
- Key calls: `any`, `chain_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:317 (WhosePredicateForm.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:214 (fold_shared_subject_comparisons)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:259 (fold_shared_subject_conjunction)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:212 (_is_clean_restriction)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:216 (_is_clean_restriction)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:215 (_is_clean_restriction)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:115 (test_references_detects_the_subject)`

### `is_boolean_attribute_chain`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L160-L174`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L160-L174) (15 LOC)

```python
def is_boolean_attribute_chain(expression: SymbolicExpression) -> bool
```

**Explanation:** >>> is_boolean_attribute_chain(variable(Task, []).completed)
True
>>> is_boolean_attribute_chain(variable(Robot, []).battery)
False

**Parameters:**
- `expression`: `SymbolicExpression` — Candidate expression.

**Returns:** `bool` — `True` when *expression* is a `MappedVariable` chain reaching a `bool`, through either a `bool`-typed attribute or a `bool`-returning method.

**Implementation Details:**
- Key calls: `chain_ends_in_boolean_terminal`, `walk_chain`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:311 (WhosePredicateForm.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:292 (BooleanPolarityTransform.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:208 (fold_shared_subject_comparisons)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:593 (NotBooleanAttributeRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:724 (_causal_effect_clause)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:104 (test_is_boolean_attribute_chain_only_for_boolean_terminal)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:105 (test_is_boolean_attribute_chain_only_for_boolean_terminal)`

### `fold_shared_subject_comparisons`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L177-L220`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L177-L220) (44 LOC)

```python
def fold_shared_subject_comparisons(operands: list[SymbolicExpression]) -> SharedSubjectComparisons | None
```

**Explanation:** Detects when all `>= 2` flattened disjuncts in `operands` are plain value comparisons (`COINDEXED_OPERATORS`) on the exact same non-boolean attribute `chain_key`, with right-hand sides that are neither `None` literals nor self-references to `chain_root`. Returns a `SharedSubjectComparisons` fold so `OrRule` can render a factored phrase (`'the battery of a Robot is greater than 50 or less than 10'`), or `None` if any operand disqualifies folding.

**Contract (Docstring):** A *plain value comparison* uses an order/equality operator (`>`, `<`, `>=`, `<=`, `==`)
to compare the subject chain to a value: its left is a pure attribute chain that is not a boolean
attribute, and its right is neither `None` (an absence) nor a reference back to the subject (a
co-indexed comparison). Those shapes — and negated/membership operators, whose factored tail
would drop the negation — keep their own dedicated surface, so they are never folded here.

>>> robot = variable(Robot, [])
>>> fold = fold_shared_subject_comparisons([robot.battery > 50, robot.battery < 10])
>>> [comparator.operation.__name__ for comparator in fold.comparators]
['gt', 'lt']
>>> fold_shared_subject_comparisons([robot.battery > 50, robot.name == 'x']) is None
True

**Parameters:**
- `operands`: `list[SymbolicExpression]` — The flattened operands of a coordination (e.g. an `OR`'s disjuncts).

**Returns:** `SharedSubjectComparisons | None` — a `SharedSubjectComparisons` when *every* operand is a plain value comparison on one shared subject chain (at least two of them), else `None` so the caller renders the operands unfactored.

**Implementation Details:**
- Key calls: `SharedSubjectComparisons`, `list`, `isinstance`, `chain_key`, `is_boolean_attribute_chain`, `is_none_literal`, `references`, `chain_root`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:434 (OrRule.build)`

### `fold_shared_subject_conjunction`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L223-L263`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L223-L263) (41 LOC)

```python
def fold_shared_subject_conjunction(operands: list[SymbolicExpression]) -> SharedSubjectConjunction | None
```

**Explanation:** Detects when all `>= 2` flattened `AND` operands are value comparisons (`Operators.is_value_comparison`, including `!=`) over the same bare non-literal `Variable`, with right-hand sides free of `None` literals and self-references. Returns a `SharedSubjectConjunction` whose tails have already been passed through `fold_range_pairs` (producing phrases like `'between 1 and 10 and not 5'`), or `None` otherwise.

**Contract (Docstring):** Bare-variable only — the relative pronoun of the *"<subject> that is …"* surface attaches
unambiguously to the subject noun. Unlike the disjunctive fold this admits `!=` (the
relative-clause tail keeps its polarity but shares the lead copula, *"not 5"*), and it range-folds
a complementary bound pair so the clause reads *"between 1 and 10 and not 5"*.

>>> x = variable(int, [])
>>> fold_shared_subject_conjunction([x > 1, x < 10, x != 5]) is not None
True
>>> robot = variable(Robot, [])
>>> fold_shared_subject_conjunction([robot.battery > 1, robot.battery < 10]) is None
True

**Parameters:**
- `operands`: `list[SymbolicExpression]` — The flattened operands of an `AND`.

**Returns:** `SharedSubjectConjunction | None` — a `SharedSubjectConjunction` when *every* operand is a plain value comparison on one shared *bare variable* (at least two of them), else `None` so the caller renders the operands as separate clauses.

**Implementation Details:**
- Key calls: `SharedSubjectConjunction`, `fold_range_pairs`, `list`, `isinstance`, `Operators.is_value_comparison`, `is_none_literal`, `references`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:144 (AndRule.build)`

### `superlative_aggregation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L283-L322`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L283-L322) (40 LOC)

```python
def superlative_aggregation(comparator: SymbolicExpression, subject: Variable | None) -> SuperlativeFold | None
```

**Explanation:** Strictly recognizes when `comparator` has the superlative pattern `subject.<chain> == max/min(peers.<chain>)` over an unconstrained collapsible `Entity` aggregation subquery (`Extreme` aggregator) whose source root is a distinct variable of the same `_type_` as `subject` with identical `attribute_names`. Returns `SuperlativeFold(aggregator=aggregator)` when all guards pass, or `None` so self-joins or filtered subqueries stay uncollapsed.

**Contract (Docstring):** Recognise a superlative restriction on *subject*.  The guard is strict so it never fires
on a self-join, a constrained sub-query, a different chain, or a non-extreme aggregation.

>>> employee, peers = variable(Employee, []), variable(Employee, [])
>>> superlative_aggregation(employee.salary == the(entity(max(peers.salary))), employee) is not None
True
>>> superlative_aggregation(employee.salary > 50, employee) is None
True

**Parameters:**
- `comparator`: `SymbolicExpression` — Candidate `==` comparator.
- `subject`: `Variable | None` — The variable the restriction is on.

**Returns:** `SuperlativeFold | None` — The fold when *comparator* is ``subject.<chain> == <unconstrained Max/Min over a different same-type variable's identical chain>`, else `None``.

**Implementation Details:**
- Key calls: `SuperlativeFold`, `attribute_names`, `aggregation_source_root`, `isinstance`, `selected_aggregator`, `is_collapsible_aggregation_subquery`, `unwrap_result_quantifiers`, `chain_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:210 (ConditionAssembler.superlative_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:231 (SuperlativeForm.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:315 (WhosePredicateForm.applies)`

## Classes

### Class `SuperlativeFold`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:L267-L280`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py#L267-L280) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

A subject restriction of the form ``subject.<chain> == max/min(<same-type>.<same
chain>)`` folded to a superlative selection modifier — *"with the maximum <leaf>"*.

English's superlative is the meaning of "equal to the extreme value over the whole
population", so this fold is meaning-preserving, not an optimisation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `aggregator` | `Aggregator` | *(required)* | The `Max` / `Min` aggregator — supplies the superlative word and the leaf attribute for the *"… <leaf>"* tail. |

*No methods defined directly on this class (pure data/enum/marker class).*
