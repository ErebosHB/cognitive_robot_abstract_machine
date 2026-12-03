[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.caching`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py) (344 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 3 classes, 5 top-level functions, 18 total functions/methods (18 active, 0 test-only, 0 unreferenced)

## Overview

Provides two memory-safe memoization mechanisms tailored to CRAM's object and class hierarchies: `weak_key_cache` (a single-argument decorator backed by `weakref.WeakKeyDictionary` that evicts dynamically generated classes once unreferenced) and per-owner thread-safe memoization (`MemoizationKey`, `MemoizedValue`, `MemoizationCache`, `memoize`, `copy_memoize`, and `clear_memoization_cache`). Per-owner caches attach directly to each receiver's `__dict__` under `__memoization_cache__` (including frozen dataclasses via `object.__setattr__`), use per-key reentrant locks so concurrent calls to distinct keys never block each other, reset cleanly on `deepcopy`/`pickle`, and are heavily used across `semantic_digital_twin`, `giskardpy`, and `krrood_synchronization`.

> **Module docstring:** Caches of the results of function calls, kept per key or per receiver of the call.

## Contents

- **Top-Level Functions:** [`weak_key_cache`](#weak_key_cache), [`_wrap_with_memoization`](#_wrap_with_memoization), [`memoize`](#memoize), [`copy_memoize`](#copy_memoize), [`clear_memoization_cache`](#clear_memoization_cache)
- **Classes:** [`MemoizationKey`](#class-memoizationkey) (0 methods), [`MemoizedValue`](#class-memoizedvalue) (2 methods), [`MemoizationCache`](#class-memoizationcache) (9 methods)

## Top-Level Functions

### `weak_key_cache`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L28-L60`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L28-L60) (33 LOC)

```python
def weak_key_cache(function: Callable[[_Key], _Value]) -> Callable[[_Key], _Value]
```

**Explanation:** Decorator that memoizes a single-argument function inside a `weakref.WeakKeyDictionary`, attaching `cache.clear` as `wrapper.cache_clear`. Because keys are held weakly, transient weak-referenceable keys such as dynamically created classes are garbage-collected and automatically evicted instead of leaking memory over long sessions like `functools.lru_cache`.

**Contract (Docstring):** Memoize a single-argument function whose argument is a weak-referenceable key (e.g.
a class).

The cache holds the key *weakly*, so an entry is evicted as soon as the key is no longer
referenced elsewhere. Unlike `functools.lru_cache` (which keeps a strong reference to every
key for the process lifetime), this does not pin transient keys — most importantly the
dynamically created classes a long-running test session produces — so memory does not grow
without bound.

> **Note:**
    The key must be weak-referenceable (classes are; plain `tuple`/`int` are not). The cached
    value is returned as-is (no copy).

**Parameters:**
- `function`: `Callable[[_Key], _Value]` — A one-argument function keyed on a weak-referenceable value.

**Returns:** `Callable[[_Key], _Value]` — The memoized function, with a `cache_clear` attribute.

**Implementation Details:**
- Key calls: `weakref.WeakKeyDictionary`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:52 (_attribute_docstrings)`

#### `weak_key_cache.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L51-L57`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L51-L57) (7 LOC)

```python
@wraps(function)
def wrapper(key: _Key) -> _Value
```

**Explanation:** Closure returned by `weak_key_cache` that looks up `key` in the `WeakKeyDictionary` using the `_MISSING` sentinel (so cached `None` or falsy values are distinguished from misses). On a miss, it evaluates `function(key)`, stores the result in `cache[key]`, and returns the cached reference as-is.

**Parameters:**
- `key`: `_Key`

**Returns:** `_Value`

**Implementation Details:**
- Key calls: `function`, `cache.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `weak_key_cache` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `_wrap_with_memoization`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L280-L311`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L280-L311) (32 LOC)

```python
def _wrap_with_memoization(function: TCallable, resolve: Callable[[MemoizedValue, Callable[[], Any]], Any]) -> TCallable
```

**Explanation:** Internal factory backing both `memoize` and `copy_memoize` that wraps `function` in a `@wraps` closure parameterized by a `resolve` strategy (`MemoizedValue.resolve` or `MemoizedValue.resolve_copy`). On each call, the wrapper builds a frozen `MemoizationKey` from the undecorated function, positional arguments, and `frozenset(keyword_arguments.items())`, obtains or creates the receiver's `MemoizationCache` entry, and executes `resolve(entry, computation=partial(function, owner, *arguments, **keyword_arguments))`.

**Contract (Docstring):** Wraps a function so its result is looked up in, and computed into, the cache of the
owner it is called on.

**Parameters:**
- `function`: `TCallable` — The function whose result is cached.
- `resolve`: `Callable[[MemoizedValue, Callable[[], Any]], Any]` — How the entry hands out its result, which is what separates `memoize` from `copy_memoize`.

**Returns:** `TCallable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:321 (memoize)`, `krrood/krrood-core/src/krrood/patterns/caching.py:332 (copy_memoize)`

#### `_wrap_with_memoization.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L294-L309`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L294-L309) (16 LOC)

```python
@wraps(function)
def wrapper(owner: Any, *arguments: Any, **keyword_arguments: Any) -> Any
```

**Explanation:** The result of `function` for `owner` and these arguments, computed on the
first such call and taken from the owner's cache afterwards.

**Parameters:**
- `owner`: `Any`
- `*arguments`: `Any`
- `**keyword_arguments`: `Any`

**Returns:** `Any` — Returns `resolve(entry, computation=partial(function, owner, *arguments, **keyword_arguments))`.

**Implementation Details:**
- Key calls: `resolve`, `partial`, `MemoizationCache.find_or_create(owner=owner, function_name=function.__name__).entry_for`, `MemoizationCache.find_or_create`, `MemoizationKey`, `frozenset`, `keyword_arguments.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_wrap_with_memoization` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `memoize`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L314-L321`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L314-L321) (8 LOC)

