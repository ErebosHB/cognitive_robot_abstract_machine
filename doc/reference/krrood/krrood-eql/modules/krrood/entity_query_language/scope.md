[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.scope`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/scope.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/scope.py) (178 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 5 top-level functions, 5 total functions/methods (3 active, 2 test-only, 0 unreferenced)

## Overview

Provides caller definition-scope capture and interactive namespace construction (`capture_caller_scope`, `eql_factory_namespace`, `attach_definition_scope`, `get_definition_scope`). Safely snapshots `{**f_globals, **f_locals}` from the innermost non-EQL user frame (dropping frame references cleanly) and overlays public non-builtin EQL factories plus rule classes for expert rule-authoring shells.

> **Module docstring:** Definition-scope capture for the Entity Query Language.

When an underspecified query (or any EQL variable/query) is created, we often need to
recover the *caller's* namespace later — for example, to drive an interactive expert
shell whose globals/locals mirror the code that built the query.

This reuses the same `inspect`-based technique as the monitoring/creation-stack
infrastructure (`krrood.entity_query_language._monitoring`,
`krrood.entity_query_language._stack`), but snapshots the namespace of the *first
user frame* — i.e. the frame outside the EQL package and outside installed site-packages
— which is "where the query was defined".

## Contents

- **Top-Level Functions:** [`_is_internal_frame`](#_is_internal_frame), [`capture_caller_scope`](#capture_caller_scope), [`eql_factory_namespace`](#eql_factory_namespace), [`attach_definition_scope`](#attach_definition_scope), [`get_definition_scope`](#get_definition_scope)

## Top-Level Functions

### `_is_internal_frame`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/scope.py:L38-L60`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/scope.py#L38-L60) (23 LOC)

```python
def _is_internal_frame(frame_info: inspect.FrameInfo, skip_packages: tuple[str, ...]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `frame_info`: `inspect.FrameInfo`
- `skip_packages`: `tuple[str, ...]`

**Returns:** `bool` — True if this frame belongs to EQL internals, an installed package, or one of the explicitly skipped packages — i.e. not user code.

**Implementation Details:**
- Key calls: `any`, `module_name.startswith`, `inspect.getmodule`, `filename.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/scope.py:85 (capture_caller_scope)`

### `capture_caller_scope`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/scope.py:L63-L91`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/scope.py#L63-L91) (29 LOC)

```python
def capture_caller_scope(skip_packages: tuple[str, ...]=(), max_depth: int=60) -> dict[str, Any]
```

**Explanation:** Snapshots a shallow `{**frame.f_globals, **frame.f_locals}` dictionary from the innermost user stack frame for interactive EQL/RDR authoring sessions. Inspects `inspect.stack()[1:max_depth]`, skips frames belonging to `krrood.entity_query_language`, any `skip_packages`, or site-/dist-packages via `_is_internal_frame`, returns `{}` if none match, and explicitly deletes `frames` in a `finally` block to prevent frame reference cycles.

**Contract (Docstring):** Snapshot the merged `{**f_globals, **f_locals}` of the innermost user frame.

Walks outward from the immediate caller, skipping frames that belong to the EQL
package or installed site-/dist-packages, and returns a shallow copy of the first
user frame's namespace (locals overriding globals).

**Parameters:**
- `skip_packages`: `tuple[str, ...]` = `()` — Additional dotted module prefixes whose frames are treated as internal; the EQL package itself is always skipped.
- `max_depth`: `int` = `60` — Maximum number of frames to inspect (safety bound).

**Returns:** `dict[str, Any]` — A new dict with the caller's namespace, or `{}` if none was found.

**Implementation Details:**
- Key calls: `_is_internal_frame`, `inspect.stack`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/scope.py:139 (attach_definition_scope)`, `krrood/krrood-eql/src/krrood/entity_query_language/scope.py:175 (get_definition_scope)`
- Test references: `test/krrood_test/test_eql/test_scope.py:86 (test_capture_caller_scope_sees_caller_locals_and_globals)`

### `eql_factory_namespace`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/scope.py:L94-L126`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/scope.py#L94-L126) (33 LOC)

```python
def eql_factory_namespace() -> dict[str, Any]
```

**Explanation:** Builds an interactive evaluation namespace automatically populated with every public symbol defined directly in `krrood.entity_query_language.factories` (skipping names that shadow Python builtins like `max` or `sum`, while binding the module itself as `eql` so `eql.max`/`eql.sum` stay accessible) plus the rule-tree classes `Add`, `Refinement`, `Alternative`, and `Next`.

**Contract (Docstring):** Automatically includes every public name defined directly in
`krrood.entity_query_language.factories` (`entity`, `an`, `variable`,
`and_`/`or_`/`not_`, `contains`, `exists`, `for_all`, the rule-tree
builders `refinement`/`alternative`/`next_rule`/`add`, and so on) — a new
public factory becomes available here automatically, without editing this
function. Names that would shadow a Python builtin (e.g. `max`, `sum`) are
left out of the flat namespace; the `factories` module itself is included as
`eql` so those stay reachable as `eql.max`, `eql.sum`, etc. The rule-tree
node classes (`Add`, `Refinement`, `Alternative`, `Next`) are added
explicitly since they're defined outside `factories`.

**Returns:** `dict[str, Any]` — A namespace mapping of EQL factory callables for use in an interactive shell or evaluation scope.

**Implementation Details:**
- Key calls: `namespace.update`, `vars(eql).items`, `vars`, `name.startswith`, `getattr`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/scope.py:177 (get_definition_scope)`
- Test references: `test/krrood_test/test_eql/test_scope.py:97 (test_eql_factory_namespace_has_core_verbs)`, `test/krrood_test/test_eql/test_scope.py:124 (test_eql_factory_namespace_picks_up_new_public_factories_automatically)`, `test/krrood_test/test_eql/test_scope.py:132 (test_eql_factory_namespace_excludes_names_shadowing_builtins)`, `test/krrood_test/test_eql/test_scope.py:139 (test_eql_factory_namespace_exposes_module_for_builtin_shadowing_names)`, `test/krrood_test/test_eql/test_scope.py:146 (test_eql_factory_namespace_excludes_private_names)` (+1 more)

### `attach_definition_scope`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/scope.py:L129-L145`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/scope.py#L129-L145) (17 LOC)

```python
def attach_definition_scope(obj: T, scope: dict[str, Any] | None=None) -> T
```

**Explanation:** Capture (or store a provided) caller scope onto `obj` for later retrieval.

**Parameters:**
- `obj`: `T` — The object (typically an underspecified query/variable) to annotate.
- `scope`: `dict[str, Any] | None` = `None` — An explicit scope to attach; if `None`, the caller scope is captured.

**Returns:** `T` — `obj` (for chaining).

**Implementation Details:**
- Key calls: `setattr`, `capture_caller_scope`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_eql/test_scope.py:170 (test_attach_and_get_definition_scope_roundtrip)`, `test/krrood_test/test_eql/test_scope.py:183 (test_get_definition_scope_factory_overlay_wins)`, `test/krrood_test/test_eql/test_scope.py:193 (test_get_definition_scope_without_factories)`

### `get_definition_scope`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/scope.py:L148-L178`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/scope.py#L148-L178) (31 LOC)

```python
def get_definition_scope(obj: Any | None=None, *, include_factories: bool=True) -> dict[str, Any]
```

**Explanation:** Resolves the namespace dictionary for an interactive expert rule-authoring session. Checks `obj.__dict__` directly for an attached `_SCOPE_ATTRIBUTE` (avoiding `getattr`, which would trigger EQL `Variable.__getattr__` and fabricate a symbolic `Attribute`), falls back to `capture_caller_scope()` if none was attached, and optionally overlays `eql_factory_namespace()` on top so EQL verbs always take precedence.

**Contract (Docstring):** Return the definition scope to use for an interactive expert session.

Resolution order:
  1. A scope previously attached to `obj` via `attach_definition_scope`
     (i.e. captured "where the query was defined").
  2. Otherwise, the live caller scope captured now.

The EQL factory namespace is layered on top (and wins over user names) so the
shell always has the EQL verbs available.

**Parameters:**
- `obj`: `Any | None` = `None` — An object that may carry an attached definition scope.
- `include_factories`: `bool` = `True` — Whether to overlay the EQL factory namespace.

**Returns:** `dict[str, Any]` — A merged namespace dict.

**Implementation Details:**
- Key calls: `scope.update`, `eql_factory_namespace`, `capture_caller_scope`, `getattr(obj, '__dict__', {}).get`, `getattr`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_test/test_eql/test_scope.py:171 (test_attach_and_get_definition_scope_roundtrip)`, `test/krrood_test/test_eql/test_scope.py:184 (test_get_definition_scope_factory_overlay_wins)`, `test/krrood_test/test_eql/test_scope.py:194 (test_get_definition_scope_without_factories)`, `test/krrood_test/test_eql/test_scope.py:200 (test_get_definition_scope_falls_back_to_live_caller)`, `test/krrood_test/test_eql/test_scope.py:211 (test_get_definition_scope_ignores_objects_with_no_attached_scope)`
