[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.query.selection`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py) (210 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 1 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SelectionAssembler` (`prose`, `one`, `parenthesised`, `_folded`) and `subject_referent_id`, converting query selected variables into either Oxford-comma prose with owner-folded coordinated genitives (`'the department and salary of an Employee'`), plural populations, or parenthesised tuples.

> **Module docstring:** Rendering a query's *selection* — the variables / columns it selects — into prose.

A selection is said differently by shape: natural Oxford-comma prose *"a, b, and c"* (no
code-like brackets), a parenthesised tuple *"(a, b)"* for a ranked set-of whose *"top
three"* pre-head needs the tuple grouped, or a plural population *"Employees"* for an
ordered report. Contiguous attributes of one owner fold into a shared genitive (*"the
department and salary of an Employee"*) via the shared
`…coordination.group_consecutive_by_owner` aggregation primitive.

Split out of `…query.assembler.QueryAssembler` so the selection-rendering
responsibility is its own cohesive collaborator (the assembler delegates to it).

## Contents

- **Top-Level Functions:** [`subject_referent_id`](#subject_referent_id)
- **Classes:** [`SelectionAssembler`](#class-selectionassembler) (5 methods)

## Top-Level Functions

### `subject_referent_id`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:L57-L67`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py#L57-L67) (11 LOC)

```python
def subject_referent_id(variable: SymbolicExpression) -> uuid.UUID | None
```

**Explanation:** single variable, which suppresses pronominalisation).

>>> robot = variable(Robot, [])
>>> subject_referent_id(robot) == robot._id_
True
>>> subject_referent_id(robot.battery) is None
True

**Parameters:**
- `variable`: `SymbolicExpression`

**Returns:** `uuid.UUID | None` — The referent id for a subject/selection variable (`None` when *variable* is not a

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:231 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:379 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:760 (QueryAssembler._build_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:786 (QueryAssembler._build_ranking_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:953 (QueryAssembler.inline_noun)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:131 (SelectionAssembler.one)`

## Classes

### Class `SelectionAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:L71-L210`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py#L71-L210) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Render a query's selected variables / columns into prose — the single owner of *how a
selection is said* (natural prose, parenthesised tuple, plural population, co-owned genitive).

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, employee.name)))
'Find the department and name of an Employee'

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `RuleContext` | *(required)* | The per-node context (recursion entry and microplanning services). |

#### `SelectionAssembler.prose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:L85-L110`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py#L85-L110) (26 LOC)

```python
def prose(self, *, variables: list[SymbolicExpression], number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Formats selected `variables` into natural English prose joined with `oxford_comma(..., 'and')`. Renders each selection independently in plural when `number is PLURAL`, or delegates to `self._folded` in singular mode so consecutive attributes sharing one owner collapse into a coordinated genitive (`'the department and name of an Employee'`).

**Contract (Docstring):** parentheses). A plural *number* lists them as populations (*"Employees"*) for an ordered
report; otherwise contiguous attributes of one owner fold into a shared genitive (*"the
department and salary of an Employee"*).

This is the natural-prose path (as opposed to `parenthesised`): the two attributes share
the Employee owner, so it emits the comma-free shared genitive *the department and name of an
Employee* rather than a parenthesised tuple.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, employee.name)))
'Find the department and name of an Employee'

**Parameters:**
- `variables`: `list[SymbolicExpression]`
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR`

**Returns:** `VerbalizationFragment` — the selections joined as natural prose *"a, b, and c"* (Oxford comma, no

**Implementation Details:**
- Key calls: `oxford_comma`, `Conjunctions.AND.as_fragment`, `self.one`, `self._folded`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:244 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:334 (QueryAssembler._set_of_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:337 (QueryAssembler._set_of_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:508 (QueryAssembler._assemble_aggregation_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:538 (QueryAssembler._assemble_grouped_report)`

#### `SelectionAssembler.one`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:L112-L133`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py#L112-L133) (22 LOC)

```python
def one(self, *, variable: SymbolicExpression, number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** plural and the selection is a variable, else its default referring form.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee)).ordered_by(variable=employee.salary, descending=True))
'Report Employees ordered by their salaries from highest to lowest'

**Parameters:**
- `variable`: `SymbolicExpression`
- `number`: `GrammaticalNumber`

**Returns:** `VerbalizationFragment` — a single selection, as a bare plural population (*"Employees"*) when *number* is

**Implementation Details:**
- Key calls: `self.context.child`, `isinstance`, `NounPhrase`, `RoleFragment.for_variable`, `subject_referent_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 4, tests: 69)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:749 (QueryAssembler._build_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:106 (SelectionAssembler.prose)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:186 (SelectionAssembler._folded)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:260 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/cramph_test/test_orm/test_orm.py:80 (store_and_read_back)`, `test/cramph_test/test_orm/test_orm.py:135 (TestStatechartNodeSurvivesRoundTrip.test_node_fields_are_read_back_unchanged)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1694 (test_violated_body_pairs_survive_storing_the_history)`, `test/giskardpy_test/test_orm/test_orm.py:71 (TestNumpyColumnsSurviveRoundTrip.test_arrays_are_read_back_unchanged)` (+64 more)

#### `SelectionAssembler.parenthesised`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:L135-L157`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py#L135-L157) (23 LOC)

```python
def parenthesised(self, *, variables: list[SymbolicExpression]) -> VerbalizationFragment
```

**Explanation:** *"the top three"* pre-head needs the tuple grouped.

>>> employee = variable(Employee, [])
>>> robot = variable(Robot, [])
>>> verbalize_expression(a(set_of(employee.name, robot.name)).ordered_by(
...     variable=employee.salary, descending=True).limit(n=2))
'Find the top two (the name of an Employee, the name of a Robot)'

**Parameters:**
- `variables`: `list[SymbolicExpression]`

**Returns:** `VerbalizationFragment` — the selections as a parenthesised tuple *"(a, b)"* — for a ranked set-of, whose

**Implementation Details:**
- Key calls: `PhraseFragment`, `Punctuation.OPEN_PAREN.as_fragment`, `Punctuation.CLOSE_PAREN.as_fragment`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:358 (QueryAssembler._assemble_ranked_set_of)`

#### `SelectionAssembler._folded`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:L159-L188`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py#L159-L188) (30 LOC)

```python
def _folded(self, *, variables: list[SymbolicExpression]) -> list[VerbalizationFragment]
```

**Explanation:** Scans `variables` with `group_consecutive_by_owner(..., self._foldable_attribute)` to collapse each maximal contiguous run of plain attributes sharing an owner into a single `coordinated_genitive` phrase, rendering all ungrouped selections individually via `self.one`.

**Contract (Docstring):** owner folded into a single coordinated genitive, and every other selection rendered alone.

It performs the fold itself: *department* and *salary* share the Employee owner, so instead of
*the department of an Employee and the salary of an Employee* it emits the single coordinated
genitive *the department and salary of an Employee*:

>>> employee = variable(Employee, [])
>>> verbalize_expression(the(set_of(employee.department, employee.salary)))
'Find the department and salary of an Employee'

**Parameters:**
- `variables`: `list[SymbolicExpression]`

**Returns:** `list[VerbalizationFragment]` — the rendered selections, with each maximal run of plain attributes sharing one

**Implementation Details:**
- Key calls: `group_consecutive_by_owner`, `self._foldable_attribute`, `isinstance`, `fragments.append`, `coordinated_genitive`, `attribute_fragment`, `self.context.child`, `self.one`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:109 (SelectionAssembler.prose)`

#### `SelectionAssembler._foldable_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:L190-L210`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py#L190-L210) (21 LOC)

```python
def _foldable_attribute(self, *, selection: SymbolicExpression) -> tuple[SymbolicExpression, PathStep] | None
```

**Explanation:** can share an owner with siblings, else `None` — a relational terminal (*"the Robot to
which …"*) does not coordinate cleanly, so it is left alone.

It is the predicate `_folded` consults: it accepts *department* and *salary* (returning
their shared Employee owner), which is what lets them collapse into *the department and salary
of an Employee*; returning `None` would keep them as separate genitives.

>>> employee = variable(Employee, [])
>>> verbalize_expression(the(set_of(employee.department, employee.salary)))
'Find the department and salary of an Employee'

**Parameters:**
- `selection`: `SymbolicExpression`

**Returns:** `tuple[SymbolicExpression, PathStep] | None` — `(owner, terminal_step)` when *selection* is a plain genitive attribute that

**Implementation Details:**
- Key calls: `self.context.microplan.plan_for`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:175 (SelectionAssembler._folded)`
