[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-planning`)](../../../README.md)

# Module `krrood.planning.fact`

- **Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py) (159 lines)
- **Package / Subpackage:** `krrood/krrood-planning`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (5 active, 1 test-only, 0 unreferenced)

## Overview

Implements the immutable `Fact` dataclass that parses EQL conditions (`expression == value`, `Predicate(...)`, or `not_(Predicate(...))`) into a `GroundTermExpression` paired with its assigned value or symbolic value expression. Validates that target ground terms exist (`has_live_value`), do not silently bypass custom Python setters (`setting_runs_code`), and conform to the class diagram's declared type (`accepts_value`) before emitting `{GroundTerm: value}` mappings.

> **Module docstring:** Facts - conditions that fix the value of ground terms - and the assignments they state.

## Contents

- **Classes:** [`Fact`](#class-fact) (6 methods)

## Classes

### Class `Fact`

**Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py:L31-L159`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py#L31-L159) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 6 test

The value of the ground term an expression reads, for every binding of the
expression's operands.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `GroundTermExpression` | *(required)* | The expression whose ground terms are given the value. |
| `value` | `Any` | *(required)* | The value the fact gives the ground term, either a constant or an expression read together with the operands.  In `block.support.clear == True` it is `True` for every block; in ``block.name == block.support.name`` each block takes the name of its own support. |

#### `Fact.from_condition`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py:L52-L77`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py#L52-L77) (26 LOC)

```python
@classmethod
def from_condition(cls, *, condition: SymbolicExpression) -> Fact
```

**Explanation:** Parses an EQL `SymbolicExpression` condition into a `Fact` fixing one or more ground terms. Recognizes three valid forms: a direct `Predicate` instantiation (value `True`), `Not` wrapping a `Predicate` (value `False`), or an equality `Comparator` (`operator.eq`) whose left operand is a `GroundTermExpression` (unwrapping `Literal._value_` when the right operand is a literal, otherwise keeping the symbolic expression). Raises `ConditionIsNotAFact` for unsupported expression shapes and `ComparisonIsNotAnEquality` for non-equality comparators such as `<` or `!=`.

**Parameters:**
- `condition`: `SymbolicExpression` — `expression == value`, a predicate, which holds, or `krrood.entity_query_language.factories.not_` of a predicate, which does not.

**Returns:** `Fact` — The fact *condition* states.

**Implementation Details:**
- Key calls: `cls`, `isinstance`, `ComparisonIsNotAnEquality`, `ConditionIsNotAFact`, `cls._is_predicate`
- Raises: `ComparisonIsNotAnEquality` (If *condition* compares a ground term by other than equality.); `ConditionIsNotAFact` (If *condition* has none of these forms.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/effect.py:151 (Assignment.selected_expressions)`, `krrood/krrood-planning/src/krrood/planning/effect.py:157 (Assignment.change_of_binding)`
- Test references: `test/krrood_test/test_planning/test_assertive_knowledge_action.py:181 (test_rejected_action_names_the_conditions_that_fail)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:198 (test_rejected_action_names_the_conditions_that_fail_in_the_state)`, `test/krrood_test/test_planning/test_state.py:312 (test_fact_on_literals_names_its_ground_term)`, `test/krrood_test/test_planning/test_state.py:323 (test_fact_about_a_variable_has_no_single_ground_term)`

#### `Fact._is_predicate`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py:L80-L89`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py#L80-L89) (10 LOC)

```python
@staticmethod
def _is_predicate(*, condition: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `SymbolicExpression` — A condition given as a fact.

**Returns:** `bool` — Whether *condition* applies a predicate.

**Implementation Details:**
- Key calls: `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/fact.py:62 (Fact.from_condition)`, `krrood/krrood-planning/src/krrood/planning/fact.py:64 (Fact.from_condition)`

#### `Fact.selected_expressions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py:L92-L102`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py#L92-L102) (11 LOC)

```python
@property
def selected_expressions(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Computes and returns the `selected_expressions` value via `isinstance`.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions a query selects to give `assignments` its bindings: the operands of `expression`, and `value` where it is an expression. A binding maps each of them to its value, so their order carries no meaning.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/effect.py:151 (Assignment.selected_expressions)`

#### `Fact.ground_term`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py:L105-L116`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py#L105-L116) (12 LOC)

```python
@property
def ground_term(self) -> GroundTerm
```

**Explanation:** Read-only property returning `self.expression._ground_term_(operand_values=tuple((operand._value_ for operand in operands)))`.

**Returns:** `GroundTerm` — The one ground term `expression` reads, for a fact whose operands are all literals.

**Implementation Details:**
- Key calls: `self.expression._ground_term_`, `tuple`, `all`, `isinstance`, `FactHasVariables`
- Raises: `FactHasVariables` (If an operand of `expression` is not a literal.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_planning/test_assertive_knowledge_action.py:182 (test_rejected_action_names_the_conditions_that_fail)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:198 (test_rejected_action_names_the_conditions_that_fail_in_the_state)`, `test/krrood_test/test_planning/test_state.py:314 (test_fact_on_literals_names_its_ground_term)`, `test/krrood_test/test_planning/test_state.py:328 (test_fact_about_a_variable_has_no_single_ground_term)`

#### `Fact.assignments`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py:L118-L146`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py#L118-L146) (29 LOC)

```python
def assignments(self, *, bindings: Iterable[Mapping[SymbolicExpression, Any]]) -> dict[GroundTerm, Any]
```

**Explanation:** Evaluates `self` across an iterable of variable `bindings` to produce a `{GroundTerm: value}` assignment map. For each binding, constructs the concrete `GroundTerm` from `self.expression._ground_term_operands_`, resolves `self.value` from the binding if it is a `SymbolicExpression` (otherwise using the literal constant), verifies mutability via `check_term_can_change` (raising `MissingGroundTerm` or `AssignmentBypassesSetter`), and checks class-diagram type compatibility via `term.accepts_value` (raising `AssignedValueHasWrongType`).

**Parameters:**
- `bindings`: `Iterable[Mapping[SymbolicExpression, Any]]` — Values of `selected_expressions`.

**Returns:** `dict[GroundTerm, Any]` — The value of `value` under each of *bindings*, for the ground term `expression` reads under it.

**Implementation Details:**
- Key calls: `self.expression._ground_term_`, `tuple`, `isinstance`, `self.check_term_can_change`, `term.accepts_value`, `AssignedValueHasWrongType`
- Raises: `AssignedValueHasWrongType` (If a value is not of the type the class diagram declares for its ground term.); `AssignmentBypassesSetter` (If live objects set one of these ground terms through code of their own class.); `MissingGroundTerm` (If one of these ground terms does not exist.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/effect.py:157 (Assignment.change_of_binding)`

#### `Fact.check_term_can_change`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-planning/src/krrood/planning/fact.py:L149-L159`](../../../../../../../krrood/krrood-planning/src/krrood/planning/fact.py#L149-L159) (11 LOC)

```python
@staticmethod
def check_term_can_change(*, term: GroundTerm) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `term`: `GroundTerm` — A ground term an effect changes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `term.setting_runs_code`, `AssignmentBypassesSetter`, `term.has_live_value`, `MissingGroundTerm`
- Raises: `AssignmentBypassesSetter` (If live objects set *term* through code of their own class.); `MissingGroundTerm` (If *term* does not exist.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/effect.py:197 (ElementInsertion.change_of_binding)`, `krrood/krrood-planning/src/krrood/planning/fact.py:142 (Fact.assignments)`
