[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.inference.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py) (339 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `InferenceAssembler`, rendering a planned `RuleStructure` into an `'If <antecedents>, then there\'s a <Consequent> whose ...'` block while handling grouped/aggregated consequents (`_binding_value`, `_group_key_value`) and subject-restricted antecedents.

## Contents

- **Classes:** [`InferenceAssembler`](#class-inferenceassembler) (10 methods)

## Classes

### Class `InferenceAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L47-L339`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L47-L339) | **Bases:** `Assembler[Entity, RuleStructure]` | **Class references:** 2 prod, 0 test

Realise the IF/THEN block from a rule structure.

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer).where(connection.parent == variable(Container, [])))
"If there's a FixedConnection whose parent is a Container, then there's a Drawer whose container is the parent of the FixedConnection, and whose handle is the child of the FixedConnection"

Reference: :cite:t:`gatt2009simplenlg` — surface realisation.

#### `InferenceAssembler.realize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L62-L84`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L62-L84) (23 LOC)

```python
def realize(self, *, node: Entity, plan: RuleStructure) -> VerbalizationFragment
```

**Explanation:** Its contribution is the two-block skeleton: it pairs the *"If"* header over
`_if_items` with the *"then"* header over `_then_items`, so the whole class
example is exactly one *"If …, then …"* construction.

**Parameters:**
- `node`: `Entity` — The inference-rule query.
- `plan`: `RuleStructure` — The IF/THEN rule structure.

**Returns:** `VerbalizationFragment` — *"If <antecedents…>, then <consequent…>"* — the two-block IF/THEN form.

**Implementation Details:**
- Key calls: `BlockFragment`, `Keywords.IF.as_fragment`, `self._if_items`, `Keywords.THEN.as_fragment`, `self._then_items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`

#### `InferenceAssembler._number`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L87-L97`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L87-L97) (11 LOC)

```python
@staticmethod
def _number(*, antecedent: AntecedentInformation) -> GrammaticalNumber
```

**Explanation:** >>> aggregated = AntecedentInformation(root=None, variable=None, type_name='Drawer',
...     aggregation_status=AggregationStatus.AGGREGATED)
>>> InferenceAssembler._number(antecedent=aggregated).name
'PLURAL'

**Parameters:**
- `antecedent`: `AntecedentInformation`

**Returns:** `GrammaticalNumber` — The grammatical number of an antecedent — plural if and only if aggregated.

**Implementation Details:**
- Key calls: `GrammaticalNumber.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:150 (InferenceAssembler._antecedent)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:187 (InferenceAssembler._antecedent_intro)`

#### `InferenceAssembler._if_items`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L101-L126`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L101-L126) (26 LOC)

```python
def _if_items(self, *, structure: RuleStructure) -> list[VerbalizationFragment]
```

**Explanation:** Builds the list of antecedent fragments placed under the `'If'` header of an inference rule verbalization. Renders each entry in `structure.primary_antecedents` via `self._antecedent(...)`, appends any `structure.unmatched_conditions` via `self.context.child(...)`, and falls back to `[Keywords.TRUE.as_fragment()]` when an inference rule has no conditions.

**Contract (Docstring):** Its contribution is the body of the IF clause: it produces every *"there's a FixedConnection
whose parent is a Container"* item that the *"If"* header then sits above, which is why the
shown sentence opens with exactly those antecedents.

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer).where(
...     connection.parent == variable(Container, []))).startswith(
...     "If there's a FixedConnection whose parent is a Container")
True

**Parameters:**
- `structure`: `RuleStructure`

**Returns:** `list[VerbalizationFragment]` — One item per antecedent — *"there's a <Type> whose …, and …"* — plus any unmatched conditions; *"true"* when there are none.

