[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.cartesian_product`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/cartesian_product.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py) (115 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CartesianProductByRankSum`, a lazy Cartesian product iterator over arbitrary `factors` (including one-shot generators) that enumerates tuples in increasing order of the sum of element ranks (`0`, `1`, `2`, ...) and lexicographic rank order within each sum. It caches read prefixes per factor in `read`, advances each underlying iterator on demand via `_reaches()`, and terminates via `_has_no_tuple_beyond()` as soon as an empty factor is detected or every factor is exhausted beyond the current rank sum.

> **Module docstring:** A cartesian product that is read from its factors only as far as it is iterated.

## Contents

- **Classes:** [`CartesianProductByRankSum`](#class-cartesianproductbyranksum) (5 methods)

## Classes

### Class `CartesianProductByRankSum`

**Source:** [`krrood/krrood-core/src/krrood/patterns/cartesian_product.py:L16-L115`](../../../../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py#L16-L115) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 6 test

The cartesian product of `factors`, the tuples with the lowest sum of ranks
first, so the values every factor yields first are combined before any tuple takes a
later one. Tuples of one rank sum come in the order of the first factor's ranks,
then the second's, and so on.

A factor is read only as far as a tuple reaches into it, and each of its values only
once, so a factor may be a one-off iterator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `factors` | `list[Iterable[Any]]` | *(required)* | The iterables a tuple takes one value of each, in their order. |
| `read` | `list[list[Any]]` | `field(init=False)` | The values read from each factor so far, in the order it yielded them. |
| `_iterators` | `list[Iterator[Any]]` | `field(init=False, repr=False)` | The iterator each factor is read through. |
| `_exhausted` | `list[bool]` | `field(init=False, repr=False)` | Whether each factor has no value beyond those in `read`. |

#### `CartesianProductByRankSum.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/cartesian_product.py:L47-L50`](../../../../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py#L47-L50) (4 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes the lazy iteration state of `CartesianProductByRankSum` from `self.factors` by creating one iterator per factor (`self._iterators`), empty per-factor prefix buffers (`self.read`), and per-factor exhaustion flags (`self._exhausted` initialized to `False`). Because iterators are constructed once and cached into `self.read`, single-pass generators can be traversed safely as combinations are requested.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._exhausted`, `self._iterators`, `self.read`
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CartesianProductByRankSum.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/cartesian_product.py:L52-L69`](../../../../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py#L52-L69) (18 LOC)

```python
def __iter__(self) -> Iterator[tuple[Any, ...]]
```

**Explanation:** Returns an iterator over the elements of this object.

**Returns:** `Iterator[tuple[Any, ...]]` — The tuples, each holding one value per factor, in the order of `factors`.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `count`, `self._ranks_summing_to`, `len`, `all`, `self._reaches`, `enumerate`, `tuple`, `self._has_no_tuple_beyond`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CartesianProductByRankSum._reaches`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/cartesian_product.py:L71-L84`](../../../../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py#L71-L84) (14 LOC)

```python
def _reaches(self, *, index: int, rank: int) -> bool
```

**Explanation:** Read the factor at `index` until it yielded its value at `rank`, or ran out.

**Parameters:**
- `index`: `int` — The position of the factor in `factors`.
- `rank`: `int` — The position of the value in the order the factor yields them.

**Returns:** `bool` — Whether the factor has a value at `rank`.

**Implementation Details:**
- Key calls: `len`, `values.extend`, `islice`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/cartesian_product.py:62 (CartesianProductByRankSum.__iter__)`

#### `CartesianProductByRankSum._has_no_tuple_beyond`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/cartesian_product.py:L86-L100`](../../../../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py#L86-L100) (15 LOC)

```python
def _has_no_tuple_beyond(self, *, rank_sum: int) -> bool
```

**Explanation:** Every factor was asked for its value at `rank_sum` while the tuples up to it
were taken, so each one that has no further value is exhausted by then.

**Parameters:**
- `rank_sum`: `int` — The sum of ranks of the tuples taken last.

**Returns:** `bool` — Whether no tuple has a higher sum of ranks.

**Implementation Details:**
- Key calls: `all`, `sum`, `len`, `any`, `zip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/cartesian_product.py:68 (CartesianProductByRankSum.__iter__)`

#### `CartesianProductByRankSum._ranks_summing_to`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/cartesian_product.py:L103-L115`](../../../../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py#L103-L115) (13 LOC)

```python
@classmethod
def _ranks_summing_to(cls, *, total: int, parts: int) -> Iterator[tuple[int, ...]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `total`: `int` — What the ranks add up to.
- `parts`: `int` — How many ranks there are.

**Returns:** `Iterator[tuple[int, ...]]` — Every tuple of `parts` ranks that add up to `total`.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `range`, `cls._ranks_summing_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/cartesian_product.py:58 (CartesianProductByRankSum.__iter__)`
