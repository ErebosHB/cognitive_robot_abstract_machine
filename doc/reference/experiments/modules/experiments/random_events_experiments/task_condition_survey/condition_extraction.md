[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.random_events_experiments.task_condition_survey.condition_extraction`

- **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py) (1073 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 8 classes, 0 top-level functions, 46 total functions/methods (46 active, 0 test-only, 0 unreferenced)

## Overview

Static Python AST analyzer (`ConditionExtractor`, `TaskConditionReader`, `ComputedConditionReader`) that recovers EQL `StatedTaskCondition` expressions from benchmark task source files without importing simulator dependencies. Tracks local variable bindings, name aliases, branch merging (`if`/`else` guards), early-returning loops (`for` -> `ForAll`/`Exists` via `QuantifiedCondition`), array-operator combinations (`&`, `|`, `*`, `logical_and`, `logical_or`, `logical_not`), chained comparisons, and records unrecognized constructs honestly as `UnreadCondition`.

> **Module docstring:** This module recovers the EQL condition a task states, from the ordinary Python the
task's success condition is written in.

Suites such as RoboCasa do not state their query-like objects in EQL, so the condition
has to be recovered from the syntax tree instead of read off. What is here covers the
suites the experiments survey, and is not a general translation from Python to EQL.

A task's success condition is a formula over relations, not a single value: the value a
scene happens to hold after a reset is a sample drawn from that condition, not the
condition itself. Reading the condition instead of observing it is entirely static, so a
whole task suite is covered rather than a curated subset, and the coverage reported is a
property of the suite rather than of the tasks someone picked.

What is recovered is an expression of the Entity Query Language: a suite's control flow
-- named intermediates, guard clauses returning early, loops deciding on the first
object -- is read back into EQL's conjunction, disjunction, negation and quantifiers
over the vocabulary of `experiments.random_events_experiments.task_condition_survey.task_conditions`.
Whatever is not recognised becomes an `...task_conditions.UnreadCondition`
rather than a guess.

Nothing here is specific to one task suite. Which method states a suite's condition, how
that method returns its outcome, and what its relations are called are supplied by the
suite's own reader.

## Contents

- **Classes:** [`StatedOutcome`](#class-statedoutcome) (1 methods), [`ReturnedValue`](#class-returnedvalue) (1 methods), [`ReturnedEntry`](#class-returnedentry) (2 methods), [`QuantifiedCondition`](#class-quantifiedcondition) (2 methods), [`ConditionExtractor`](#class-conditionextractor) (30 methods), [`SuiteSourceNotFound`](#class-suitesourcenotfound) (2 methods), [`TaskConditionReader`](#class-taskconditionreader) (4 methods), [`ComputedConditionReader`](#class-computedconditionreader) (4 methods)

## Classes

### Class `StatedOutcome`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L66-L79`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L66-L79) | **Bases:** `ABC` | **Class references:** 8 prod, 2 test

Where in a return statement a condition method states its outcome.

A suite either returns the outcome itself or returns it among other measurements,
and which of the two decides what a return statement is read as.

#### `StatedOutcome.stated_by`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L75-L79`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L75-L79) (5 LOC)

```python
@abstractmethod
def stated_by(self, returned: ast.expr) -> ast.expr | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `returned`: `ast.expr` — The expression a condition method returns.

**Returns:** `ast.expr | None` — The part of it stating the outcome, or `None` when it states none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `experiments.random_events_experiments.task_condition_survey.condition_extraction.ReturnedValue.stated_by`, `experiments.random_events_experiments.task_condition_survey.condition_extraction.ReturnedEntry.stated_by`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:298 (ConditionExtractor.condition_of_return)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:343 (ConditionExtractor.condition_of_assigned)`

### Class `ReturnedValue`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L83-L89`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L83-L89) | **Bases:** `StatedOutcome` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 2 test

The outcome is the returned expression itself.

#### `ReturnedValue.stated_by`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L88-L89`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L88-L89) (2 LOC)

```python
def stated_by(self, returned: ast.expr) -> ast.expr | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `returned`: `ast.expr` — The expression a condition method returns.

**Returns:** `ast.expr | None` — The part of it stating the outcome, or `None` when it states none.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.task_condition_survey.condition_extraction.StatedOutcome.stated_by) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.condition_extraction.StatedOutcome.stated_by`

### Class `ReturnedEntry`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L93-L123`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L93-L123) | **Bases:** `StatedOutcome` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 8 test

The outcome is one named entry of a returned mapping, which also carries
measurements the condition does not depend on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `str` | *(required)* | Name of the entry stating the outcome. |

#### `ReturnedEntry.stated_by`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L104-L114`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L104-L114) (11 LOC)

```python
def stated_by(self, returned: ast.expr) -> ast.expr | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `returned`: `ast.expr` — The expression a condition method returns.

**Returns:** `ast.expr | None` — The part of it stating the outcome, or `None` when it states none.

**Implementation Details:**
- Key calls: `isinstance`, `self.constructs_a_mapping`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.task_condition_survey.condition_extraction.StatedOutcome.stated_by) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.condition_extraction.StatedOutcome.stated_by`

