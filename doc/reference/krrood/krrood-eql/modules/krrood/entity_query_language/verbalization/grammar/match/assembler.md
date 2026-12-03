[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.match.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py) (355 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements `MatchAssembler`, realizing a `MatchPlan` into a `BlockFragment` anchored to the resolved query (`'Generate/Find a <Type> [and predict its ... value(s)] given that ... [where ...]'`). Groups multi-attribute concrete assignments into `'... are ... respectively'` points, isolates absence and predicted blocks, and delegates free `WHERE` conditions to `ConditionAssembler`.

## Contents

- **Classes:** [`MatchAssembler`](#class-matchassembler) (13 methods)

## Classes

### Class `MatchAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L46-L355`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L46-L355) | **Bases:** `Assembler[Match, MatchPlan]` | **Class references:** 4 prod, 0 test

Realise a match into *"Find/Generate <selection> [, and predict its … values]"* with
a *"given that"* block (the construction pattern, attributes aggregated per object)
and a *"where"* block (the free conditions), each condition its own point.

The selection and every condition/value are recursed through `context.child`, so the existing
chain / comparator / coreference machinery renders them; this assembler only decides the
match-specific structure.

Reference: :cite:t:`gatt2009simplenlg` — surface realisation.

>>> verbalize_expression(a(Robot)(name="R2", battery=80))
"Generate a Robot given that the name and battery of the Robot are 'R2' and 80 respectively"

#### `MatchAssembler.realize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L64-L100`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L64-L100) (37 LOC)

```python
def realize(self, *, node: Match, plan: MatchPlan) -> VerbalizationFragment
```

**Explanation:** Assembles a complete `Match` expression from its `MatchPlan` into a `BlockFragment` anchored to `node._get_expression_()` so coreference recognizes the selection as the discourse subject. Builds the header using `performative_override` or `Directive.GENERATE` plus `plan.selection` and optional `_inline_predict`, then appends separate `_predict_block`, `_given_that_block`, and `_where_block` items when present.

**Contract (Docstring):** >>> verbalize_expression(a(Mission)(assigned_to=a(Robot)(name="R2")))
"Generate a Mission given that the name of the Robot to which it is assigned is 'R2'"

**Parameters:**
- `node`: `Match` — The match being verbalised.
- `plan`: `MatchPlan` — The match plan.

**Returns:** `VerbalizationFragment` — The match's block, sourced at the resolved query so the coreference pass scopes the selection as the discourse subject (*"its …"*).

**Implementation Details:**
- Key calls: `BlockFragment`, `PhraseFragment`, `node._get_expression_`, `items.append`, `self._where_block`, `self._given_that_block`, `self._predict_block`, `header_parts.append`, `(self.context.services.performative_override or Directive.GENERATE).as_fragment`, `self.context.child` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`

#### `MatchAssembler._inline_predict`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L104-L128`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L104-L128) (25 LOC)

```python
def _inline_predict(self, *, predict_groups: list[AttributeGroup], plan: MatchPlan) -> VerbalizationFragment | None
```

**Explanation:** Formats a compact inline `'and predict its <attrs> value(s)'` clause attached to the `Match` header when there is exactly one `predict_groups` entry and its `object._id_` matches `plan.selection._id_`. Pluralizes `'value'`/`'values'` by attribute count, or returns `None` when predictions target nested objects (falling back to `_predict_block`).

**Contract (Docstring):** predicted attributes are the selection's own (the simple case), else `None` (a *"predict"*
block is used instead — see `_predict_block`).

>>> verbalize_expression(a(Robot)(name="R2", battery=...))
"Generate a Robot and predict its battery value given that its name is 'R2'"

**Parameters:**
- `predict_groups`: `list[AttributeGroup]`
- `plan`: `MatchPlan`

**Returns:** `VerbalizationFragment | None` — The header-folded *"and predict its <attrs> value(s)"* clause when the only

