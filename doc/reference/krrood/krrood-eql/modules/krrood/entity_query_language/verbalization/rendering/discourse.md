[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.discourse`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py) (269 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 5 classes, 0 top-level functions, 12 total functions/methods (9 active, 0 test-only, 3 unreferenced)

## Overview

Builds the query-scope focus model (`DiscourseView`, `DiscourseModel`, `DiscourseScopeRule`, `QueryScope`, `QuantifierScope`) mapping each `Query` and logical quantifier scope node to its focal referent UUID and recording selected aggregation leaf quantities for `CoreferenceProcessor`.

## Contents

- **Classes:** [`DiscourseView`](#class-discourseview) (3 methods), [`DiscourseScopeRule`](#class-discoursescoperule) (2 methods), [`QueryScope`](#class-queryscope) (2 methods), [`QuantifierScope`](#class-quantifierscope) (1 methods), [`DiscourseModel`](#class-discoursemodel) (4 methods)

## Classes

### Class `DiscourseView`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L31-L44`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L31-L44) | **Bases:** `Protocol` | **Decorators:** `@runtime_checkable` | **Class references:** 4 prod, 0 test

The narrow slice of discourse information the coreference pass consumes.

The pass depends on this, not on `QueryPlan` or the planners (ISP/DIP): it only
needs to know whether a fragment's source node opens a discourse scope, and who its
focus referent is.

#### `DiscourseView.is_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L40-L40`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L40-L40) (1 LOC)

```python
def is_scope(self, *, source: FoldNode | None) -> bool
```

**Explanation:** Read-model interface method returning `True` when a `FoldNode` `source` opens a discourse scope (such as a `Query` or logical quantifier) tracked by the coreference pass.

**Parameters:**
- `source`: `FoldNode | None`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:176 (CoreferenceProcessor._walk)`

#### `DiscourseView.focus_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L42-L42`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L42-L42) (1 LOC)

```python
def focus_of(self, *, source: FoldNode | None) -> uuid.UUID | None
```

**Explanation:** Read-model interface method returning the focal referent `uuid.UUID` owned by discourse scope `source`, or `None` when the scope has no single focal entity (e.g., a multi-variable `SetOf`).

**Parameters:**
- `source`: `FoldNode | None`

**Returns:** `uuid.UUID | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:178 (CoreferenceProcessor._walk)`

#### `DiscourseView.is_selected_quantity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L44-L44`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L44-L44) (1 LOC)

```python
def is_selected_quantity(self, *, node_id: uuid.UUID | None) -> bool
```

**Explanation:** Read-model interface method reporting whether `node_id` identifies an aggregation's measured leaf attribute so `CoreferenceProcessor._reduced_selected_quantity` can shorten repeat mentions to a bare definite noun.

**Parameters:**
- `node_id`: `uuid.UUID | None`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:417 (CoreferenceProcessor._reduced_selected_quantity)`

### Class `DiscourseScopeRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L47-L81`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L47-L81) | **Bases:** `SpecificityRule` | **Class references:** 3 prod, 0 test

A construct that opens a discourse scope, and who its focus referent is.

Both a query (its WHERE subject is in focus, so *"its salary"*) and a quantified
conditional (its bound variable is in focus, so *"its battery"* / *"their
batteries"*) introduce a referent that a pronoun inside their body resolves to. Each
is one alternative here, selected by construct, so a new scope-opening construct is
a new subclass — the projection loop never grows a branch (open/closed).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `construct` | `ClassVar[type]` | *(required)* | The EQL node class this scope rule opens a scope for (the `isinstance` gate). |

#### `DiscourseScopeRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L62-L73`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L62-L73) (12 LOC)

```python
@classmethod
def applies(cls, *, node: SymbolicExpression, microplan: Microplan) -> bool
```

**Explanation:** >>> robot = variable(Robot, [])
>>> QuantifierScope.applies(
...     node=exists(robot, robot.battery > 0), microplan=None
... )
True
>>> QuantifierScope.applies(node=robot.battery > 0, microplan=None)
False

**Parameters:**
- `node`: `SymbolicExpression`
- `microplan`: `Microplan`

**Returns:** `bool` — `True` when *node* is an instance of this rule's `construct`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `DiscourseScopeRule.focus`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L77-L81`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L77-L81) (5 LOC)

```python
@classmethod
@abstractmethod
def focus(cls, *, node: SymbolicExpression, microplan: Microplan) -> uuid.UUID | None
```

**Explanation:** resolves to (`None` when the scope has no single subject).

**Parameters:**
- `node`: `SymbolicExpression`
- `microplan`: `Microplan`

**Returns:** `uuid.UUID | None` — The id of *node*'s focus referent — the one a possessive pronoun in its body

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.discourse.QueryScope.focus`, `krrood.entity_query_language.verbalization.rendering.discourse.QuantifierScope.focus`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:223 (DiscourseModel.from_expression)`

### Class `QueryScope`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L84-L128`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L84-L128) | **Bases:** `DiscourseScopeRule` | **Class references:** 0 prod, 0 test

A query opens a scope focused on its WHERE subject (an aggregation's source for a value
sub-query, else the common chain root) — so a chain rooted there reads *"its …"*.

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).where(employee.salary > employee.starting_salary)))
'Find an Employee such that its salary is greater than its starting_salary'

