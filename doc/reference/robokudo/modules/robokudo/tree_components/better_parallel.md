[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.tree_components.better_parallel`

- **Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py) (160 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 6 classes, 0 top-level functions, 5 total functions/methods (4 active, 0 test-only, 1 unreferenced)

## Overview

Provides `ParallelPolicy` (`Base`, `SuccessOnAll`, `SuccessOnOne`, `SuccessOnSelected`) and an enhanced `Parallel` subclass of `py_trees.composites.Parallel` with explicit synchronized-child skipping and running-child interruption on termination.

> **Module docstring:** Enhanced parallel behavior tree components.

This module provides enhanced parallel behavior tree components that improve upon
the standard py_trees parallel implementation. It supports:

* Configurable success policies
* Synchronization options
* Child status management
* Improved interrupt handling

The module is primarily used for:

* Complex parallel task execution
* Synchronized behavior coordination
* Robust failure handling

## Contents

- **Classes:** [`ParallelPolicy`](#class-parallelpolicy) (0 methods), [`ParallelPolicy.Base`](#class-parallelpolicybase) (1 methods), [`ParallelPolicy.SuccessOnAll`](#class-parallelpolicysuccessonall) (1 methods), [`ParallelPolicy.SuccessOnOne`](#class-parallelpolicysuccessonone) (1 methods), [`ParallelPolicy.SuccessOnSelected`](#class-parallelpolicysuccessonselected) (1 methods), [`Parallel`](#class-parallel) (1 methods)

## Classes

### Class `ParallelPolicy`

**Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L28-L100`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L28-L100) | **Bases:** `object` | **Class references:** 6 prod, 0 test

Configurable policies for parallel behavior execution.

This class provides policy configurations that determine how parallel behaviors
complete based on their children's status.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ParallelPolicy.Base`

**Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L36-L51`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L36-L51) | **Bases:** `object` | **Class references:** 3 prod, 0 test

Base class for parallel policies.

> **Warning:**
   Should never be used directly. Use derived policy classes instead.

#### `ParallelPolicy.Base.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L44-L51`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L44-L51) (8 LOC)

```python
def __init__(self, synchronise: bool=False) -> None
```

**Explanation:** Initialize base policy.

**Parameters:**
- `synchronise`: `bool` = `False`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.synchronise`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/tree_components/better_parallel.py:67 (SuccessOnAll.__init__)`, `robokudo/src/robokudo/tree_components/better_parallel.py:82 (SuccessOnOne.__init__)`, `robokudo/src/robokudo/tree_components/better_parallel.py:99 (SuccessOnSelected.__init__)`

### Class `ParallelPolicy.SuccessOnAll`

**Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L53-L67`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L53-L67) | **Bases:** `Base` | **Class references:** 0 prod, 0 test

Policy requiring all children to succeed.

Returns SUCCESS only when each child returns SUCCESS. With synchronization,
successful children are skipped until all succeed or one fails.

#### `ParallelPolicy.SuccessOnAll.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L61-L67`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L61-L67) (7 LOC)

```python
def __init__(self, synchronise: bool=True) -> None
```

**Explanation:** Initialize SuccessOnAll policy.

**Parameters:**
- `synchronise`: `bool` = `True` — Stop ticking successful children until all succeed

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/tree_components/better_parallel.py:82 (SuccessOnOne.__init__)`, `robokudo/src/robokudo/tree_components/better_parallel.py:99 (SuccessOnSelected.__init__)`

### Class `ParallelPolicy.SuccessOnOne`

**Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L69-L82`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L69-L82) | **Bases:** `Base` | **Class references:** 0 prod, 0 test

Policy requiring only one child to succeed.

Returns SUCCESS when at least one child succeeds and others are RUNNING.

#### `ParallelPolicy.SuccessOnOne.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L76-L82`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L76-L82) (7 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize SuccessOnOne policy.

No configuration needed as synchronization is always disabled.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/tree_components/better_parallel.py:67 (SuccessOnAll.__init__)`, `robokudo/src/robokudo/tree_components/better_parallel.py:99 (SuccessOnSelected.__init__)`

### Class `ParallelPolicy.SuccessOnSelected`

**Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L84-L100`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L84-L100) | **Bases:** `Base` | **Class references:** 0 prod, 0 test

Policy requiring specific children to succeed.

Returns SUCCESS when all specified children succeed. With synchronization,
successful children are skipped until all specified succeed or one fails.

#### `ParallelPolicy.SuccessOnSelected.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L92-L100`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L92-L100) (9 LOC)

```python
def __init__(self, children: list[Behaviour], synchronise: bool=True) -> None
```

**Explanation:** Initialize SuccessOnSelected policy.

**Parameters:**
- `children`: `list[Behaviour]` — List of children that must succeed
- `synchronise`: `bool` = `True` — Stop ticking successful children until specified succeed

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.children`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/tree_components/better_parallel.py:67 (SuccessOnAll.__init__)`, `robokudo/src/robokudo/tree_components/better_parallel.py:82 (SuccessOnOne.__init__)`

### Class `Parallel`

**Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L103-L160`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L103-L160) | **Bases:** `OriginalParallel` | **Class references:** 4 prod, 0 test

Enhanced parallel behavior tree node.

This class extends py_trees.composites.Parallel with:

* Improved policy handling
* Better child status management
* Proper interrupt propagation

> **Note:**
   Children are ticked in sequence but may run concurrently.

#### `Parallel.tick`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/tree_components/better_parallel.py:L117-L160`](../../../../../../robokudo/src/robokudo/tree_components/better_parallel.py#L117-L160) (44 LOC)

```python
def tick(self) -> Iterator[OriginalParallel | Any]
```

**Explanation:** Custom `py_trees` `Parallel` tick implementation intended to evaluate all children according to `ParallelPolicy.SuccessOnAll` or `ParallelPolicy.SuccessOnOne` with optional synchronization. Calls `self.initialise()` when not already `RUNNING`, iterates children (skipping `SUCCESS` children when `policy.synchronise` is set), computes `new_status` (`FAILURE` if any child failed, otherwise policy-dependent `SUCCESS` or `RUNNING`), interrupts still-running children with `child.stop(Status.INVALID)` once a final status is reached, and yields `self`. Currently unreferenced in favor of `py_trees`'s native `Parallel`.

**Contract (Docstring):** Tick all children according to policy.

This method:
* Initializes if not running
* Ticks each child according to policy
* Updates status based on children and policy
* Handles interrupts for running children

:yield: Reference to self or children during traversal

**Returns:** `Iterator[OriginalParallel | Any]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self.status`
- Key calls: `child.stop`, `self.stop`, `any`, `isinstance`, `all`, `child.tick`, `self.logger.debug`, `self.initialise`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