#### `ReturnedEntry.constructs_a_mapping`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L117-L123`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L117-L123) (7 LOC)

```python
@staticmethod
def constructs_a_mapping(call: ast.Call) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `call`: `ast.Call` — A call whose result is returned.

**Returns:** `bool` — Whether it builds a mapping, rather than merely carrying a keyword of the same name as the entry stating the outcome.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:110 (ReturnedEntry.stated_by)`

### Class `QuantifiedCondition`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L130-L160`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L130-L160) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 5 prod, 0 test

A condition together with the object of a scene it is quantified over.

The collection's size is not known statically, which is precisely why the object is
kept apart from the condition stated of it: quantifying is what turns one stated
condition into as many conjuncts or disjuncts as the scene holds objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `objects` | `Variable` | *(required)* | The EQL variable standing for each object of the collection. |
| `body` | `SymbolicExpression` | *(required)* | The condition stated of that object. |

#### `QuantifiedCondition.holds_for_every_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L149-L153`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L149-L153) (5 LOC)

```python
def holds_for_every_object(self) -> ForAll
```

**Explanation:** Implementation defined in source.

**Returns:** `ForAll` — The condition requiring every object of the collection to satisfy the body.

**Implementation Details:**
- Key calls: `for_all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:455 (ConditionExtractor.condition_of_for)`

#### `QuantifiedCondition.holds_for_some_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L155-L160`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L155-L160) (6 LOC)

```python
def holds_for_some_object(self) -> Exists
```

**Explanation:** Implementation defined in source.

**Returns:** `Exists` — The condition requiring at least one object of the collection to satisfy the body.

**Implementation Details:**
- Key calls: `exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:461 (ConditionExtractor.condition_of_for)`

### Class `ConditionExtractor`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L167-L926`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L167-L926) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Recovers the EQL condition a task's condition method states, from its syntax tree.

Suites state these conditions as ordinary Python: named intermediates, guard clauses
that return early, and loops that return on the first object to decide the outcome.
This reads that control flow back into the EQL condition it computes, and records
whatever it does not recognise as an
`experiments.random_events_experiments.task_condition_survey.task_conditions.UnreadCondition` rather
than guessing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vocabulary` | `PredicateVocabulary` | *(required)* | Classifies the names encountered while reading. |
| `outcome` | `StatedOutcome` | `field(default_factory=ReturnedValue)` | Where in a return statement the method states its outcome. |
| `bindings` | `dict[str, SymbolicExpression]` | `field(default_factory=dict)` | Conditions bound to local names by assignments seen so far. |
| `name_aliases` | `dict[str, str]` | `field(default_factory=dict)` | Dotted name each local name stands for, so a value read back through a local is still named after where it came from. |
| `quantified_objects` | `dict[str, Variable]` | `field(default_factory=dict)` | The EQL variable each local name of a quantified object stands for, so a condition stated of a loop's object is stated of the variable the quantifier binds. |
| `comparisons` | `ClassVar[dict[type, Callable[[Any, Any], bool]]]` | `{ast.Lt: operator.lt, ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge, ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Is: operator.is_, ast.IsNot: operator.is_not}` | The comparisons a task can bound a measured value with, and the operation each states.  > **Note:** Membership is left out because it is not a bound on a value but a containment     between the value and a collection, which EQL states either way round. |
| `reversed_comparisons` | `ClassVar[dict[Callable[[Any, Any], bool], Callable]]` | `{operator.lt: operator.gt, operator.le: operator.ge, operator.gt: operator.lt, operator.ge: operator.le, operator.eq: operator.eq, operator.ne: operator.ne, operator.is_: operator.is_, operator.is_not: operator.is_not}` | The operation stating the same bound once the measured value moves to the left, so a threshold written before its value bounds it the same way as one written after it. |
| `combining_calls` | `ClassVar[dict[str, Callable[..., SymbolicExpression]]]` | `{'logical_and': and_, 'logical_or': or_}` | Array-library functions that combine outcomes, and the condition each one states. |
| `truth_value_casts` | `ClassVar[frozenset[str]]` | `frozenset({'bool'})` | Methods that cast an outcome to a truth value without changing where it holds. |

#### `ConditionExtractor.extract`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L252-L260`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L252-L260) (9 LOC)

```python
def extract(self, function: ast.FunctionDef) -> StatedTaskCondition
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `function`: `ast.FunctionDef` — The condition method to read.

**Returns:** `StatedTaskCondition` — The condition the method states its outcome as.

**Implementation Details:**
- Mutates state: `self.bindings`, `self.name_aliases`, `self.quantified_objects`
- Key calls: `StatedTaskCondition`, `self.condition_of_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:1071 (ComputedConditionReader.condition_of_method)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:56 (extracted_condition)`

#### `ConditionExtractor.relation_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L262-L268`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L262-L268) (7 LOC)

```python
def relation_of(self, name: str, objects: Variable) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — Name the task states the relation under.
- `objects`: `Variable` — The objects it is stated of.

**Returns:** `SymbolicExpression` — The relation, classified by the vocabulary.

