[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.microplanning.referring`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py) (762 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 8 classes, 9 top-level functions, 26 total functions/methods (26 active, 0 test-only, 0 unreferenced)

## Overview

Implements referring-expression generation and same-noun disambiguation (762 LOC): union-find `referent_aliases` collapsing `==`-unified entities, `operand_head_noun` (resolving concrete types, abstract subclass disjunctions, or sole predicate field names), `ReferringExpressions` pre-scanning, `DistinguisherIndex` (`AlternativeDistinguisher` for pairs, `OrdinalDistinguisher` for 3+), and `referring_noun_with_restrictions`.

## Contents

- **Top-Level Functions:** [`referring_noun_with_restrictions`](#referring_noun_with_restrictions), [`_child_edges_by_id`](#_child_edges_by_id), [`_sole_predicate_field`](#_sole_predicate_field), [`_concrete_type_alternatives`](#_concrete_type_alternatives), [`operand_type_alternatives`](#operand_type_alternatives), [`disjunctive_type_head`](#disjunctive_type_head), [`operand_head_noun`](#operand_head_noun), [`_entity_referent_id`](#_entity_referent_id), [`referent_aliases`](#referent_aliases)
- **Classes:** [`ParentEdge`](#class-parentedge) (0 methods), [`Distinguisher`](#class-distinguisher) (0 methods), [`AlternativeDistinguisher`](#class-alternativedistinguisher) (0 methods), [`OrdinalDistinguisher`](#class-ordinaldistinguisher) (0 methods), [`DistinguisherIndex`](#class-distinguisherindex) (1 methods), [`_HeadNounGrouping`](#class-_headnoungrouping) (4 methods), [`NounForm`](#class-nounform) (0 methods), [`ReferringExpressions`](#class-referringexpressions) (10 methods)

## Top-Level Functions

### `referring_noun_with_restrictions`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L50-L81`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L50-L81) (32 LOC)

```python
def referring_noun_with_restrictions(variable: Variable, selected_type: str, definiteness: Definiteness, restriction: RestrictionFragments | None) -> NounPhrase
```

**Explanation:** Assembles a referring `NounPhrase` for `variable` with `selected_type`, `definiteness`, and `referent_id` carrying post-nominal modifiers extracted from `restriction` in reading order: `inline_modifiers`, `relative_clauses`, optional `whose` block, and `'where <residual>'`. Shared by nested entity noun rendering and relational binding folds.

**Contract (Docstring):** modifiers — the shared assembly behind a nested entity noun (*"a Mission with priority greater
than 2"* / *"a Worker whose tasks contains a Task"*).

The pieces attach in reading order: inline modifiers and relative clauses hug the noun, the
coordinated *"whose"* block and a *"where"*-headed residual follow. A referring noun phrase is the
subject of its own modifiers, so the coreference pass pronominalises later mentions correctly.

**Parameters:**
- `variable`: `Variable`
- `selected_type`: `str`
- `definiteness`: `Definiteness`
- `restriction`: `RestrictionFragments | None`

**Returns:** `NounPhrase` — a referring noun phrase for *variable* carrying *restriction* as post-nominal

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_variable`, `isinstance`, `modifiers.extend`, `modifiers.append`, `PhraseFragment`, `Keywords.WHERE.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:444 (RelationalBindingForm.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:845 (QueryAssembler._as_noun)`

### `_child_edges_by_id`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L103-L132`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L103-L132) (30 LOC)

```python
def _child_edges_by_id(expression: SymbolicExpression) -> dict[uuid.UUID, list[ParentEdge]]
```

**Explanation:** Pre-scans an `expression` DAG to map every child expression UUID to its list of incoming `ParentEdge` descriptors, deduplicating parents via `visited_parents` so DAG sharing does not double-count edges. Records the declared `field_name` on edges originating from `InstantiatedVariable._child_variables_` so `operand_head_noun` can distinguish sole-field predicate operands from multi-use variables.

**Contract (Docstring):** `ParentEdge`'s field name is set only when the parent is an `InstantiatedVariable`
and the edge is one of its declared fields (so the same variable filling two fields on one
predicate is two distinct edges, via `InstantiatedVariable._child_variables_`; every other
structural edge carries no field name).

Used to tell an operand that fills exactly one predicate field, and appears nowhere else, from
a variable also referenced elsewhere (a query subject, an `==`-constrained pair) — the
condition `operand_head_noun` uses to decide whether a field-derived noun applies.

Deduplicates by parent id first: `SymbolicExpression._all_expressions_` revisits a
shared node once per reachable path, so a parent reached twice would otherwise double-count
its own child edges.

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `dict[uuid.UUID, list[ParentEdge]]` — every node's parent edges in *expression*, keyed by the child's `_id_`. A

**Implementation Details:**
- Key calls: `visited_parents.add`, `isinstance`, `node._child_variables_.items`, `edges[child._id_].append`, `ParentEdge`, `set`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:553 (ReferringExpressions._group_referents_by_noun)`

### `_sole_predicate_field`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L135-L145`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L135-L145) (11 LOC)

