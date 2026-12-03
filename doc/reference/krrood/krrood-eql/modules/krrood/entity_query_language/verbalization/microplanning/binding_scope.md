[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.microplanning.binding_scope`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py) (65 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `BindingScope`, managing scoped deferred-constraint stacks (`push_constraint_frame`, `pop_constraint_frame`, `defer_constraint`) and `binding_overrides` dictionaries during `InstantiatedVariable` and inline-entity verbalization.

## Contents

- **Classes:** [`BindingScope`](#class-bindingscope) (3 methods)

## Classes

### Class `BindingScope`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py:L15-L65`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py#L15-L65) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

The deferred-constraint frame stack and the field-reference override map used when
verbalizing an instantiated variable.

An instantiated variable such as `inference(Drawer)(container=fc.parent)` is
rendered as *"a Drawer where the container of the Drawer is …"*: the field bindings
are rendered first, any constraints on those fields are deferred into a frame, and
the pre-rendered field fragments are registered as overrides so the deferred
constraints reuse them instead of re-verbalizing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `constraint_frames` | `list[list[SymbolicExpression]]` | `field(default_factory=list)` | Stack of deferred-expression frames.  Each frame belongs to one nesting level of InstantiatedVariable verbalization. |
| `binding_overrides` | `dict[uuid.UUID, VerbalizationFragment]` | `field(default_factory=dict)` | Maps a child expression's `_id_` → a `VerbalizationFragment` that substitutes for it on subsequent encounters, so a pre-rendered field reference is reused rather than re-verbalized. |

#### `BindingScope.push_constraint_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py:L43-L47`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py#L43-L47) (5 LOC)

```python
def push_constraint_frame(self) -> None
```

**Explanation:** Open a new constraint frame for the current InstantiatedVariable.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.constraint_frames.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:75 (InstantiatedAssembler.realize)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:100 (test_binding_scope_frame_collects_deferred_in_order)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:114 (test_binding_scope_frames_nest)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:116 (test_binding_scope_frames_nest)`

#### `BindingScope.pop_constraint_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py:L49-L56`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py#L49-L56) (8 LOC)

```python
def pop_constraint_frame(self) -> list[SymbolicExpression]
```

**Explanation:** Close the current frame and return its deferred expressions (empty when none
open).

**Returns:** `list[SymbolicExpression]` — Deferred expressions from the closed frame, in deferral order.

**Implementation Details:**
- Key calls: `self.constraint_frames.pop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:80 (InstantiatedAssembler.realize)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:103 (test_binding_scope_frame_collects_deferred_in_order)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:109 (test_binding_scope_defer_without_frame_is_noop)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:118 (test_binding_scope_frames_nest)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:119 (test_binding_scope_frames_nest)`

#### `BindingScope.defer_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py:L58-L65`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/binding_scope.py#L58-L65) (8 LOC)

```python
def defer_constraint(self, *, expression: SymbolicExpression) -> None
```

**Explanation:** Defer *expression* into the top constraint frame; a no-op when no frame is open.

**Parameters:**
- `expression`: `SymbolicExpression` — EQL expression to defer.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.constraint_frames[-1].append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:948 (QueryAssembler.inline_noun)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:101 (test_binding_scope_frame_collects_deferred_in_order)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:102 (test_binding_scope_frame_collects_deferred_in_order)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:108 (test_binding_scope_defer_without_frame_is_noop)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:115 (test_binding_scope_frames_nest)`, `test/krrood_test/test_eql/test_verbalization/test_microplanning.py:117 (test_binding_scope_frames_nest)`