**Implementation Details:**
- Key calls: `self.vocabulary.classify(name).relation_stated_of`, `self.vocabulary.classify`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:576 (ConditionExtractor.condition_of_expression)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:791 (ConditionExtractor.condition_of_call)`

#### `ConditionExtractor.condition_of_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L270-L289`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L270-L289) (20 LOC)

```python
def condition_of_body(self, statements: list[ast.stmt]) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statements`: `list[ast.stmt]` — The statements of a function or block, in order.

**Returns:** `SymbolicExpression` — The condition under which running the block returns True.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self.condition_of_body`, `isinstance`, `self.condition_of_for`, `self.condition_of_if`, `self.bind`, `self.condition_of_return`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:260 (ConditionExtractor.extract)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:363 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:366 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:369 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:414 (ConditionExtractor.condition_after_branching)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:418 (ConditionExtractor.condition_after_branching)` (+6 more)

#### `ConditionExtractor.condition_of_return`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L291-L308`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L291-L308) (18 LOC)

```python
def condition_of_return(self, statement: ast.Return) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `ast.Return` — A return statement.

**Returns:** `SymbolicExpression` — The condition the returned expression states.

**Implementation Details:**
- Key calls: `UnreadCondition.found`, `ast.unparse`, `isinstance`, `self.condition_of_expression`, `self.outcome.stated_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:281 (ConditionExtractor.condition_of_body)`

#### `ConditionExtractor.bind`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L310-L328`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L310-L328) (19 LOC)

```python
def bind(self, statement: ast.Assign) -> None
```

**Explanation:** Binds the condition an assignment's value states to the name it assigns.

Only single-name targets are bound, since those are the named intermediates the
conditions actually read back.

**Parameters:**
- `statement`: `ast.Assign` — An assignment whose value may be used as a condition later.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.condition_of_assigned`, `isinstance`, `self.dotted_name`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:283 (ConditionExtractor.condition_of_body)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:519 (ConditionExtractor.condition_of_fallthrough)`

#### `ConditionExtractor.condition_of_assigned`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L330-L346`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L330-L346) (17 LOC)

```python
def condition_of_assigned(self, value: ast.expr) -> SymbolicExpression
```

**Explanation:** Reads an assigned value as the condition the name it is bound to states.

Binding the outcome rather than the mapping is what lets a conditional that names
the outcome differently in each branch state both: bindings are merged per branch,
so anything read back through a name has to be a condition and not the syntax it
came from.

**Parameters:**
- `value`: `ast.expr` — The value an assignment binds to a name.

**Returns:** `SymbolicExpression` — The condition that name states, which is the outcome the value carries when the value is a mapping stating one.

**Implementation Details:**
- Key calls: `self.condition_of_expression`, `self.outcome.stated_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:328 (ConditionExtractor.bind)`

#### `ConditionExtractor.condition_of_if`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L348-L375`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L348-L375) (28 LOC)

```python
def condition_of_if(self, statement: ast.If, rest: list[ast.stmt]) -> SymbolicExpression
```

**Explanation:** Translates an `ast.If` node and its continuation `rest` into an EQL condition. If neither branch contains a `return` (`decides_outcome`), delegates to `condition_after_branching` to merge branch-conditional variable bindings; otherwise evaluates `consequent`, combines `if/else` via `or_(and_(test, consequent), and_(not_(test), alternative))`, or simplifies early-return guards (`return False` -> `and_(not_(test), continuation)`, `return True` -> `or_(test, continuation)`).

**Parameters:**
- `statement`: `ast.If` — A conditional statement.
- `rest`: `list[ast.stmt]` — The statements following it.

**Returns:** `SymbolicExpression` — The condition under which the conditional and what follows return True.

**Implementation Details:**
- Key calls: `or_`, `and_`, `not_`, `ConstantCondition.stated_by`, `self.condition_of_body`, `self.decides_outcome`, `self.condition_after_branching`, `self.condition_of_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:286 (ConditionExtractor.condition_of_body)`

#### `ConditionExtractor.decides_outcome`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L378-L393`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L378-L393) (16 LOC)

```python
@staticmethod
def decides_outcome(statements: list[ast.stmt]) -> bool
```

**Explanation:** Tells whether a branch settles the outcome or only prepares for what follows it.

A branch may return from inside a nested conditional or loop, so what matters is
whether it returns at all and not whether it returns immediately.

**Parameters:**
- `statements`: `list[ast.stmt]` — The statements of a branch.

**Returns:** `bool` — Whether the branch settles the condition's outcome by returning, rather than only naming intermediates for what follows to use.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `ast.walk`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:358 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:521 (ConditionExtractor.condition_of_fallthrough)`

#### `ConditionExtractor.condition_after_branching`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L395-L429`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L395-L429) (35 LOC)

```python
def condition_after_branching(self, statement: ast.If, test: SymbolicExpression, rest: list[ast.stmt]) -> SymbolicExpression
```

**Explanation:** Handles non-returning `ast.If` blocks that only bind local intermediate names. Snapshots `self.bindings`, evaluates `statement.body` and `statement.orelse` separately from that snapshot, merges every bound variable across both branches as `or_(and_(test, consequent_val), and_(not_(test), alternative_val))` (falling back to the outer binding or `NEVER`), and continues with `self.condition_of_body(rest)`.