```python
def _sole_predicate_field(edges: list[ParentEdge]) -> ParentEdge | None
```

**Explanation:** the structural (not heuristic) condition for treating a variable as an anonymous operand of that
one field: it must be reachable through exactly that field and nowhere else in the expression.

**Parameters:**
- `edges`: `list[ParentEdge]`

**Returns:** `ParentEdge | None` — the sole edge in *edges* when it is a named predicate field, else `None`. This is

**Implementation Details:**
- Key calls: `isinstance`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:252 (operand_head_noun)`

### `_concrete_type_alternatives`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L148-L165`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L148-L165) (18 LOC)

```python
def _concrete_type_alternatives(type_: type) -> tuple[type, ...]
```

**Explanation:** referent (an abstract base with `krrood.patterns.specificity_ranking.concrete_subclasses`
of its own) and the family is small enough to spell out — the operand-naming case behind
*"a Body or a Region"* for a `KinematicStructureEntity`-typed operand. Empty when *type_*
is concrete (nameable directly) or its family is empty or larger than `MAX_SET_MEMBERS`
(naming every alternative would overwhelm the sentence, so the abstract type is named plainly
instead — the same bounded-listing trade-off `…microplanning.coordination.one_of` makes
for a value domain).

**Parameters:**
- `type_`: `type` — An operand's declared type.

**Returns:** `tuple[type, ...]` — *type_*'s concrete subclasses, when *type_* is itself never a valid direct

**Implementation Details:**
- Key calls: `len`, `tuple`, `concrete_subclasses`, `inspect.isabstract`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:179 (operand_type_alternatives)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:248 (operand_head_noun)`

### `operand_type_alternatives`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L168-L179`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L168-L179) (12 LOC)

```python
def operand_type_alternatives(node: Variable) -> tuple[type, ...]
```

**Explanation:** when that type is an abstract base with a small, nameable family of concrete subclasses
(`_concrete_type_alternatives`); empty when *node*'s type should be named directly
(a concrete class, the uninformative `object` placeholder, or too large a family).

**Parameters:**
- `node`: `Variable` — The referent variable.

**Returns:** `tuple[type, ...]` — the concrete types that should name *node* in place of its own declared type,

**Implementation Details:**
- Key calls: `_concrete_type_alternatives`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:562 (ReferringExpressions._group_referents_by_noun)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:567 (test_abstract_type_alternatives_are_its_concrete_subclasses)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:575 (test_concrete_type_has_no_alternatives_even_with_subclasses)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:583 (test_abstract_type_beyond_the_cap_has_no_alternatives)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:587 (test_uninformative_type_has_no_alternatives)`

### `disjunctive_type_head`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L182-L190`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L182-L190) (9 LOC)

```python
def disjunctive_type_head(alternatives: tuple[type, ...]) -> VerbalizationFragment
```

**Explanation:** to its own class — `operand_head_noun`'s same-noun grouping key text.

**Parameters:**
- `alternatives`: `tuple[type, ...]` — The concrete types to name, from `operand_type_alternatives`.

**Returns:** `VerbalizationFragment` — the bare disjunctive noun naming *alternatives* (*"Body or Region"*), each linked

**Implementation Details:**
- Key calls: `disjunctive_phrase`, `RoleFragment.for_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:250 (operand_head_noun)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:592 (test_disjunctive_type_head_renders_a_bare_or_joined_noun)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:611 (test_three_member_family_head_noun_matches_the_oxford_comma_joined_fragment)`

### `operand_head_noun`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L193-L261`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L193-L261) (69 LOC)

```python
def operand_head_noun(node: Variable, edges: list[ParentEdge]) -> str
```

