[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language._monitoring`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py) (103 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Provides isolated object-creation stack monitoring via `MonitoredRegistry` (and its singleton `monitored` decorator) without importing any other EQL modules so foundational AST classes (`Variable`, `Query`, `InstantiatedVariable`) can decorate themselves without circular dependencies. Wraps dataclass `__post_init__` to capture a filtered `CallStack` on creation and exposes `is_monitored`, `get_stack`, `unregister`, `monitored_classes`, and a `disabled()` context manager used by explanation tracking and benchmarking profilers.

> **Module docstring:** Isolated monitoring infrastructure for EQL object creation tracking.

This module intentionally has no intra-package EQL imports so that it can be safely
imported by modules (variable.py, query.py) that are themselves dependencies of the main
explanation module, without triggering circular imports.

## Contents

- **Classes:** [`MonitoredRegistry`](#class-monitoredregistry) (6 methods)

## Classes

### Class `MonitoredRegistry`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L21-L99`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L21-L99) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Registry for monitoring EQL object creation stacks.

Acts as a class decorator and provides lookup methods.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_monitored` | `set[type]` | `field(default_factory=set)` | Set of classes that are currently being monitored. |
| `_is_disabled` | `bool` | `field(default=False)` | When True, stack capture is skipped for all monitored classes. |

#### `MonitoredRegistry.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L38-L57`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L38-L57) (20 LOC)

```python
def __call__(self, cls: type) -> type
```

**Explanation:** Decorate a class to automatically record its creation stack as a
`CallStack`.

**Returns:** `type` — Returns `cls`.

**Implementation Details:**
- Mutates state: `self.__post_init__`, `self._is_monitored_`
- Key calls: `getattr`, `self._monitored.add`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `MonitoredRegistry.__call__.<locals>.new_post_init`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L49-L54`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L49-L54) (6 LOC)

```python
@wraps(original_post_init)
def new_post_init(self, *args, **kwargs)
```

**Explanation:** Wrapper installed around a decorated dataclass's `__post_init__` by `MonitoredRegistry.__call__` to record object creation provenance. Unless stack capture is temporarily suppressed via `monitored._is_disabled`, it calls `CallStack.capture(skip=1)`—dropping its own wrapper frame and filtering out third-party site-packages frames—and stores the resulting `CallStack` on `self._creation_stack`. It then unconditionally forwards `*args` and `**kwargs` to `original_post_init` so normal expression or query initialization proceeds unchanged.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Mutates state: `self._creation_stack`
- Key calls: `original_post_init`, `CallStack.capture`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `__call__` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MonitoredRegistry.get_stack`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L59-L65`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L59-L65) (7 LOC)

```python
def get_stack(self, *, instance: Any) -> CallStack | None
```

**Explanation:** Retrieve the creation stack for a monitored instance.

**Parameters:**
- `instance`: `Any`

**Returns:** `CallStack | None`

**Implementation Details:**
- Key calls: `self.is_monitored`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:715 (register_inference)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:288 (test_variable_stack_tracking)`, `test/krrood_test/test_eql/test_explanation.py:289 (test_variable_stack_tracking)`

#### `MonitoredRegistry.is_monitored`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L67-L73`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L67-L73) (7 LOC)

```python
def is_monitored(self, *, target: type | Callable) -> bool
```

**Explanation:** Reports whether a given `target` class or callable has been registered for creation-stack monitoring. It checks both membership in the registry's internal `_monitored` set and a fallback `_is_monitored_` boolean attribute on `target` via `getattr`, returning `True` if either indicates monitoring. This dual check supports cross-package introspection (such as benchmarking and profiling tools in `experiments`) even when inspecting subclasses or wrapped callables.

**Contract (Docstring):** Check whether a class or callable is monitored.

**Parameters:**
- `target`: `type | Callable`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `bool`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 2, tests: 1)
- Cross-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:363 (monitoring_target_functions)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:63 (MonitoredRegistry.get_stack)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:287 (test_variable_stack_tracking)`

#### `MonitoredRegistry.unregister`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L75-L81`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L75-L81) (7 LOC)

```python
def unregister(self, *, cls: type) -> None
```

**Explanation:** Removes a previously registered class `cls` from the `MonitoredRegistry`. It discards `cls` from `self._monitored` and deletes the `_is_monitored_` marker attribute from `cls` if present. Used by monitoring diagnostics and benchmarks to undo registration state cleanly between runs.

**Contract (Docstring):** Remove a class from monitoring.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._is_monitored_`
- Key calls: `hasattr`, `self._monitored.discard`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:169 (MeshFileStorage.remove)`

#### `MonitoredRegistry.disabled`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L84-L92`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L84-L92) (9 LOC)

```python
@contextmanager
def disabled(self)
```

**Explanation:** Context manager that temporarily disables call-stack capture across all classes registered with `MonitoredRegistry`. On entry it sets `self._is_disabled = True`, yields control to the caller, and unconditionally resets `self._is_disabled = False` inside a `finally` block. Profiling utilities and performance-sensitive workflows use it to bypass stack-walking overhead when creation provenance is not needed.

**Contract (Docstring):** Context manager that suppresses stack capture for all monitored classes.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self._is_disabled`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/eql_experiments/monitoring_profile.py:244 (apply_monitoring_level)`

#### `MonitoredRegistry.monitored_classes`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py:L95-L99`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/_monitoring.py#L95-L99) (5 LOC)

```python
@property
def monitored_classes(self) -> tuple[type, ...]
```

**Explanation:** Read-only property that returns an immutable `tuple[type, ...]` snapshot of every class currently tracked in `self._monitored`. Returning a tuple prevents callers from mutating the registry's internal set while allowing external tools and profilers to inspect which EQL AST and query types are actively monitored.

**Returns:** `tuple[type, ...]` — An immutable snapshot of all currently monitored classes as a tuple.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/eql_experiments/monitoring_profile.py:374 (monitoring_target_functions)`