**Contract (Docstring):** Reads what follows a conditional that only names intermediates.

A conditional that assigns rather than returns leaves the condition to be stated
by what comes after it, so its branches contribute the names they bind and not
the outcome.

**Parameters:**
- `statement`: `ast.If` — A conditional whose branches only name intermediates.
- `test`: `SymbolicExpression` — The condition the conditional branches on.
- `rest`: `list[ast.stmt]` — The statements following it.

**Returns:** `SymbolicExpression` — The condition stated by what follows, with every name the branches gave a different meaning bound to both meanings, each guarded by the branch that gave it.

**Implementation Details:**
- Mutates state: `self.bindings`
- Key calls: `self.condition_of_body`, `set`, `outer_bindings.get`, `or_`, `and_`, `consequent_bindings.get`, `not_`, `alternative_bindings.get`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:361 (ConditionExtractor.condition_of_if)`

#### `ConditionExtractor.condition_of_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L431-L468`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L431-L468) (38 LOC)

```python
def condition_of_for(self, statement: ast.For, rest: list[ast.stmt]) -> SymbolicExpression
```

**Explanation:** Translates an `ast.For` loop and trailing statements `rest` into quantified EQL logic. Loops with no `return` are scanned only for variable bindings; loops whose every `return` returns `False` become `and_(for_all(objects, condition_of_fallthrough(body)), continuation)`; loops that can return `True` become `exists(objects, condition_of_body(body))` disjoined with `continuation` unless `continuation` is `NEVER`.

**Parameters:**
- `statement`: `ast.For` — A loop, which decides the outcome when it returns inside its body.
- `rest`: `list[ast.stmt]` — The statements following the loop.

**Returns:** `SymbolicExpression` — The quantified condition the loop states, combined with what follows.

**Implementation Details:**
- Key calls: `or_`, `ConstantCondition.stated_by`, `self.condition_of_body`, `QuantifiedCondition(objects=objects, body=self.condition_of_body(statement.body)).holds_for_some_object`, `QuantifiedCondition`, `all`, `self.states_failure`, `self.condition_of_fallthrough`, `and_`, `QuantifiedCondition(objects=objects, body=held).holds_for_every_object` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:288 (ConditionExtractor.condition_of_body)`

#### `ConditionExtractor.quantify_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L470-L479`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L470-L479) (10 LOC)

```python
def quantify_over(self, target: ast.expr) -> Variable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `ast.expr` — The name a loop or a comprehension gives each object it ranges over.

**Returns:** `Variable` — The EQL variable standing for that object, which every condition stated of the name is then stated of.

**Implementation Details:**
- Key calls: `isinstance`, `SceneObject.provided_by_the_scene`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:450 (ConditionExtractor.condition_of_for)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:843 (ConditionExtractor.quantified_comprehension)`

#### `ConditionExtractor.record_bindings_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L481-L491`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L481-L491) (11 LOC)

```python
def record_bindings_of(self, statements: list[ast.stmt]) -> None
```

**Explanation:** Reads a block for the names it binds alone.

A loop that never returns states no condition of its own, but the names it binds
are still there for what follows it to read, so the block is read for its
bindings and the condition it states is deliberately discarded.

**Parameters:**
- `statements`: `list[ast.stmt]` — The statements of a block that decides no outcome.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.condition_of_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:447 (ConditionExtractor.condition_of_for)`

#### `ConditionExtractor.states_failure`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L494-L501`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L494-L501) (8 LOC)

```python
@staticmethod
def states_failure(statement: ast.Return) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `ast.Return` — A return statement inside a loop.

**Returns:** `bool` — Whether it states that the condition fails.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:452 (ConditionExtractor.condition_of_for)`

#### `ConditionExtractor.condition_of_fallthrough`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L503-L526`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L503-L526) (24 LOC)

```python
def condition_of_fallthrough(self, statements: list[ast.stmt]) -> SymbolicExpression
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statements`: `list[ast.stmt]` — The statements of a loop body that returns only on failure.

**Returns:** `SymbolicExpression` — The condition under which the body runs to its end without returning, which is what has to hold of every object for such a loop to be passed.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self.condition_of_fallthrough`, `isinstance`, `self.decides_outcome`, `and_`, `not_`, `self.condition_of_expression`, `self.bind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:453 (ConditionExtractor.condition_of_for)`

#### `ConditionExtractor.condition_of_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L528-L580`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L528-L580) (53 LOC)

```python
def condition_of_expression(self, expression: ast.expr) -> SymbolicExpression
```

**Explanation:** Core AST expression dispatcher that lowers Python boolean operations (`and`/`or`), element-wise array combinators (`BinOp`), unary `not`/`~`, ternary `IfExp`, boolean constants, bound local names, chained comparisons (`Compare`), calls (`Call`), and state-dictionary subscripts (`Subscript`) into EQL `SymbolicExpression` nodes, returning `UnreadCondition.found(...)` for unsupported constructs.

**Parameters:**
- `expression`: `ast.expr` — An expression evaluated as a condition.

**Returns:** `SymbolicExpression` — The condition it states.

**Implementation Details:**
- Recursive implementation.
- Key calls: `UnreadCondition.found`, `type`, `isinstance`, `self.relation_of`, `self.subscripted_name`, `SceneObject.written_as`, `self.condition_of_call`, `self.condition_of_comparison`, `ConstantCondition`, `or_` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:300 (ConditionExtractor.condition_of_return)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:345 (ConditionExtractor.condition_of_assigned)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:346 (ConditionExtractor.condition_of_assigned)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:356 (ConditionExtractor.condition_of_if)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:523 (ConditionExtractor.condition_of_fallthrough)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:601 (ConditionExtractor.condition_of_combined_outcomes)` (+7 more)