**Implementation Details:**
- Key calls: `PhraseFragment`, `Conjunctions.AND.as_fragment`, `Keywords.PREDICT.as_fragment`, `self._owned_attributes`, `WordFragment`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:75 (MatchAssembler.realize)`

#### `MatchAssembler._predict_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L130-L147`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L130-L147) (18 LOC)

```python
def _predict_block(self, *, predict_groups: list[AttributeGroup], plan: MatchPlan) -> VerbalizationFragment
```

**Explanation:** (*"x, y, and z of its position"*, or *"its <attrs>"* for the selection's own).

>>> verbalize_expression(a(Mission)(assigned_to=a(Robot)(battery=...)))
'Generate a Mission and predict the battery of the Robot to which it is assigned'

**Parameters:**
- `predict_groups`: `list[AttributeGroup]`
- `plan`: `MatchPlan`

**Returns:** `VerbalizationFragment` — The *"and predict"* block — one point per object whose attributes are generated

**Implementation Details:**
- Key calls: `BlockFragment`, `PhraseFragment`, `Conjunctions.AND.as_fragment`, `Keywords.PREDICT.as_fragment`, `self._predict_point`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:88 (MatchAssembler.realize)`

#### `MatchAssembler._predict_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L149-L163`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L149-L163) (15 LOC)

```python
def _predict_point(self, *, group: AttributeGroup, plan: MatchPlan) -> VerbalizationFragment
```

**Explanation:** `OwnedAttributes`, which coreference renders as *"its <attrs>"* for the selection's own
attributes or *"<attrs> of <object>"* (*"the x, y, and z of its position"*) for a sub-object;
`_predict_block` wraps these under the shared *"and predict"* header.

>>> verbalize_expression(a(Mission)(assigned_to=a(Robot)(battery=...)))
'Generate a Mission and predict the battery of the Robot to which it is assigned'

**Parameters:**
- `group`: `AttributeGroup`
- `plan`: `MatchPlan`

**Returns:** `VerbalizationFragment` — a single predict point — the object's predicted attributes as an

**Implementation Details:**
- Key calls: `self._owned_attributes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:140 (MatchAssembler._predict_block)`

#### `MatchAssembler._given_that_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L167-L191`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L167-L191) (25 LOC)

```python
def _given_that_block(self, *, plan: MatchPlan) -> VerbalizationFragment | None
```

**Explanation:** Constructs the `'given that'` `BlockFragment` of a `Match` verbalization by collecting concrete attribute points (`_concrete_points`) for every `AttributeGroup` with `group.concrete` and appending standalone statements for `plan.other_conditions` via `ConditionAssembler.as_statements`. Returns `None` when no concrete assignments or conditions exist.

**Contract (Docstring):** and per non-grouping condition — or `None` when there is nothing to give.

Its contribution is the whole *"given that …"* block in the shown sentence: it places the
*"given that"* header over the per-group concrete points (here the single *"name and battery
of the Robot are 'R2' and 80 respectively"* point) and any free-condition statements.

>>> verbalize_expression(a(Robot)(name="R2", battery=80))
"Generate a Robot given that the name and battery of the Robot are 'R2' and 80 respectively"

**Parameters:**
- `plan`: `MatchPlan`

**Returns:** `VerbalizationFragment | None` — The *"given that"* block — one point per attribute group (concrete assignments)

**Implementation Details:**
- Key calls: `BlockFragment`, `Keywords.GIVEN_THAT.as_fragment`, `Conjunctions.AND.as_fragment`, `ConditionAssembler(context=self.context).as_statements`, `ConditionAssembler`, `self._concrete_points`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:89 (MatchAssembler.realize)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py:93 (DistributionRule.build)`

#### `MatchAssembler._concrete_points`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L193-L216`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L193-L216) (24 LOC)

```python
def _concrete_points(self, *, group: AttributeGroup) -> list[VerbalizationFragment]
```

**Explanation:** coordinate under one *"x, y, and z of the <object> are 1, 2, and 3 respectively"* point — but
only up to `_MAX_RESPECTIVELY` of them, since the reader must zip attributes to values
in order. A value that renders as a phrase (*"one of …"*, *"a specific …"*, a sub-query), or
any assignment once the cap is exceeded, gets its own *"x of the <object> is …"* point; and
`None` assignments their own *"the <object> has no <attrs>"* point (an absence flips
subject/object and cannot fold into the coordination).

