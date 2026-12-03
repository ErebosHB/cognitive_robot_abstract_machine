[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.instantiated.planner`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py) (121 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `BindingPlan`, `InstantiatedPlan`, and `InstantiatedPlanner`, inspecting an `InstantiatedVariable`'s factory type and `_child_variables_` to extract planned field bindings and check whether the factory supplies a custom `Verbalizable._verbalization_fragment_`.

## Contents

- **Classes:** [`BindingPlan`](#class-bindingplan) (0 methods), [`InstantiatedPlan`](#class-instantiatedplan) (0 methods), [`InstantiatedPlanner`](#class-instantiatedplanner) (4 methods)

## Classes

### Class `BindingPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:L14-L32`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py#L14-L32) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 0 test

One field binding of an InstantiatedVariable (number decided up front).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_name` | `str` | *(required)* | The Python attribute name on the consequent type (e.g. `"container"`). |
| `is_plural` | `bool` | *(required)* | `True` when *field_name* is plural. |
| `value` | `SymbolicExpression` | *(required)* | The EQL expression providing the field's value. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InstantiatedPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:L36-L49`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py#L36-L49) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 0 test

Complete decomposition of an InstantiatedVariable (the plan).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_name` | `str` | *(required)* | Display name of the instantiated type (e.g. `"Drawer"`). |
| `bindings` | `list[BindingPlan]` | *(required)* | Ordered field bindings. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InstantiatedPlanner`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:L53-L121`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py#L53-L121) | **Bases:** `Planner[InstantiatedVariable, InstantiatedPlan]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 2 test

Decompose an instantiated variable (a *"a TypeName where the field of the TypeName is …"*
form) into an `InstantiatedPlan`.

It records the type name and, per field binding, the field name, grammatical number, and
value expression — no fragments, no context, no recursion.

Reference: :cite:t:`reiter2000building` — content/structure determination (microplanning).

>>> connection = variable(FixedConnection, [])
>>> InstantiatedPlanner(node=inference(Drawer)(container=connection.parent, handle=connection.child)).plan().type_name
'Drawer'

#### `InstantiatedPlanner.plan`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:L68-L76`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py#L68-L76) (9 LOC)

```python
def plan(self) -> InstantiatedPlan
```

**Explanation:** >>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> InstantiatedPlanner(node=drawer).plan().type_name
'Drawer'

**Returns:** `InstantiatedPlan` — The plan: the type name and its field bindings.

**Implementation Details:**
- Key calls: `InstantiatedPlan`, `self._type_name`, `self._bindings`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2296 (test_instantiated_planner_decomposes_bindings_without_rendering)`

#### `InstantiatedPlanner._type_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:L78-L85`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py#L78-L85) (8 LOC)

```python
def _type_name(self) -> str
```

**Explanation:** >>> connection = variable(FixedConnection, [])
>>> InstantiatedPlanner(node=inference(Drawer)(container=connection.parent, handle=connection.child))._type_name()
'Drawer'

**Returns:** `str` — The display name of the instantiated type (*"Drawer"*).

**Implementation Details:**
- Key calls: `getattr`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:76 (InstantiatedPlanner.plan)`

#### `InstantiatedPlanner._bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:L87-L102`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py#L87-L102) (16 LOC)

```python
def _bindings(self) -> list[BindingPlan]
```

**Explanation:** >>> connection = variable(FixedConnection, [])
>>> bindings = InstantiatedPlanner(node=inference(Drawer)(container=connection.parent, handle=connection.child))._bindings()
>>> [binding.field_name for binding in bindings]
['container', 'handle']

**Returns:** `list[BindingPlan]` — One `BindingPlan` per field binding, in construction order.

**Implementation Details:**
- Key calls: `BindingPlan`, `morphology.is_plural`, `self.node._child_variables_.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:76 (InstantiatedPlanner.plan)`

#### `InstantiatedPlanner.has_fragment`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:L105-L121`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py#L105-L121) (17 LOC)

```python
@staticmethod
def has_fragment(*, node: InstantiatedVariable) -> bool
```

**Explanation:** >>> connection = variable(FixedConnection, [])
>>> InstantiatedPlanner.has_fragment(node=inference(Drawer)(container=connection.parent, handle=connection.child))
False

**Parameters:**
- `node`: `InstantiatedVariable` — The instantiated variable.

**Returns:** `bool` — `True` when *node*'s type implements `Verbalizable` and overrides `_verbalization_fragment_` with its own structured surface.

**Implementation Details:**
- Key calls: `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:517 (NotVerbalizablePredicateRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/rules.py:72 (InstantiatedVerbalizableRule.when)`