#### `ConditionExtractor.condition_of_combined_outcomes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L582-L609`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L582-L609) (28 LOC)

```python
def condition_of_combined_outcomes(self, expression: ast.BinOp) -> SymbolicExpression
```

**Explanation:** Lowers element-wise array binary operators used in batched environments like ManiSkill into EQL logical connectives: maps `&` (`BitAnd`) and `*` (`Mult`) to `and_`, `|` (`BitOr`) to `or_`, and emits `UnreadCondition` for any other binary operator.

**Contract (Docstring):** Reads outcomes combined element-wise as the condition they state together.

Conditions evaluated over arrays of environments combine their outcomes
element-wise rather than with the boolean keywords: `&` and `*` both hold
exactly where all of their operands hold, and `|` wherever any of them does.

> **Warning:** This reads `*` as a conjunction, which holds only because a suite
    writing it means it of outcomes. Multiplying two quantities is arithmetic and
    not a condition, and nothing here can tell the two apart.

**Parameters:**
- `expression`: `ast.BinOp` — Two outcomes combined by an operator.

**Returns:** `SymbolicExpression` — The condition their combination states.

**Implementation Details:**
- Key calls: `UnreadCondition.found`, `type`, `isinstance`, `or_`, `and_`, `self.condition_of_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:542 (ConditionExtractor.condition_of_expression)`

#### `ConditionExtractor.condition_of_comparison`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L611-L632`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L611-L632) (22 LOC)

```python
def condition_of_comparison(self, expression: ast.Compare) -> SymbolicExpression
```

**Explanation:** Reads a comparison as the bounds it states of the value it measures.

A comparison against a threshold measures a value and bounds it, and the kind of
set the bound describes follows from what the value is compared against.

**Parameters:**
- `expression`: `ast.Compare` — A comparison evaluated as a condition.

**Returns:** `SymbolicExpression` — The bounds it puts on the value being compared, required together.

**Implementation Details:**
- Key calls: `and_`, `self.bounds_on`, `self.vocabulary.classify_comparison(name, compared_values).value_measured_over`, `self.vocabulary.classify_comparison`, `self.measured_over`, `self.literals_compared_against`, `self.dotted_name`, `self.compared_quantity`, `self.condition_of_expression`, `not_` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:570 (ConditionExtractor.condition_of_expression)`

#### `ConditionExtractor.bounds_on`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L634-L666`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L634-L666) (33 LOC)

```python
def bounds_on(self, value: SymbolicExpression, expression: ast.Compare, quantity: ast.expr) -> list[SymbolicExpression]
```

**Explanation:** Decomposes a Python chained comparison (`ast.Compare`, e.g., `low < x < high`) into a list of individual EQL bound expressions on `value`. Iterates over adjacent `(left, op, right)` pairs touching `quantity`, records whether `quantity` appeared on the left (`value_written_first`), and delegates each pair to `bound_stated_by`.

**Contract (Docstring):** States every bound a comparison chain puts on the value it measures.

A value bounded from both sides is bounded twice, and the two bounds describe
different sets, so they are stated as two comparisons rather than collapsed into
one.

**Parameters:**
- `value`: `SymbolicExpression` — The measured value the comparison is about.
- `expression`: `ast.Compare` — A comparison evaluated as a condition.
- `quantity`: `ast.expr` — The operand the comparison is about.

**Returns:** `list[SymbolicExpression]` — One bound per comparison the chain states of the value, each written with the value on the left so that a threshold written before its value states the same bound as one written after it.

