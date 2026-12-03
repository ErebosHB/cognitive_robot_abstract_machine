[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.conditions.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py) (315 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ConditionAssembler`, assembling comparator predicates (`predicate` via `PredicateTransform`), reduced standalone statement lists (`as_statements`), `'whose'` attribute modifiers (`attribute_modifier`, `range_modifier`), compact `'with ...'` modifiers (`with_attribute_modifier`), superlative modifiers (`superlative_modifier`), and implicit-owner `attribute_predicate` clauses.

## Contents

- **Classes:** [`ConditionAssembler`](#class-conditionassembler) (9 methods)

## Classes

### Class `ConditionAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L38-L315`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L38-L315) | **Bases:** `Assembler[Comparator, None]` | **Class references:** 15 prod, 0 test

Render a condition in a requested surface form (predicate / modifier / …) — the
single owner of every surface form a condition can take.

A comparator/condition is said differently depending on where it sits: a standalone predicate
(*"x is greater than 5"*), a post-nominal attribute modifier on a subject (the bare *"<attribute>
op <value>"* that a *"whose …"* envelope wraps), a range modifier (*"<attribute> is between low and
high"*), or the inference whose-attribute body (*"<attribute> is <value>"* agreeing in number).

Reference: :cite:t:`gatt2009simplenlg` — surface realisation.

#### `ConditionAssembler.realize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L51-L65`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L51-L65) (15 LOC)

```python
def realize(self, *, node: Comparator, plan: None=None) -> VerbalizationFragment
```

**Explanation:** Choosing the predicate form as the default is what makes a bare comparator render as the full
*the battery of a Robot is greater than 50* sentence; it adds no phrasing of its own beyond
that choice.

>>> robot = variable(Robot, [])
>>> verbalize_expression(robot.battery > 50)
'the battery of a Robot is greater than 50'

**Parameters:**
- `node`: `Comparator` — The condition (comparator) to render.
- `plan`: `None` = `None` — Unused (this assembler has no plan).

**Returns:** `VerbalizationFragment` — The default form — a standalone predicate.

**Implementation Details:**
- Key calls: `self.predicate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`

#### `ConditionAssembler.predicate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L67-L91`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L67-L91) (25 LOC)

```python
def predicate(self, *, comparator: Comparator, negated: bool=False) -> VerbalizationFragment
```

**Explanation:** Dispatches a standalone `Comparator` (with optional outer `negated` polarity) through `PredicateTransform.most_applicable(comparator=comparator, negated=negated)` and invokes `transform.render(...)`. Automatically selects specialized surface forms such as absence (`'has no priority'`), boolean polarity (`'is operational'`), or generic comparisons.

**Contract (Docstring):** Dispatching to the winning transform is what produces the example: the `== None` shape
selects the absence transform, so the result is *a Mission has no priority* rather than a
value comparison.

>>> mission = variable(Mission, [])
>>> verbalize_expression(mission.priority == None)
'a Mission has no priority'

**Parameters:**
- `comparator`: `Comparator` — The comparator to render.
- `negated`: `bool` = `False` — Whether an outer negation applies.

**Returns:** `VerbalizationFragment` — The standalone predicate — dispatched over the `PredicateTransform` registry, so the generic *"<left> <operator> <right>"* is one transform alongside the absence (*"has no …"* / *"does not exist"*) and boolean-polarity (*"is [not] <attr>"*) forms; the most-specific applicable one wins, and adding a new one is a new subclass.

**Implementation Details:**
- Key calls: `transform.render`, `PredicateTransform.most_applicable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:65 (ConditionAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:111 (ComparatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:566 (NotComparatorRule.build)`

#### `ConditionAssembler.as_statements`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L93-L120`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L93-L120) (28 LOC)

```python
def as_statements(self, *, conditions: list[SymbolicExpression]) -> list[VerbalizationFragment]
```

**Explanation:** Converts a list of standalone `conditions` (e.g., `AND` operands or `where` blocks) into rendered clause fragments by first applying `reduce_conjuncts(list(conditions))`—folding complementary bounds into `RangeFold` and co-indexed comparisons into `CoindexedFold`—and then folding each reduced item through `self.context.child(node=item)`.

**Contract (Docstring):** Say a list of conditions as standalone statements — the entry a caller uses when the
conditions stand on their own (an `AND`'s operands, a `where` block), as opposed to
attaching to a subject noun (`as_subject_restrictions`). The verbalizer decides
everything inside: it reduces the conjuncts (a complementary lower/upper bound pair on one
chain becomes one *"… is between …"*; co-indexed comparisons across two prefixes fold into
one *"… have the same …"*) and says each resulting condition.

The caller only knows it has conditions and that this says them; it never sees the folding,
nor chooses among the per-form methods below.

It supplies the two clause fragments of the example — *the battery of a Robot is greater than
50* and *the name of the Robot is 'x'* — as a list; the caller (`AndRule.build`) adds
the *, and* that joins them.

>>> robot = variable(Robot, [])
>>> verbalize_expression(and_(robot.battery > 50, robot.name == 'x'))
"the battery of a Robot is greater than 50, and the name of the Robot is 'x'"

**Parameters:**
- `conditions`: `list[SymbolicExpression]` — The conditions to say, in order.

**Returns:** `list[VerbalizationFragment]` — One standalone-statement fragment per condition (after reduction), in order.

**Implementation Details:**
- Key calls: `self.context.child`, `reduce_conjuncts`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:147 (AndRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:182 (MatchAssembler._given_that_block)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:211 (MatchAssembler._concrete_points)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:328 (MatchAssembler._where_block)`

#### `ConditionAssembler.attribute_modifier`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L122-L159`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L122-L159) (38 LOC)

```python
def attribute_modifier(self, *, comparator: Comparator, subject: Variable, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Builds the bare `'<attribute> <operator> <value>'` predicate fragment placed inside a `'whose ...'` envelope for a single-hop attribute `comparator` on `subject`. Extracts `single_hop_attribute(comparator.left, subject)` and renders attribute noun, predicative `comparator_operator(..., compact=False, number=number)`, and value child all agreeing in `number`.

**Contract (Docstring):** It owns the *battery is greater than 50* span of the example — the attribute noun, operator,
and value with the subject dropped — which the caller's *whose* envelope then wraps.

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

**Parameters:**
- `comparator`: `Comparator` — The comparator on *subject*'s single-hop attribute.
- `subject`: `Variable` — The subject variable.
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The number the attribute noun, operator, and value agree with — singular for a singular subject; plural for a plural one (a ranking / ordered report, or an aggregated inference antecedent — *"whose salaries are greater than 5"*).

**Returns:** `VerbalizationFragment` — The bare *"<attribute> <operator> <value>"* grouped predicate a *"whose …"* envelope wraps, all agreeing with *number* — the predicative operator factors its copula out so a plural subject reads *"are greater than"* (see `…predication.comparator_operator`).

**Implementation Details:**
- Key calls: `PhraseFragment`, `RoleFragment.for_attribute`, `comparator_operator`, `self.context.child`, `single_hop_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:329 (WhosePredicateForm.render)`

#### `ConditionAssembler.with_attribute_modifier`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L161-L190`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L161-L190) (30 LOC)

```python
def with_attribute_modifier(self, *, comparator: Comparator, subject: Variable) -> VerbalizationFragment
```

**Explanation:** Builds the compact copula-less post-nominal modifier `'with <attribute> <comparison> <value>'` (e.g., `'with battery greater than 50'`) for an introduced entity noun. Uses `single_hop_attribute`, `Prepositions.WITH`, `comparator_operator(..., compact=True)`, and `self.context.child(node=comparator.right, as_value=True)`.

**Contract (Docstring):** It reuses the copula-less operator surface (`…predication.comparator_operator` with
`compact`), so the operator reads *"greater than"* rather than *"is greater than"*.

>>> mission, robot = variable(Mission, []), variable(Robot, [])
>>> verbalize_expression(an(entity(mission).where(mission.assigned_to == robot, robot.battery > 50)))
'Find a Mission that is assigned to a Robot with battery greater than 50'

**Parameters:**
- `comparator`: `Comparator` — An order comparison (`<`/`<=`/`>`/`>=`) on *subject*'s single-hop attribute.
- `subject`: `Variable` — The subject variable.

**Returns:** `VerbalizationFragment` — The compact post-nominal modifier *"with <attribute> <comparison>"* — copula- and article-less (*"with priority greater than 2"*), for an introduced entity noun where the fuller *"whose … is …"* clause would read heavily.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Prepositions.WITH.as_fragment`, `RoleFragment.for_attribute`, `comparator_operator`, `self.context.child`, `single_hop_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:410 (WithAttributeForm.render)`

#### `ConditionAssembler.superlative_modifier`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L192-L223`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L192-L223) (32 LOC)

```python
def superlative_modifier(self, *, comparator: Comparator, subject: Variable) -> VerbalizationFragment
```

**Explanation:** Renders a recognized superlative comparison (`subject.attr == max/min(peers.attr)`) as the compact noun modifier `'with the maximum <leaf>'` or `'with the minimum <leaf>'`. Reads the matched `SuperlativeFold` via `superlative_aggregation(comparator, subject)` and combines `Prepositions.WITH`, `Articles.THE`, `Aggregations.for_aggregator(...)`, and `RoleFragment.for_attribute` for the leaf attribute.

**Contract (Docstring):** It owns the whole *with the maximum salary* span of the example — reading the aggregator to
pick *maximum* over *minimum* and naming the leaf attribute *salary*.

>>> employee, peers = variable(Employee, []), variable(Employee, [])
>>> verbalize_expression(
...     an(entity(employee).where(employee.salary == the(entity(max(peers.salary)))))
... )
'Find an Employee with the maximum salary'

**Parameters:**
- `comparator`: `Comparator` — The `subject.<chain> == max/min(over all <Type>.<chain>)` comparator.
- `subject`: `Variable` — The subject variable.

**Returns:** `VerbalizationFragment` — The superlative selection modifier *"with the maximum <leaf>"* / *"with the minimum <leaf>"*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Prepositions.WITH.as_fragment`, `Articles.THE.as_fragment`, `Aggregations.for_aggregator(aggregator_type=type(fold.aggregator)).as_fragment`, `Aggregations.for_aggregator`, `type`, `RoleFragment.for_attribute`, `superlative_aggregation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:242 (SuperlativeForm.render)`

#### `ConditionAssembler.range_modifier`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L225-L260`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L225-L260) (36 LOC)

