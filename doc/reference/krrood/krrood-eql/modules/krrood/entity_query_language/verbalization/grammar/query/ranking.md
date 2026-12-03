[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.query.ranking`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py) (300 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 6 classes, 4 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements ranking phrase selection (`RankingRequest`, `RankingSurface`, `ranking_surface`) through specificity-ranked `RankingForm` rules (`LeadingRankForm`, `AttributeSuperlativeForm`, `AttributeRankedByForm`). Translates `ordered_by` + `limit(n)` into natural English pre-head/post-nominal modifiers (`'top three ... by salary'`, `'highest-salary ...'`, `'bottom two ...'`).

## Contents

- **Top-Level Functions:** [`_quality`](#_quality), [`_cardinal`](#_cardinal), [`_key_attribute`](#_key_attribute), [`ranking_surface`](#ranking_surface)
- **Classes:** [`RankingRequest`](#class-rankingrequest) (0 methods), [`RankingSurface`](#class-rankingsurface) (0 methods), [`RankingForm`](#class-rankingform) (2 methods), [`LeadingRankForm`](#class-leadingrankform) (2 methods), [`AttributeSuperlativeForm`](#class-attributesuperlativeform) (2 methods), [`AttributeRankedByForm`](#class-attributerankedbyform) (2 methods)

## Top-Level Functions

### `_quality`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L70-L83`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L70-L83) (14 LOC)

```python
def _quality(direction: SortDirection, n: int) -> RankingWords
```

**Explanation:** (descending, n=1/n>1), *lowest*/*bottom* (ascending, n=1/n>1).

>>> _quality(SortDirection.DESCENDING, 1).name
'HIGHEST'
>>> _quality(SortDirection.DESCENDING, 3).name
'TOP'

**Parameters:**
- `direction`: `SortDirection`
- `n`: `int`

**Returns:** `RankingWords` — The leading quality word for a (direction, n): *first* (no order), *highest*/*top*

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:183 (LeadingRankForm.render)`

### `_cardinal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L86-L92`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L86-L92) (7 LOC)

```python
def _cardinal(n: int) -> VerbalizationFragment
```

**Explanation:** >>> _cardinal(3).text
'three'

**Parameters:**
- `n`: `int`

**Returns:** `VerbalizationFragment` — The cardinal-word fragment for *n* (`3` → *"three"*).

**Implementation Details:**
- Key calls: `WordFragment`, `morphology.cardinal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:184 (LeadingRankForm.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:273 (AttributeRankedByForm.render)`

### `_key_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L95-L106`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L95-L106) (12 LOC)

```python
def _key_attribute(order_key: SymbolicExpression) -> VerbalizationFragment
```

**Explanation:** verbose *"the salary of the Employee"*).

>>> _key_attribute(variable(Employee, []).salary).text
'salary'

**Parameters:**
- `order_key`: `SymbolicExpression`

**Returns:** `VerbalizationFragment` — The order key's terminal attribute as a bare attribute word (*"salary"*, not the

**Implementation Details:**
- Key calls: `RoleFragment.for_attribute`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:230 (AttributeSuperlativeForm.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:276 (AttributeRankedByForm.render)`

### `ranking_surface`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L283-L300`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L283-L300) (18 LOC)

```python
def ranking_surface(request: RankingRequest) -> RankingSurface
```

**Explanation:** Render a query's ranking into the selection's pieces — the single entry the query assembler
uses. The form is chosen by the registry (most-specific applicable; the leading fallback
guarantees a match), so the caller never inspects the ranking's shape.

The chosen form drives the selection's surface — *"the top three Employees by salary"* for a
descending attribute ranking of several:

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     the(entity(employee)).ordered_by(variable=employee.salary, descending=True).limit(n=3))
'Find the top three Employees by salary'

**Parameters:**
- `request`: `RankingRequest` — The ranking and selection-type label.

**Returns:** `RankingSurface` — The ranking pieces for the selection noun phrase.

**Implementation Details:**
- Key calls: `RankingForm.most_applicable(request=request).render`, `RankingForm.most_applicable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:370 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:659 (QueryAssembler._set_of_header)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:701 (QueryAssembler._subject_number)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:777 (QueryAssembler._build_ranking_selection)`

## Classes

### Class `RankingRequest`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L33-L42`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L33-L42) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 14 prod, 2 test