**Implementation Details:**
- Key calls: `enumerate`, `bounds.append`, `self.bound_stated_by`, `self.bound_written_as`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:632 (ConditionExtractor.condition_of_comparison)`

#### `ConditionExtractor.bound_stated_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L668-L706`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L668-L706) (39 LOC)

```python
def bound_stated_by(self, comparison: ast.cmpop, value: SymbolicExpression, compared_against: Any, value_written_first: bool) -> SymbolicExpression
```

**Explanation:** Translates one comparison operator (`ast.cmpop`) between `value` and `compared_against` into an EQL `Comparator` or membership predicate. Handles asymmetric `in`/`not in` via `in_` vs. `contains` depending on `value_written_first`, looks up ordering/equality operators in `self.comparisons` (flipping via `reversed_comparisons` when the threshold precedes the value), and returns `UnreadCondition` for unrecognized operators.

**Contract (Docstring):** States the bound one comparison of a chain puts on the value it measures.

An ordering, an equality or an identity is stated of the value first whichever
side the task writes it on, since the same bound is stated either way. A
containment is not symmetric, so which side the value is written on decides
whether the value is held by what it is compared against or holds it.

**Parameters:**
- `comparison`: `ast.cmpop` — How the task compares the value it measures.
- `value`: `SymbolicExpression` — The measured value.
- `compared_against`: `Any` — What the task compares it against, as written.
- `value_written_first`: `bool` — Whether the task writes the value before what it is compared against.

**Returns:** `SymbolicExpression` — The condition the comparison states, which is unread when the survey does not recognise the comparison.

**Implementation Details:**
- Key calls: `Comparator`, `UnreadCondition.found`, `type`, `self.comparisons.get`, `isinstance`, `in_`, `contains`, `not_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:659 (ConditionExtractor.bounds_on)`

#### `ConditionExtractor.bound_written_as`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L709-L717`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L709-L717) (9 LOC)

```python
@staticmethod
def bound_written_as(operand: ast.expr) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand`: `ast.expr` — What a measured value is compared against.

**Returns:** `Any` — The bound as the task writes it, which is the number or state itself when the task writes a literal and the source text of the bound otherwise.

**Implementation Details:**
- Key calls: `ast.unparse`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:662 (ConditionExtractor.bounds_on)`

#### `ConditionExtractor.literals_compared_against`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L720-L739`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L720-L739) (20 LOC)

```python
@staticmethod
def literals_compared_against(expression: ast.Compare, quantity: ast.expr) -> tuple[object, ...]
```

**Explanation:** Collects what a comparison chain writes its quantity against as literals.

Every operand of the chain except the quantity itself is something the quantity
is compared against, whichever side of the comparison it is written on, so a
threshold written before its quantity states the same bound as one written after
it.

**Parameters:**
- `expression`: `ast.Compare` — A comparison evaluated as a condition.
- `quantity`: `ast.expr` — The operand the comparison is about.

**Returns:** `tuple[object, ...]` — The literal values the quantity is compared against.

**Implementation Details:**
- Key calls: `tuple`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:628 (ConditionExtractor.condition_of_comparison)`

#### `ConditionExtractor.measured_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L741-L755`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L741-L755) (15 LOC)

```python
def measured_over(self, quantity: ast.expr) -> Variable
```

**Explanation:** Names what a bounded value was measured over.

The same measure taken over a whole position and over a slice of one describes
regions of different dimension, so what it was applied to is part of what the
comparison states and not only of how it was written.

**Parameters:**
- `quantity`: `ast.expr` — The value a comparison bounds.

**Returns:** `Variable` — The objects the value was measured over, or the empty naming when its own name already says so.

**Implementation Details:**
- Key calls: `SceneObject.written_as`, `isinstance`, `self.objects_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:631 (ConditionExtractor.condition_of_comparison)`

#### `ConditionExtractor.condition_of_call`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L757-L791`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L757-L791) (35 LOC)

```python
def condition_of_call(self, expression: ast.Call) -> SymbolicExpression
```

**Explanation:** Translates an `ast.Call` node into an EQL condition. Unwraps no-arg truth-value casts like `.bool()`, converts `logical_and`/`logical_or`/`logical_not` into EQL connectives, lowers `all(...)`/`any(...)` comprehensions into `ForAll`/`Exists` quantifiers via `quantified_comprehension`, and classifies all remaining calls as domain relations via `self.relation_of`.

**Parameters:**
- `expression`: `ast.Call` — A call evaluated as a condition.

**Returns:** `SymbolicExpression` — The condition it states, which is a quantification when the call is `all` or `any`, a combination when it combines outcomes element-wise, and a relation otherwise.

**Implementation Details:**
- Key calls: `self.relation_of`, `self.objects_of`, `self.quantified_comprehension`, `quantified.holds_for_every_object`, `quantified.holds_for_some_object`, `name.rsplit`, `not_`, `self.condition_of_expression`, `len`, `combination` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:573 (ConditionExtractor.condition_of_expression)`

#### `ConditionExtractor.objects_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L793-L812`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L793-L812) (20 LOC)

```python
def objects_of(self, expression: ast.Call) -> Variable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `ast.Call` — A call stating a relation or measuring a value.

**Returns:** `Variable` — The objects it is stated of, which is the variable a quantifier binds when the call is stated of a quantified object, and the objects as written otherwise. The scene every relation is passed carries nothing and is left out.

**Implementation Details:**
- Key calls: `SceneObject.written_as`, `', '.join`, `ast.unparse`, `isinstance`, `self.quantified_object_in`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:754 (ConditionExtractor.measured_over)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:791 (ConditionExtractor.condition_of_call)`

#### `ConditionExtractor.quantified_object_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L814-L828`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L814-L828) (15 LOC)

```python
def quantified_object_in(self, arguments: list[ast.expr]) -> Variable | None
```

**Explanation:** Finds the quantified object a call is applied to.

A quantified object is reached through whatever the task writes around it, so
the arguments are searched rather than only matched.

**Parameters:**
- `arguments`: `list[ast.expr]` — The arguments a call is applied to.

**Returns:** `Variable | None` — The quantified object they name, or `None` when they name none.

**Implementation Details:**
- Key calls: `ast.walk`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:800 (ConditionExtractor.objects_of)`

