[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.conditions.scoping`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py) (218 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 6 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RelationalBindingFold` and `bind_relational_entities`, scanning a subject's `WHERE` conjuncts to absorb forward or reverse relational entity bindings (`subject.rel == entity` / `entity.rel == subject`) together with all transitively reachable restrictions on the introduced entity into nested relative-clause folds.

> **Module docstring:** Subject-aware grouping of WHERE conjuncts into relational-binding scopes.

A query subject can *introduce* a secondary entity through a relational attribute
(`robot.assigned_to == mission`) and separately *restrict* that entity
(`mission.priority > 2`). This module collapses such a binding together with the
entity's own conjuncts into a single `RelationalBindingFold`, so the pair reads
as one nested relative clause on the subject noun (*"a Robot that is assigned to a
Mission with priority greater than 2"*) rather than a binding clause plus an orphaned
*"such that the priority of the Mission …"* residual.

It runs inside `…placement.as_subject_restrictions` right after
`reduce_conjuncts` — where the subject is in hand — so it sits beside the
(subject-agnostic) coordination reducer rather than inside it. Gathering is transitive:
an entity bound within the subtree pulls its own restrictions in too, so nesting
generalises to arbitrary depth through the placement layer's recursion.

## Contents

- **Top-Level Functions:** [`bind_relational_entities`](#bind_relational_entities), [`_subtree_indices`](#_subtree_indices), [`_relational_binding`](#_relational_binding), [`_single_relational_hop`](#_single_relational_hop), [`_item_root`](#_item_root), [`_is_clean_restriction`](#_is_clean_restriction)
- **Classes:** [`RelationalBindingFold`](#class-relationalbindingfold) (0 methods)

## Top-Level Functions

### `bind_relational_entities`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:L79-L123`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py#L79-L123) (45 LOC)

```python
def bind_relational_entities(items: ConjunctList, subject: Variable) -> list[BoundConjunct]
```

**Explanation:** Scans a subject's flattened conjuncts to fold forward (`subject.rel == other`) and reverse (`other.rel == subject`) relational bindings together with all transitively reachable conjuncts belonging to `other` (`_subtree_indices`) into `RelationalBindingFold` items. Preserves original order and deliberately skips folding bare reverse bindings that carry no nested restrictions so they keep their simpler default phrasing.

**Contract (Docstring):** a `RelationalBindingFold` that also absorbs that entity's own (transitively reachable)
conjuncts; order preserved, everything else untouched. A no-op when no such binding folds.

A binding is recognised in either direction: `subject.<relational_attr> == entity` (the relation
on the subject) and `entity.<relational_attr> == subject` (the relation on the other entity,
pointing back — the referent-unification shape). A *reverse* binding only folds when the entity
actually carries a restriction to nest; a bare one keeps its existing *"it is <participle> …"*
rendering.

**Parameters:**
- `items`: `ConjunctList`
- `subject`: `Variable`

**Returns:** `list[BoundConjunct]` — *items* with each relational binding between *subject* and another entity replaced by

**Implementation Details:**
- Key calls: `enumerate`, `candidates.items`, `_subtree_indices`, `claimed.discard`, `claimed.update`, `RelationalBindingFold`, `sorted`, `set`, `list`, `_relational_binding`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:549 (as_subject_restrictions)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_relational_binding.py:157 (test_bind_relational_entities_collapses_binding_and_restriction)`, `test/krrood_test/test_eql/test_verbalization/test_relational_binding.py:173 (test_bind_relational_entities_noop_without_binding)`

### `_subtree_indices`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:L126-L149`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py#L126-L149) (24 LOC)

```python
def _subtree_indices(items: ConjunctList, entity: Variable, subject: Variable, claimed: set[int]) -> set[int]
```

**Explanation:** the transitive closure over relational bindings — excluding already-*claimed* indices and any
conjunct whose value side references the outer *subject* (a cross-correlation stays in the subject
residual rather than being mis-attributed to the entity noun).

**Parameters:**
- `items`: `ConjunctList`
- `entity`: `Variable`
- `subject`: `Variable`
- `claimed`: `set[int]`

**Returns:** `set[int]` — the indices of *items* that restrict *entity* or an entity bound within its subtree —

**Implementation Details:**
- Key calls: `enumerate`, `_item_root`, `_is_clean_restriction`, `collected.add`, `_relational_binding`, `reachable.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:107 (bind_relational_entities)`

### `_relational_binding`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:L152-L173`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py#L152-L173) (22 LOC)

```python
def _relational_binding(item: BoundConjunct) -> tuple[Attribute, Variable, Variable] | None
```

**Explanation:** (either operand order, *entity* a bare variable distinct from *owner*), else `None`. A
plain-attribute equality or an `== None` absence is not a binding.

**Parameters:**
- `item`: `BoundConjunct`

**Returns:** `tuple[Attribute, Variable, Variable] | None` — `(relation_hop, owner, entity)` when *item* is `owner.<relational_attr> == entity`

**Implementation Details:**
- Key calls: `isinstance`, `_single_relational_hop`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:94 (bind_relational_entities)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:145 (_subtree_indices)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:192 (_item_root)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:209 (_is_clean_restriction)`

### `_single_relational_hop`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:L176-L186`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py#L176-L186) (11 LOC)

```python
def _single_relational_hop(expression: object) -> Attribute | None
```

**Explanation:** (one hop whose name is a relation verb), else `None`.

**Parameters:**
- `expression`: `object`

**Returns:** `Attribute | None` — the single relational-attribute hop when *expression* is `<variable>.<relational_attr>`

**Implementation Details:**
- Key calls: `relational_verb`, `len`, `isinstance`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:166 (_relational_binding)`

### `_item_root`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:L189-L201`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py#L189-L201) (13 LOC)

```python
def _item_root(item: BoundConjunct) -> uuid.UUID | None
```

**Explanation:** comparator's/range-fold's chain, else `None`.

**Parameters:**
- `item`: `BoundConjunct`

**Returns:** `uuid.UUID | None` — the id of the variable *item* restricts — the owner of a binding, else the root of a

**Implementation Details:**
- Key calls: `isinstance`, `walk_chain`, `_relational_binding`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:141 (_subtree_indices)`

### `_is_clean_restriction`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:L204-L218`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py#L204-L218) (15 LOC)

```python
def _is_clean_restriction(item: BoundConjunct, subject: Variable) -> bool
```

**Explanation:** structure) always is; a comparator/range-fold is only when its value side does not reference the
outer *subject*, so a cross-correlation is left in the subject residual. Anything else is not
nested (conservative).

**Parameters:**
- `item`: `BoundConjunct`
- `subject`: `Variable`

**Returns:** `bool` — whether *item* is safe to nest — a relational binding (which defines deeper

**Implementation Details:**
- Key calls: `isinstance`, `references`, `_relational_binding`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:142 (_subtree_indices)`

## Classes

### Class `RelationalBindingFold`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:L46-L69`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py#L46-L69) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 2 test

A subject→entity relational binding collapsed with the entity's own restrictions.

Rendered as a subject-relative clause naming the entity with its restrictions nested
onto it (*"that is assigned to a Mission with priority greater than 2"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relation_hop` | `Attribute` | *(required)* | The subject's single relational-attribute hop (`robot.assigned_to`) whose verb names the clause. |
| `entity` | `Variable` | *(required)* | The secondary variable the relation introduces (the clause's object). |
| `nested` | `list[FoldNode]` | *(required)* | The entity's own conjuncts, transitively (removed from the subject's list); empty for a bare binding that only names the entity. |

*No methods defined directly on this class (pure data/enum/marker class).*
