[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.conditions.subject`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py) (157 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 1 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `restriction_subject` via specificity-ranked `RestrictionSubjectRule` subclasses (`SelectedVariableSubjectRule`, `AggregationSourceSubjectRule`) to identify which `Variable` acts as the grammatical subject of a query's `WHERE` restrictions.

## Contents

- **Top-Level Functions:** [`restriction_subject`](#restriction_subject)
- **Classes:** [`RestrictionSubjectRule`](#class-restrictionsubjectrule) (2 methods), [`SelectedVariableSubjectRule`](#class-selectedvariablesubjectrule) (2 methods), [`AggregationSourceSubjectRule`](#class-aggregationsourcesubjectrule) (2 methods)

## Top-Level Functions

### `restriction_subject`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L136-L157`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L136-L157) (22 LOC)

```python
def restriction_subject(expression: SymbolicExpression, selected_variable: SymbolicExpression) -> Variable | None
```

**Explanation:** >>> robot = variable(Robot, [])
>>> query = an(entity(robot).where(robot.battery > 50))
>>> restriction_subject(query, query.selected_variable) is robot
True

**Parameters:**
- `expression`: `SymbolicExpression` — The query whose restriction subject to resolve.
- `selected_variable`: `SymbolicExpression` — The query's selected variable.

**Returns:** `Variable | None` — The variable a selection's `WHERE` restricts (most-specific rule wins), or `None`.

**Implementation Details:**
- Key calls: `chosen.subject`, `RestrictionSubjectRule.most_applicable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:356 (QueryPlanner._subject)`

## Classes

### Class `RestrictionSubjectRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L16-L54`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L16-L54) | **Bases:** `SpecificityRule` | **Class references:** 3 prod, 0 test

Resolve which variable a query's selection restricts, so the selection's `WHERE`
can fold into a post-nominal *"whose …"* modifier on it.

A selection matched by no rule has no groupable subject — its `WHERE` stays a full
*"such that …"* clause.

#### `RestrictionSubjectRule.applies`

- **Kind:** `abstract_classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L27-L38`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L27-L38) (12 LOC)

```python
@classmethod
@abstractmethod
def applies(cls, *, expression: SymbolicExpression, selected_variable: SymbolicExpression) -> bool
```

**Explanation:** >>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

**Parameters:**
- `expression`: `SymbolicExpression` — The query whose restriction subject to resolve.
- `selected_variable`: `SymbolicExpression` — The query's selected variable.

**Returns:** `bool` — `True` when this rule can name the restriction subject of *expression*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.subject.SelectedVariableSubjectRule.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.subject.AggregationSourceSubjectRule.applies`

#### `RestrictionSubjectRule.subject`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L42-L54`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L42-L54) (13 LOC)

```python
@classmethod
@abstractmethod
def subject(cls, *, expression: SymbolicExpression, selected_variable: SymbolicExpression) -> Variable | None
```

**Explanation:** >>> robot = variable(Robot, [])
>>> query = an(entity(robot).where(robot.battery > 50))
>>> restriction_subject(query, query.selected_variable) is robot
True

**Parameters:**
- `expression`: `SymbolicExpression` — The query whose restriction subject to resolve.
- `selected_variable`: `SymbolicExpression` — The query's selected variable.

**Returns:** `Variable | None` — The variable the `WHERE` restricts.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.subject.SelectedVariableSubjectRule.subject`, `krrood.entity_query_language.verbalization.grammar.conditions.subject.AggregationSourceSubjectRule.subject`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:154 (restriction_subject)`

### Class `SelectedVariableSubjectRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L57-L88`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L57-L88) | **Bases:** `RestrictionSubjectRule` | **Class references:** 0 prod, 0 test

The selection is a plain variable → it is its own subject.

#### `SelectedVariableSubjectRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L63-L75`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L63-L75) (13 LOC)