>>> verbalize_expression(a(Robot)(name="R2", battery=None))
"Generate a Robot given that its name is 'R2', and the Robot has no battery"

**Parameters:**
- `group`: `AttributeGroup`

**Returns:** `list[VerbalizationFragment]` — The given-that points for a group's concrete assignments. Atomic scalar values

**Implementation Details:**
- Key calls: `points.append`, `self._absence_point`, `ConditionAssembler(context=self.context).as_statements`, `ConditionAssembler`, `self._group_point`, `self._split_groupable`, `is_none_literal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:181 (MatchAssembler._given_that_block)`

#### `MatchAssembler._split_groupable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L219-L231`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L219-L231) (13 LOC)

```python
@staticmethod
def _split_groupable(*, present: list) -> tuple
```

**Explanation:** *"respectively"* point, and the assignments to say each on their own. Grouping applies only
when 2..`_MAX_RESPECTIVELY` atomic values are present; otherwise every assignment stands
alone (a lone value needs no *"respectively"*, and too many would be unreadable to zip).

>>> verbalize_expression(a(Robot)(name="R2", battery=80, operational=True))
"Generate a Robot given that the name, battery, and operational of the Robot are 'R2', 80, and True respectively"

**Parameters:**
- `present`: `list`

**Returns:** `tuple` — `(grouped, singles)` — the atomic-scalar assignments to coordinate under one

**Implementation Details:**
- Key calls: `len`, `is_atomic_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:207 (MatchAssembler._concrete_points)`

#### `MatchAssembler._absence_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L233-L247`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L233-L247) (15 LOC)

```python
def _absence_point(self, *, group: AttributeGroup, absent: list) -> VerbalizationFragment
```

**Explanation:** >>> verbalize_expression(a(Mission)(priority=None))
'Generate a Mission given that the Mission has no priority'

**Parameters:**
- `group`: `AttributeGroup`
- `absent`: `list`

**Returns:** `VerbalizationFragment` — *"the <object> has no <attrs>"* for attributes assigned `None`.

**Implementation Details:**
- Key calls: `PhraseFragment`, `self.context.child`, `Absence.HAS_NO.as_fragment`, `self._attribute_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:215 (MatchAssembler._concrete_points)`

#### `MatchAssembler._group_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L249-L276`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L249-L276) (28 LOC)

```python
def _group_point(self, *, group: AttributeGroup, concrete: list) -> VerbalizationFragment
```

**Explanation:** Coordinates multiple concrete single-hop attribute assignments belonging to the same `group.object` into a single `'the <attr1> and <attr2> of <owner> are <val1> and <val2> respectively'` `PhraseFragment`. Uses `_genitive_attribute_phrase`, plural `Copulas.ARE`, `oxford_comma` over rendered values, and `Keywords.RESPECTIVELY`.

**Contract (Docstring):** atomic-valued attributes coordinated under one point.

Its contribution is the single coordinated given-that point and its plural copula agreement —
the *"the name and battery of the Robot are 'R2' and 80 respectively"* span. Ungrouped singles do
not pass through here: they are said via the shared comparator-predicate path (see
`_concrete_points`), so a lone assignment reads *"its name is 'R2'"*.

>>> verbalize_expression(a(Robot)(name="R2", battery=80))
"Generate a Robot given that the name and battery of the Robot are 'R2' and 80 respectively"

**Parameters:**
- `group`: `AttributeGroup`
- `concrete`: `list`

**Returns:** `VerbalizationFragment` — *"x, y, and z of the <object> are 1, 2, and 3 respectively"* for the several

**Implementation Details:**
- Key calls: `PhraseFragment`, `self._genitive_attribute_phrase`, `Copulas.ARE.as_fragment`, `Keywords.RESPECTIVELY.as_fragment`, `oxford_comma`, `self.context.child`, `Conjunctions.AND.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:210 (MatchAssembler._concrete_points)`

#### `MatchAssembler._genitive_attribute_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L278-L294`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L278-L294) (17 LOC)

```python
def _genitive_attribute_phrase(self, *, attributes: list[Attribute], owner: SymbolicExpression) -> VerbalizationFragment
```