**Implementation Details:**
- Key calls: `Keywords.TRUE.as_fragment`, `self.context.child`, `self._antecedent`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:77 (InferenceAssembler.realize)`

#### `InferenceAssembler._antecedent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L128-L168`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L128-L168) (41 LOC)

```python
def _antecedent(self, *, antecedent: AntecedentInformation) -> VerbalizationFragment
```

**Explanation:** Renders a single `AntecedentInformation` entry for an inference rule's `IF` clause as an existential introduction woven with its subject restrictions. Builds the intro via `self._antecedent_intro`, returns it directly when unconditioned, or runs `as_subject_restrictions(...)` with `_number(antecedent)` to attach inline modifiers to the header and emit `whose` and `'such that <residual>'` items inside a `BlockFragment(bulleted_header=False)`.

**Contract (Docstring):** the intro woven with its conditions by the shared restriction machinery (the same per-clause
*"whose"* / *"such that …"* form a query selection uses). Inline / in paragraph this reads
*"there's a <Type> whose a, and whose b"*; in hierarchical each condition is its own sub-point.

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> "there's a FixedConnection whose parent is a Container" in verbalize_expression(
...     entity(drawer).where(connection.parent == variable(Container, [])))
True

**Parameters:**
- `antecedent`: `AntecedentInformation`

**Returns:** `VerbalizationFragment` — The antecedent's existential intro as a head line with its conditions beneath it —

**Implementation Details:**
- Key calls: `BlockFragment`, `items.append`, `PhraseFragment`, `Keywords.SUCH_THAT.as_fragment`, `as_subject_restrictions`, `self._number`, `self._antecedent_intro`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:119 (InferenceAssembler._if_items)`

#### `InferenceAssembler._antecedent_intro`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L170-L191`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L170-L191) (22 LOC)

```python
def _antecedent_intro(self, *, antecedent: AntecedentInformation) -> VerbalizationFragment
```

**Explanation:** Its contribution is only the leading *"there's a FixedConnection"* noun phrase of the shown
antecedent; the *"whose parent is a Container"* restriction that follows is woven on by
`_antecedent`, not here.

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer).where(
...     connection.parent == variable(Container, []))).startswith("If there's a FixedConnection")
True

**Parameters:**
- `antecedent`: `AntecedentInformation`

**Returns:** `VerbalizationFragment` — *"there's a <Type>"* / *"there are <Types>"* — the antecedent's existential intro.

**Implementation Details:**
- Key calls: `ExistentialPhrase.for_number(number=self._number(antecedent=antecedent)).build_phrase`, `ExistentialPhrase.for_number`, `self._number`, `self._antecedent_referent_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:143 (InferenceAssembler._antecedent)`

#### `InferenceAssembler._antecedent_referent_id`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L194-L217`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L194-L217) (24 LOC)

```python
@staticmethod
def _antecedent_referent_id(*, antecedent: AntecedentInformation) -> uuid.UUID | None
```

**Explanation:** The shared referent lets the THEN clause refer back to the antecedent (*"the
FixedConnection"*):

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer).where(
...     connection.parent == variable(Container, []))).count("FixedConnection")
3

**Parameters:**
- `antecedent`: `AntecedentInformation`

**Returns:** `uuid.UUID | None` — The antecedent's canonical referent id — the selected variable for an entity root, else the root's own id (matching the variable the THEN-clause chains reference).

**Implementation Details:**
- Key calls: `isinstance`, `root.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:190 (InferenceAssembler._antecedent_intro)`

#### `InferenceAssembler._then_items`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L221-L258`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L221-L258) (38 LOC)

```python
def _then_items(self, *, structure: RuleStructure) -> list[VerbalizationFragment]
```

**Explanation:** Builds the `THEN` clause items for an inference rule consequent. Creates an existential intro (`'there\'s a <Consequent>'`) via `ExistentialPhrase.for_number(SINGULAR).build_phrase`, wraps each entry of `structure.consequent_bindings` as `'whose <binding_predicate>'`, and bundles them into a `BlockFragment` joined with `'and'` (or returns `[intro]` alone when no field bindings are specified).

**Contract (Docstring):** field binding prefixed by its own *"whose"* (the same form a query subject restriction uses):
*"whose <field> is <value>, and whose …"* inline / in paragraph, sub-points in hierarchical.

Its contribution is the entire span beneath the *"then"* header: the *"there's a Drawer"*
intro plus the per-field *"whose container is …, and whose handle is …"* bindings, which is
why every consequent field reads with its own repeated *"whose"* in the result.

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> "then there's a Drawer whose container is the parent of the FixedConnection" in (
...     verbalize_expression(entity(drawer).where(connection.parent == variable(Container, []))))
True

**Parameters:**
- `structure`: `RuleStructure`

**Returns:** `list[VerbalizationFragment]` — The consequent as a single entry — *"there's a <Consequent>"* head line with each

