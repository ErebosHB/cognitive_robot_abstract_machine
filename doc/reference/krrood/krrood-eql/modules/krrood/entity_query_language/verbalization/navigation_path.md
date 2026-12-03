[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.navigation_path`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py) (216 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 3 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Translates `MappedVariable` chains into structured `PathStep` and `RelationStep` hop descriptors (`build_path_parts`, `_is_scalar_value`, `_append_index`). Recognizes relational verb attributes, folds integer subscripts onto collection attributes, and skips transparent `Call`/`Flatten` steps.

> **Module docstring:** The hops of an attribute navigation chain, as the data a possessive is read out from.

## Contents

- **Top-Level Functions:** [`build_path_parts`](#build_path_parts), [`_is_scalar_value`](#_is_scalar_value), [`_append_index`](#_append_index)
- **Classes:** [`RelationStep`](#class-relationstep) (0 methods), [`PathStep`](#class-pathstep) (2 methods)

## Top-Level Functions

### `build_path_parts`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:L114-L183`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py#L114-L183) (70 LOC)

```python
def build_path_parts(chain: list[MappedVariable], relation_verb: Callable[[str], RelationVerb | None] | None=None) -> list[PathStep]
```

**Explanation:** Translates a walked `MappedVariable` chain (innermost-first) into an ordered list of `PathStep` hops for possessive and relative-clause rendering. Converts `Attribute` nodes (flagging relational verbs into `RelationStep` when `relation_verb` matches and recording `_is_scalar_value`), folds integer `Index` steps into preceding attributes via `_append_index`, and skips `Call` and non-`SingleValueMapping` (`Flatten`) nodes whose parent step already named the path.

**Contract (Docstring):** Convert a walked chain into `PathStep` hops.

Hop rules:

* `Attribute` nodes appear as the attribute name, linked to their source reference. When
  *relation_verb* recognises the name as a verb relation (returns its split verb), the hop is
  flagged relational, so it renders as a relative clause instead of a genitive.
* An integer `Index` node folds its ordinal (`0` → `"first"`) into the collection attribute
  it subscripts, which singularizes: *"the first task of …"* rather than *"the first of the tasks
  of …"* or a raw subscript (`"tasks[0]"`). An index that does not follow a plain attribute
  (e.g. on a call result) stays a standalone ordinal hop. Non-integer keys keep the `"[key]"`
  bracket form.
* `Call` nodes name no hop of their own: the attribute hop before them already names the
  method, so *"the collision of a Body"* rather than *"the () of the collision of a Body"*.
* Nodes that are not a `SingleValueMapping` are skipped.

>>> from krrood.entity_query_language.core.expression_structure import walk_chain
>>> chain, _ = walk_chain(variable(BankTransaction, []).amount_details.amount)
>>> [step.name for step in build_path_parts(chain)]
['amount_details', 'amount']

**Parameters:**
- `chain`: `list[MappedVariable]` — Innermost-first chain list (nearest the root first).
- `relation_verb`: `Callable[[str], RelationVerb | None] | None` = `None` — Optional name → split-verb recogniser, injected so this module stays decoupled from the grammar's recognizers; `None` disables relational rendering.

**Returns:** `list[PathStep]` — Ordered list of `PathStep`, innermost hop first.

**Implementation Details:**
- Key calls: `isinstance`, `relation_verb`, `RelationStep`, `parts.append`, `PathStep`, `SourceReference.for_attribute`, `_is_scalar_value`, `_append_index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:109 (ChainPlanner.plan)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:335 (InferenceAssembler._group_key_value)`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:64 (<module>)`, `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:68 (<module>)`, `test/krrood_test/test_eql/test_verbalization/test_method_call_chains.py:70 (test_a_call_names_no_hop_of_its_own)`

### `_is_scalar_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:L186-L193`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py#L186-L193) (8 LOC)

```python
def _is_scalar_value(value_type: type | None) -> bool
```

**Explanation:** (an entity is a dataclass and reads as an owner, not a distributable value).

>>> _is_scalar_value(int), _is_scalar_value(Robot), _is_scalar_value(None)
(True, False, False)

**Parameters:**
- `value_type`: `type | None`

**Returns:** `bool` — `True` when *value_type* is an atomic scalar — a primitive value, not an entity

**Implementation Details:**
- Key calls: `is_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:171 (build_path_parts)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:213 (_append_index)`

### `_append_index`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:L196-L216`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py#L196-L216) (21 LOC)

```python
def _append_index(parts: list[PathStep], node: Index) -> None
```

**Explanation:** Fold an integer index into the plain attribute hop it subscripts (*"the first task"*), else
append it as a standalone hop.

An integer index selects one element of the preceding collection attribute, so its ordinal folds
into that hop and the noun singularizes. When the index does not follow a plain attribute (e.g.
a call result) it becomes a standalone ordinal hop; a non-integer key keeps the `"[key]"` form.

**Parameters:**
- `parts`: `list[PathStep]`
- `node`: `Index`

**Returns:** `None`

**Implementation Details:**
- Key calls: `parts.append`, `PathStep`, `replace`, `_is_scalar_value`, `isinstance`, `repr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:175 (build_path_parts)`

## Classes

### Class `RelationStep`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:L30-L59`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py#L30-L59) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 2 test

The data a *relational* hop renders from — the related type (the relative clause's head
noun), the verb split into participle + preposition (so the preposition pied-pipes before
*"which"*), and the owner class (for the verb's source link).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value_type` | `type \| None` | *(required)* | The hop's value type — the head noun of the relative clause (*"the Robot"*). |
| `owner_class` | `type` | *(required)* | The attribute's owner class — supplies the verb's source link. |
| `participle` | `str` | *(required)* | The past-participle verb word(s) (*"assigned"*) — the *"… is assigned"* tail. |
| `preposition` | `str` | *(required)* | The trailing preposition (*"to"*) — pied-piped to *"to which …"*. |
| `referent_id` | `uuid.UUID \| None` | `None` | The navigated value node's id. The relative clause is a *referring* expression for that entity, so a repeat mention of the same navigation reduces to a bare *"the <Type>"* (coreference) rather than repeating the whole *"the Robot to which it is assigned"*; `None` disables it. |
| `is_agentive` | `bool` | `False` | `True` for an agentive relation (preposition *"by"*), read in the active voice (*"the Person who owns a Book"*) instead of the passive relative clause (*"the Person by which a Book is owned"*). |
| `active_verb` | `str` | `''` | The active present verb (*"owns"*) used for the active-voice reading of an agentive relation; unused for a non-agentive relation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PathStep`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:L63-L111`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py#L63-L111) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 31 prod, 5 test

One hop of a navigation chain — a display name and the source reference it links to.

Replaces a bare `(name, source_reference)` tuple so the two halves are named (`.name` /
`.source_reference`) rather than positional.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The display text for this hop (e.g. `"amount"`, `"[0]"`). |
| `source_reference` | `SourceReference \| None` | `None` | The attribute's source reference, or `None` for composite / index hops. |
| `relation` | `RelationStep \| None` | `None` | When set, this hop is a *relation* named as a verb (`assigned_to`) and renders as a relative clause *"the <Type> which <owner> is <verb-phrase>"* instead of the genitive *"the <attr> of <owner>"*; `None` for a plain noun hop. |
| `is_scalar_value` | `bool` | `False` | `True` when this hop's value is an atomic scalar (a number / string / date), not an entity. A scalar leaf possessed by a plural subject distributes (*"their salaries"*); an entity owner of further structure does not (*"the begin and end of their period"*). |
| `index` | `int \| None` | `None` | The sequence index this hop selects, counted from the end when negative; `None` for a hop that selects no element. On a plain attribute hop the collection noun singularizes and takes the ordinal (*"the first task"* rather than *"the first of the tasks"*). |

#### `PathStep.is_plain_attribute`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:L93-L97`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py#L93-L97) (5 LOC)

```python
@property
def is_plain_attribute(self) -> bool
```

**Explanation:** attribute and is not a relative-clause relation, so an integer index can fold its ordinal
into it (*"the first task"*).

**Returns:** `bool` — `True` when this hop is a plain genitive attribute — it links to a source

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:84 (indexed_noun)`

#### `PathStep.is_relation`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:L100-L111`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py#L100-L111) (12 LOC)

```python
@property
def is_relation(self) -> bool
```

**Explanation:** >>> from krrood.entity_query_language.core.expression_structure import walk_chain
>>> from krrood.entity_query_language.verbalization.relational_attributes import relational_verb
>>> chain, _ = walk_chain(variable(Mission, []).assigned_to)
>>> build_path_parts(chain, relational_verb)[0].is_relation
True
>>> build_path_parts(walk_chain(variable(Robot, []).battery)[0])[0].is_relation
False

**Returns:** `bool` — `True` when this hop renders as a relative clause rather than a genitive.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:282 (_extend_hop)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:343 (_pronominal_first_hop)`