```python
def memoize(function: TCallable) -> TCallable
```

**Explanation:** Thread-safe per-owner method/function memoization decorator implemented via `_wrap_with_memoization(function, MemoizedValue.resolve)`. It stores results on each receiver's own `__memoization_cache__` attribute (never leaking across instances or subclasses) and guarantees each unique `(function, args, kwargs)` call computes once under a per-key reentrant lock; heavily used (`31` cross-package production call sites) in `semantic_digital_twin`, `giskardpy`, and `krrood_synchronization`.

**Contract (Docstring):** Caches the return value of a function call for the owner it was called on.

Thread-safe: each cached result is computed once, however many threads ask for it at
the same time, and results of different calls are computed independently.

**Parameters:**
- `function`: `TCallable`

**Returns:** `TCallable`

**Implementation Details:**
- Key calls: `_wrap_with_memoization`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (31 sites) (cross-pkg: 31, intra-pkg: 18, dynamic: 0, tests: 12)
- Cross-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:79 (MessageOrigin.to_json)`, `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:75 (BrakingProfile._solve_fastest_braking)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:343 (CollisionManager.get_buffer_zone_distance)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:357 (CollisionManager.get_violated_distance)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:488 (BulletCollisionDetector.collision_matrix_to_bullet_query)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:190 (ForwardKinematicsManager.compute_np)` (+25 more)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_signature.py:48 (CallSignature._from_hashable_callable_)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:234 (AssociationThroughRoleTaker.get_original_source_instance_given_this_relation_source_instance)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:650 (ClassDiagram.get_common_role_taker_associations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:676 (ClassDiagram.get_role_taker_associations_of_cls)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:691 (ClassDiagram.get_neighbors_with_relation_type)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:715 (ClassDiagram.get_outgoing_neighbors_with_relation_type)` (+12 more)
- Test references: `test/krrood_test/test_patterns/test_memoization.py:39 (SquaringOwner.square)`, `test/krrood_test/test_patterns/test_memoization.py:51 (SelfReferencingOwner.identity)`, `test/krrood_test/test_patterns/test_memoization.py:56 (name_tokens)`, `test/krrood_test/test_patterns/test_memoization.py:75 (FrozenSquaringOwner.square)`, `test/krrood_test/test_patterns/test_memoization.py:87 (origin_name)` (+7 more)

### `copy_memoize`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L324-L332`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L324-L332) (9 LOC)

```python
def copy_memoize(function: TCallable) -> TCallable
```

**Explanation:** Thread-safe per-owner memoization decorator implemented via `_wrap_with_memoization(function, MemoizedValue.resolve_copy)` that caches the first computed value per owner and argument key but returns `deepcopy(self.value)` on every call. Because `deepcopy` executes while holding the entry's `RLock`, two threads never deep-copy the cached value simultaneously and callers can mutate their returned copy without corrupting the cache.

**Contract (Docstring):** Caches the return value of a function call for the owner it was called on, but
returns a copy of it.

Thread-safe like `memoize`, and additionally never copies one cached value
from two threads at once.

**Parameters:**
- `function`: `TCallable`

**Returns:** `TCallable`

**Implementation Details:**
- Key calls: `_wrap_with_memoization`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:142 (ForwardKinematicsManager.compose_expression)`
- Test references: `test/krrood_test/test_patterns/test_memoization_thread_safety.py:106 (_CopyMemoizingOwner.build_value)`

### `clear_memoization_cache`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L335-L344`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L335-L344) (10 LOC)

```python
def clear_memoization_cache(owner: Any) -> None
```

