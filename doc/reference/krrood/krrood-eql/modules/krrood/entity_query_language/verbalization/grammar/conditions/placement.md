[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.conditions.placement`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py) (611 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 12 classes, 3 top-level functions, 20 total functions/methods (20 active, 0 test-only, 0 unreferenced)

## Overview

Implements subject-restriction placement (`SurfacePosition`, `Placement`, `Placed`, `RestrictionFragments`, `place`, `as_subject_restrictions`) using a `SpecificityRule` hierarchy (`ConditionForm`, `StandaloneForm`, `SuperlativeForm`, `WhoseRangeForm`, `WhosePredicateForm`, `AbsenceForm`, `WithAttributeForm`, `RelationalBindingForm`) to route each `WHERE` conjunct to its natural surface position.

## Contents

- **Top-Level Functions:** [`place`](#place), [`as_subject_restrictions`](#as_subject_restrictions), [`_join_residual`](#_join_residual)
- **Classes:** [`SurfacePosition`](#class-surfaceposition) (0 methods), [`Placement`](#class-placement) (0 methods), [`Placed`](#class-placed) (0 methods), [`ConditionForm`](#class-conditionform) (3 methods), [`StandaloneForm`](#class-standaloneform) (2 methods), [`SuperlativeForm`](#class-superlativeform) (2 methods), [`WhoseRangeForm`](#class-whoserangeform) (2 methods), [`WhosePredicateForm`](#class-whosepredicateform) (2 methods), [`AbsenceForm`](#class-absenceform) (2 methods), [`WithAttributeForm`](#class-withattributeform) (2 methods), [`RelationalBindingForm`](#class-relationalbindingform) (2 methods), [`RestrictionFragments`](#class-restrictionfragments) (0 methods)

## Top-Level Functions

### `place`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L459-L480`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L459-L480) (22 LOC)

```python
def place(request: Placement, context: RuleContext) -> Placed
```

**Explanation:** Render a condition relative to its subject and report the position it occupies — the single entry a
position-aware caller uses. The form is chosen by the registry (most-specific applicable; the
standalone fallback guarantees a match), so the caller never inspects the condition's shape.

Pairing the rendered fragment with the winning form's `position` is what lets the caller route
`robot.battery > 50` to the *whose* position, producing the *whose battery is greater than 50*
placement in the example.

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

**Parameters:**
- `request`: `Placement` — The condition and the subject it may attach to.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `Placed` — The rendered condition tagged with its surface position.

**Implementation Details:**
- Key calls: `Placed`, `form.render`, `ConditionForm.most_applicable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:551 (as_subject_restrictions)`

### `as_subject_restrictions`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L510-L590`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L510-L590) (81 LOC)

```python
def as_subject_restrictions(conditions: list[SymbolicExpression], subject: Variable, context: RuleContext, number: GrammaticalNumber=GrammaticalNumber.SINGULAR, *, compact: bool=False) -> RestrictionFragments
```

**Explanation:** Plans and buckets a subject variable's `WHERE` conjuncts into structured `RestrictionFragments` (`inline_modifiers`, `relative_clauses`, `whose` `BlockFragment`, and joined `residual`). Runs `reduce_conjuncts` followed by `bind_relational_entities` to absorb nested relational constraints onto introduced entities, calls `place(...)` on each item to assign its `SurfacePosition`, wraps `WHOSE` items with `'whose'`, and joins `STANDALONE` items with `_join_residual`.

**Contract (Docstring):** Say a subject's WHERE conjuncts as restrictions on its noun — the counterpart to
`ConditionAssembler.as_statements` for when conditions attach to a subject rather than
standing alone. Each conjunct is placed and the results bucketed by position into the pieces a
caller positions: superlative / compact noun modifiers, relative-clause bindings, the shared
*"whose"* group, and the standalone residual. This is the list form of `place`.

The conjuncts are reduced here first (a complementary lower/upper bound pair on one chain
becomes a single *"… is between …"*; co-indexed comparisons across two prefixes fold into one
*"… have the same …"*), then a relational binding from *subject* to a secondary entity is grouped
with that entity's own conjuncts (`…scoping.bind_relational_entities`), so it renders as a
nested relative clause rather than an orphaned residual.