**Explanation:** Resolves the head noun naming a `Variable` operand in decreasing specificity: (1) its concrete `_type_` noun (or disjunctive concrete subclass nouns via `_concrete_type_alternatives` when `_type_` is an abstract base class with a small subclass family); (2) when untyped or `object`, the owning predicate field's `GrammarMetadata.display_name` if the variable fills strictly one field (`_sole_predicate_field`); (3) that field's snake-case name with spaces; or (4) `'object'` as fallback.

**Contract (Docstring):** predicate or function. Resolved in order of decreasing specificity:

1. *node*'s own type noun, when informative (a concrete class other than the bare `object`
   placeholder) — the type is the default identifier for a referring expression
   (:cite:t:`dale1995gricean`'s Incremental Algorithm) and always wins, so a genuinely typed
   operand (`HasType(a_body, Apple)` → *"a Body"*) is never overridden by a field's name.
   When the type is itself an abstract base with a small, nameable family of concrete
   subclasses (`_concrete_type_alternatives`), the disjunction of those subclasses'
   nouns stands in for it (*"Body or Region"* for a `KinematicStructureEntity`-typed
   operand), since the abstract type itself is never a valid direct referent;
2. only once the type carries no information: the owning predicate field's declared
   `krrood.entity_query_language.verbalization.grammar_metadata.GrammarMetadata.display_name`,
   checked only when
   *node* fills exactly that one field and appears nowhere else (`_sole_predicate_field`);
3. the sole owning field's name itself (verbatim, underscores read as spaces), when no
   metadata is declared;
4. `"object"` as the last resort (no sole field at all).

A variable referenced anywhere besides that one field (a query subject, an
`==`-constrained pair) never reaches steps 2-3 — it keeps its type-named identity, since a
tracked entity is identified by its category, not by the role it happens to fill here.

>>> operand_head_noun(variable(Robot, []), [])
'Robot'

A typed operand keeps its type noun even filling a field of `IsReachable` (whose
`location` field is declared `object`, an uninformative type on its own):

>>> reachable = IsReachable(location=variable(Robot, []), body=variable(Robot, []))
>>> operand_head_noun(variable(Robot, []), [ParentEdge(parent=reachable, field_name="location")])
'Robot'

An untyped operand falls through to the field name, else to `"object"` once there is no
sole field to name it by:

>>> operand_head_noun(variable(object, []), [ParentEdge(parent=reachable, field_name="location")])
'location'
>>> operand_head_noun(variable(object, []), [])
'object'

A variable reachable through more than one edge is not a sole predicate operand, so it never
reads a field name — only its type, or `"object"` as the last resort:

>>> operand_head_noun(
...     variable(object, []), [ParentEdge(parent=reachable, field_name="location"), ParentEdge(parent=reachable, field_name="location")]
... )
'object'

**Parameters:**
- `node`: `Variable` — The referent variable.
- `edges`: `list[ParentEdge]` — *node*'s parent edges, from `_child_edges_by_id`.

**Returns:** `str` — the head noun naming *node* — an *operand*, a variable filling one argument of a

**Implementation Details:**
- Key calls: `sole_field.field_name.replace`, `GrammarMetadata.of_field`, `_sole_predicate_field`, `isinstance`, `_concrete_type_alternatives`, `flatten_fragment_to_plain_text`, `disjunctive_type_head`, `type_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:645 (ReferringExpressions._resolve_head_noun)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:444 (test_informative_type_is_the_default_head_noun)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:454 (test_informative_type_wins_over_field_metadata)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:460 (test_uninformative_type_falls_through_to_field_metadata)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:466 (test_uninformative_type_falls_through_to_field_name)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:470 (test_uninformative_type_with_no_sole_field_falls_through_to_object)` (+6 more)

### `_entity_referent_id`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L718-L725`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L718-L725) (8 LOC)

```python
def _entity_referent_id(node: SymbolicExpression) -> uuid.UUID | None
```

**Explanation:** (the related entity it introduces) — else `None`. The same notion of a numberable referent
`ReferringExpressions._is_numberable` uses, so identity and disambiguation agree on what
counts as an entity.

**Parameters:**
- `node`: `SymbolicExpression`

**Returns:** `uuid.UUID | None` — the referent id of an entity-denoting node — a free variable, or a relational hop

**Implementation Details:**
- Key calls: `ReferringExpressions._is_numberable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:759 (referent_aliases)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:758 (referent_aliases)`

### `referent_aliases`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L728-L762`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L728-L762) (35 LOC)

```python
def referent_aliases(expression: SymbolicExpression) -> dict[uuid.UUID, uuid.UUID]
```

**Explanation:** Uses a union-find structure over all `Comparator(operation=operator.eq)` nodes in `expression._all_expressions_` to collapse entity referents equated by `==` (e.g., `mission.assigned_to == robot`) into a single equivalence class. Returns a mapping from each participating referent UUID to its canonical representative UUID so disambiguation and coreference treat equated entities as one referent.

**Contract (Docstring):** >>> robot, mission = variable(Robot, []), variable(Mission, [])
>>> aliases = referent_aliases(and_(mission.assigned_to == robot, mission.priority > 2))
>>> len(set(aliases.values()))  # the relation and the variable collapse to one entity
1

**Parameters:**
- `expression`: `SymbolicExpression` — Root expression to scan.

**Returns:** `dict[uuid.UUID, uuid.UUID]` — A map from each entity referent id that participates in an identity to its representative-referent id. An `==` constraint between two entity referents (`m.assigned_to == r`) makes them one entity, so disambiguation and coreference can treat the pair as a single referent (*"a Robot"*, not *"a Robot"* / *"another Robot"*). Referents in no identity do not appear (each is its own representative referent).

**Implementation Details:**
- Key calls: `find`, `isinstance`, `_entity_referent_id`, `union`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:552 (ReferringExpressions._group_referents_by_noun)`

#### `referent_aliases.<locals>.find`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L744-L751`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L744-L751) (8 LOC)