#### `QueryScope.focus`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L96-L110`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L96-L110) (15 LOC)

```python
@classmethod
def focus(cls, *, node: SymbolicExpression, microplan: Microplan) -> uuid.UUID | None
```

**Explanation:** >>> robot = variable(Robot, [])
>>> from krrood.entity_query_language.verbalization.context import MicroplanningServices
>>> query = entity(robot).where(robot.battery > 50)
>>> services = MicroplanningServices.from_expression(expression=query)
>>> QueryScope.focus(node=query, microplan=services.microplan) == robot._id_
True

**Parameters:**
- `node`: `SymbolicExpression`
- `microplan`: `Microplan`

**Returns:** `uuid.UUID | None` — The query's focus referent, read from its plan.

**Implementation Details:**
- Key calls: `cls._focus_from_plan`, `microplan.plan_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.discourse.DiscourseScopeRule.focus`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:223 (DiscourseModel.from_expression)`

#### `QueryScope._focus_from_plan`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L113-L128`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L113-L128) (16 LOC)

```python
@staticmethod
def _focus_from_plan(*, plan: QueryPlan) -> uuid.UUID | None
```

**Explanation:** aggregation value-subquery, else the WHERE subject, else the single common chain root (so a
subject-less query like a `set_of` still pronominalises *"its …"*), else `None`.

>>> robot = variable(Robot, [])
>>> scope = entity(robot).where(robot.battery > 50)
>>> QueryScope._focus_from_plan(plan=QueryPlanner(node=scope).plan()) == robot._id_
True

**Parameters:**
- `plan`: `QueryPlan`

**Returns:** `uuid.UUID | None` — The focus referent id for a query plan — the aggregation source for an

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:108 (QueryScope.focus)`

### Class `QuantifierScope`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L131-L155`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L131-L155) | **Bases:** `DiscourseScopeRule` | **Class references:** 0 prod, 0 test

A quantified conditional (`ForAll` / `Exists`) opens a scope focused on its bound
variable — so the condition over that variable reads *"its battery"* (existential) or
*"their batteries"* (universal, the population read as plural), not a repeated *"the battery of
the Robot"*.

>>> robot = variable(Robot, [])
>>> verbalize_expression(exists(robot, robot.battery > 50))
'there exists a Robot such that its battery is greater than 50'

#### `QuantifierScope.focus`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L145-L155`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L145-L155) (11 LOC)

```python
@classmethod
def focus(cls, *, node: SymbolicExpression, microplan: Microplan) -> uuid.UUID | None
```

**Explanation:** pronominalise.

>>> robot = variable(Robot, [])
>>> QuantifierScope.focus(node=exists(robot, robot.battery > 0), microplan=None) == robot._id_
True

**Parameters:**
- `node`: `SymbolicExpression`
- `microplan`: `Microplan`

**Returns:** `uuid.UUID | None` — The bound variable's referent id — the condition's chains rooted there

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.discourse.DiscourseScopeRule.focus`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:223 (DiscourseModel.from_expression)`

### Class `DiscourseModel`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L159-L263`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L159-L263) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 2 test

The focus referent of every discourse scope, projected once via the
`DiscourseScopeRule` family.

