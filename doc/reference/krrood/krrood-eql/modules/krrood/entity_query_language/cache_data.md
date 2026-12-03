[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.cache_data`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py) (274 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements low-level caching and lazy domain-iteration primitives powering EQL evaluation: `SeenSet` (exact-key and subset-constraint binding deduplication), `InstanceFilteredDomain` (lazy `isinstance` filtering over heterogeneous iterables), and `ReEnterableLazyIterable` (memoized, concurrently re-enterable lazy iteration that releases idle source generators so suspended frames holding heavy objects like deep-copied worlds can be garbage-collected).

## Contents

- **Classes:** [`SeenSet`](#class-seenset) (4 methods), [`InstanceFilteredDomain`](#class-instancefiltereddomain) (1 methods), [`ReEnterableLazyIterable`](#class-reenterablelazyiterable) (6 methods)

## Classes

### Class `SeenSet`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L16-L95`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L16-L95) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Coverage index for previously seen partial assignments.

This replaces the linear scan with a trie-based index using a fixed key order. An
assignment A is considered covered if there exists a stored constraint C such that
C.items() is a subset of A.items().

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `keys` | `tuple` | `field(default_factory=tuple, repr=False)` |  |
| `all_seen` | `bool` | `field(default=False, init=False)` |  |
| `constraints` | `list` | `field(default_factory=list, init=False, repr=False)` |  |
| `exact` | `set` | `field(default_factory=set, init=False, repr=False)` |  |

#### `SeenSet.add`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L30-L50`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L30-L50) (21 LOC)

```python
def add(self, *, assignment: dict) -> None
```

**Explanation:** Add a constraint (partial assignment) to the coverage index.

**Parameters:**
- `assignment`: `dict`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.all_seen`
- Key calls: `self.constraints.append`, `all`, `self.exact.add`, `tuple`, `ensure_hashable`, `assignment.items`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:885 (Query._get_distinct_results_)`

#### `SeenSet.check`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L52-L78`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L52-L78) (27 LOC)

```python
def check(self, *, assignment: dict) -> bool
```

**Explanation:** Tests whether a binding `assignment` dictionary is already covered by any previously recorded assignment in the deduplication set. It short-circuits to `True` if `self.all_seen` is set; if `assignment` is empty, it flips `self.all_seen = True` and returns `False` on the first observation so an unconstrained branch can populate once. Otherwise it takes an O(1) exact-key lookup (`exact_contains`) when all tracked `self.keys` appear in `assignment`, falling back to a linear subset check against `self.constraints` for partial assignments.

**Contract (Docstring):** Return True if any stored constraint is a subset of the given assignment.

Mirrors previous semantics: encountering an empty assignment flips all_seen
but returns False the first time to allow population.

**Parameters:**
- `assignment`: `dict`

**Returns:** `bool`

**Implementation Details:**
- Mutates state: `self.all_seen`
- Key calls: `all`, `constraint.items`, `self.exact_contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:883 (Query._get_distinct_results_)`

#### `SeenSet.exact_contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L80-L90`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L80-L90) (11 LOC)

```python
def exact_contains(self, *, assignment: dict) -> bool
```

**Explanation:** Return True if the assignment contains all cache keys and the exact key tuple
exists in the cache.

This is an O(1) membership test and does not consult the coverage trie.

**Parameters:**
- `assignment`: `dict`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `tuple`, `ensure_hashable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:69 (SeenSet.check)`

#### `SeenSet.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L92-L95`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L92-L95) (4 LOC)

```python
def clear(self)
```

**Explanation:** Resets all deduplication state on `SeenSet` by setting `self.all_seen = False` and clearing both `self.constraints` and `self.exact`. Invoked when resetting cached evaluation state across fresh query runs or quantifier restarts.

**Implementation Details:**
- Mutates state: `self.all_seen`
- Key calls: `self.exact.clear`, `self.constraints.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:777 (Query._produce_results_)`

### Class `InstanceFilteredDomain`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L99-L124`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L99-L124) | **Bases:** `Generic[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A re-iterable view over a domain that yields only the elements that are instances of
a type.

