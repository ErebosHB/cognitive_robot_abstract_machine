[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.query.rules`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py) (173 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 5 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Registers 5 `PhraseRule` dispatchers covering query and quantifier nodes (`TopLevelEntityRule`, `NestedEntityRule`, `SetOfRule`, `InlineEntityRule`, and `ResultQuantifierRule`) with `enters_query_scope` depth tracking so nested entities render as referring noun phrases rather than imperative `'Find'` commands.

## Contents

- **Classes:** [`TopLevelEntityRule`](#class-toplevelentityrule) (2 methods), [`NestedEntityRule`](#class-nestedentityrule) (2 methods), [`SetOfRule`](#class-setofrule) (1 methods), [`InlineEntityRule`](#class-inlineentityrule) (2 methods), [`ResultQuantifierRule`](#class-resultquantifierrule) (1 methods)

## Classes

### Class `TopLevelEntityRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L17-L49`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L17-L49) | **Bases:** `PhraseRule` | **Class references:** 2 prod, 0 test

Top-level Entity → imperative *"Find …"* (only at query_depth 0).

>>> verbalize_expression(an(entity(variable(Robot, []))))
'Find a Robot'

#### `TopLevelEntityRule.when`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L28-L37`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L28-L37) (10 LOC)

```python
def when(self, *, node: Entity, context: RuleContext) -> bool
```

**Explanation:** This is the decision that routes the entity to the imperative *"Find …"* surface rather than
the nested noun-phrase form — it is the outermost entity, so the result opens with the verb:

>>> verbalize_expression(an(entity(variable(Robot, []))))
'Find a Robot'

**Parameters:**
- `node`: `Entity` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` only for a top-level (query depth 0), non-inline entity.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.inference.rules.InferenceRuleRule.when`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py:43 (InferenceRuleRule.when)`

#### `TopLevelEntityRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L39-L49`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L39-L49) (11 LOC)

```python
def build(self, *, node: Entity, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** It produces the whole imperative sentence by delegating to the query assembler, which emits
the leading *"Find"* and weaves in the selection and its restrictions:

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

**Parameters:**
- `node`: `Entity` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — the imperative *"Find …"* form built by the query assembler.

**Implementation Details:**
- Key calls: `QueryAssembler(context=context).assemble`, `QueryAssembler`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.inference.rules.InferenceRuleRule.build`

### Class `NestedEntityRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L52-L91`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L52-L91) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Nested Entity → noun phrase (query_depth > 0); never emits *"Find"*.

>>> worker = variable(Worker, [])
>>> verbalize_expression(
...     an(entity(worker).where(contains(worker.tasks, an(entity(variable(Task, []))))))
... )
'Find a Worker whose tasks contains a Task'

#### `NestedEntityRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L65-L77`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L65-L77) (13 LOC)

```python
def when(self, *, node: Entity, context: RuleContext) -> bool
```

**Explanation:** This is the decision that routes the inner entity to the bare noun-phrase surface — being
nested, it contributes only the trailing *"a Task"* and never a second *"Find"*:

>>> worker = variable(Worker, [])
>>> verbalize_expression(
...     an(entity(worker).where(contains(worker.tasks, an(entity(variable(Task, []))))))
... )
'Find a Worker whose tasks contains a Task'

**Parameters:**
- `node`: `Entity` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` only for a nested (query depth > 0), non-inline entity.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `NestedEntityRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L79-L91`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L79-L91) (13 LOC)

```python
def build(self, *, node: Entity, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** For the nested entity it produces only the inner noun phrase *"a Task"*, leaving the outer
query to supply the surrounding *"Find a Worker whose tasks contains …"*:

>>> worker = variable(Worker, [])
>>> verbalize_expression(
...     an(entity(worker).where(contains(worker.tasks, an(entity(variable(Task, []))))))
... )
'Find a Worker whose tasks contains a Task'

**Parameters:**
- `node`: `Entity` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — the noun-phrase form built by the query assembler (never *"Find …"*).

**Implementation Details:**
- Key calls: `QueryAssembler(context=context).assemble_nested`, `QueryAssembler`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `SetOfRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L94-L115`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L94-L115) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

SetOf → *"Find v1 and v2 such that …"* (a search), or *"Report …"* / *"For each …
report …"* when the selection computes aggregates (a report).

>>> verbalize_expression(an(set_of(variable(Robot, []), variable(Task, []))))
'Find a Robot and a Task'

#### `SetOfRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L106-L115`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L106-L115) (10 LOC)

```python
def build(self, *, node: SetOf, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** It produces the whole set-of sentence by delegating to the query assembler, which here emits
*"Find"* followed by the coordinated selection *"a Robot and a Task"*:

>>> verbalize_expression(an(set_of(variable(Robot, []), variable(Task, []))))
'Find a Robot and a Task'

**Parameters:**
- `node`: `SetOf` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — the set-of form built by the query assembler.

**Implementation Details:**
- Key calls: `QueryAssembler(context=context).assemble_set_of`, `QueryAssembler`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `InlineEntityRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L118-L151`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L118-L151) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Entity in chain-root position → the inline-noun form (*"a Robot"*, no *"Find"*, its
WHERE deferred to the binding scope).

Selected when the fold recurses with `inline` — so the chain assembler just
recurses the root and the dispatch picks the form, rather than type-checking and
calling the query assembler by hand.

#### `InlineEntityRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L130-L140`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L130-L140) (11 LOC)

```python
def when(self, *, node: Entity, context: RuleContext) -> bool
```

**Explanation:** This is the decision that routes the entity to the inline-noun surface — sitting at the root
of the `.name` chain, it contributes only *"a Robot"*, so the chain reads *"the name of a
Robot"* rather than an imperative *"Find"* sentence:

>>> verbalize_expression(an(entity(variable(Robot, []))).name)
'the name of a Robot'

**Parameters:**
- `node`: `Entity` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` only when the fold recurses in inline (chain-root) position.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `InlineEntityRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L142-L151`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L142-L151) (10 LOC)

```python
def build(self, *, node: Entity, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** It produces only the chain-root noun *"a Robot"* (the *"the name of"* comes from the
enclosing attribute chain), with the entity's WHERE deferred to the binding scope:

>>> verbalize_expression(an(entity(variable(Robot, []))).name)
'the name of a Robot'

**Parameters:**
- `node`: `Entity` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — the inline-noun form *"a Robot"* (no *"Find"*; the entity's WHERE deferred).

**Implementation Details:**
- Key calls: `QueryAssembler(context=context).inline_noun`, `QueryAssembler`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `ResultQuantifierRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L154-L173`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L154-L173) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Transparent wrapper (An / The / …) → delegate to the child, forwarding the render
context (an `inline` chain root stays inline through the wrapper).

#### `ResultQuantifierRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:L162-L173`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py#L162-L173) (12 LOC)

```python
def build(self, *, node: ResultQuantifier, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** It adds no words of its own: the entire *"Find the unique Robot"* is produced by the wrapped
entity, and this method only passes the render context straight through:

>>> verbalize_expression(the(entity(variable(Robot, []))))
'Find the unique Robot'

**Parameters:**
- `node`: `ResultQuantifier` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — the child's fragment, forwarding the render context (the wrapper is transparent).

**Implementation Details:**
- Key calls: `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
