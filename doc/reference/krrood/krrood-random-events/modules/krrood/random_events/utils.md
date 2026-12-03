[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.utils`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/utils.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/utils.py) (27 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides the minimal `CPPWrapper` abstract base dataclass shared across `krrood.random_events` wrappers (`AbstractSimpleSet`, `AbstractCompositeSet`, and `Variable`). Declares the uninitialized `cpp_object` slot and the abstract `_from_cpp(*, cpp_object)` reconstruction hook that preserves Python-only instance metadata when lifting C++ `random_events_lib` return values back into Python.

## Contents

- **Classes:** [`CPPWrapper`](#class-cppwrapper) (1 methods)

## Classes

### Class `CPPWrapper`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/utils.py:L8-L27`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/utils.py#L8-L27) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Class for wrapping C++ objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `Any` | `field(init=False)` | The C++ object that this class wraps. |

#### `CPPWrapper._from_cpp`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/utils.py:L19-L27`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/utils.py#L19-L27) (9 LOC)

```python
@abstractmethod
def _from_cpp(self, *, cpp_object: Any) -> Self
```

**Explanation:** Create a new instance of this class from a C++ object.

This method should also add fields that are python only to the instance that is
created. This cannot be a class method since the values of the python-only
fields are instance-specific.

**Parameters:**
- `cpp_object`: `Any`

**Returns:** `Self`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 1, tests: 0)
- Overridden by: `krrood.random_events.interval.SimpleInterval._from_cpp`, `krrood.random_events.interval.Interval._from_cpp`, `krrood.random_events.product_algebra.SimpleEvent._from_cpp`, `krrood.random_events.product_algebra.Event._from_cpp`, `krrood.random_events.set.SetElement._from_cpp`, `krrood.random_events.set.Set._from_cpp`, `krrood.random_events.variable.Variable._from_cpp`, `krrood.random_events.variable.Continuous._from_cpp` (+2 more)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:46 (AbstractSimpleSet.intersection_with)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:55 (AbstractSimpleSet.complement)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:103 (AbstractSimpleSet.difference_with)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:194 (AbstractCompositeSet.simple_sets)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:204 (AbstractCompositeSet.union_with)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:214 (AbstractCompositeSet.intersection_with)` (+5 more)
