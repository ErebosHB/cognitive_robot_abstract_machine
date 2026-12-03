[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.chain.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py) (181 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ChainAssembler`, realizing planned `MappedVariable` navigation chains into possessive/genitive chains (`PossessiveChain`), bare plural attributes, boolean predicative clauses (`'is operational'`), or open boolean alternatives (`'is either operational or not'`).

## Contents

- **Classes:** [`ChainAssembler`](#class-chainassembler) (7 methods)

## Classes

### Class `ChainAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L41-L181`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L41-L181) | **Bases:** `Assembler[MappedVariable, ChainPlan]` | **Class references:** 8 prod, 0 test

Render a `MappedVariable` chain into one of its surface forms.

The `ChainPlanner` decides the chain's content — its root, display path-parts, and
whether it ends in a boolean attribute. *Which* surface form to use is no longer decided here:
that choice lives in the grammar as guarded `MappedVariable` rules (plural-attribute /
boolean-predicative / possessive). This assembler is the shared rendering toolkit those rules
call: each form is a public method, and `realize` is the unguarded possessive default.

The forms are the possessive path *"the attribute of the Root"* (optionally pronominalised to
*"its …"* when the root is the current coreference subject), the predicative *"<navigation> is
[not] <attribute>"* for a boolean terminal, and the bare plural *"attributes of Roots"*.

>>> verbalize_expression(variable(Robot, []).battery)
'the battery of a Robot'

Reference: :cite:t:`gatt2009simplenlg` — surface realisation.

#### `ChainAssembler.realize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L63-L71`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L63-L71) (9 LOC)

```python
def realize(self, *, node: MappedVariable, plan: ChainPlan) -> VerbalizationFragment
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `MappedVariable` — The chain to render.
- `plan`: `ChainPlan` — The chain plan computed for *node*.

**Returns:** `VerbalizationFragment` — The possessive rendering — the unguarded default form.

**Implementation Details:**
- Key calls: `self.possessive`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`

#### `ChainAssembler.possessive`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L75-L93`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L75-L93) (19 LOC)

```python
def possessive(self, *, plan: ChainPlan) -> VerbalizationFragment
```

**Explanation:** >>> verbalize_expression(variable(Task, []).name)
'the name of a Task'

**Parameters:**
- `plan`: `ChainPlan` — The analysed chain.

**Returns:** `VerbalizationFragment` — The possessive path *"the attribute of the Root"*; for a variable root, deferred to the coreference pass as a `PossessiveChain` (it knows whether the root is the current discourse subject, for *"its …"*).

**Implementation Details:**
- Key calls: `possessive_path`, `isinstance`, `PossessiveChain`, `self._chain_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:71 (ChainAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:129 (PossessiveChainRule.build)`

#### `ChainAssembler.plural_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L95-L117`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L95-L117) (23 LOC)

```python
def plural_attribute(self, *, plan: ChainPlan) -> VerbalizationFragment
```

**Explanation:** >>> verbalize_expression(sum(variable(Robot, []).battery))
'the sum of batteries of Robots'

**Parameters:**
- `plan`: `ChainPlan` — The analysed chain (a single attribute on a variable — see `ChainPlan.is_single_variable_attribute`).

**Returns:** `VerbalizationFragment` — The bare plural *"attributes of Roots"*.

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_attribute`, `Prepositions.OF.as_fragment`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:63 (PluralChainAttributeRule.build)`

#### `ChainAssembler._chain_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L119-L129`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L119-L129) (11 LOC)

```python
def _chain_root(self, *, root: SymbolicExpression) -> VerbalizationFragment
```

**Explanation:** >>> verbalize_expression(variable(Mission, []).assigned_to)
'the Robot to which a Mission is assigned'

**Parameters:**
- `root`: `SymbolicExpression` — The chain root.

**Returns:** `VerbalizationFragment` — The noun phrase for the chain root. Recursed in `inline` position, so an entity root is dispatched to the inline-noun form and anything else renders normally — the chain assembler doesn't decide which, nor call the query assembler.

**Implementation Details:**
- Key calls: `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:85 (ChainAssembler.possessive)`

#### `ChainAssembler.boolean_predicative`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L131-L149`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L131-L149) (19 LOC)

```python
def boolean_predicative(self, *, plan: ChainPlan, negated: bool=False) -> VerbalizationFragment
```

**Explanation:** >>> verbalize_expression(variable(Robot, []).operational)
'a Robot is operational'

**Parameters:**
- `plan`: `ChainPlan` — The analysed chain (a boolean terminal — see `ChainPlan.is_boolean_terminal`).
- `negated`: `bool` = `False` — Whether to negate the predicative.

**Returns:** `VerbalizationFragment` — The predicative clause for the boolean attribute, in the form its field declares (or the shape heuristic infers): *"<navigation> has milk"* / *"is operational"* / *"produces milk"*, negated via do-support / copula suppletion.

**Implementation Details:**
- Key calls: `boolean_predicate_clause`, `resolve_boolean_predicate`, `self._boolean_navigation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:102 (BooleanAttributeChainRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:316 (BooleanPolarityTransform.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:606 (NotBooleanAttributeRule.build)`

#### `ChainAssembler.boolean_alternative`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L151-L163`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L151-L163) (13 LOC)

```python
def boolean_alternative(self, *, plan: ChainPlan) -> VerbalizationFragment
```

**Explanation:** >>> verbalize_expression(variable(Task, []).completed == variable(bool, [True, False]))
'a Task is either completed or not'

**Parameters:**
- `plan`: `ChainPlan` — The analysed boolean-terminal chain.

**Returns:** `VerbalizationFragment` — The unconstrained-boolean predicative *"<navigation> is either <attribute> or not"* — for a boolean attribute compared to a domain holding both `True` and `False` (the value is left open, so neither polarity is asserted).

**Implementation Details:**
- Key calls: `boolean_alternative_clause`, `resolve_boolean_predicate`, `self._boolean_navigation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:310 (BooleanPolarityTransform.render)`

#### `ChainAssembler._boolean_navigation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:L165-L181`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py#L165-L181) (17 LOC)

```python
def _boolean_navigation(self, *, plan: ChainPlan) -> tuple
```

**Explanation:** prefix and the terminal attribute node, shared by the predicative and the open-alternative
forms.

The prefix is the chain minus its boolean terminal, recursed through the standard grammar
(`terminal._child_`) rather than re-rendered here: it is itself a navigable referent, so
the recursion supplies its surface form (root *"a Mission"*, ordinal *"the first of …"*,
relational *"the Robot to which a Mission is assigned"*) and — crucially — pronominalises it
to the discourse subject (*"the Robot to which it is assigned"*) when one is in scope.

>>> verbalize_expression(variable(Worker, []).tasks[0].completed)
'the first task of a Worker is completed'

**Parameters:**
- `plan`: `ChainPlan`

**Returns:** `tuple` — `(navigation_fragment, terminal)` for a boolean-terminal chain — the navigation

**Implementation Details:**
- Key calls: `self.context.child`, `boolean_terminal_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:145 (ChainAssembler.boolean_predicative)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:161 (ChainAssembler.boolean_alternative)`