**Explanation:** Invalidates all cached call results attached to `owner` by looking up `MemoizationCache.existing_for(owner=owner)` and calling `cache.clear()` if a cache exists (a safe no-op otherwise). Actively called across `10` cross-package production sites such as `ForwardKinematicsManager.on_model_change`, `CollisionManager.update_collision_matrix`, and `Giskard.setup` whenever underlying kinematic or world state changes.

**Contract (Docstring):** Forgets every result memoized for an owner.

**Parameters:**
- `owner`: `Any` — The object whose memoized results are no longer valid.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cache.clear`, `MemoizationCache.existing_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 3, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:214 (Giskard.setup)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:304 (CollisionManager.update_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:314 (CollisionManager.set_collision_matrix)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:483 (BulletCollisionDetector.reset_cache)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:79 (ForwardKinematicsManager.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:139 (ForwardKinematicsManager.recompute)` (+4 more)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1219 (ClassDiagram.add_relation)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1229 (ClassDiagram.remove_relation)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1304 (ClassDiagram.clear)`
- Test references: `test/krrood_test/test_patterns/test_memoization.py:165 (test_clearing_a_subclass_cache_leaves_the_base_class_cache_intact)`, `test/krrood_test/test_patterns/test_memoization.py:194 (test_clearing_an_instance_cache_leaves_its_class_cache_intact)`

## Classes

### Class `MemoizationKey`

**Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L69-L87`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L69-L87) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

Identifies one memoized call within the cache of a single owner.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `function` | `Callable[..., Any]` | *(required)* | The undecorated function whose result is cached. |
| `arguments` | `tuple[Any, ...]` | *(required)* | The positional arguments the call was made with, excluding the owner. |
| `keyword_arguments` | `frozenset[tuple[str, Any]]` | *(required)* | The keyword arguments the call was made with, as name-value pairs. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MemoizedValue`

**Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L91-L135`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L91-L135) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

The result of one memoized call, together with the lock that keeps its computation
and its copies single-threaded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lock` | `threading.RLock` | `field(default_factory=threading.RLock)` | Guards this one result: at most one thread computes it, and at most one thread copies it, at a time.  Reentrant so a memoized call that re-enters itself fails with a recursion error rather than silently deadlocking on its own frame. |
| `value` | `Any` | `_MISSING` | The computed result, or the sentinel while it has not been computed yet. |

#### `MemoizedValue.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L111-L120`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L111-L120) (10 LOC)

```python
def resolve(self, *, computation: Callable[[], Any]) -> Any
```

**Explanation:** Returns the result, running the computation if it has not run yet.

**Parameters:**
- `computation`: `Callable[[], Any]` — The call that produces the result on the first request.

**Returns:** `Any` — Returns `self.value`.

**Implementation Details:**
- Mutates state: `self.value`
- Key calls: `computation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:321 (memoize)`

#### `MemoizedValue.resolve_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L122-L135`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L122-L135) (14 LOC)

```python
def resolve_copy(self, *, computation: Callable[[], Any]) -> Any
```

**Explanation:** Returns an independent copy of the result, running the computation if it has not
run yet.

Copying happens under the lock so one cached value is never copied by two
threads at once.

**Parameters:**
- `computation`: `Callable[[], Any]` — The call that produces the result on the first request.

**Returns:** `Any` — Returns `deepcopy(self.value)`.

**Implementation Details:**
- Mutates state: `self.value`
- Key calls: `computation`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:332 (copy_memoize)`

### Class `MemoizationCache`

**Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L139-L277`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L139-L277) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

The memoized results of one owner.

An owner keeps its cache as an attribute of its own, never one inherited from its
class, so a class never shares a cache with its subclasses or with its instances.
The cache copies and pickles as an empty one, so memoizing a call does not stop an
owner from being copied.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_name` | `ClassVar[str]` | `'__memoization_cache__'` | The attribute an owner keeps its cache under.  Spelled as a dunder because a parametrized generic forwards the assignment of every other name to the class it parametrizes, which would make all of its parametrizations share one cache. |
| `registration_lock` | `ClassVar[threading.Lock]` | `threading.Lock()` | Serialises the creation of an owner's cache, so two threads racing to memoize a call on the same owner cannot end up with a cache each. |
| `entries` | `dict[MemoizationKey, MemoizedValue]` | `field(default_factory=dict)` | The result of every memoized call made on the owner so far. |
| `entries_lock` | `threading.Lock` | `field(default_factory=threading.Lock)` | Guards the entry table itself.  Never held while a memoized call runs, so unrelated keys do not wait for each other. |

#### `MemoizationCache.find_or_create`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L177-L195`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L177-L195) (19 LOC)

```python
@classmethod
def find_or_create(cls, *, owner: Any, function_name: str) -> MemoizationCache
```

**Explanation:** Returns the owner's cache, creating it on first use.