Bucketing each placed conjunct by position is what splits the two conditions in the example: the
battery comparison fills the *whose* group while the `== None` conjunct becomes the standalone
residual, so the sentence joins *whose battery is greater than 50* with *such that the Robot has
no name*.

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(and_(robot.battery > 50, robot.name == None))))
'Find a Robot whose battery is greater than 50, such that the Robot has no name'

**Parameters:**
- `conditions`: `list[SymbolicExpression]` — The subject's WHERE conjuncts (an `AND` already flattened to a list).
- `subject`: `Variable` — The variable the restriction is on.
- `context`: `RuleContext` — The per-node context (recursion and services).
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The number the subject agrees with — singular for a query selection, plural for an aggregated inference antecedent.
- `compact`: `bool` = `False` — `True` when *subject* is an introduced entity noun (the recursive call for a binding's nested conjuncts), enabling the compact *"with <attribute> <comparison>"* form.

**Returns:** `RestrictionFragments` — The placed restriction pieces.

**Implementation Details:**
- Key calls: `RestrictionFragments`, `_join_residual`, `BlockFragment`, `Conjunctions.AND.as_fragment`, `PhraseFragment`, `Keywords.WHOSE.as_fragment`, `place`, `Placement`, `bind_relational_entities`, `reduce_conjuncts` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:63 (ClauseComposer.restriction)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:441 (RelationalBindingForm.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:146 (InferenceAssembler._antecedent)`

### `_join_residual`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L593-L611`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L593-L611) (19 LOC)

```python
def _join_residual(fragments: list[VerbalizationFragment]) -> VerbalizationFragment | None
```

**Explanation:** It supplies the comma-and join that knits the two absence clauses of the example into the single
residual *the Mission has no priority, and the Mission has not been assigned to any Robot* the
caller frames with *such that*.

>>> mission = variable(Mission, [])
>>> verbalize_expression(
...     an(entity(mission).where(and_(mission.priority == None, mission.assigned_to == None)))
... )
'Find a Mission such that the Mission has no priority, and the Mission has not been assigned to any Robot'

**Parameters:**
- `fragments`: `list[VerbalizationFragment]`

**Returns:** `VerbalizationFragment | None` — The standalone conjuncts joined into one residual condition, or `None`.

**Implementation Details:**
- Key calls: `oxford_comma`, `Conjunctions.AND.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:583 (as_subject_restrictions)`

## Classes

### Class `SurfacePosition`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L67-L80`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L67-L80) | **Bases:** `Enum` | **Class references:** 13 prod, 11 test

Where a condition's rendered form attaches in a sentence — the surface-position taxonomy a
caller maps to an actual position (a noun modifier vs. a standalone clause).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Placement`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L84-L100`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L84-L100) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 18 prod, 8 test

The request a `ConditionForm` reads: one condition to say relative to a subject.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `item` | `SymbolicExpression \| RangeFold \| RelationalBindingFold` | *(required)* | The grouped `WHERE` conjunct — a raw expression, a range fold, or a relational binding. |
| `subject` | `Variable` | *(required)* | The variable the condition may attach to. |
| `number` | `GrammaticalNumber` | `GrammaticalNumber.SINGULAR` | The number the subject (and so the predicate) agrees with — singular for a query subject, plural for an aggregated inference antecedent (*"whose children are …"*). |
| `compact` | `bool` | `False` | `True` when the condition restricts an *introduced* entity noun (a nested binding), which admits the compact *"with <attribute> <comparison>"* form; `False` for the query subject, which keeps the full *"whose … is …"* clause. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Placed`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L104-L111`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L104-L111) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

