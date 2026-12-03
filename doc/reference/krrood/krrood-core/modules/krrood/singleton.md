[Master Index](../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../README.md)

# Module `krrood.singleton`

- **Source:** [`krrood/krrood-core/src/krrood/singleton.py`](../../../../../../krrood/krrood-core/src/krrood/singleton.py) (59 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides `SingletonMeta`, a thread-safe metaclass enforcing one instance per class via a reentrant `_construction_lock` (`threading.RLock`), per-class `_instances` map, circular-construction detection (`_is_being_created`, raising `RuntimeError` if a thread re-enters its own constructor), and `clear_instance()` for test isolation. Used by `SymbolGraph`, `JSONSerializableTypeRegistry`, and `FactoryMethodRegistry`.

## Contents

- **Classes:** [`SingletonMeta`](#class-singletonmeta) (2 methods)

## Classes

### Class `SingletonMeta`

**Source:** [`krrood/krrood-core/src/krrood/singleton.py:L7-L59`](../../../../../../krrood/krrood-core/src/krrood/singleton.py#L7-L59) | **Bases:** `type` | **Class references:** 9 prod, 1 test

A metaclass for creating singleton classes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_instances` | `ClassVar[dict[type, Any]]` | `{}` | The available instances of the singleton classes. |
| `_is_being_created` | `ClassVar[list[type]]` | `[]` | A list of classes that are currently being created. |
| `_construction_lock` | `ClassVar[threading.RLock]` | `threading.RLock()` | Serialises singleton construction so a different thread racing to construct the same class waits for it instead of seeing the in-progress construction as a circular dependency.  Reentrant so the same thread recursing into its own construction is still caught by `_is_being_created`. |

#### `SingletonMeta.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/singleton.py:L32-L51`](../../../../../../krrood/krrood-core/src/krrood/singleton.py#L32-L51) (20 LOC)

```python
def __call__(cls, *args, **kwargs)
```

**Explanation:** Intercept the initialization of every class using this metaclass to check if
there is an instance registered already.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `RuntimeError`, `cls._is_being_created.append`, `super().__call__`, `super`, `cls._is_being_created.remove`
- Raises: `RuntimeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SingletonMeta.clear_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/singleton.py:L53-L59`](../../../../../../krrood/krrood-core/src/krrood/singleton.py#L53-L59) (7 LOC)

```python
def clear_instance(cls)
```

**Explanation:** Removes the single, stored instance of this class, allowing a new one to be
created on the next call.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:377 (SymbolGraph.clear)`
- Test references: `test/conftest.py:247 (cleanup_after_test)`, `test/conftest.py:252 (cleanup_after_test)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:272 (test_a_module_counts_once_it_has_finished_initializing)`, `test/krrood_test/test_class_diagram/test_partial_init_scope_recovery.py:291 (test_a_module_seen_finished_is_not_inspected_again)`, `test/krrood_test/test_singleton.py:39 (test_concurrent_first_construction_does_not_raise_circular_dependency)` (+2 more)