**Parameters:**
- `owner`: `Any` — The receiver of the memoized call.
- `function_name`: `str` — The name of the memoized function, for error reporting.

**Returns:** `MemoizationCache`

**Implementation Details:**
- Key calls: `cls.existing_for`, `cls`, `cls.attach`, `cls.can_own_a_cache`, `UnmemoizableOwnerError`
- Raises: `UnmemoizableOwnerError` (If the owner cannot hold a cache.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:304 (_wrap_with_memoization.wrapper)`

#### `MemoizationCache.attach`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L198-L214`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L198-L214) (17 LOC)

```python
@classmethod
def attach(cls, *, owner: Any, cache: MemoizationCache) -> None
```

**Explanation:** Give the owner the cache as an attribute of its own, also where the owner is a
frozen dataclass, which refuses assignments to its fields but holds a cache that
is none of them.

**Parameters:**
- `owner`: `Any` — The receiver of a memoized call, which has no cache yet.
- `cache`: `MemoizationCache` — The cache the owner keeps from now on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `setattr`, `is_dataclass`, `isinstance`, `object.__setattr__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:194 (MemoizationCache.find_or_create)`

#### `MemoizationCache.existing_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L217-L227`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L217-L227) (11 LOC)

```python
@classmethod
def existing_for(cls, *, owner: Any) -> MemoizationCache | None
```

**Explanation:** Looks up an owner's own cache, ignoring the cache of its class or of any class
it inherits from.

**Parameters:**
- `owner`: `Any` — The object to look up the cache of.

**Returns:** `MemoizationCache | None` — The owner's cache, or None if it has never memoized a call.

**Implementation Details:**
- Key calls: `vars(owner).get`, `vars`, `cls.can_own_a_cache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:185 (MemoizationCache.find_or_create)`, `krrood/krrood-core/src/krrood/patterns/caching.py:191 (MemoizationCache.find_or_create)`, `krrood/krrood-core/src/krrood/patterns/caching.py:341 (clear_memoization_cache)`
- Test references: `test/krrood_test/test_patterns/test_memoization.py:134 (test_owner_is_collected_even_when_its_cached_value_references_it)`, `test/krrood_test/test_patterns/test_memoization_thread_safety.py:225 (test_concurrent_memoize_misses_on_distinct_keys_each_compute_once)`

#### `MemoizationCache.can_own_a_cache`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L230-L235`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L230-L235) (6 LOC)

```python
@classmethod
def can_own_a_cache(cls, *, owner: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `owner`: `Any` — The receiver of a memoized call.

**Returns:** `bool` — Whether the owner can store attributes of its own.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:188 (MemoizationCache.find_or_create)`, `krrood/krrood-core/src/krrood/patterns/caching.py:225 (MemoizationCache.existing_for)`

#### `MemoizationCache.entry_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L237-L247`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L237-L247) (11 LOC)

```python
def entry_for(self, *, key: MemoizationKey) -> MemoizedValue
```

**Explanation:** Returns the entry holding the result of one call, creating it on first use.

**Parameters:**
- `key`: `MemoizationKey` — The call to look up.

**Returns:** `MemoizedValue`

**Implementation Details:**
- Key calls: `self.entries.setdefault`, `MemoizedValue`, `self.entries.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:304 (_wrap_with_memoization.wrapper)`

#### `MemoizationCache.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L249-L257`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L249-L257) (9 LOC)

```python
def clear(self) -> None
```

**Explanation:** Forgets every memoized result.

A computation that is still running keeps the entry it started on, so its result
is discarded rather than resurrecting the cleared cache.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.entries.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/caching.py:344 (clear_memoization_cache)`

#### `MemoizationCache.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L259-L263`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L259-L263) (5 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of elements/items held by this object.

**Returns:** `int` — The number of calls whose result the owner has cached.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MemoizationCache.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L265-L270`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L265-L270) (6 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any]) -> MemoizationCache
```

**Explanation:** Returns an empty cache, so a copy of an owner starts out with nothing cached
instead of inheriting results computed for the original.

**Parameters:**
- `memo`: `dict[int, Any]`

**Returns:** `MemoizationCache` — Returns `MemoizationCache()`.

**Implementation Details:**
- Key calls: `MemoizationCache`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MemoizationCache.__reduce__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/caching.py:L272-L277`](../../../../../../../krrood/krrood-core/src/krrood/patterns/caching.py#L272-L277) (6 LOC)

```python
def __reduce__(self) -> tuple[Callable[[], MemoizationCache], tuple[()]]
```

**Explanation:** Pickles as an empty cache, since a lock cannot be pickled and cached results do
not survive the owner they were computed for.

**Returns:** `tuple[Callable[[], MemoizationCache], tuple[()]]` — Returns `(MemoizationCache, ())`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
