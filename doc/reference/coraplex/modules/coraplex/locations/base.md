[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.locations.base`

- **Source:** [`coraplex/src/coraplex/locations/base.py`](../../../../../../coraplex/src/coraplex/locations/base.py) (49 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 1 test-only, 0 unreferenced)

## Overview

Defines the abstract `Location` base class implementing `Iterable[Pose2D]` for regions of 2D standing poses sampled lazily during plan grounding. Its `__iter__` uses `yield from self.candidates()` so that EQL's `variable(Pose2D, domain=...)` does not trigger expensive costmap generation while the plan is still being constructed, and `ground()` returns the first candidate pose.

> **Module docstring:** The regions a robot can be sent to, iterated as the poses sampled from them.

## Contents

- **Classes:** [`Location`](#class-location) (3 methods)

## Classes

### Class `Location`

**Source:** [`coraplex/src/coraplex/locations/base.py:L16-L49`](../../../../../../coraplex/src/coraplex/locations/base.py#L16-L49) | **Bases:** `Iterable[Pose2D]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

A region of poses the robot can be sent to, iterated as the pose candidates sampled
from it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_samples` | `int` | `field(default=2000, kw_only=True)` | How many candidates to sample at most. |

#### `Location.candidates`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/locations/base.py:L28-L33`](../../../../../../coraplex/src/coraplex/locations/base.py#L28-L33) (6 LOC)

```python
@abstractmethod
def candidates(self) -> Iterator[Pose2D]
```

**Explanation:** Sample pose candidates from this location, `number_of_samples` of them.

**Returns:** `Iterator[Pose2D]` — The pose candidates, in the order they should be tried.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `coraplex.locations.costmaps.Costmap.candidates`, `coraplex.locations.locations.CostmapLocation.candidates`, `coraplex.locations.locations.ReachabilityLocation.candidates`
- Intra-package callers: `coraplex/src/coraplex/locations/base.py:49 (Location.__iter__)`
- Test references: `test/coraplex_test/test_costmaps.py:369 (test_sample_to_pose_gau)`

#### `Location.ground`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/locations/base.py:L35-L39`](../../../../../../coraplex/src/coraplex/locations/base.py#L35-L39) (5 LOC)

```python
def ground(self) -> Pose2D
```

**Explanation:** Implementation defined in source.

**Returns:** `Pose2D` — The first pose candidate of this location.

**Implementation Details:**
- Key calls: `next`, `iter`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/coraplex_test/test_locations.py:133 (test_a_location_grounds_to_its_first_candidate)`

#### `Location.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/locations/base.py:L41-L49`](../../../../../../coraplex/src/coraplex/locations/base.py#L41-L49) (9 LOC)

```python
def __iter__(self) -> Iterator[Pose2D]
```

**Explanation:** > **Warning:**
    Must stay a generator, so nothing is sampled before the first `next`.
    EQL's `variable` calls `iter` on its domain while the plan is built.

**Returns:** `Iterator[Pose2D]` — The candidates of this location.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.candidates`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