#### `ConditionExtractor.quantified_comprehension`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L830-L846`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L830-L846) (17 LOC)

```python
def quantified_comprehension(self, expression: ast.expr) -> QuantifiedCondition
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `ast.expr` — The argument of a quantifying call.

**Returns:** `QuantifiedCondition` — Its element condition together with the object it is quantified over.

**Implementation Details:**
- Key calls: `QuantifiedCondition`, `self.condition_of_expression`, `self.quantify_over`, `isinstance`, `SceneObject.provided_by_the_scene`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:786 (ConditionExtractor.condition_of_call)`

#### `ConditionExtractor.truth_comparison_polarity`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L849-L873`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L849-L873) (25 LOC)

```python
@staticmethod
def truth_comparison_polarity(expression: ast.Compare) -> bool | None
```

**Explanation:** Detects single comparisons of the form `expr == True`, `expr == False`, `expr != True`, or `expr != False`. Returns `True` if the comparison asserts `expr`, `False` if it negates `expr`, and `None` for any multi-op or non-boolean comparison.

**Contract (Docstring):** Tells whether a comparison against a truth value asserts or denies its left
side.

Conditions are often written by comparing a check against `True` or `False`
rather than by using it directly. Such a comparison states the check itself, or
its negation, and reading it as an opaque relation would silently drop that
distinction.

**Parameters:**
- `expression`: `ast.Compare` — A comparison evaluated as a condition.

**Returns:** `bool | None` — Whether the comparison asserts that its left side holds, whether it asserts that it fails, or `None` when it is not a comparison against a truth value at all.

**Implementation Details:**
- Key calls: `isinstance`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:621 (ConditionExtractor.condition_of_comparison)`

#### `ConditionExtractor.compared_quantity`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L876-L893`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L876-L893) (18 LOC)

```python
@staticmethod
def compared_quantity(expression: ast.Compare) -> ast.expr
```

**Explanation:** Picks out the operand a comparison is about.

> **Note:** A quantity bounded from both sides is the only operand of the chain that
    is compared against rather than compared with, so it is the subject whether or
    not its bounds are written as literals.

**Parameters:**
- `expression`: `ast.Compare` — A comparison evaluated as a condition.

**Returns:** `ast.expr` — The operand naming what is being compared, which is the middle one when the quantity is bounded from both sides, and the right-hand one when the comparison is written with its threshold first.

**Implementation Details:**
- Key calls: `isinstance`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:626 (ConditionExtractor.condition_of_comparison)`

#### `ConditionExtractor.subscripted_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L895-L909`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L895-L909) (15 LOC)

```python
def subscripted_name(self, expression: ast.Subscript) -> str
```

**Explanation:** Names the entry a subscript reads out of a state collection.

A fixture's state is read one key at a time, and each key stands for its own
condition, so the key belongs in the relation's name rather than being collapsed
into the collection it was read from.

**Parameters:**
- `expression`: `ast.Subscript` — A subscript reading one entry of a state collection.

**Returns:** `str` — The name of the entry read, keeping the key when it is a literal.

**Implementation Details:**
- Key calls: `isinstance`, `self.dotted_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:577 (ConditionExtractor.condition_of_expression)`

#### `ConditionExtractor.dotted_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L911-L926`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L911-L926) (16 LOC)

```python
def dotted_name(self, expression: ast.expr) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `ast.expr` — The expression naming a relation or a measure.

**Returns:** `str` — The dotted name it spells, or a placeholder when it is not a plain name.

**Implementation Details:**
- Recursive implementation.
- Key calls: `type`, `isinstance`, `self.dotted_name`, `self.name_aliases.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:327 (ConditionExtractor.bind)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:627 (ConditionExtractor.condition_of_comparison)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:764 (ConditionExtractor.condition_of_call)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:906 (ConditionExtractor.subscripted_name)`

### Class `SuiteSourceNotFound`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L933-L951`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L933-L951) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Raised when a suite's task definitions cannot be located, since a survey of a suite
that is not there would report an empty suite rather than a missing one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | *(required)* | Name of the package whose task definitions were looked for. |

#### `SuiteSourceNotFound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L944-L948`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L944-L948) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SuiteSourceNotFound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L950-L951`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L950-L951) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `TaskConditionReader`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L955-L1025`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L955-L1025) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Reads the success condition every task of one suite states.

A suite decides where its task definitions live, what it calls its relations, and
how a task states its condition. Everything else -- walking the suite, and reporting
one condition per task class -- is shared.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `task_root` | `pathlib.Path` | *(required)* | Directory holding the task definitions to read. |
| `vocabulary` | `PredicateVocabulary` | *(required)* | Classifies the names this suite's conditions are stated under. |

#### `TaskConditionReader.conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L974-L981`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L974-L981) (8 LOC)

```python
def conditions(self) -> dict[str, StatedTaskCondition]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, StatedTaskCondition]` — The condition each task class states, keyed by class name.