**Implementation Details:**
- Key calls: `BlockFragment`, `Conjunctions.AND.as_fragment`, `PhraseFragment`, `Keywords.WHOSE.as_fragment`, `self._binding_predicate`, `ExistentialPhrase.for_number(number=GrammaticalNumber.SINGULAR).build_phrase`, `ExistentialPhrase.for_number`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:81 (InferenceAssembler.realize)`

#### `InferenceAssembler._binding_predicate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L260-L278`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L260-L278) (19 LOC)

```python
def _binding_predicate(self, *, binding: ConsequentBinding) -> VerbalizationFragment
```

**Explanation:** shared *"whose"* envelope is added once by `_then_items`).

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> "handle is the child of the FixedConnection" in verbalize_expression(
...     entity(drawer).where(connection.parent == variable(Container, [])))
True

**Parameters:**
- `binding`: `ConsequentBinding`

**Returns:** `VerbalizationFragment` — The bare *"<field> is/are <value>"* predicate for one consequent binding (the

**Implementation Details:**
- Key calls: `ConditionAssembler(context=self.context).attribute_predicate`, `ConditionAssembler`, `self._binding_value`, `GrammaticalNumber.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:244 (InferenceAssembler._then_items)`

#### `InferenceAssembler._binding_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L280-L313`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L280-L313) (34 LOC)

```python
def _binding_value(self, *, binding: ConsequentBinding) -> VerbalizationFragment
```

**Explanation:** Selects the surface form of a single `ConsequentBinding`'s right-hand value inside an inference rule consequent. Emits `'the <plural value>'` when `is_plural_field` and `AggregationStatus.AGGREGATED` both hold, bare plural rendering for non-aggregated plural fields, `self._group_key_value(...)` for `AggregationStatus.GROUP_KEY`, and plain `self.context.child(...)` otherwise.

**Contract (Docstring):** Its contribution is choosing which of those forms the value takes: here the grouped query
makes the plural `drawers` binding aggregated, so it picks the *"the Drawers"* form seen
after *"drawers are"* rather than a bare plural or the plain rendering.

>>> from krrood.entity_query_language.factories import inference
>>> container = variable(Container, [])
>>> cabinet = inference(Cabinet)(container=container, drawers=variable(Drawer, []))
>>> verbalize_expression(entity(cabinet).grouped_by(container))
"If true, then there's a Cabinet whose container is a Container, and whose drawers are the Drawers"

**Parameters:**
- `binding`: `ConsequentBinding`

**Returns:** `VerbalizationFragment` — The binding's value: *"the <plural chain>"* (aggregated), bare plural, the group-key *"common …"* phrase, or the plain rendering.

**Implementation Details:**
- Key calls: `self.context.child`, `self._group_key_value`, `PhraseFragment`, `Articles.THE.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:277 (InferenceAssembler._binding_predicate)`

#### `InferenceAssembler._group_key_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:L315-L339`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py#L315-L339) (25 LOC)

```python
def _group_key_value(self, *, expression: SymbolicExpression) -> VerbalizationFragment
```

**Explanation:** Formats a `GROUP BY` key referenced in an inference consequent as `'the common <field> of the <Roots>'` (`GroupKeyPhrases.COMMON_OF.build_phrase`). Inspects `walk_chain(expression)`: if the group key is a bare variable rather than an attribute chain on a `Variable`, it bypasses the `'common ...'` phrasing and falls back to plain `self.context.child(node=expression)`.

**Contract (Docstring):** Its contribution here is the guard, not the *"common …"* phrase: the group key is a bare
`Container` variable rather than an attribute chain, so the method falls back to the plain
rendering, which is why the binding reads *"container is a Container"* and not *"the common
… of …"*.

>>> from krrood.entity_query_language.factories import inference
>>> container = variable(Container, [])
>>> cabinet = inference(Cabinet)(container=container, drawers=variable(Drawer, []))
>>> "container is a Container" in verbalize_expression(entity(cabinet).grouped_by(container))
True

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `VerbalizationFragment` — *"the common <field> of the <Roots>"* — a binding that refers to a GROUP BY key.

**Implementation Details:**
- Key calls: `GroupKeyPhrases.COMMON_OF.build_phrase`, `list`, `reversed`, `build_path_parts`, `FallbackNouns.ENTITY.name_of`, `isinstance`, `self.context.child`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:312 (InferenceAssembler._binding_value)`
