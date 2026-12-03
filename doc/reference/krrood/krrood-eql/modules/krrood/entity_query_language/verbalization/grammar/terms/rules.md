[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.terms.rules`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py) (298 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Defines term-level `PhraseRule` classes (`VariableRule`, `LiteralRule`, `ExternalVariableRule`). Renders typed variables as referring `NounPhrase`s (or bounded enum/primitive candidate lists `'one of ...'` in value position), unwraps untyped `ExpressionDomain` variables, and formats concrete domain object literals as `'a specific <Type> with <id_field> <value>'`.

> **Module docstring:** The phrase rules that verbalize the terms of a query, such as variables, literals and
flattened collections.

## Contents

- **Classes:** [`VariableRule`](#class-variablerule) (3 methods), [`LiteralRule`](#class-literalrule) (5 methods), [`ExternalVariableRule`](#class-externalvariablerule) (1 methods)

## Classes

### Class `VariableRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L65-L154`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L65-L154) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

*"a/an Robot"* (first mention) or *"the Robot"* (subsequent) — a determiner-
distinguished form (*"another Robot"* / *"a second Robot"*) when its noun is shared
with another referent is decided later, by the coreference pass.

>>> verbalize_expression(variable(Robot, []))
'a Robot'

#### `VariableRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L77-L109`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L77-L109) (33 LOC)

```python
def build(self, *, node: Variable, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Grammar rule turning a `Variable` AST node into a `VerbalizationFragment`. Unwraps untyped `ExpressionDomain` variables directly to their underlying expression, checks `_domain_choice` in value position for small enum/primitive sets (`'one of ...'`), delegates plural renderings to `_plural`, and otherwise queries `context.refer.noun_for_parts` to construct a referring `NounPhrase` (including union `additional_heads` when present) tagged with `referent_id=node._id_`.

**Contract (Docstring):** >>> verbalize_expression(variable_from(variable(Worker, []).tasks))
'the tasks of a Worker'

**Parameters:**
- `node`: `Variable` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The variable noun phrase (*"a Robot"* / *"the Robot"*), or, for a variable given no type over an expression, the expression's rendering.

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_type`, `RoleFragment.for_variable`, `context.refer.noun_for_parts`, `self._plural`, `self._domain_choice`, `isinstance`, `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

#### `VariableRule._domain_choice`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L112-L136`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L112-L136) (25 LOC)

```python
@staticmethod
def _domain_choice(*, node: Variable, context: RuleContext) -> VerbalizationFragment | None
```

**Explanation:** Checks whether a `Variable` in value position has an `Enum` or primitive value type (`_PRIMITIVE_VALUE_TYPES`) with a small bounded domain (reading up to `MAX_SET_MEMBERS + 1` elements via `itertools.islice`). Returns `one_of(...)` over literal fragments (`"one of 'Sales' or 'Eng'"`), or `None` for entity types or unbounded sets so the caller falls back to a noun phrase.

**Contract (Docstring):** In value position, a domain-constrained value-type variable says its candidate set —
*"one of OPTION_A, OPTION_B, or OPTION_C"* (an enum) / *"one of 1, or 2"* (a primitive), or
just the value for a singleton domain. `None` (use the type-name noun) unless the type is
an `enum` / primitive value type and its domain is a small, bounded set — an entity type's
domain is the inferred population and is never listed.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(entity(employee).where(employee.department == variable(str, ["Sales", "Eng"]))))
"Find an Employee whose department is one of 'Sales' or 'Eng'"

**Parameters:**
- `node`: `Variable` — The variable in value position.
- `context`: `RuleContext` — The per-node context (for value lexicalisation).

**Returns:** `VerbalizationFragment | None` — The candidate-set fragment, or `None` to fall back to the noun form.

**Implementation Details:**
- Key calls: `one_of`, `RoleFragment.for_literal`, `itertools.islice`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:89 (VariableRule.build)`

#### `VariableRule._plural`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L139-L154`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L139-L154) (16 LOC)