```python
def find(node_id: uuid.UUID) -> uuid.UUID
```

**Explanation:** Path-compressing union-find `find` helper nested inside `referent_aliases` that initializes unseen UUIDs as self-parents, locates the equivalence-class root, and compresses traversed nodes directly onto the root.

**Parameters:**
- `node_id`: `uuid.UUID`

**Returns:** `uuid.UUID`

**Implementation Details:**
- Key calls: `parent.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `referent_aliases` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `referent_aliases.<locals>.union`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L753-L754`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L753-L754) (2 LOC)

```python
def union(first: uuid.UUID, second: uuid.UUID) -> None
```

**Explanation:** Union-find merge helper nested inside `referent_aliases` that attaches the root of `second` beneath the root of `first` to unify equated entity referents.

**Parameters:**
- `first`: `uuid.UUID`
- `second`: `uuid.UUID`

**Returns:** `None`

**Implementation Details:**
- Key calls: `find`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `referent_aliases` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `ParentEdge`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L88-L100`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L88-L100) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 6 test

One structural edge from a child node up to a parent it is reachable through in an expression
graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `SymbolicExpression` | *(required)* | The parent node this edge descends from. |
| `field_name` | `str \| None` | `None` | The declared predicate field the child fills on *parent*, when *parent* is an `InstantiatedVariable` and this edge is one of its declared fields; `None` for every other structural edge. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Distinguisher`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L268-L273`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L268-L273) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The determiner-level feature distinguishing one member of a same-noun group of ≥ 2 distinct
referents from the others — mirrors `…fragments.base.NounPhrase.alternative` /
`…fragments.base.NounPhrase.ordinal`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AlternativeDistinguisher`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L277-L280`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L277-L280) | **Bases:** `Distinguisher` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Distinguish using `another`/`the other`. Used for two distinguish identical nouns.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OrdinalDistinguisher`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L284-L292`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L284-L292) | **Bases:** `Distinguisher` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Distinguish using ordinals.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ordinal` | `int` | *(required)* | A member's position within a same-noun group of three or more, counting the first member as position 1 — so a value of 2 realises as an ordinal word (*"a second …"*), 3 as *"a third …"*, and so on. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DistinguisherIndex`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L296-L358`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L296-L358) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Assigns each same-noun group's members a distinguishing feature the first time the coreference
pass encounters them, in discourse (document) order.

The pre-scan (`ReferringExpressions._group_referents_by_noun`) only knows which
representative referents share a noun and how many there are — it walks the expression graph,
not the rendered text, so it cannot know which referent will be *said* first (folding,
coordination, and shared-subject reduction all rewrite the mention order). Deciding "who is
plain and who is another" is therefore deferred to the coreference pass, which walks the
realised tree in the order it will actually be read.

References:

* :cite:t:`reiter2000building` — referring-expression generation as a discourse-order
  decision, not an input-structure-order one.