```python
def range_modifier(self, *, range_fold: RangeFold, subject: Variable, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Renders a `RangeFold` (a paired lower/upper bound on a single-hop attribute of `subject`) as `'<attribute> is/are between <low> and <high>'` agreeing with `number`. Extracts the single-hop attribute, builds its `RoleFragment`, and delegates framing to `build_between(..., compact=False, number=number)`.

**Contract (Docstring):** It owns the *salary is between 100 and 200* span of the example — naming the attribute and
emitting the *between … and …* frame over the fold's bounds — which the *whose* envelope wraps.

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     an(entity(employee).where(and_(employee.salary > 100, employee.salary < 200)))
... )
'Find an Employee whose salary is between 100 and 200'

**Parameters:**
- `range_fold`: `RangeFold` — The folded lower/upper bound pair on *subject*'s single-hop attribute.
- `subject`: `Variable` — The subject variable.
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The number the attribute noun and copula agree with — *"salaries are between …"* for a plural subject.

**Returns:** `VerbalizationFragment` — The modifier *"<attribute> is between low and high"*.

**Implementation Details:**
- Key calls: `build_between`, `self.context.child`, `RoleFragment.for_attribute`, `single_hop_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:282 (WhoseRangeForm.render)`

#### `ConditionAssembler.attribute_predicate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L262-L295`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L262-L295) (34 LOC)

```python
def attribute_predicate(self, *, attribute_name: str, number: GrammaticalNumber, value: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Builds a bare `'<attribute> <copula> <value>'` predicate with agreeing `number` and no source link on the attribute noun (`self._attribute_noun`), intended for field bindings whose owner is implicit (such as inference consequents prefixed with `'whose'` by the caller).

**Contract (Docstring):** The bare *"<attribute> <copula> <value>"* predicate (the noun and copula agree with
*number*), with no source link on the noun — for a field binding whose owner is implicit.
The caller prefixes each with its own *"whose"* and joins them *"whose …, and whose …"*,
exactly as a query subject restriction does.

Each *"<field> is <value>"* binding of an inference consequent is one such predicate: this
method owns the *container is …* and *handle is …* spans of the example (noun plus copula plus
the caller's value), which the caller then prefixes with *"whose"* and joins.

>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer))
"If true, then there's a Drawer whose container is the parent of a FixedConnection, and whose handle is its child"

**Parameters:**
- `attribute_name`: `str` — The attribute / field's name.
- `number`: `GrammaticalNumber` — The grammatical number the noun and copula agree with.
- `value`: `VerbalizationFragment` — The value fragment (supplied by the caller; it may itself be number-folded).

**Returns:** `VerbalizationFragment` — The bare predicate *"<attribute> <copula> <value>"*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `self._attribute_noun`, `Copulas.for_number`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:274 (InferenceAssembler._binding_predicate)`

#### `ConditionAssembler._attribute_noun`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:L297-L315`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py#L297-L315) (19 LOC)

```python
def _attribute_noun(self, *, name: str, number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** It supplies just the bare attribute noun: the *container* and *handle* words of the example
come from here, while `attribute_predicate` adds the copula and value around each.

>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer))
"If true, then there's a Drawer whose container is the parent of a FixedConnection, and whose handle is its child"

**Parameters:**
- `name`: `str` — The attribute's name.
- `number`: `GrammaticalNumber` — The grammatical number to tag for inflection.

**Returns:** `VerbalizationFragment` — A role-tagged attribute noun (no source link — name only) tagged with *number*.

**Implementation Details:**
- Key calls: `RoleFragment.for_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:291 (ConditionAssembler.attribute_predicate)`