A scope's focus — the referent a possessive pronoun resolves to (*"its"*/*"their"*)
— is a *what to say* fact each scope-opening construct fixes: the aggregation source
population or WHERE subject for a query (and nothing for a set-of), the bound
variable for a quantifier. Every such decision lives here, derived from the read
model, so neither the rules nor the coreference pass re-derive it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_focus_by_scope` | `dict[uuid.UUID, uuid.UUID \| None]` | *(required)* | The focus referent id of each scope, keyed by the scope node's id (`None` when the scope has no single subject, e.g. a set-of). |
| `_selected_quantities` | `frozenset[uuid.UUID]` | `frozenset()` | Node ids of the quantities a query *selects* — an aggregation's measured attribute (the `battery` behind `average(m.assigned_to.battery)`).  A later mention of one (a WHERE on that same attribute) reduces to a bare *"the battery"*. |

#### `DiscourseModel.from_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L187-L231`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L187-L231) (45 LOC)

```python
@classmethod
def from_expression(cls, *, expression: SymbolicExpression, microplan: Microplan) -> DiscourseModel
```

**Explanation:** Builds an immutable `DiscourseModel` by scanning every node in `expression._all_expressions_`. For each node, dispatches `DiscourseScopeRule.most_applicable(node=node, microplan=microplan)` to record its focal referent UUID in `_focus_by_scope`, and for `Entity` nodes extracts any `aggregation_leaf_attribute(node)` into `_selected_quantities`.

**Contract (Docstring):** >>> from krrood.entity_query_language.verbalization.context import MicroplanningServices
>>> robot = variable(Robot, [])
>>> query = a(entity(robot).where(robot.battery > 50))
>>> services = MicroplanningServices.from_expression(expression=query)
>>> model = DiscourseModel.from_expression(expression=query, microplan=services.microplan)
>>> scope = next(node for node in query._all_expressions_ if isinstance(node, Entity))
>>> model.is_scope(source=scope)
True
>>> model.focus_of(source=scope) == robot._id_
True

A quantifier opens a scope too, focused on its bound variable:

>>> robot = variable(Robot, [])
>>> existential = exists(robot, robot.battery > 50)
>>> services = MicroplanningServices.from_expression(expression=existential)
>>> model = DiscourseModel.from_expression(expression=existential, microplan=services.microplan)
>>> model.focus_of(source=existential) == robot._id_
True

**Parameters:**
- `expression`: `SymbolicExpression` — The root EQL expression.
- `microplan`: `Microplan` — The shared plan read model (query plans are taken from it).

**Returns:** `DiscourseModel` — A discourse model mapping each query scope to its focus referent (`None` for a scope with no single subject, e.g. a set-of).

**Implementation Details:**
- Key calls: `cls`, `frozenset`, `DiscourseScopeRule.most_applicable`, `scope_rule.focus`, `isinstance`, `aggregation_leaf_attribute`, `selected_quantities.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:89 (EQLVerbalizer.build)`

#### `DiscourseModel.is_scope`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L233-L244`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L233-L244) (12 LOC)

```python
def is_scope(self, *, source: FoldNode | None) -> bool
```

**Explanation:** Only a real expression carries an `_id_`; a synthetic coordination artifact (or `None`)
is never a scope.

>>> EMPTY_DISCOURSE.is_scope(source=None)
False

**Parameters:**
- `source`: `FoldNode | None`

**Returns:** `bool` — `True` when *source* is a query node that opens a discourse scope.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DiscourseModel.focus_of`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L246-L254`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L246-L254) (9 LOC)

```python
def focus_of(self, *, source: FoldNode | None) -> uuid.UUID | None
```

**Explanation:** >>> EMPTY_DISCOURSE.focus_of(source=None) is None
True

**Parameters:**
- `source`: `FoldNode | None`

**Returns:** `uuid.UUID | None` — The focus referent of *source*'s scope, or `None`.

**Implementation Details:**
- Key calls: `self._focus_by_scope.get`, `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DiscourseModel.is_selected_quantity`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:L256-L263`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py#L256-L263) (8 LOC)

```python
def is_selected_quantity(self, *, node_id: uuid.UUID | None) -> bool
```

**Explanation:** measured attribute), so its repeat mention reduces to a bare *"the <attribute>"*.

>>> EMPTY_DISCOURSE.is_selected_quantity(node_id=None)
False

**Parameters:**
- `node_id`: `uuid.UUID | None`

**Returns:** `bool` — `True` when *node_id* is a quantity the query selects (e.g. an aggregation's

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