A rendered condition together with the position it occupies, for the caller to position.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `SurfacePosition` | *(required)* | The surface position the fragment occupies. |
| `fragment` | `VerbalizationFragment` | *(required)* | The rendered condition. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConditionForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L114-L169`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L114-L169) | **Bases:** `SpecificityRule` | **Class references:** 4 prod, 8 test

One surface form a condition can take next to a subject noun — recognise it, render it, and
declare its `SurfacePosition`. The single, *total* registry of these forms is the one authority on
*how a condition is said relative to a subject*: every position-aware caller (a query's subject
restriction) asks it via `place` and never picks a form itself.

The registry is total because `StandaloneForm` is the unguarded base every specific form
refines, so `SpecificityRule.most_applicable` always returns a form (the more-derived
specific form when it applies, else the standalone fallback) — no `None`, no residual special
case. Adding a form is a new subclass; nothing else changes (open/closed).

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

Reference: :cite:t:`dale1995gricean` — referring expressions / post-nominal modification;
production-rule selection (the most-specific guarded alternative wins).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `ClassVar[SurfacePosition]` | *(required)* | The surface position this form's output occupies. |

#### `ConditionForm.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L137-L143`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L137-L143) (7 LOC)

```python
def __init_subclass__(cls, **kwargs: object) -> None
```

**Explanation:** Fail fast at class-definition time when a concrete form forgets to declare its
`position` (otherwise the omission is a silent `AttributeError` deep in `place`).

**Parameters:**
- `**kwargs`: `object`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `inspect.isabstract`, `hasattr`, `UndeclaredFormPositionError`, `super().__init_subclass__`, `super`
- Raises: `UndeclaredFormPositionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ConditionForm.applies`

- **Kind:** `abstract_classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L147-L155`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L147-L155) (9 LOC)

```python
@classmethod
@abstractmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** It is the gate each concrete form overrides to claim a situation; here the winning override
(`WhosePredicateForm`) is what routes `robot.battery > 50` into the *whose* position, so
the class example renders *whose battery is greater than 50* rather than a standalone clause.

**Parameters:**
- `request`: `Placement` — The condition and the subject it may attach to.

**Returns:** `bool` — `True` when this form renders *request*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.SuperlativeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhoseRangeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.AbsenceForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WithAttributeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.RelationalBindingForm.applies`

#### `ConditionForm.render`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L159-L169`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L159-L169) (11 LOC)

```python
@classmethod
@abstractmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** It emits the condition's surface text; here the selected form's override produces *battery is
greater than 50*, the span the *whose* envelope then wraps to give the class example.

**Parameters:**
- `request`: `Placement` — The condition and its subject.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — *request* rendered in this form.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.SuperlativeForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhoseRangeForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.AbsenceForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WithAttributeForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.RelationalBindingForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `StandaloneForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L172-L204`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L172-L204) | **Bases:** `ConditionForm` | **Class references:** 5 prod, 4 test

The unguarded fallback: a condition that does not fold onto the subject noun is said as its
own clause, via the normal recursion. Being the base every specific form refines, it makes the
registry total — it applies to anything, and a more-specific form outranks it when one fits.

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).where(employee.salary > employee.starting_salary)))
'Find an Employee such that its salary is greater than its starting_salary'

#### `StandaloneForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L185-L192`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L185-L192) (8 LOC)

```python
@classmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** A self-referential comparator folds onto no subject noun, so it falls here.

Returning `True` unconditionally, it is the catch-all gate that claims the comparator no
specific form accepts — which is why the class example lands in a *such that …* clause instead
of the *whose* position a one-sided attribute comparison would take.

**Parameters:**
- `request`: `Placement` — The condition and the subject it may attach to.

**Returns:** `bool` — `True` when this form renders *request*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.placement.SuperlativeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhoseRangeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.AbsenceForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WithAttributeForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.RelationalBindingForm.applies`

#### `StandaloneForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L195-L204`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L195-L204) (10 LOC)

```python
@classmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Render the residual condition as its own clause via the normal recursion.

Deferring to the recursion is what supplies the whole *its salary is greater than its
starting_salary* clause; this form contributes only the decision to render it standalone (its
`position` is `SurfacePosition.STANDALONE`), so the caller frames it with *such that*.

