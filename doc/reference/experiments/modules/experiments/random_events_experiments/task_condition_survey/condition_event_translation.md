[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.random_events_experiments.task_condition_survey.condition_event_translation`

- **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py) (205 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Translates propositional EQL `StatedTaskCondition` expressions into `krrood.random_events.product_algebra.Event` DNF representations (`ConditionEventTranslator`) by assigning one boolean `Symbolic` variable per distinct `StatedProposition` over the full variable set. Rejects incomplete readings with `ConditionNotFullyRead` and quantified first-order expressions with `WhereExpressionIsFirstOrder`, allowing surveys to measure exact DNF simple-set counts.

> **Module docstring:** This module turns the EQL condition a task states into a
`krrood.random_events` event.

Each proposition a condition states becomes one boolean symbolic variable meaning "this
proposition holds". What the proposition *means* is deliberately ignored here: bounding
a distance and asserting a containment both become one variable, so what is represented
is the condition's logical skeleton alone. Refining a bounded value into the interval it
actually describes is a separate question, asked separately.

An `krrood.random_events.product_algebra.Event` is a disjunctive normal form, so the
number of terms a condition needs is a property of that skeleton and is what the survey
reports as the size of a condition's representation.

> **Note:**
    The product algebra is propositional: an event constrains a fixed set of variables.
    A condition quantifying over the objects a scene provides states something about those
    objects instead, and is refused rather than instantiated over some chosen number of
    them, since the number instantiated -- and not the condition -- would decide the size
    of the result.

## Contents

- **Classes:** [`ConditionNotFullyRead`](#class-conditionnotfullyread) (2 methods), [`ConditionEventTranslator`](#class-conditioneventtranslator) (7 methods)

## Classes

### Class `ConditionNotFullyRead`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L48-L68`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L48-L68) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a condition containing a part the survey could not read is asked to be
represented, since what that part constrains is unknown.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unread` | `str` | *(required)* | What was found in place of a condition the survey represents. |

#### `ConditionNotFullyRead.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L59-L62`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L59-L62) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConditionNotFullyRead.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L64-L68`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L64-L68) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConditionEventTranslator`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L75-L205`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L75-L205) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Represents an EQL condition as a random event over one boolean variable per
proposition the condition states.

Every leaf is built over the whole variable set rather than over the single variable
it constrains, because the product algebra's operations combine events by the
variables they already carry and would otherwise silently drop the variables an
operand does not mention.

> **Note:**
    `krrood.parametrization.random_events_translator.WhereExpressionToRandomEventTranslator`
    does not translate these conditions. Its leaves are comparisons between an
    attribute of a queried object and a literal value, which it represents as the
    interval or the set of states that attribute is left with. A condition read from
    a suite's source has no such leaf: it applies a relation, or compares a value the
    suite measures against whatever bound the source writes, a name as often as a
    number. What is asked of it here is the size of its logical skeleton, for which
    one boolean variable per proposition is enough.

#### `ConditionEventTranslator.translate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L96-L107`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L96-L107) (12 LOC)

```python
def translate(self, condition: StatedTaskCondition) -> Event
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `StatedTaskCondition` — The condition to represent.

**Returns:** `Event` — The event holding exactly where the condition holds.

**Implementation Details:**
- Key calls: `self.event_of`, `self.variables_of`, `ConditionNotFullyRead`, `', '.join`, `condition.unread_parts`
- Raises: `ConditionNotFullyRead` (When part of the condition was never read.); `WhereExpressionIsFirstOrder` (When the condition quantifies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:114 (ConditionEventTranslator.simple_set_count)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:32 (translated)`

#### `ConditionEventTranslator.simple_set_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L109-L114`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L109-L114) (6 LOC)