**Explanation:** point's attributes take (*"the name and battery of the Robot"*).

>>> verbalize_expression(a(Robot)(name="R2", battery=80))
"Generate a Robot given that the name and battery of the Robot are 'R2' and 80 respectively"

**Parameters:**
- `attributes`: `list[Attribute]`
- `owner`: `SymbolicExpression`

**Returns:** `VerbalizationFragment` — the definite genitive *"the <attrs> of <owner>"* the grouped *"respectively"*

**Implementation Details:**
- Key calls: `PhraseFragment`, `Articles.THE.as_fragment`, `self._attribute_list`, `Prepositions.OF.as_fragment`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:269 (MatchAssembler._group_point)`

#### `MatchAssembler._owned_attributes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L296-L307`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L296-L307) (12 LOC)

```python
def _owned_attributes(self, *, attributes: list[Attribute], owner: SymbolicExpression) -> VerbalizationFragment
```

**Explanation:** it as the possessive *"its <attrs>"* when *owner* is the discourse subject, else the genitive
*"the <attrs> of <owner>"*. The pronoun choice is the coreference pass's, not this assembler's.

**Parameters:**
- `attributes`: `list[Attribute]`
- `owner`: `SymbolicExpression`

**Returns:** `VerbalizationFragment` — an `OwnedAttributes` naming *attributes* on *owner* — coreference renders

**Implementation Details:**
- Key calls: `OwnedAttributes`, `self._attribute_list`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:125 (MatchAssembler._inline_predict)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:160 (MatchAssembler._predict_point)`

#### `MatchAssembler._where_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L311-L335`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L311-L335) (25 LOC)

```python
def _where_block(self, *, plan: MatchPlan) -> VerbalizationFragment | None
```

**Explanation:** Builds the `'where'` `BlockFragment` for free `.where(...)` conditions attached to a `Match` pattern. Returns `None` when `plan.where_conditions` is empty; otherwise delegates statement assembly and conjunct folding to `ConditionAssembler.as_statements` and joins items with `'and'`.

**Contract (Docstring):** The points are whatever the condition verbalizer makes of the `where` conditions — the
assembler only knows it has a list of conditions to say, and hands them over; folding a
bound pair into a *between* is the verbalizer's concern, not this one's.

>>> from krrood.entity_query_language.backends import EntityQueryLanguageBackend
>>> robot_match = a(Robot)(name="R2")
>>> verbalize_expression(
...     robot_match.where(robot_match.battery > 50),
...     backend=EntityQueryLanguageBackend(),
... )
"Find a Robot given that its name is 'R2', where its battery is greater than 50"

**Parameters:**
- `plan`: `MatchPlan`

**Returns:** `VerbalizationFragment | None` — The *"where"* block — one point per free condition — or `None` when absent.

**Implementation Details:**
- Key calls: `BlockFragment`, `Keywords.WHERE.as_fragment`, `Conjunctions.AND.as_fragment`, `ConditionAssembler(context=self.context).as_statements`, `ConditionAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:92 (MatchAssembler.realize)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py:96 (DistributionRule.build)`

#### `MatchAssembler._attribute_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:L339-L355`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py#L339-L355) (17 LOC)

```python
def _attribute_list(self, *, attributes: list[Attribute]) -> VerbalizationFragment
```

**Explanation:** Its contribution is only the attribute-name list — the *"name and battery"* span in the shown
sentence; the *"of the Robot"*, the copula, the values, and *"respectively"* are added around
it by `_group_point`.

>>> verbalize_expression(a(Robot)(name="R2", battery=80))
"Generate a Robot given that the name and battery of the Robot are 'R2' and 80 respectively"

**Parameters:**
- `attributes`: `list[Attribute]`

**Returns:** `VerbalizationFragment` — The attribute names as a single fragment — *"x, y, and z"* or *"x"*.

**Implementation Details:**
- Key calls: `oxford_comma`, `Conjunctions.AND.as_fragment`, `RoleFragment.for_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:245 (MatchAssembler._absence_point)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:290 (MatchAssembler._genitive_attribute_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/match/assembler.py:304 (MatchAssembler._owned_attributes)`
