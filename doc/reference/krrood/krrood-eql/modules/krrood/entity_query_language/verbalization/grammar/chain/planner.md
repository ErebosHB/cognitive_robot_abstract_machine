[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.chain.planner`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py) (111 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ChainPlan` and `ChainPlanner`, walking a `MappedVariable` chain via `walk_chain` and `build_path_parts` to classify whether it is a single-variable attribute, renders as a bare plural attribute, or terminates in a boolean field.

## Contents

- **Classes:** [`ChainPlan`](#class-chainplan) (2 methods), [`ChainPlanner`](#class-chainplanner) (1 methods)

## Classes

### Class `ChainPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:L30-L83`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py#L30-L83) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 0 test

A `MappedVariable` chain analysed once into the values its rendering needs: the
walked chain, its root, the display path-parts, and whether it reaches a boolean.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `chain` | `list[MappedVariable]` | *(required)* | The access path, root-adjacent first. |
| `root` | `SymbolicExpression` | *(required)* | The chain root (first non-`MappedVariable` node). |
| `parts` | `list[PathStep]` | *(required)* | The display path-parts. |
| `is_boolean_terminal` | `bool` | *(required)* | `True` when the chain reaches a `bool` (predicative form). |

#### `ChainPlan.is_single_variable_attribute`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:L57-L68`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py#L57-L68) (12 LOC)

```python
@property
def is_single_variable_attribute(self) -> bool
```

**Explanation:** *"attributes of Roots"* form).

>>> ChainPlanner(node=variable(Robot, []).battery).plan().is_single_variable_attribute
True

**Returns:** `bool` — `True` when the chain is a single attribute on a variable (the bare-plural

**Implementation Details:**
- Key calls: `isinstance`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:83 (ChainPlan.renders_as_plural_attribute)`

#### `ChainPlan.renders_as_plural_attribute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:L70-L83`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py#L70-L83) (14 LOC)

```python
def renders_as_plural_attribute(self, *, number: GrammaticalNumber) -> bool
```

**Explanation:** The chain precedence policy in one place: a single attribute on a variable,
asked for in the plural, renders as the bare-plural noun phrase *"attributes of
Roots"* — which takes precedence over the predicative form a boolean terminal
would otherwise produce.

>>> ChainPlanner(node=variable(Robot, []).battery).plan().renders_as_plural_attribute(number=GrammaticalNumber.PLURAL)
True

**Parameters:**
- `number`: `GrammaticalNumber` — The grammatical number requested for the chain.

**Returns:** `bool` — `True` when the chain renders as the bare-plural attribute form.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:51 (PluralChainAttributeRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:88 (BooleanAttributeChainRule.when)`

### Class `ChainPlanner`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:L87-L111`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py#L87-L111) | **Bases:** `Planner[MappedVariable, ChainPlan]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 0 test

Analyse a `MappedVariable` chain into a `ChainPlan`: its root, the display path-
parts, and whether it reaches a boolean (predicative form) — the chain decisions of
*what to say*, before any surface form is chosen.

Reference: :cite:t:`reiter2000building` — content/structure determination (microplanning).

>>> ChainPlanner(node=variable(Task, []).completed).plan().is_boolean_terminal
True

#### `ChainPlanner.plan`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:L99-L111`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py#L99-L111) (13 LOC)

```python
def plan(self) -> ChainPlan
```

**Explanation:** >>> ChainPlanner(node=variable(Task, []).name).plan().is_boolean_terminal
False

**Returns:** `ChainPlan` — The chain plan: the walked chain, its root, display parts, and boolean form.

**Implementation Details:**
- Key calls: `ChainPlan`, `build_path_parts`, `chain_ends_in_boolean_terminal`, `walk_chain`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan`
