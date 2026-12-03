[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.instantiated.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py) (236 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `InstantiatedAssembler`, verbalizing standalone `InstantiatedVariable` nodes as referring noun phrases (`'a <Type>, where the <field> of the <Type> is <value>[, such that <deferred>]'`). Coordinates `BindingScope` constraint frames and field-reference overrides so deferred constraints and sibling bindings refer cleanly to bound fields.

## Contents

- **Classes:** [`InstantiatedAssembler`](#class-instantiatedassembler) (6 methods)

## Classes

### Class `InstantiatedAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:L39-L236`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py#L39-L236) | **Bases:** `Assembler[InstantiatedVariable, InstantiatedPlan]` | **Class references:** 2 prod, 0 test

Realise an instantiated variable from its plan into *"a TypeName where the field of the
TypeName is … such that …"*.

It owns the order-dependent constraint-deferral handling: a binding's value must not be
rendered under a sibling binding's override, and the deferred constraints reference those
overrides.

Reference: :cite:t:`gatt2009simplenlg` — surface realisation.

>>> connection = variable(FixedConnection, [])
>>> verbalize_expression(inference(Drawer)(container=connection.parent, handle=connection.child))
'a Drawer, where the container of the Drawer is the parent of a FixedConnection, and the handle of the Drawer is the child of the FixedConnection'

#### `InstantiatedAssembler.realize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:L57-L90`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py#L57-L90) (34 LOC)

```python
def realize(self, *, node: InstantiatedVariable, plan: InstantiatedPlan) -> VerbalizationFragment
```

**Explanation:** Orchestrates verbalization of a standalone `InstantiatedVariable` as `'a <Type>, where <bindings>[, such that <deferred>]'`. Pushes a constraint frame onto `self.context.scope`, builds binding fragments and field-reference overrides via `self._bindings`, installs the overrides so deferred constraints can refer back to field bindings, pops deferred constraints into rendered fragments, and hands everything to `self._phrase`.

**Contract (Docstring):** Its contribution is the orchestration that yields the whole shown phrase: it opens a
constraint frame so sibling-override constraints can be deferred into the *"such that"* tail,
collects the *"where …"* bindings, then hands both to `_phrase`. With no deferred
constraints here the result is just *"a Drawer, where …"* with no *"such that"* tail.

>>> connection = variable(FixedConnection, [])
>>> verbalize_expression(inference(Drawer)(container=connection.parent, handle=connection.child))
'a Drawer, where the container of the Drawer is the parent of a FixedConnection, and the handle of the Drawer is the child of the FixedConnection'

**Parameters:**
- `node`: `InstantiatedVariable` — The instantiated variable.
- `plan`: `InstantiatedPlan` — The instantiated plan.

**Returns:** `VerbalizationFragment` — *"a TypeName, where the <field> of the TypeName is <value> …, such that <deferred>"*.

**Implementation Details:**
- Key calls: `self._phrase`, `self.context.child`, `self.context.scope.pop_constraint_frame`, `self.context.scope.binding_overrides.update`, `self._bindings`, `self.context.scope.push_constraint_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`

#### `InstantiatedAssembler._bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:L94-L126`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py#L94-L126) (33 LOC)

```python
def _bindings(self, *, plan: InstantiatedPlan, instantiated_type: type) -> tuple[list[VerbalizationFragment], dict[uuid.UUID, VerbalizationFragment]]
```

**Explanation:** Builds the `'the <field> of the <Type> is <value>'` binding clauses for each `plan.bindings` entry of an `InstantiatedVariable`. Pairs each `_field_reference`, `_copula`, and `_value` in a `PhraseFragment` and populates an `overrides` dictionary mapping `binding.value._id_` to `field_reference` so later clauses reuse the field name.

**Contract (Docstring):** Its contribution is the *"where"* clause body: it builds each *"the container of the Drawer is
the parent of a FixedConnection"* triple by joining a `_field_reference`, a
`_copula`, and a `_value`. It also records each field reference as an override so a
later binding can refer back to it, which is why both bindings appear side by side here.

>>> connection = variable(FixedConnection, [])
>>> verbalize_expression(inference(Drawer)(container=connection.parent, handle=connection.child))
'a Drawer, where the container of the Drawer is the parent of a FixedConnection, and the handle of the Drawer is the child of the FixedConnection'

**Parameters:**
- `plan`: `InstantiatedPlan`
- `instantiated_type`: `type`

**Returns:** `tuple[list[VerbalizationFragment], dict[uuid.UUID, VerbalizationFragment]]` — Every binding fragment and the field-reference overrides.

**Implementation Details:**
- Key calls: `self._field_reference`, `binding_fragments.append`, `PhraseFragment`, `self._copula`, `self._value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:76 (InstantiatedAssembler.realize)`

#### `InstantiatedAssembler._field_reference`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:L128-L150`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py#L128-L150) (23 LOC)

```python
def _field_reference(self, *, field_name: str, type_name: str, instantiated_type: type) -> VerbalizationFragment
```

**Explanation:** Drawer"*).

Its contribution is only the left side of each binding — the *"the container of the Drawer"*
and *"the handle of the Drawer"* possessives in the shown phrase; the *"is"* and the value
after them are supplied by `_copula` and `_value`.

>>> connection = variable(FixedConnection, [])
>>> verbalize_expression(inference(Drawer)(container=connection.parent, handle=connection.child))
'a Drawer, where the container of the Drawer is the parent of a FixedConnection, and the handle of the Drawer is the child of the FixedConnection'

**Parameters:**
- `field_name`: `str`
- `type_name`: `str`
- `instantiated_type`: `type`

**Returns:** `VerbalizationFragment` — *"the <field> of the <Type>"* — a single-hop possessive (*"the container of the

**Implementation Details:**
- Key calls: `possessive_path`, `PathStep`, `PhraseFragment`, `Articles.THE.as_fragment`, `RoleFragment.for_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:111 (InstantiatedAssembler._bindings)`

#### `InstantiatedAssembler._copula`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:L152-L161`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py#L152-L161) (10 LOC)

```python
def _copula(self, *, binding: BindingPlan) -> VerbalizationFragment
```

**Explanation:** field takes *"are"*).

>>> verbalize_expression(inference(Cabinet)(container=variable(Container, []), drawers=variable(Drawer, [])))
'a Cabinet, where the container of the Cabinet is a Container, and the drawers of the Cabinet are Drawers'

**Parameters:**
- `binding`: `BindingPlan`

**Returns:** `VerbalizationFragment` — *"is"* / *"are"* agreeing with the binding's plurality (the plural `drawers`

**Implementation Details:**
- Key calls: `Copulas.for_number`, `GrammaticalNumber.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:120 (InstantiatedAssembler._bindings)`

#### `InstantiatedAssembler._value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:L163-L177`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py#L163-L177) (15 LOC)

```python
def _value(self, *, binding: BindingPlan) -> VerbalizationFragment
```

**Explanation:** a FixedConnection"*).

Its contribution is only the right side of each binding — the *"the parent of a
FixedConnection"* / *"the child of the FixedConnection"* values after *"is"*; recursing
through `context.child` is what renders them as full chains rather than bare names.

>>> connection = variable(FixedConnection, [])
>>> verbalize_expression(inference(Drawer)(container=connection.parent, handle=connection.child))
'a Drawer, where the container of the Drawer is the parent of a FixedConnection, and the handle of the Drawer is the child of the FixedConnection'

**Parameters:**
- `binding`: `BindingPlan`

**Returns:** `VerbalizationFragment` — The binding's value expression, rendered in the binding's number (*"the parent of

**Implementation Details:**
- Key calls: `self.context.child`, `GrammaticalNumber.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:121 (InstantiatedAssembler._bindings)`

#### `InstantiatedAssembler._phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:L181-L236`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py#L181-L236) (56 LOC)

```python
def _phrase(self, *, node: InstantiatedVariable, type_name: str, binding_fragments: list[VerbalizationFragment], constraint_fragments: list[VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation:** Wraps an `InstantiatedVariable`'s head noun (`RoleFragment.for_variable`) together with appositive `', where <bindings>'` and optional `', such that <constraints>'` modifiers joined with `oxford_comma(..., pair_comma=True)`. Returns a referring `NounPhrase(referent_id=node._id_)` whose droppable modifiers let `CoreferenceProcessor` shorten subsequent mentions to `'the <Type>'`.

**Contract (Docstring):** phrase with its appositive clauses as droppable modifiers.

Its contribution is the envelope around the bindings: the *"a Drawer"* head plus the *",
where …"* (and, when present, *", such that …"*) appositive modifiers, joined with the
oxford comma seen between the two bindings. The modifiers are droppable, so a repeat mention
reduces to just *"the Drawer"*.

>>> connection = variable(FixedConnection, [])
>>> verbalize_expression(inference(Drawer)(container=connection.parent, handle=connection.child))
'a Drawer, where the container of the Drawer is the parent of a FixedConnection, and the handle of the Drawer is the child of the FixedConnection'

**Parameters:**
- `node`: `InstantiatedVariable`
- `type_name`: `str`
- `binding_fragments`: `list[VerbalizationFragment]`
- `constraint_fragments`: `list[VerbalizationFragment]`

**Returns:** `VerbalizationFragment` — *"a <type>, where <bindings>, such that <constraints>"* — the referring noun

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_variable`, `oxford_comma`, `Conjunctions.AND.as_fragment`, `modifiers.append`, `PhraseFragment`, `Punctuation.COMMA.as_fragment`, `Keywords.SUCH_THAT.as_fragment`, `Keywords.WHERE.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:85 (InstantiatedAssembler.realize)`