A query's ranking together with the selection type label — the input a ranking form
reads.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan` | `RankingPlan` | *(required)* | The `limit` (+ ordering) decomposition. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RankingSurface`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L46-L67`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L46-L67) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 8 prod, 0 test

The placed pieces of a ranking phrase, for the selection noun phrase to carry.

The selection noun is built around these: `"the"` + *pre_head* + head (in *number*) +
*modifiers* — e.g. `"the"` + `"top three"` + `"Employees"` + `"by salary"`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pre_head` | `VerbalizationFragment \| None` | *(required)* | The qualifier between the determiner and the head (*"first two"* / *"top three"* / *"highest"*), or `None` (the attribute-superlative form carries it as a modifier instead). |
| `number` | `GrammaticalNumber` | *(required)* | The head's grammatical number — `SINGULAR` for *n = 1*, `PLURAL` for *n > 1*. |
| `modifiers` | `list[VerbalizationFragment]` | *(required)* | Post-nominal modifiers — *"with the highest salary"* / *"by salary"* — or empty. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RankingForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L109-L152`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L109-L152) | **Bases:** `SpecificityRule` | **Class references:** 2 prod, 2 test

One surface template for a query's `limit` ranking phrase — recognise the (direction, count,
key-relation) situation and produce the `RankingSurface` the selection noun carries.

The registry is *total*: `LeadingRankForm` is the unguarded base every specific form
refines, so `SpecificityRule.most_applicable` always returns a form. Adding a template is
a new subclass; nothing else changes (open/closed). Mirrors `grammar/conditions/placement.py`.

>>> employee = variable(Employee, [])
>>> verbalize_expression(entity(employee).ordered_by(variable=employee.salary, descending=True).limit(n=3))
'Find the top three Employees by salary'

The family's alternatives are its three templates, and a descending ranking by an
attribute selects the attribute form:

>>> sorted(rule.__name__ for rule in RankingForm.alternatives())
['AttributeRankedByForm', 'AttributeSuperlativeForm', 'LeadingRankForm']
>>> from krrood.entity_query_language.verbalization.grammar.query.planner import (
...     RankingPlan, SortDirection, RankingKeyRelation)
>>> plan = RankingPlan(limit_number=3, direction=SortDirection.DESCENDING,
...     relation=RankingKeyRelation.ATTRIBUTE, order_key=None)
>>> RankingForm.most_applicable(request=RankingRequest(plan=plan)).__name__
'AttributeRankedByForm'

#### `RankingForm.applies`

- **Kind:** `abstract_classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L137-L143`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L137-L143) (7 LOC)

```python
@classmethod
@abstractmethod
def applies(cls, *, request: RankingRequest) -> bool
```

**Explanation:** This is the per-form guard that decides whether the ranking takes this form's surface; the
winning form for the class example is what makes it read *"the top three Employees by
salary"*.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `bool` — `True` when this form renders *request*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.query.ranking.LeadingRankForm.applies`, `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeSuperlativeForm.applies`, `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeRankedByForm.applies`

#### `RankingForm.render`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L147-L152`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L147-L152) (6 LOC)

```python
@classmethod
@abstractmethod
def render(cls, *, request: RankingRequest) -> RankingSurface
```

**Explanation:** It produces the ranking pieces the selection noun carries — here the *"top three"* qualifier
and the *"by salary"* modifier that surround the head of the class example.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `RankingSurface` — *request* rendered into the selection's ranking pieces.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.query.ranking.LeadingRankForm.render`, `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeSuperlativeForm.render`, `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeRankedByForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:300 (ranking_surface)`

### Class `LeadingRankForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L155-L189`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L155-L189) | **Bases:** `RankingForm` | **Class references:** 2 prod, 0 test

The default: the quality (+ count) leads the noun, with no key named — *"the first two
Robots"*, *"the highest Robot"*, *"the top three Robots"*. Covers no-ordering, ordering by the
selection itself, and the unrelated-key fallback (key suppressed).

>>> robot = variable(Robot, [])
>>> verbalize_expression(entity(robot).limit(n=2))
'Find the first two Robots'

#### `LeadingRankForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L166-L173`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L166-L173) (8 LOC)

```python
@classmethod
def applies(cls, *, request: RankingRequest) -> bool
```