**Parameters:**
- `request`: `Placement` — The condition and its subject.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — *request* rendered in this form.

**Implementation Details:**
- Key calls: `context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.render`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.placement.SuperlativeForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhoseRangeForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.AbsenceForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.WithAttributeForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.RelationalBindingForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `SuperlativeForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L207-L244`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L207-L244) | **Bases:** `StandaloneForm` | **Class references:** 0 prod, 2 test

`subject.<chain> == max/min(over all <same-type>.<same chain>)` → the superlative selection
modifier *"with the maximum/minimum <leaf>"*.

>>> t1 = variable(BankTransaction, domain=None)
>>> t2 = variable(BankTransaction, domain=None)
>>> verbalize_expression(
...     the(entity(t1).where(
...         t1.amount_details.amount == an(entity(max(t2.amount_details.amount)))
...     ))
... )
'Find the unique BankTransaction with the maximum amount'

#### `SuperlativeForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L224-L231`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L224-L231) (8 LOC)

```python
@classmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** Fires on `subject.<chain> == max/min(over the same-type population)`.

Recognising the equality-against-an-aggregate shape is the gate that selects this form over
the plain `WhosePredicateForm`, which is why the class example collapses to the
selection modifier *with the maximum amount* instead of *whose amount is equal to …*.

**Parameters:**
- `request`: `Placement`

**Returns:** `bool` — Returns `superlative_aggregation(request.item, request.subject) is not None`.

**Implementation Details:**
- Key calls: `superlative_aggregation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `SuperlativeForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L234-L244`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L234-L244) (11 LOC)

```python
@classmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Render the post-nominal superlative modifier *"with the maximum/minimum <leaf>"*.

It owns the entire *with the maximum amount* span of the class example, reading the aggregator
to choose *minimum* or *maximum* and naming the leaf attribute.

**Parameters:**
- `request`: `Placement`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — Returns `ConditionAssembler(context=context).superlative_modifier(comparator=request.item, subject=request.subject)`.

**Implementation Details:**
- Key calls: `ConditionAssembler(context=context).superlative_modifier`, `ConditionAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `WhoseRangeForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L247-L284`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L247-L284) | **Bases:** `StandaloneForm` | **Class references:** 0 prod, 3 test

A range fold on a single-hop subject attribute → *"<attribute> is between low and high"*.

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     an(entity(employee).where(and_(employee.salary > 100, employee.salary < 200)))
... )
'Find an Employee whose salary is between 100 and 200'

#### `WhoseRangeForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L260-L271`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L260-L271) (12 LOC)

```python
@classmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** Fires when a lower/upper bound pair on a single-hop subject attribute has folded.

Detecting the folded `RangeFold` is the gate that selects this form over two separate
`WhosePredicateForm` comparisons, which is why the bound pair reads as the single
*whose salary is between 100 and 200* rather than *whose salary is greater than 100, and …*.

**Parameters:**
- `request`: `Placement`

**Returns:** `bool` — Returns `isinstance(request.item, RangeFold) and single_hop_attribute(request.item.chain_expression, request.subject) is not None`.

**Implementation Details:**
- Key calls: `isinstance`, `single_hop_attribute`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `WhoseRangeForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L274-L284`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L274-L284) (11 LOC)

```python
@classmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Render the *"<attribute> is between low and high"* whose-modifier.

It owns the *salary is between 100 and 200* span — naming the attribute and emitting the
*between … and …* frame over the two bounds — which the *whose* envelope then wraps.

**Parameters:**
- `request`: `Placement`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — Returns `ConditionAssembler(context=context).range_modifier(range_fold=request.item, subject=request.subject, number=request.number)`.

**Implementation Details:**
- Key calls: `ConditionAssembler(context=context).range_modifier`, `ConditionAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `WhosePredicateForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L287-L331`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L287-L331) | **Bases:** `StandaloneForm` | **Class references:** 1 prod, 5 test

A single-hop, non-boolean subject-attribute comparator whose right side does not reference the
subject → *"<attribute> is greater than 100"* / *"<attribute> is equal to <calc>"*.

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

#### `WhosePredicateForm.applies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L299-L317`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L299-L317) (19 LOC)

```python
@classmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** Fires on a single-hop, non-boolean subject attribute compared to a subject-free value.