```python
@staticmethod
def _plural(*, node: Variable, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Bare plural variable noun phrase (*"Robots"*); the determiner phase drops the
article and the morphology pass inflects the head.

>>> verbalize_expression(count(variable(Robot, [])))
'the number of Robots'

**Parameters:**
- `node`: `Variable`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — Returns `NounPhrase(head=RoleFragment.for_variable(label=context.refer.head_noun_of(variable=node), expression=node), number=GrammaticalNumber.PLURAL, definiteness=Definiteness.INDEFINITE, `.

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_variable`, `context.refer.head_noun_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:93 (VariableRule.build)`

### Class `LiteralRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L157-L280`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L157-L280) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

A literal value (e.g. `42`, `"hello"`, `True`), or *"a specific <Type>"* for a
concrete object literal — we mean its identity, and its `repr` can be arbitrarily
large.

>>> verbalize_expression(variable(Robot, []).battery == 42)
'the battery of a Robot is 42'

#### `LiteralRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L169-L189`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L169-L189) (21 LOC)

```python
def build(self, *, node: Literal, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** A bare class used as a value renders as a linked type reference, and a tuple of classes as a
coordinated value (*"Robot and Task"*, each linked). A tuple is a *value* here — reading it
as a membership set (*"one of …"*) is the consuming predicate's call (see
`HasTypes._verbalization_fragment_`), not the literal's, so an equality
`x == (Robot, Task)` is not mis-read as membership.

**Parameters:**
- `node`: `Literal` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The literal value, or *"a specific <Type>"* for a concrete object literal.

**Implementation Details:**
- Key calls: `RoleFragment.for_literal`, `oxford_comma`, `RoleFragment.for_type`, `Conjunctions.AND.as_fragment`, `type_members`, `isinstance`, `is_concrete_object_literal`, `self._concrete_object`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

#### `LiteralRule._concrete_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L191-L229`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L191-L229) (39 LOC)

```python
def _concrete_object(self, *, node: Literal, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Renders a concrete domain-object `Literal` as `'a specific <Type> [with <id_field> <val> ...]'` rather than dumping a verbose `repr`. Queries `self._identifying_fields(value)` (checking `GrammarMetadata.is_identifying_field` and conventional ID fields), builds a `'with ...'` modifier list when identifying fields exist, and returns an indefinite `NounPhrase` with `pre_head=Specificity.SPECIFIC`.

**Contract (Docstring):** huge) repr — qualified by its identifying field(s) when any are known (*"a specific Body with
name 'door'"*). The fields are those marked with `GrammarMetadata.is_identifying_field`,
else the first present `conventional identity field`.

This method builds the whole *"a specific Robot with name 'R2D2'"* noun phrase — the
identity head plus the qualifying detail `_identifying_fields` supplies:

>>> robot = variable(Robot, [])
>>> verbalize_expression(a(entity(robot).where(robot == Robot(name="R2D2", battery=80, operational=True))))
"Find a Robot such that the Robot is a specific Robot with name 'R2D2'"

**Parameters:**
- `node`: `Literal`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — *"a specific <Type>"* for a concrete object literal — identity, not its (possibly

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_variable`, `type`, `Specificity.SPECIFIC.as_fragment`, `Prepositions.WITH.as_fragment`, `oxford_comma`, `Conjunctions.AND.as_fragment`, `PhraseFragment`, `RoleFragment.for_attribute`, `RoleFragment.for_literal` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:180 (LiteralRule.build)`

#### `LiteralRule._identifying_fields`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L232-L251`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L232-L251) (20 LOC)

```python
@staticmethod
def _identifying_fields(*, value: Any) -> list[tuple]
```

**Explanation:** `HasIdentifyingAttributes` declares, else the first present conventional identity
field — keeping only scalar values.

Its contribution is just the identifying detail: it returns `[("name", "R2D2")]` here, which
is what becomes the *"with name 'R2D2'"* qualifier (drop it and the phrase is the bare *"a
specific Robot"*):

>>> robot = variable(Robot, [])
>>> verbalize_expression(a(entity(robot).where(robot == Robot(name="R2D2", battery=80, operational=True))))
"Find a Robot such that the Robot is a specific Robot with name 'R2D2'"

**Parameters:**
- `value`: `Any`

**Returns:** `list[tuple]` — The `(name, value)` pairs that identify *value* for display — the attributes a

**Implementation Details:**
- Key calls: `getattr`, `hasattr`, `isinstance`, `LiteralRule._declared_identifying_names`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:214 (LiteralRule._concrete_object)`

#### `LiteralRule._declared_identifying_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L254-L262`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L254-L262) (9 LOC)

```python
@staticmethod
def _declared_identifying_names(*, value: Any) -> list[str]
```

**Explanation:** with `GrammarMetadata.is_identifying_field`, else the first present conventional
identity field.

**Parameters:**
- `value`: `Any`

**Returns:** `list[str]` — The identifying attribute names for *value* — the dataclass fields its class marks

**Implementation Details:**
- Key calls: `hasattr`, `LiteralRule._identifying_attribute_fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:245 (LiteralRule._identifying_fields)`

#### `LiteralRule._identifying_attribute_fields`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L265-L280`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L265-L280) (16 LOC)

```python
@staticmethod
def _identifying_attribute_fields(*, value: Any) -> list[str]
```

**Explanation:** declaration order (empty when *value* is not a dataclass or marks none).

**Parameters:**
- `value`: `Any`

**Returns:** `list[str]` — The names of *value*'s dataclass fields marked as identifying attributes, in

**Implementation Details:**
- Key calls: `fields`, `GrammarMetadata.of_field`, `is_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:258 (LiteralRule._declared_identifying_names)`

### Class `ExternalVariableRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L283-L298`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L283-L298) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

*"a/an TypeName"* for an opaque externally-set variable (no coreference).

>>> verbalize_expression(ExternallySetVariable(_type_=Robot))
'a Robot'

#### `ExternalVariableRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:L293-L298`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py#L293-L298) (6 LOC)

```python
def build(self, *, node: ExternallySetVariable, context: RuleContext) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`):** Build the fragment for *node*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `ExternallySetVariable` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The indefinite type-name noun phrase for the externally-set variable.

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_type`, `FallbackNouns.VARIABLE.name_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