**Explanation:** Being the always-matching base, this is the decision that routes any ranking with no more
specific form to the leading-quality surface — ordering by the selection itself names no key,
so a descending `limit(3)` on the selection reads the bare *"the top three Robots"*.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `bool` — Always `True` — the unguarded base every specific form refines.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.ranking.RankingForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeSuperlativeForm.applies`, `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeRankedByForm.applies`

#### `LeadingRankForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L176-L189`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L176-L189) (14 LOC)

```python
@classmethod
def render(cls, *, request: RankingRequest) -> RankingSurface
```

**Explanation:** It emits the leading qualifier *"first two"* placed before the head, with no trailing key
modifier — so the class example's ranking reads *"the first two Robots"*.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `RankingSurface` — The quality (+ count) leading the noun, with no key named.

**Implementation Details:**
- Key calls: `RankingSurface`, `GrammaticalNumber.of`, `PhraseFragment`, `_cardinal`, `_quality(request.plan.direction, n).as_fragment`, `_quality`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.ranking.RankingForm.render`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeSuperlativeForm.render`, `krrood.entity_query_language.verbalization.grammar.query.ranking.AttributeRankedByForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:300 (ranking_surface)`

### Class `AttributeSuperlativeForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L192-L235`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L192-L235) | **Bases:** `LeadingRankForm` | **Class references:** 0 prod, 0 test

Ordering by an attribute of the selection, *n = 1* → the superlative attaches to the key:
*"the Employee with the highest salary"* / *"… with the lowest salary"*.

>>> employee = variable(Employee, [])
>>> verbalize_expression(entity(employee).ordered_by(variable=employee.salary, descending=True).limit(n=1))
'Find the Employee with the highest salary'

#### `AttributeSuperlativeForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L202-L210`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L202-L210) (9 LOC)

```python
@classmethod
def applies(cls, *, request: RankingRequest) -> bool
```

**Explanation:** This is the decision that routes a single result ordered by an attribute to the superlative
surface — so the class example's output is *"the Employee with the highest salary"* rather
than a leading-quality *"the highest Employee"*.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `bool` — `True` for an attribute key with *n = 1*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.ranking.LeadingRankForm.applies`, `krrood.entity_query_language.verbalization.grammar.query.ranking.RankingForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `AttributeSuperlativeForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L213-L235`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L213-L235) (23 LOC)

```python
@classmethod
def render(cls, *, request: RankingRequest) -> RankingSurface
```

**Explanation:** It emits no leading qualifier; instead it attaches a post-nominal modifier such as *"with the
lowest salary"* (ascending) or the class example's *"with the highest salary"* (descending) to
the head, which is why the result trails the key rather than fronting a quality word.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `RankingSurface` — The superlative attached to the key — *"with the highest/lowest <attribute>"*.

**Implementation Details:**
- Key calls: `RankingSurface`, `PhraseFragment`, `Prepositions.WITH.as_fragment`, `Articles.THE.as_fragment`, `superlative.as_fragment`, `_key_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.ranking.LeadingRankForm.render`, `krrood.entity_query_language.verbalization.grammar.query.ranking.RankingForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:300 (ranking_surface)`

### Class `AttributeRankedByForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L238-L280`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L238-L280) | **Bases:** `LeadingRankForm` | **Class references:** 0 prod, 0 test

Ordering by an attribute of the selection, *n > 1* → *"the top three Employees by salary"* /
*"the bottom three Employees by salary"*.

>>> employee = variable(Employee, [])
>>> verbalize_expression(entity(employee).ordered_by(variable=employee.salary, descending=True).limit(n=3))
'Find the top three Employees by salary'

#### `AttributeRankedByForm.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L248-L256`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L248-L256) (9 LOC)

```python
@classmethod
def applies(cls, *, request: RankingRequest) -> bool
```

**Explanation:** This is the decision that routes several results ordered by an attribute to the *"by
<attribute>"* surface — so the class example's ranking reads *"the top three Employees by
salary"* rather than dropping the key as the leading base form would.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `bool` — `True` for an attribute key with *n > 1*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.ranking.LeadingRankForm.applies`, `krrood.entity_query_language.verbalization.grammar.query.ranking.RankingForm.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `AttributeRankedByForm.render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:L259-L280`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py#L259-L280) (22 LOC)

```python
@classmethod
def render(cls, *, request: RankingRequest) -> RankingSurface
```

**Explanation:** It emits both a leading qualifier — *"bottom three"* (ascending) or the class example's
*"top three"* (descending) — and the post-nominal *"by salary"* modifier, so the head is
framed on both sides.

**Parameters:**
- `request`: `RankingRequest`

**Returns:** `RankingSurface` — The count leading the noun with the key named — *"top/bottom <n> … by <attribute>"*.

**Implementation Details:**
- Key calls: `RankingSurface`, `PhraseFragment`, `RankingWords.BY.as_fragment`, `_key_attribute`, `quality.as_fragment`, `_cardinal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.ranking.LeadingRankForm.render`, `krrood.entity_query_language.verbalization.grammar.query.ranking.RankingForm.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:300 (ranking_surface)`