Passing this guard is what selects the *whose* form for `robot.battery > 50`, so the
class example reads *whose battery is greater than 50* rather than the standalone *such that …*
clause the fallback would produce; the rejected branches route absence, boolean, and
superlative comparisons to their own forms instead.

**Parameters:**
- `request`: `Placement`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `references`, `superlative_aggregation`, `is_none_literal`, `is_boolean_attribute_chain`, `single_hop_attribute`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.placement.WithAttributeForm.applies`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:400 (WithAttributeForm.applies)`

#### `WhosePredicateForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L320-L331`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L320-L331) (12 LOC)

```python
@classmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Render the bare *"<attribute> <operator> <value>"* the *"whose"* envelope wraps.

It owns the *battery is greater than 50* span of the class example — the attribute noun,
operator, and value with the subject dropped — leaving only the *whose* header for the
envelope to add.

**Parameters:**
- `request`: `Placement`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — Returns `ConditionAssembler(context=context).attribute_modifier(comparator=request.item, subject=request.subject, number=request.number)`.

**Implementation Details:**
- Key calls: `ConditionAssembler(context=context).attribute_modifier`, `ConditionAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.render`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.placement.WithAttributeForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `AbsenceForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L334-L372`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L334-L372) | **Bases:** `StandaloneForm` | **Class references:** 0 prod, 0 test

A non-negated `<chain> == None` comparison → the absence predicate *"<owner> has no
<attribute>"* (an owned attribute) or *"<subject> does not exist"* (a bare variable), said as
its own clause rather than folded onto the subject noun (the subject/object flip cannot sit in a
*"whose …"* coordination).

>>> mission = variable(Mission, [])
>>> verbalize_expression(an(entity(mission).where(mission.priority == None)))
'Find a Mission such that the Mission has no priority'

#### `AbsenceForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L348-L360`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L348-L360) (13 LOC)

```python
@classmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** Fires on a non-negated `<chain> == None` comparison.

Recognising the `== None` shape is the gate that selects this form over
`WhosePredicateForm`, which is why the class example becomes the standalone *such that
the Mission has no priority* rather than being folded into a *whose* group.

**Parameters:**
- `request`: `Placement`

**Returns:** `bool` — Returns `isinstance(item, Comparator) and item.operation is operator.eq and is_none_literal(item.right)`.

**Implementation Details:**
- Key calls: `isinstance`, `is_none_literal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `AbsenceForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L363-L372`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L363-L372) (10 LOC)

```python
@classmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Render the standalone absence predicate *"<owner> has no <attribute>"*.

It owns the *the Mission has no priority* span, flipping owner and attribute into the *has
no* frame; tagged `SurfacePosition.STANDALONE`, it is why the caller frames the result with *such
that* rather than *whose*.

**Parameters:**
- `request`: `Placement`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — Returns `render_absence(request.item, context, number=request.number)`.

**Implementation Details:**
- Key calls: `render_absence`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `WithAttributeForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L380-L412`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L380-L412) | **Bases:** `WhosePredicateForm` | **Class references:** 0 prod, 0 test

A single-hop order comparison on an *introduced* entity → the compact post-nominal *"with
<attribute> <comparison>"* (*"with battery greater than 50"*). Refines `WhosePredicateForm`
so it wins only when the placement is compact and the operator is an order comparison; otherwise
the base *"whose"* form applies (top-level subjects, equality, non-order shapes).

>>> mission, robot = variable(Mission, []), variable(Robot, [])
>>> verbalize_expression(an(entity(mission).where(mission.assigned_to == robot, robot.battery > 50)))
'Find a Mission that is assigned to a Robot with battery greater than 50'

#### `WithAttributeForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L394-L403`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L394-L403) (10 LOC)