```python
@classmethod
def applies(cls, *, expression: SymbolicExpression, selected_variable: SymbolicExpression) -> bool
```

**Explanation:** Fires when the selection is a plain variable.

>>> robot = variable(Robot, [])
>>> query = an(entity(robot).where(robot.battery > 50))
>>> SelectedVariableSubjectRule.applies(
...     expression=query, selected_variable=query.selected_variable
... )
True

**Parameters:**
- `expression`: `SymbolicExpression` — The query whose restriction subject to resolve.
- `selected_variable`: `SymbolicExpression` — The query's selected variable.

**Returns:** `bool` — `True` when this rule can name the restriction subject of *expression*.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.subject.RestrictionSubjectRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `SelectedVariableSubjectRule.subject`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L78-L88`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L78-L88) (11 LOC)

```python
@classmethod
def subject(cls, *, expression: SymbolicExpression, selected_variable: SymbolicExpression) -> Variable | None
```

**Explanation:** The plain selection is its own restriction subject.

>>> robot = variable(Robot, [])
>>> query = an(entity(robot).where(robot.battery > 50))
>>> SelectedVariableSubjectRule.subject(expression=query, selected_variable=query.selected_variable) is robot
True

**Parameters:**
- `expression`: `SymbolicExpression` — The query whose restriction subject to resolve.
- `selected_variable`: `SymbolicExpression` — The query's selected variable.

**Returns:** `Variable | None` — The variable the `WHERE` restricts.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.subject.RestrictionSubjectRule.subject`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:154 (restriction_subject)`

### Class `AggregationSourceSubjectRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L91-L133`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L91-L133) | **Bases:** `RestrictionSubjectRule` | **Class references:** 0 prod, 0 test

The selection aggregates over a single source variable's chain (e.g.
`max(t.amount_details.amount)`); the `WHERE` restricts that aggregated entity,
whose noun ends the selection so a *"whose …"* modifier attaches grammatically.

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     an(entity(max(employee.salary)).where(employee.department == 'Sales'))
... )
"Find the maximum of the salary of an Employee whose department is 'Sales'"

#### `AggregationSourceSubjectRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L105-L120`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L105-L120) (16 LOC)

```python
@classmethod
def applies(cls, *, expression: SymbolicExpression, selected_variable: SymbolicExpression) -> bool
```

**Explanation:** Fires when the selection aggregates over a single source variable's chain.

>>> employee = variable(Employee, [])
>>> query = an(entity(max(employee.salary)).where(employee.department == 'Sales'))
>>> AggregationSourceSubjectRule.applies(
...     expression=query, selected_variable=query.selected_aggregator
... )
True

**Parameters:**
- `expression`: `SymbolicExpression` — The query whose restriction subject to resolve.
- `selected_variable`: `SymbolicExpression` — The query's selected variable.

**Returns:** `bool` — `True` when this rule can name the restriction subject of *expression*.

**Implementation Details:**
- Key calls: `isinstance`, `aggregation_source_root`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.subject.RestrictionSubjectRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `AggregationSourceSubjectRule.subject`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:L123-L133`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py#L123-L133) (11 LOC)

```python
@classmethod
def subject(cls, *, expression: SymbolicExpression, selected_variable: SymbolicExpression) -> Variable | None
```

**Explanation:** The aggregated source variable is the restriction subject.

>>> employee = variable(Employee, [])
>>> query = an(entity(max(employee.salary)).where(employee.department == 'Sales'))
>>> AggregationSourceSubjectRule.subject(expression=query, selected_variable=query.selected_aggregator) is employee
True

**Parameters:**
- `expression`: `SymbolicExpression` — The query whose restriction subject to resolve.
- `selected_variable`: `SymbolicExpression` — The query's selected variable.

**Returns:** `Variable | None` — The variable the `WHERE` restricts.

**Implementation Details:**
- Key calls: `aggregation_source_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.subject.RestrictionSubjectRule.subject`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:154 (restriction_subject)`