* :cite:t:`gundel1993givenness` — the given/new distinction behind the indefinite
  *"another"* (a fresh alternative) vs. the definite *"the other"* (an already-identified
  one) that `Distinguisher.alternative` realises.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `representative_of` | `dict[uuid.UUID, uuid.UUID]` | `field(default_factory=dict)` | Every referent id's representative-referent id — an `==`-unified group collapses to one (see `referent_aliases`); a referent in no identity is its own representative referent. |
| `noun_of_representative` | `dict[uuid.UUID, str]` | `field(default_factory=dict)` | Each representative referent's resolved head noun. |
| `group_size` | `dict[str, int]` | `field(default_factory=dict)` | How many distinct representative referents share each noun. |
| `_assigned_position` | `dict[uuid.UUID, int]` | `field(default_factory=dict, repr=False)` | Each representative referent's position within its noun group, counting the first member as position 0, filled lazily on first encounter. |
| `_next_position` | `dict[str, int]` | `field(default_factory=dict, repr=False)` | The next unassigned position for each noun group. |

#### `DistinguisherIndex.distinguisher_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L335-L358`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L335-L358) (24 LOC)

```python
def distinguisher_for(self, *, referent_id: uuid.UUID) -> Distinguisher | None
```

**Explanation:** its noun group (or shares no group at all). The first call for a given representative
referent assigns its position, in call order; every later call for the same representative
referent (a repeat mention) returns the same feature — it keeps the distinguisher that was
assigned to its first mention.

**Parameters:**
- `referent_id`: `uuid.UUID` — A referent's own id (before resolving it to its representative referent).

**Returns:** `Distinguisher | None` — the distinguishing feature for *referent_id*, or `None` when it is alone in

**Implementation Details:**
- Key calls: `OrdinalDistinguisher`, `AlternativeDistinguisher`, `self._next_position.get`, `self._assigned_position.get`, `self.group_size.get`, `self.noun_of_representative.get`, `self.representative_of.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:575 (CoreferenceProcessor._distinguished)`

### Class `_HeadNounGrouping`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L362-L450`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L362-L450) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Numberable referents grouped under their representative referent (`==`-unified referents
collapse to one) and then by resolved head noun, recording each noun's representative
referents in first-encounter (pre-scan) order — feeding both the first-mention noun text
(`ReferringExpressions.head_noun_of`) and the group structure that the coreference pass
later disambiguates by determiner (`DistinguisherIndex`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `representatives_by_noun` | `dict[str, list[uuid.UUID]]` | `field(default_factory=lambda: defaultdict(list))` | Each noun's representative referents, in first-encounter order — a noun with two or more is disambiguated. |
| `members_by_representative` | `dict[uuid.UUID, list[uuid.UUID]]` | `field(default_factory=lambda: defaultdict(list))` | Every original referent id that maps to a given representative referent. |
| `_noun_of_representative` | `dict[uuid.UUID, str]` | `field(default_factory=dict)` | The noun a representative referent was first registered under (guards against re-listing it). |
| `_type_alternatives_of_representative` | `dict[uuid.UUID, tuple[type, ...]]` | `field(default_factory=dict)` | The concrete-subclass alternatives a representative referent was first registered under, when its declared type is an abstract base named by disjunction (`operand_type_alternatives`); absent for a representative referent named directly. |

#### `_HeadNounGrouping.add`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L393-L412`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L393-L412) (20 LOC)

```python
def add(self, *, referent_id: uuid.UUID, representative: uuid.UUID, noun: str, type_alternatives: tuple[type, ...]=()) -> None
```

**Explanation:** Record *referent_id* as a member of *representative*, registering it under *noun* (and
its *type_alternatives*, if any) on first sight — an `==`-unified group whose members
would otherwise resolve different nouns keeps the first-encountered one, a single
deterministic rule.

**Parameters:**
- `referent_id`: `uuid.UUID`
- `representative`: `uuid.UUID`
- `noun`: `str`
- `type_alternatives`: `tuple[type, ...]` = `()`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.members_by_representative[representative].append`, `self.representatives_by_noun[noun].append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:566 (ReferringExpressions._group_referents_by_noun)`

#### `_HeadNounGrouping.head_nouns`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L414-L422`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L414-L422) (9 LOC)

```python
def head_nouns(self) -> dict[uuid.UUID, str]
```

**Explanation:** head noun.

**Returns:** `dict[uuid.UUID, str]` — every member referent id mapped to its representative referent's resolved

**Implementation Details:**
- Key calls: `self.representatives_by_noun.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:535 (ReferringExpressions.from_expression)`