Unlike `filter`, which is a one-shot iterator that eagerly holds
`iter(domain)` for its whole lifetime, this creates a fresh underlying iterator on
every iteration and holds none between them. That keeps
`ReEnterableLazyIterable` able to release and recreate its source, so a
domain whose iterator only holds a heavy object in its suspended frame (for example
a location generator that deep-copied the world) is not pinned for the variable's
whole life.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_` | `type` | *(required)* | The type each yielded element must be an instance of. |
| `domain` | `Iterable[T]` | *(required)* | The underlying domain to filter. |

#### `InstanceFilteredDomain.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L123-L124`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L123-L124) (2 LOC)

```python
def __iter__(self) -> Iterator[T]
```

**Explanation:** Lazily yields only elements from `self.domain` that satisfy `isinstance(element, self.type_)`. Used to wrap heterogeneous source domains (such as `SymbolGraph` collections or custom iterables) so an EQL `Variable` only iterates over objects conforming to its declared Python type.

**Returns:** `Iterator[T]`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ReEnterableLazyIterable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L128-L274`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L128-L274) | **Bases:** `Generic[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A wrapper for an iterable that allows multiple iterations over its elements,
materializing values as they are iterated over.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `iterable` | `Iterator[T] \| None` | `field(default=None)` | The live source iterator currently feeding new values, or `None` when it has been released.  It is recreated on demand from `_source` so releasing it never loses values still to come. |
| `materialized_values` | `list[T]` | `field(default_factory=list)` | The materialized values of the iterable. |
| `_source` | `Iterable[T] \| None` | `field(default=None, init=False, repr=False)` | The original iterable, kept so a released source iterator can be recreated for a later iteration. |
| `_source_is_re_iterable` | `bool` | `field(default=False, init=False)` | Whether iterating `_source` yields a fresh iterator each time; only then can the live source be released early and recreated without losing values. |
| `_source_exhausted` | `bool` | `field(default=False, init=False)` | Whether the source has been fully materialized; once true, iterations serve only from the buffer. |
| `_active_iteration_count` | `int` | `field(default=0, init=False, repr=False)` | How many iterations are currently in flight, so the source is only released when none remain. |

#### `ReEnterableLazyIterable.set_iterable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L172-L190`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L172-L190) (19 LOC)

```python
def set_iterable(self, *, iterable)
```

**Explanation:** Set the iterable and wrap it in a generator.

This is needed because of the weakref data we get from SymbolGraph. If we do `self.iterable = iterable` and
weakref instances die, the iterable would have None values for them. But if we wrap it in a generator,
they are actually removed, and the generator doesn't find them, which is the wanted behavior.

Replacing the iterable also discards any values materialized from the previous one, so re-targeting a
variable's domain (e.g. to classify a different case) does not leak prior values.

**Parameters:**
- `iterable`

**Implementation Details:**
- Mutates state: `self._source`, `self._source_exhausted`, `self._source_is_re_iterable`, `self.iterable`, `self.materialized_values`
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:158 (InstancesOfType.__post_init__)`
- Test references: `test/krrood_test/test_eql/test_domain_iteration_release.py:79 (test_re_enterable_lazy_iterable_replays_after_source_release)`

#### `ReEnterableLazyIterable.__iter__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L192-L229`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L192-L229) (38 LOC)

```python
def __iter__(self)
```

**Explanation:** Provides re-enterable, memoized lazy iteration over a potentially expensive or single-pass source iterable so multiple simultaneous nested loops can share materialized elements. It first replays already cached entries from `self.materialized_values`; once past the cached prefix, if not `_source_exhausted`, it calls `_ensure_source()`, pulls the next item from `self.iterable`, appends it to `self.materialized_values`, and yields it (marking `_source_exhausted = True` and releasing the underlying iterator on `StopIteration`). An `_active_iteration_count` guarded by a `finally` block calls `_release_source_if_idle()` when no iterators remain active so suspended generator frames holding heavy objects (like deep-copied worlds) can be garbage-collected.

**Contract (Docstring):** Iterate over the values, materializing them as they are iterated over.

This allows multiple iterations over the iterable simultaneously, and it also
allows for efficient access to previously materialized values.

When a re-iterable source has no iteration left in flight its live iterator is
released, so a source that only holds a heavy object in its suspended frame (for
example a location generator that deep-copied the world) does not keep it alive;
a later iteration recreates the source and skips the already-materialized
values.

**Returns:** An iterator over the values.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self._active_iteration_count`, `self._source_exhausted`
- Key calls: `len`, `self._ensure_source`, `next`, `self._release_source`, `self.materialized_values.append`, `self._release_source_if_idle`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.variable.ExistingValues.__iter__`, `krrood.entity_query_language.core.variable.InstancesOfType.__iter__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:140 (ExistingValues.__iter__)`

#### `ReEnterableLazyIterable._release_source_if_idle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L231-L242`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L231-L242) (12 LOC)

```python
def _release_source_if_idle(self) -> None
```

**Explanation:** Release the live source once nothing is iterating it, but only when it can be
recreated without losing values (a re-iterable source that is not yet
exhausted).

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._release_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:229 (ReEnterableLazyIterable.__iter__)`

#### `ReEnterableLazyIterable._ensure_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L244-L256`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L244-L256) (13 LOC)

```python
def _ensure_source(self) -> None
```

**Explanation:** Recreate the live source iterator if it was released, skipping the values
already materialized.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.iterable`
- Key calls: `next`, `islice`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:217 (ReEnterableLazyIterable.__iter__)`

#### `ReEnterableLazyIterable._release_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L258-L266`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L258-L266) (9 LOC)

```python
def _release_source(self) -> None
```

**Explanation:** Close and drop the live source iterator so its suspended frame (and anything it
holds) is freed.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.iterable`
- Key calls: `released_source.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:222 (ReEnterableLazyIterable.__iter__)`, `krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:242 (ReEnterableLazyIterable._release_source_if_idle)`

#### `ReEnterableLazyIterable.__bool__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py:L268-L274`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/cache_data.py#L268-L274) (7 LOC)

```python
def __bool__(self)
```

**Explanation:** Return True if the iterable has values, False otherwise.

**Returns:** Returns `bool(self.materialized_values) or (not self._source_exhausted and self._source is not None)`.

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
