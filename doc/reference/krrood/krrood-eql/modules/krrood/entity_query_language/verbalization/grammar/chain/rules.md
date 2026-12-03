[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.chain.rules`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py) (129 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Registers three mutually exclusive `PhraseRule` classes for `MappedVariable` chains (`PluralChainAttributeRule`, `BooleanAttributeChainRule`, `PossessiveChainRule`) dispatched by specificity via `select`.

> **Module docstring:** Grammar rules for attribute / index / call chains — one guarded `PhraseRule` per
surface form, dispatched by `select`.

The guards are mutually exclusive, so at most one fires and no
ordering between them is needed: the precedence *"the bare-plural noun phrase wins over the
predicative"* lives in `krrood.entity_query_language.verbalization.grammar.chain.planner.ChainPlan.renders_as_plural_attribute`,
which both the plural and boolean rules consult. The guarded forms outrank the unguarded possessive
fallback; adding a chain form is a new guarded rule here, with no change to existing rules.

## Contents

- **Classes:** [`PluralChainAttributeRule`](#class-pluralchainattributerule) (2 methods), [`BooleanAttributeChainRule`](#class-booleanattributechainrule) (2 methods), [`PossessiveChainRule`](#class-possessivechainrule) (1 methods)

## Classes

### Class `PluralChainAttributeRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L30-L63`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L30-L63) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Plural single-attribute chain → bare plural *"attributes of Roots"*.

>>> verbalize_expression(sum(variable(Robot, []).battery))
'the sum of batteries of Robots'

#### `PluralChainAttributeRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L40-L51`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L40-L51) (12 LOC)

```python
def when(self, *, node: MappedVariable, context: RuleContext) -> bool
```

**Explanation:** Its contribution is the guard that admits this rule: `salary` over a plural `Employees`
variable is a plural single attribute, so this rule fires and the chain surfaces as the bare
plural *"salaries of Employees"* instead of the possessive fallback.

>>> verbalize_expression(count(variable(Employee, []).salary))
'the number of salaries of Employees'

**Parameters:**
- `node`: `MappedVariable` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` when the chain is a plural single attribute on a variable.

**Implementation Details:**
- Key calls: `plan.renders_as_plural_attribute`, `context.microplan.plan_for`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `PluralChainAttributeRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L53-L63`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L53-L63) (11 LOC)

```python
def build(self, *, node: MappedVariable, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Its contribution is the bare-plural surface itself: it builds the *"batteries of Robots"*
span seen inside *"the sum of …"*, pluralising both attribute and root rather than emitting a
single possessive.

**Parameters:**
- `node`: `MappedVariable` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The bare plural *"attributes of Roots"*.

**Implementation Details:**
- Key calls: `ChainAssembler(context=context).plural_attribute`, `ChainAssembler`, `context.microplan.plan_for`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `BooleanAttributeChainRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L66-L102`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L66-L102) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Boolean-terminal chain → predicative *"<navigation> is <attribute>"* (unless the
bare-plural attribute form takes precedence).

>>> verbalize_expression(variable(Task, []).completed)
'a Task is completed'

#### `BooleanAttributeChainRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L77-L90`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L77-L90) (14 LOC)

```python
def when(self, *, node: MappedVariable, context: RuleContext) -> bool
```

**Explanation:** Its contribution is the guard that admits this rule: `operational` is a boolean terminal and
not a bare-plural attribute, so this rule fires and the chain surfaces predicatively as *"a
Robot is operational"* rather than as a possessive.

>>> verbalize_expression(variable(Robot, []).operational)
'a Robot is operational'

**Parameters:**
- `node`: `MappedVariable` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` for a boolean-terminal chain that is not a bare-plural attribute.

**Implementation Details:**
- Key calls: `plan.renders_as_plural_attribute`, `context.microplan.plan_for`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `BooleanAttributeChainRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L92-L102`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L92-L102) (11 LOC)

```python
def build(self, *, node: MappedVariable, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Its contribution is the predicative surface itself: it builds the *"a Task is completed"*
sentence, turning the boolean terminal into an *"is <attribute>"* predicate rather than a
possessive noun phrase.

**Parameters:**
- `node`: `MappedVariable` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The predicative *"<navigation> is <attribute>"*.

**Implementation Details:**
- Key calls: `ChainAssembler(context=context).boolean_predicative`, `ChainAssembler`, `context.microplan.plan_for`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `PossessiveChainRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L105-L129`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L105-L129) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Any attribute / index / call chain → possessive path *"the attribute of the Root"*
(the unguarded fallback form).

>>> verbalize_expression(variable(Task, []).name)
'the name of a Task'

#### `PossessiveChainRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:L116-L129`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py#L116-L129) (14 LOC)

```python
def build(self, *, node: MappedVariable, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Its contribution is the possessive fallback surface: with no guarded form matching, it builds
the *"the battery of a Robot"* possessive path — the default when the chain is neither a
bare-plural attribute nor a boolean terminal.

>>> verbalize_expression(variable(Robot, []).battery)
'the battery of a Robot'

**Parameters:**
- `node`: `MappedVariable` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The possessive path *"the attribute of the Root"*.

**Implementation Details:**
- Key calls: `ChainAssembler(context=context).possessive`, `ChainAssembler`, `context.microplan.plan_for`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