#### `_HeadNounGrouping.type_alternatives`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L424-L433`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L424-L433) (10 LOC)

```python
def type_alternatives(self) -> dict[uuid.UUID, tuple[type, ...]]
```

**Explanation:** concrete-subclass alternatives — only for representative referents named by disjunction,
per `operand_type_alternatives`.

**Returns:** `dict[uuid.UUID, tuple[type, ...]]` — every member referent id mapped to its representative referent's

**Implementation Details:**
- Key calls: `self._type_alternatives_of_representative.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:536 (ReferringExpressions.from_expression)`

#### `_HeadNounGrouping.distinguisher_index`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L435-L450`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L435-L450) (16 LOC)

```python
def distinguisher_index(self) -> DistinguisherIndex
```

**Explanation:** yet — the coreference pass assigns those lazily, in discourse order.

**Returns:** `DistinguisherIndex` — the `DistinguisherIndex` for these groups, with no positions assigned

**Implementation Details:**
- Key calls: `DistinguisherIndex`, `dict`, `len`, `self.representatives_by_noun.items`, `self.members_by_representative.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:537 (ReferringExpressions.from_expression)`

### Class `NounForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L454-L476`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L454-L476) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

The first-mention determiner form for a variable noun: its definiteness and label.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `definiteness` | `Definiteness` | *(required)* | Always `INDEFINITE` (*"a Robot"*) — the disambiguating determiner (if any) is decided later, by the coreference pass, once discourse order is known. |
| `label` | `str` | *(required)* | The display label for the noun head. |
| `type_alternatives` | `tuple[type, ...]` | `()` | When non-empty, the noun head is a disjunction of these concrete types (`operand_type_alternatives`), rendered as a `…fragments.base.NounPhrase` with one `…fragments.base.NounPhrase.additional_heads` entry per alternative (*"a Body or a Region"*). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ReferringExpressions`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L480-L715`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L480-L715) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 6 test

Pre-computed referring-expression state for a verbalization pass: each referent's resolved
head noun and the set of referents already introduced.

This is the referring-expression generation subtask of microplanning: deciding a referent's
head noun (`operand_head_noun`), between an indefinite first mention (*"a Robot"*), a
definite subsequent mention (*"the Robot"*), a determiner-distinguished form when its noun is
shared with another referent (*"another Robot"* / *"a second Robot"*), and a pronoun (*"its
…"*) when a chain is rooted at the current discourse subject.

References:

* :cite:t:`reiter2000building` — referring-expression generation as a microplanning subtask.
* :cite:t:`dale1995gricean` — interpreting the Gricean maxims in referring-expression generation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seen` | `set[uuid.UUID]` | `field(default_factory=set)` | Referent `_id_` s introduced so far, used to seed coreference across builds sharing this context, so verbalizing the same expression twice reads *"a Robot"* then *"the Robot"*. |
| `head_nouns` | `dict[uuid.UUID, str]` | `field(default_factory=dict)` | Maps referent `_id_` → resolved head noun, pre-computed before verbalization begins (`operand_head_noun`). |
| `type_alternatives` | `dict[uuid.UUID, tuple[type, ...]]` | `field(default_factory=dict)` | Maps referent `_id_` → concrete-subclass alternatives, pre-computed alongside `head_nouns` (`operand_type_alternatives`) — present only for a referent whose declared type is an abstract base named by disjunction. |
| `distinguishers` | `DistinguisherIndex` | `field(default_factory=DistinguisherIndex)` | Same-noun-group disambiguation, assigned lazily in discourse order by the coreference pass. |

#### `ReferringExpressions.from_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L523-L538`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L523-L538) (16 LOC)

```python
@classmethod
def from_expression(cls, *, expression: SymbolicExpression) -> ReferringExpressions
```

**Explanation:** >>> first, second = variable(Robot, []), variable(Robot, [])
>>> referring = ReferringExpressions.from_expression(expression=an(set_of(first, second)))
>>> referring.head_nouns[first._id_]
'Robot'

**Parameters:**
- `expression`: `SymbolicExpression` — Root EQL expression or query to scan.

**Returns:** `ReferringExpressions` — An instance with the head-noun map pre-built for *expression*.

**Implementation Details:**
- Key calls: `cls`, `grouping.head_nouns`, `grouping.type_alternatives`, `grouping.distinguisher_index`, `cls._group_referents_by_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/context.py:76 (MicroplanningServices.from_expression)`

#### `ReferringExpressions._group_referents_by_noun`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L541-L572`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L541-L572) (32 LOC)