**Implementation Details:**
- Key calls: `sorted`, `self.task_root.rglob`, `conditions.update`, `self.conditions_of_module`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/set_kind_survey.py:454 (stated_conditions)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:656 (test_survey_reads_every_class_stating_a_success_condition)`, `test/experiments_test/test_task_condition_survey/test_mani_skill_condition_survey.py:35 (read)`, `test/experiments_test/test_task_condition_survey/test_rlbench_condition_survey.py:36 (read_condition)`

#### `TaskConditionReader.conditions_of_module`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L983-L998`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L983-L998) (16 LOC)

```python
def conditions_of_module(self, path: pathlib.Path) -> dict[str, StatedTaskCondition]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `pathlib.Path` — A module possibly defining task classes.

**Returns:** `dict[str, StatedTaskCondition]` — The condition each task class in it states, keyed by class name.

**Implementation Details:**
- Key calls: `ast.walk`, `isinstance`, `self.condition_of_class`, `ast.parse`, `path.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:980 (TaskConditionReader.conditions)`

#### `TaskConditionReader.condition_of_class`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L1001-L1005`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L1001-L1005) (5 LOC)

```python
@abstractmethod
def condition_of_class(self, task: ast.ClassDef) -> StatedTaskCondition | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `task`: `ast.ClassDef` — A class that may define a task.

**Returns:** `StatedTaskCondition | None` — The condition it states, or `None` when it states none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.random_events_experiments.task_condition_survey.condition_extraction.ComputedConditionReader.condition_of_class`, `experiments.random_events_experiments.task_condition_survey.rlbench_condition_survey.RLBenchConditionSurvey.condition_of_class`
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:995 (TaskConditionReader.conditions_of_module)`

#### `TaskConditionReader.installed_source_directory`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L1008-L1025`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L1008-L1025) (18 LOC)

```python
@staticmethod
def installed_source_directory(package_name: str, tasks_within: str) -> pathlib.Path
```

**Explanation:** Locates the task definitions of an installed suite.

A suite is located rather than imported, since the survey reads its source and
would otherwise need the simulator the suite drives to be installed too.

**Parameters:**
- `package_name`: `str` — Name of the installed package holding the suite.
- `tasks_within`: `str` — Path of the task definitions inside that package.

**Returns:** `pathlib.Path` — Directory the suite's task definitions live in.

**Implementation Details:**
- Key calls: `pathlib.Path`, `SuiteSourceNotFound`, `importlib.util.find_spec`
- Raises: `SuiteSourceNotFound` (When the package is not installed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/mani_skill_condition_survey.py:115 (ManiSkillConditionSurvey.for_installed_mani_skill)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/rlbench_condition_survey.py:268 (RLBenchConditionSurvey.for_installed_rlbench)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/robocasa_condition_survey.py:113 (RoboCasaConditionSurvey.for_installed_robocasa)`

### Class `ComputedConditionReader`

**Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L1029-L1073`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L1029-L1073) | **Bases:** `TaskConditionReader` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Reads the conditions of a suite whose tasks compute and return their outcome.

Such a suite states its condition as ordinary Python in one named method, so reading
it means following that method's control flow, and a suite is added by naming the
method and saying where in a return statement the outcome sits.

#### `ComputedConditionReader.condition_method_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L1040-L1043`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L1040-L1043) (4 LOC)

```python
@property
@abstractmethod
def condition_method_name(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — Name of the method a task of this suite states its success condition in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:1061 (ComputedConditionReader.condition_of_class)`

#### `ComputedConditionReader.outcome`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L1047-L1050`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L1047-L1050) (4 LOC)

```python
@property
@abstractmethod
def outcome(self) -> StatedOutcome
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StatedOutcome` — Where in a return statement that method states its outcome.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:1072 (ComputedConditionReader.condition_of_method)`

#### `ComputedConditionReader.condition_of_class`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L1052-L1064`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L1052-L1064) (13 LOC)

```python
def condition_of_class(self, task: ast.ClassDef) -> StatedTaskCondition | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `task`: `ast.ClassDef` — A class that may define a task.

**Returns:** `StatedTaskCondition | None` — The condition its condition method states, or `None` when it defines no such method.

**Implementation Details:**
- Key calls: `isinstance`, `self.condition_of_method`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (experiments.random_events_experiments.task_condition_survey.condition_extraction.TaskConditionReader.condition_of_class) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `experiments.random_events_experiments.task_condition_survey.condition_extraction.TaskConditionReader.condition_of_class`

#### `ComputedConditionReader.condition_of_method`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:L1066-L1073`](../../../../../../../experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py#L1066-L1073) (8 LOC)

```python
def condition_of_method(self, method: ast.FunctionDef) -> StatedTaskCondition
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `method`: `ast.FunctionDef` — The method a task states its condition in.

**Returns:** `StatedTaskCondition` — The condition it states.

**Implementation Details:**
- Key calls: `ConditionExtractor(vocabulary=self.vocabulary, outcome=self.outcome).extract`, `ConditionExtractor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_extraction.py:1063 (ComputedConditionReader.condition_of_class)`
