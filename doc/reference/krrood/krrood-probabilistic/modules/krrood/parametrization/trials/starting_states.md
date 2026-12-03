[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.trials.starting_states`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py) (116 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 3 classes, 0 top-level functions, 8 total functions/methods (7 active, 1 test-only, 0 unreferenced)

## Overview

Defines `StateReacher`, `StateStore`, and `StartingStateRecipe` (a `ParallelJob` subclass) for reaching candidate trial starting states in parallel workers, filtering them with `is_wanted`, and storing valid states under persistent integer IDs before running a `TrialCampaign`.

> **Module docstring:** Reaching the state a behaviour's trials start from, checking it is the state wanted, and
keeping every state that is.

## Contents

- **Classes:** [`StateReacher`](#class-statereacher) (1 methods), [`StateStore`](#class-statestore) (2 methods), [`StartingStateRecipe`](#class-startingstaterecipe) (5 methods)

## Classes

### Class `StateReacher`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L27-L37`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L27-L37) | **Bases:** `Generic[StateTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Reaches a state by the steps that lead to it, each time anew.

#### `StateReacher.reach`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L33-L37`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L33-L37) (5 LOC)

```python
@abstractmethod
def reach(self) -> StateTypeVar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StateTypeVar` — The state the steps led to, which need not be the one wanted, since reaching it can fail and physics varies.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:113 (StartingStateRecipe.work_through_items)`

### Class `StateStore`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L41-L58`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L41-L58) | **Bases:** `Generic[StateTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Keeps the states trials start from, each as soon as it is reached, under an id the
trials refer to it by.

#### `StateStore.prepare`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L47-L51`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L47-L51) (5 LOC)

```python
def prepare(self) -> None
```

**Explanation:** Makes the store ready for workers to keep states in at once, such as by creating
its tables; by default there is nothing to make ready.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:103 (StartingStateRecipe.reach_and_store)`

#### `StateStore.add`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L54-L58`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L54-L58) (5 LOC)

```python
@abstractmethod
def add(self, *, state: StateTypeVar) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `state`: `StateTypeVar` — The state to keep.

**Returns:** `int` — The id it is kept under, such as its database id.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:115 (StartingStateRecipe.work_through_items)`

### Class `StartingStateRecipe`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L65-L116`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L65-L116) | **Bases:** `ParallelJob[int, int]`, `Generic[StateTypeVar]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

How to reach the state the trials of a behaviour start from and how to tell it is
the one wanted; attempts to reach it run in several workers at once, and every state
that is the one wanted is kept.

#### `StartingStateRecipe.reaching`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L73-L77`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L73-L77) (5 LOC)

```python
@abstractmethod
def reaching(self) -> AbstractContextManager[StateReacher[StateTypeVar]]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `AbstractContextManager[StateReacher[StateTypeVar]]` — A context in which the reacher can reach states, such as a running simulation, closed once the worker is done.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:109 (StartingStateRecipe.work_through_items)`

#### `StartingStateRecipe.is_wanted`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L80-L85`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L80-L85) (6 LOC)

```python
@abstractmethod
def is_wanted(self, *, state: StateTypeVar) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `state`: `StateTypeVar` — A state the steps led to.

**Returns:** `bool` — Whether it is the state the trials are to start from, such as an object being held and touching its target.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:114 (StartingStateRecipe.work_through_items)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:220 (test_only_the_states_wanted_are_kept)`

#### `StartingStateRecipe.create_store`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L88-L91`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L88-L91) (4 LOC)

```python
@abstractmethod
def create_store(self) -> StateStore[StateTypeVar]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StateStore[StateTypeVar]` — Where a worker keeps the states that are the one wanted.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:103 (StartingStateRecipe.reach_and_store)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:107 (StartingStateRecipe.work_through_items)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:215 (test_only_the_states_wanted_are_kept)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:235 (test_trials_start_from_a_state_the_recipe_kept)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:264 (test_a_single_worker_keeps_every_trial_it_tries)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:283 (test_several_workers_keep_every_trial_of_their_share)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:333 (test_a_campaign_whose_pilot_trials_all_fail_stops_after_them)` (+3 more)

#### `StartingStateRecipe.reach_and_store`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L93-L104`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L93-L104) (12 LOC)

```python
def reach_and_store(self, *, attempts: int, worker_pool: WorkerPool) -> list[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attempts`: `int` — How often to try to reach the state.
- `worker_pool`: `WorkerPool` — The workers the attempts are divided among.

**Returns:** `list[int]` — The id of every state reached that is the one wanted; fewer than attempted when the attempts were stopped.

**Implementation Details:**
- Key calls: `worker_pool.run`, `list`, `range`, `self.create_store().prepare`, `self.create_store`, `worker_pool.workers_that_fit`
- Raises: `NotEnoughMemoryForWorkers` (If not even one worker fits into the memory.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:212 (test_only_the_states_wanted_are_kept)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:229 (test_trials_start_from_a_state_the_recipe_kept)`

#### `StartingStateRecipe.work_through_items`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:L106-L116`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py#L106-L116) (11 LOC)

```python
def work_through_items(self, *, items: list[int], stop: EventProxy) -> list[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `items`: `list[int]` — The share of the items of one worker, in order.
- `stop`: `EventProxy` — Set when the job is to stop; checked before each item.

**Returns:** `list[int]` — The result of every item worked through, in order.

**Implementation Details:**
- Key calls: `self.reaching`, `stop.is_set`, `reacher.reach`, `self.is_wanted`, `stored_ids.append`, `store.add`, `self.create_store`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_compute_resources.workers.ParallelJob.work_through_items) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_compute_resources.workers.ParallelJob.work_through_items`