```python
def simple_set_count(self, condition: StatedTaskCondition) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `StatedTaskCondition` — The condition to represent.

**Returns:** `int` — Number of terms the condition's disjunctive normal form needs.

**Implementation Details:**
- Key calls: `len`, `self.translate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:417 (SetKindSurvey.average_simple_sets)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:178 (test_alternatives_on_private_relation_pairs_multiply_the_terms)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:195 (test_shared_relations_keep_the_representation_small)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:205 (test_outcome_settled_outright_costs_nothing_to_require)`

#### `ConditionEventTranslator.variables_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L117-L134`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L117-L134) (18 LOC)

```python
@staticmethod
def variables_of(condition: StatedTaskCondition) -> list[Symbolic]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `StatedTaskCondition` — A propositional condition.

**Returns:** `list[Symbolic]` — One boolean variable per proposition the condition states, in first statement order.

**Implementation Details:**
- Key calls: `Symbolic`, `Set.from_iterable`, `condition.propositions`, `names.append`, `WhereExpressionIsFirstOrder`, `condition.quantifications`
- Raises: `WhereExpressionIsFirstOrder` (When the condition quantifies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:106 (ConditionEventTranslator.translate)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:154 (test_first_order_condition_has_no_fixed_variable_set)`

#### `ConditionEventTranslator.event_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L136-L169`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L136-L169) (34 LOC)

```python
def event_of(self, expression: SymbolicExpression, variables: list[Symbolic]) -> Event
```

**Explanation:** Recursively translates a propositional EQL `SymbolicExpression` into a `krrood.random_events.product_algebra.Event` over `variables`. Maps `AND`, `OR`, and `Not` to `&`, `|`, and `.complement()`, rejects `QuantifiedConditional` with `WhereExpressionIsFirstOrder`, resolves `ConstantCondition` to `everything`/`nothing`, maps `StatedProposition` leaves via `proposition_holds`, and raises `ConditionNotFullyRead` on any unrecognized node.

**Parameters:**
- `expression`: `SymbolicExpression` — A propositional EQL condition.
- `variables`: `list[Symbolic]` — The variables the event is represented over.

**Returns:** `Event` — The event holding exactly where the condition holds.

**Implementation Details:**
- Recursive implementation.
- Key calls: `ConditionNotFullyRead`, `type`, `self.proposition_holds`, `StatedProposition.stated_by`, `self.everything`, `self.nothing`, `ConstantCondition.stated_by`, `isinstance`, `WhereExpressionIsFirstOrder`, `self.event_of(expression._child_, variables).complement` (+1 more)
- Raises: `ConditionNotFullyRead`; `WhereExpressionIsFirstOrder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:107 (ConditionEventTranslator.translate)`

#### `ConditionEventTranslator.proposition_holds`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L172-L187`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L172-L187) (16 LOC)

```python
@staticmethod
def proposition_holds(variable_name: str, variables: list[Symbolic]) -> Event
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_name`: `str` — What the proposition constrains.
- `variables`: `list[Symbolic]` — The variables the event is represented over.

**Returns:** `Event` — The event where that proposition holds and every other is unconstrained.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data({variable: variable.make_value(value=True) if variable.name == variable_name else variable.domain `, `SimpleEvent.from_data`, `variable.make_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:167 (ConditionEventTranslator.event_of)`

#### `ConditionEventTranslator.everything`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L190-L197`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L190-L197) (8 LOC)

```python
@staticmethod
def everything(variables: list[Symbolic]) -> Event
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `list[Symbolic]` — The variables the event is represented over.

**Returns:** `Event` — The event holding everywhere, the identity of intersection.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data({variable: variable.domain for variable in variables}).as_composite_set`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:160 (ConditionEventTranslator.event_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:205 (ConditionEventTranslator.nothing)`

#### `ConditionEventTranslator.nothing`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:L200-L205`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py#L200-L205) (6 LOC)

```python
@classmethod
def nothing(cls, variables: list[Symbolic]) -> Event
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `list[Symbolic]` — The variables the event is represented over.

**Returns:** `Event` — The event holding nowhere, the identity of union.

**Implementation Details:**
- Key calls: `cls.everything(variables).complement`, `cls.everything`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:162 (ConditionEventTranslator.event_of)`