```python
@classmethod
def _group_referents_by_noun(cls, *, expression: SymbolicExpression) -> _HeadNounGrouping
```

**Explanation:** Pre-scans an expression AST to group every numberable referent by its canonical representative ID (from `referent_aliases`, unifying `==`-equated pairs) and resolved head noun in encounter order. Builds `Query` expressions first, suppresses aggregation source populations (`_aggregation_source_ids`), avoids revisiting shared DAG nodes, and attaches any abstract-type `operand_type_alternatives`.

**Contract (Docstring):** resolved head noun, in encounter order. Literal nodes, already-seen ids, and aggregation
sources are skipped; an `==`-unified pair shares one representative referent (so it is
named once).

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `_HeadNounGrouping` — Every numberable referent grouped under its representative referent, then its

**Implementation Details:**
- Key calls: `cls._resolve_head_noun`, `seen.add`, `isinstance`, `operand_type_alternatives`, `grouping.add`, `aliases.get`, `set`, `_HeadNounGrouping`, `_child_edges_by_id`, `referent_aliases` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:533 (ReferringExpressions.from_expression)`

#### `ReferringExpressions._aggregation_source_ids`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L575-L598`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L575-L598) (24 LOC)

```python
@staticmethod
def _aggregation_source_ids(*, expression: SymbolicExpression) -> set[uuid.UUID]
```

**Explanation:** Such a variable denotes a population to aggregate over, not a specific entity, so it must not
consume a disambiguating distinguisher — otherwise the outer subject would pick up a
spurious *"another"* with no matching plain mention, and a constrained aggregation scope
would read *"among another BankTransaction"* rather than *"among BankTransactions"*.

>>> transaction = variable(BankTransaction, [])
>>> source = an(entity(max(transaction.amount_details.amount)))
>>> transaction._id_ in ReferringExpressions._aggregation_source_ids(expression=source)
True

**Parameters:**
- `expression`: `SymbolicExpression` — Root expression to scan.

**Returns:** `set[uuid.UUID]` — The `_id_` of every variable that serves as the source population of an aggregation sub-query (e.g. the `BankTransaction` behind `max(t.amount_details.amount)`), to exclude from disambiguation.

**Implementation Details:**
- Key calls: `isinstance`, `selected_aggregator`, `aggregation_source_root`, `ids.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:551 (ReferringExpressions._group_referents_by_noun)`

#### `ReferringExpressions._is_relational_referent`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L601-L611`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L601-L611) (11 LOC)

```python
@staticmethod
def _is_relational_referent(*, node: SymbolicExpression) -> bool
```

**Explanation:** `assigned_to`, whose relative clause names a distinct entity that must be told apart
from other same-noun entities).

**Parameters:**
- `node`: `SymbolicExpression` — The expression node to test.

**Returns:** `bool` — whether *node* is a relational attribute hop (a verb-named hop such as

**Implementation Details:**
- Key calls: `isinstance`, `relational_verb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:623 (ReferringExpressions._is_numberable)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:646 (ReferringExpressions._resolve_head_noun)`

#### `ReferringExpressions._is_numberable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L614-L623`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L614-L623) (10 LOC)

```python
@staticmethod
def _is_numberable(*, node: SymbolicExpression) -> bool
```

**Explanation:** relational attribute hop. Independent of *which* noun it resolves to
(`_resolve_head_noun`) — used where only entity identity matters.

**Parameters:**
- `node`: `SymbolicExpression` — The expression node to test.

**Returns:** `bool` — whether *node* denotes a numberable entity — a (non-literal) variable, or a

**Implementation Details:**
- Key calls: `ReferringExpressions._is_relational_referent`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:723 (_entity_referent_id)`

#### `ReferringExpressions._resolve_head_noun`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L626-L649`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L626-L649) (24 LOC)

```python
@staticmethod
def _resolve_head_noun(*, node: SymbolicExpression, edges_by_id: dict[uuid.UUID, list[ParentEdge]]) -> str | None
```

**Explanation:** operand-aware resolution (`operand_head_noun`) for a (non-literal) variable, or the
*value* type noun for a relational attribute. `None` for anything that does not denote a
numberable entity.

>>> ReferringExpressions._resolve_head_noun(node=variable(Robot, []), edges_by_id={})
'Robot'

