[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.random_events_translator`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py) (327 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 1 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WhereExpressionToRandomEventTranslator`, which compiles propositional EQL `where` ASTs (`AND`, `OR`, `Not`, `CausesEffect`, `Literal`, and literal `Comparator` leaves `==`, `!=`, `<`, `<=`, `>`, `>=`) into normalized `krrood.random_events.product_algebra.Event` objects over the full query variable set while explicitly rejecting first-order `QuantifiedConditional` and non-literal comparisons.

> **Module docstring:** Translation of the where clause of an entity query into a random event.

## Contents

- **Classes:** [`WhereExpressionToRandomEventTranslator`](#class-whereexpressiontorandomeventtranslator) (14 methods)

## Classes

### Class `WhereExpressionToRandomEventTranslator`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L44-L327`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L44-L327) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 2 test

Class that translates a query into a random event.

Conjunction, disjunction and negation are translated into the corresponding
operations of the product algebra, which normalizes the result itself, so the query
may have any propositional shape. Quantified conditions are refused, since a product
algebra constrains a fixed set of variables and states nothing about the objects a
quantifier ranges over.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditions_root` | `ConditionType` | *(required)* | The query to translate. |

#### `WhereExpressionToRandomEventTranslator.variables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L61-L87`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L61-L87) (27 LOC)

```python
@cached_property
def variables(self) -> dict[MappedVariable, krrood.random_events.variable.Variable]
```

**Explanation:** Cached property that traverses `self.conditions_root` and all of its AST `_descendants_` to map every literal-compared left-hand `MappedVariable` to its corresponding `krrood.random_events.variable.Variable`. Normalizes each subject via `comparator.left._variable_rooted_` before calling `variable_from_name_and_type` so query-rooted and variable-rooted spellings of the same attribute map to the identical random variable name.

**Contract (Docstring):** The random variable of every attribute a literal comparison of the query
constrains.

**Returns:** `dict[MappedVariable, krrood.random_events.variable.Variable]`

**Implementation Details:**
- Key calls: `itertools.chain`, `isinstance`, `comparator._is_literal_comparator_`, `krrood.random_events.variable.variable_from_name_and_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:385 (UnderspecifiedParameters._extract_effect_variables_from_causes_effect_conditions)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:394 (UnderspecifiedParameters.variables)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1272 (ConditionParameters.variables)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1281 (ConditionParameters.queried_class)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_queries.py:121 (Probability._evaluate_natively_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:96 (WhereExpressionToRandomEventTranslator._get_variable_from_comparator)` (+1 more)

#### `WhereExpressionToRandomEventTranslator._get_variable_from_comparator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L89-L96`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L89-L96) (8 LOC)

```python
def _get_variable_from_comparator(self, *, expression: Comparator) -> krrood.random_events.variable.Variable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `Comparator` — The comparator to get the parameterization variable from.

**Returns:** `krrood.random_events.variable.Variable` — The parameterization variable that corresponds to the comparator's left side.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:169 (WhereExpressionToRandomEventTranslator._translate_comparator)`

#### `WhereExpressionToRandomEventTranslator.translate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L98-L105`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L98-L105) (8 LOC)

```python
def translate(self) -> Event
```

**Explanation:** Implementation defined in source.

**Returns:** `Event` — The random event that corresponds to the query.

**Implementation Details:**
- Key calls: `self._translate_expression(expression=self.conditions_root).simplify`, `self._translate_expression`
- Raises: `WhereExpressionHasNoRandomEventRepresentation` (When a part of the query constrains nothing that a random event variable stands for.); `WhereExpressionIsFirstOrder` (When the query quantifies over a variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:338 (UnderspecifiedParameters.__post_init__)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1264 (ConditionParameters.event)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_random_events_translator.py:47 (translate)`

#### `WhereExpressionToRandomEventTranslator._translate_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L107-L154`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L107-L154) (48 LOC)

```python
def _translate_expression(self, *, expression: SymbolicExpression) -> Event
```

**Explanation:** Recursively compiles a propositional EQL condition AST into a `krrood.random_events.product_algebra.Event`. Rejects `QuantifiedConditional` nodes with `WhereExpressionIsFirstOrder`, maps `AND` to `&`, `OR` to `|`, `Not` to `.complement()`, unwraps `CausesEffect` to its child, turns boolean `Literal` nodes into `unconstrained_event()` or `impossible_event()`, rejects non-literal/non-binary nodes with `WhereExpressionHasNoRandomEventRepresentation`, and dispatches literal comparators to `_translate_comparator`.

**Contract (Docstring):** Translate a where expression of any propositional shape into a random event.

**Parameters:**
- `expression`: `SymbolicExpression` — The expression to translate.

**Returns:** `Event` — The random event that holds exactly where the expression holds.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self._translate_comparator`, `isinstance`, `expression._is_literal_comparator_`, `WhereExpressionHasNoRandomEventRepresentation`, `self.unconstrained_event`, `self.impossible_event`, `self._translate_expression`, `self._translate_expression(expression=expression._child_).complement`, `WhereExpressionIsFirstOrder`
- Raises: `WhereExpressionHasNoRandomEventRepresentation` (When the expression constrains nothing that a random event variable stands for.); `WhereExpressionIsFirstOrder` (When the expression quantifies over a variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:105 (WhereExpressionToRandomEventTranslator.translate)`

#### `WhereExpressionToRandomEventTranslator._translate_comparator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L156-L214`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L156-L214) (59 LOC)

```python
def _translate_comparator(self, *, comparator: Comparator) -> Event
```

**Explanation:** Translates a single literal `Comparator` leaf into an `Event` spanning all variables in `self.variables` (seeded from `unconstrained_simple_event()` so subsequent product-algebra intersections preserve unmentioned variables). Treats an `Ellipsis` right-hand side as unconstrained, otherwise pattern-matches `comparator.operation` across `==`, `!=`, `>`, `<`, `>=`, and `<=` to intersect the target variable's domain via the corresponding `_translate_*` helper and returns `result.as_composite_set()`.

**Contract (Docstring):** Translate a comparison between a variable and a literal into a random event.

The event is built over every variable of the query rather than over the
compared one alone, because the product algebra combines events by the variables
they already carry and would otherwise drop the variables an operand does not
mention.

**Parameters:**
- `comparator`: `Comparator` — The comparison to translate.

**Returns:** `Event` — The random event that holds exactly where the comparison holds.

**Implementation Details:**
- Key calls: `result.as_composite_set`, `self._translate_equal`, `self._translate_not_equal`, `self._translate_greater_than`, `self._translate_less_than`, `self._translate_greater_than_or_equal`, `self._translate_less_than_or_equal`, `assert_never`, `isinstance`, `type` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:154 (WhereExpressionToRandomEventTranslator._translate_expression)`

#### `WhereExpressionToRandomEventTranslator.unconstrained_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L216-L223`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L216-L223) (8 LOC)

```python
def unconstrained_simple_event(self) -> SimpleEvent
```

**Explanation:** Implementation defined in source.

**Returns:** `SimpleEvent` — The simple event that leaves every variable of the query on its full domain.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `self.variables.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:168 (WhereExpressionToRandomEventTranslator._translate_comparator)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:229 (WhereExpressionToRandomEventTranslator.unconstrained_event)`

#### `WhereExpressionToRandomEventTranslator.unconstrained_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L225-L229`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L225-L229) (5 LOC)

```python
def unconstrained_event(self) -> Event
```

**Explanation:** Implementation defined in source.

**Returns:** `Event` — The event that holds everywhere, the identity of intersection.

**Implementation Details:**
- Key calls: `self.unconstrained_simple_event().as_composite_set`, `self.unconstrained_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:141 (WhereExpressionToRandomEventTranslator._translate_expression)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:235 (WhereExpressionToRandomEventTranslator.impossible_event)`

#### `WhereExpressionToRandomEventTranslator.impossible_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L231-L235`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L231-L235) (5 LOC)

```python
def impossible_event(self) -> Event
```

**Explanation:** Implementation defined in source.

**Returns:** `Event` — The event that holds nowhere, the identity of union.

**Implementation Details:**
- Key calls: `self.unconstrained_event().complement`, `self.unconstrained_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:143 (WhereExpressionToRandomEventTranslator._translate_expression)`

#### `WhereExpressionToRandomEventTranslator._translate_equal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L237-L249`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L237-L249) (13 LOC)

```python
def _translate_equal(self, *, comparator: Comparator, parametrization_variable: krrood.random_events.variable.Variable, result: SimpleEvent) -> None
```

**Explanation:** Restrict the variable in `result` to the value it is compared to.

**Parameters:**
- `comparator`: `Comparator`
- `parametrization_variable`: `krrood.random_events.variable.Variable`
- `result`: `SimpleEvent`

**Returns:** `None`

**Implementation Details:**
- Key calls: `parametrization_variable.make_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:176 (WhereExpressionToRandomEventTranslator._translate_comparator)`

#### `WhereExpressionToRandomEventTranslator._translate_not_equal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L251-L264`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L251-L264) (14 LOC)

```python
def _translate_not_equal(self, *, comparator: Comparator, parametrization_variable: krrood.random_events.variable.Variable, result: SimpleEvent) -> None
```

**Explanation:** Restrict the variable in `result` to every value but the one it is compared
to.

**Parameters:**
- `comparator`: `Comparator`
- `parametrization_variable`: `krrood.random_events.variable.Variable`
- `result`: `SimpleEvent`

**Returns:** `None`

**Implementation Details:**
- Key calls: `parametrization_variable.make_value(value=comparator.right._value_).complement`, `parametrization_variable.make_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:182 (WhereExpressionToRandomEventTranslator._translate_comparator)`

#### `WhereExpressionToRandomEventTranslator._translate_greater_than`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L266-L279`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L266-L279) (14 LOC)

```python
def _translate_greater_than(self, *, comparator: Comparator, parametrization_variable: krrood.random_events.variable.Variable, result: SimpleEvent) -> None
```

**Explanation:** Restrict the variable in `result` to the values above the one it is compared
to.

**Parameters:**
- `comparator`: `Comparator`
- `parametrization_variable`: `krrood.random_events.variable.Variable`
- `result`: `SimpleEvent`

**Returns:** `None`

**Implementation Details:**
- Key calls: `krrood.random_events.interval.open`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:188 (WhereExpressionToRandomEventTranslator._translate_comparator)`

#### `WhereExpressionToRandomEventTranslator._translate_less_than`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L281-L295`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L281-L295) (15 LOC)

```python
def _translate_less_than(self, *, comparator: Comparator, parametrization_variable: krrood.random_events.variable.Variable, result: SimpleEvent) -> None
```

**Explanation:** Restrict the variable in `result` to the values below the one it is compared
to.

**Parameters:**
- `comparator`: `Comparator`
- `parametrization_variable`: `krrood.random_events.variable.Variable`
- `result`: `SimpleEvent`

**Returns:** `None`

**Implementation Details:**
- Key calls: `closed_open`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:194 (WhereExpressionToRandomEventTranslator._translate_comparator)`

#### `WhereExpressionToRandomEventTranslator._translate_less_than_or_equal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L297-L311`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L297-L311) (15 LOC)

```python
def _translate_less_than_or_equal(self, *, comparator: Comparator, parametrization_variable: krrood.random_events.variable.Variable, result: SimpleEvent) -> None
```

**Explanation:** Restrict the variable in `result` to the values up to the one it is compared
to.

**Parameters:**
- `comparator`: `Comparator`
- `parametrization_variable`: `krrood.random_events.variable.Variable`
- `result`: `SimpleEvent`

**Returns:** `None`

**Implementation Details:**
- Key calls: `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:206 (WhereExpressionToRandomEventTranslator._translate_comparator)`

#### `WhereExpressionToRandomEventTranslator._translate_greater_than_or_equal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:L313-L327`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py#L313-L327) (15 LOC)

```python
def _translate_greater_than_or_equal(self, *, comparator: Comparator, parametrization_variable: krrood.random_events.variable.Variable, result: SimpleEvent) -> None
```

**Explanation:** Restrict the variable in `result` to the values from the one it is compared to
on.

**Parameters:**
- `comparator`: `Comparator`
- `parametrization_variable`: `krrood.random_events.variable.Variable`
- `result`: `SimpleEvent`

**Returns:** `None`

**Implementation Details:**
- Key calls: `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:200 (WhereExpressionToRandomEventTranslator._translate_comparator)`
