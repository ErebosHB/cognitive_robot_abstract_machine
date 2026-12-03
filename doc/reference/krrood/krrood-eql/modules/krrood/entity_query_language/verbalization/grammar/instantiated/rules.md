[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.instantiated.rules`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py) (99 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Registers the two `PhraseRule` handlers for `InstantiatedVariable`: `InstantiatedVariableRule` (defaulting to `InstantiatedAssembler`) and the higher-specificity guarded `InstantiatedVerbalizableRule` (invoking `_verbalization_fragment_` with `RenderedFields` for `Predicate` and `SymbolicFunction` callables).

## Contents

- **Classes:** [`InstantiatedVariableRule`](#class-instantiatedvariablerule) (1 methods), [`InstantiatedVerbalizableRule`](#class-instantiatedverbalizablerule) (2 methods)

## Classes

### Class `InstantiatedVariableRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py:L24-L50`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py#L24-L50) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

*"a TypeName where the field of the TypeName is … such that …"*.

#### `InstantiatedVariableRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py:L31-L50`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py#L31-L50) (20 LOC)

```python
def build(self, *, node: InstantiatedVariable, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** noun phrase, built by the `InstantiatedAssembler`.

Its contribution is selecting the generic decomposed surface for a *non-predicate*
constructed entity: with no verbalization fragment on `Drawer`, this fallback rule fires
and delegates to the assembler, which is why the result is the long *"a Drawer, where …"*
form. A `Verbalizable` predicate, by contrast, is *required* to supply a fragment —
reaching this rule without one is an error, not a name-based fallback.

>>> connection = variable(FixedConnection, [])
>>> verbalize_expression(inference(Drawer)(container=connection.parent, handle=connection.child))
'a Drawer, where the container of the Drawer is the parent of a FixedConnection, and the handle of the Drawer is the child of the FixedConnection'

**Parameters:**
- `node`: `InstantiatedVariable` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The instantiated variable's *"a TypeName, where the field of the TypeName is …"*

**Implementation Details:**
- Key calls: `InstantiatedAssembler(context=context).assemble`, `InstantiatedAssembler`, `isinstance`, `issubclass`, `PredicateFragmentRequiredError`
- Raises: `PredicateFragmentRequiredError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `InstantiatedVerbalizableRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py:L53-L99`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py#L53-L99) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

An InstantiatedVariable whose type builds its own verbalization
`VerbalizationFragment`.

#### `InstantiatedVerbalizableRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py:L61-L72`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py#L61-L72) (12 LOC)

```python
def when(self, *, node: InstantiatedVariable, context: RuleContext) -> bool
```

**Explanation:** over the generic *"a TypeName, where …"* form.

Its contribution is the guard that admits this rule: `IsReachable` supplies a fragment, so
this rule wins and the example renders as *"a Location is reachable for a Robot"* instead
of the generic decomposed phrase. `build` then assembles that fragment.

>>> verbalize_expression(inference(IsReachable)(location=variable(Location, []), body=variable(Robot, [])))
'a Location is reachable for a Robot'

**Parameters:**
- `node`: `InstantiatedVariable` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` when *node*'s type supplies a verbalization fragment, selecting this rule

**Implementation Details:**
- Key calls: `InstantiatedPlanner.has_fragment`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `InstantiatedVerbalizableRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py:L74-L99`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py#L74-L99) (26 LOC)

```python
def build(self, *, node: InstantiatedVariable, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Grammar rule realizing an `InstantiatedVariable` whose `_factory_` implements `Verbalizable._verbalization_fragment_` (such as `Predicate` and `Triple` subclasses). Renders every child variable into a `RenderedFields` mapping, invokes `node._factory_._verbalization_fragment_(fields=fields)`, and validates that the return value is a `VerbalizationFragment` (raising `NonFragmentPredicateError` otherwise).

**Contract (Docstring):** (*"a Location is reachable for a Robot"*).

The type composes the surface from the shared vocabulary, so the result is a structured
fragment that flows through the remaining passes (coreference, determiner, morphology) — not
an opaque string blob — which is why a wrapping `Not` can negate it inline.

>>> verbalize_expression(inference(IsReachable)(location=variable(Location, []), body=variable(Robot, [])))
'a Location is reachable for a Robot'

**Parameters:**
- `node`: `InstantiatedVariable` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — the type's verbalization fragment, built from its rendered field fragments

**Implementation Details:**
- Key calls: `isinstance`, `NonFragmentPredicateError`, `node._factory_._verbalization_fragment_`, `RenderedFields`, `context.child`, `node._child_variables_.items`
- Raises: `NonFragmentPredicateError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