**Parameters:**
- `node`: `SymbolicExpression` — The expression node to resolve a head noun for.
- `edges_by_id`: `dict[uuid.UUID, list[ParentEdge]]` — Every node's parent edges in the same expression, from `_child_edges_by_id` — looked up for *node* and passed on to `operand_head_noun`.

**Returns:** `str | None` — The head noun a node is disambiguated (and later referred to) under — the

**Implementation Details:**
- Key calls: `ReferringExpressions._is_relational_referent`, `isinstance`, `type_noun`, `operand_head_noun`, `edges_by_id.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:557 (ReferringExpressions._group_referents_by_noun)`

#### `ReferringExpressions._variable_type_label`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L652-L659`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L652-L659) (8 LOC)

```python
@staticmethod
def _variable_type_label(*, variable: Variable) -> str
```

**Explanation:** `_type_` (*"Integer"* for `int`), else its own class name.

**Parameters:**
- `variable`: `Variable`

**Returns:** `str` — The display noun for *variable*'s type — the friendly type noun when it carries a

**Implementation Details:**
- Key calls: `type_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:688 (ReferringExpressions.head_noun_of)`

#### `ReferringExpressions.head_noun_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L661-L689`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L661-L689) (29 LOC)

```python
def head_noun_of(self, *, variable: Variable) -> str
```

**Explanation:** Returns the pre-scanned head noun for `variable._id_` from `self.head_nouns`, falling back to `self._variable_type_label(variable=variable)` for variables built after pre-scanning or deliberately excluded from `head_nouns` (such as aggregation source populations).

**Contract (Docstring):** label as a fallback when *variable* has no entry in `head_nouns`. That happens for a
variable never scanned in the first place (e.g. one built after
`from_expression` ran), and for a variable the pre-scan did see but deliberately
excluded — an aggregation source population is rendered
(`…grammar.aggregation.assembler.AggregationValueAssembler`) but is never given a
head noun (`_aggregation_source_ids`), so it always falls back to its plain type
label.

A scanned variable resolves from the map:

>>> robot = variable(Robot, [])
>>> ReferringExpressions.from_expression(expression=an(entity(robot))).head_noun_of(variable=robot)
'Robot'

An aggregation source is scanned but excluded, so it falls back to its type label:

>>> transaction = variable(BankTransaction, [])
>>> query = a(entity(sum(transaction.amount_details.amount)))
>>> referring = ReferringExpressions.from_expression(expression=query)
>>> transaction._id_ in referring.head_nouns
False
>>> referring.head_noun_of(variable=transaction)
'BankTransaction'

**Parameters:**
- `variable`: `Variable`

**Returns:** `str` — *variable*'s resolved head noun — pre-computed in the pre-scan, or its type

**Implementation Details:**
- Key calls: `self.head_nouns.get`, `self._variable_type_label`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:149 (VariableRule._plural)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:713 (ReferringExpressions.noun_for_parts)`

#### `ReferringExpressions.type_alternatives_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L691-L698`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L691-L698) (8 LOC)

```python
def type_alternatives_of(self, *, variable: Variable) -> tuple[type, ...]
```

**Explanation:** (`operand_type_alternatives`), or empty when it was not scanned or is named
directly rather than by disjunction.

**Parameters:**
- `variable`: `Variable` — The referent variable.

**Returns:** `tuple[type, ...]` — *variable*'s concrete-subclass alternatives, pre-computed in the pre-scan

**Implementation Details:**
- Key calls: `self.type_alternatives.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:714 (ReferringExpressions.noun_for_parts)`

#### `ReferringExpressions.noun_for_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:L700-L715`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py#L700-L715) (16 LOC)

```python
def noun_for_parts(self, *, variable: Variable) -> NounForm
```

**Explanation:** >>> ReferringExpressions().noun_for_parts(variable=variable(Robot, [])).label
'Robot'

**Parameters:**
- `variable`: `Variable` — A variable instance.

**Returns:** `NounForm` — The first-mention `NounForm` for *variable* — always `INDEFINITE`; a determiner-distinguished form (if this noun turns out to be shared with another referent) is decided later, by the coreference pass.

**Implementation Details:**
- Key calls: `NounForm`, `self.head_noun_of`, `self.type_alternatives_of`, `self.seen.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:94 (VariableRule.build)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:55 (test_noun_for_parts_returns_first_mention_form_and_records)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:64 (test_noun_for_parts_returns_first_mention_form_and_records)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:80 (test_noun_for_parts_uses_the_precomputed_head_noun)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:91 (test_noun_for_parts_records_the_mention)`