```python
@classmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** Fires on a compact placement of a single-hop order comparison — the refinement over
`WhosePredicateForm` that routes it to the compact *"with …"* modifier.

**Parameters:**
- `request`: `Placement`

**Returns:** `bool` — Returns `request.compact and super().applies(request=request) and isinstance(request.item, Comparator) and (request.item.operation in _ORDER_OPERATORS)`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().applies`, `super`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.applies, krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `WithAttributeForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L406-L412`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L406-L412) (7 LOC)

```python
@classmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Render the compact *"with <attribute> <comparison>"* modifier.

**Parameters:**
- `request`: `Placement`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — Returns `ConditionAssembler(context=context).with_attribute_modifier(comparator=request.item, subject=request.subject)`.

**Implementation Details:**
- Key calls: `ConditionAssembler(context=context).with_attribute_modifier`, `ConditionAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.WhosePredicateForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `RelationalBindingForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L415-L456`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L415-L456) | **Bases:** `StandaloneForm` | **Class references:** 0 prod, 0 test

A subject→entity relational binding grouped with the entity's restrictions → the post-nominal
subject-relative clause *"that is <participle> <preposition> <entity>"*, the entity carrying its
restrictions nested onto it (*"that is assigned to a Robot with battery greater than 50"*).

The entity's conjuncts are rendered by recursing through `as_subject_restrictions` in
*compact* mode, so nesting generalises to arbitrary depth.

>>> mission, robot = variable(Mission, []), variable(Robot, [])
>>> verbalize_expression(an(entity(mission).where(mission.assigned_to == robot)))
'Find a Mission that is assigned to a Robot'

#### `RelationalBindingForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L431-L433`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L431-L433) (3 LOC)

```python
@classmethod
def applies(cls, *, request: Placement) -> bool
```

**Explanation:** Fires on a `RelationalBindingFold` — the artifact grouping produces.

**Parameters:**
- `request`: `Placement`

**Returns:** `bool` — Returns `isinstance(request.item, RelationalBindingFold)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `RelationalBindingForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L436-L456`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L436-L456) (21 LOC)

```python
@classmethod
def render(cls, *, request: Placement, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Render *"that is <participle> <preposition> <entity-with-restrictions>"*.

**Parameters:**
- `request`: `Placement`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — Returns `subject_relative_relation(fold.relation_hop._owner_class_, fold.relation_hop._attribute_name_, relational_verb(fold.relation_hop._attribute_name_), entity_noun, request.number)`.

**Implementation Details:**
- Key calls: `subject_relative_relation`, `relational_verb`, `referring_noun_with_restrictions`, `as_subject_restrictions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.placement.StandaloneForm.render`, `krrood.entity_query_language.verbalization.grammar.conditions.placement.ConditionForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:479 (place)`

### Class `RestrictionFragments`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:L487-L507`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py#L487-L507) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 0 test

The placed pieces of a subject's WHERE, for the caller to position — each goes to a different
sentence position, so they are kept apart rather than pre-joined.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `inline_modifiers` | `list[VerbalizationFragment]` | `field(default_factory=list)` | Post-nominal prepositional phrases that attach inline, right after the selection noun — a superlative (*"with the maximum amount"*) or a compact attribute restriction (*"with battery greater than 50"*). |
| `relative_clauses` | `list[VerbalizationFragment]` | `field(default_factory=list)` | Subject-relative clauses on the selection noun — one per relational binding (*"that is assigned to a Robot …"*). Empty when the subject binds no related entity. |
| `whose` | `VerbalizationFragment \| None` | `None` | The *"whose"* group as a coordinated block (header *"whose"*, one bare predicate per item, Oxford-joined) — a sub-list of points in hierarchical rendering, *"whose a, and b"* inline / in paragraph. `None` when nothing folds into a *"whose"*. |
| `residual` | `VerbalizationFragment \| None` | `None` | The residual condition for a separate *"such that …"* / *"where …"* clause; the caller picks the keyword and position. `None` when the WHERE folds entirely into the other pieces. |

*No methods defined directly on this class (pure data/enum/marker class).*
