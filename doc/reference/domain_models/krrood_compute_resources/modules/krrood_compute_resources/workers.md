[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_compute_resources`)](../../README.md)

# Module `krrood_compute_resources.workers`

- **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py) (172 lines)
- **Package / Subpackage:** `domain_models/krrood_compute_resources`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements memory-bounded multi-process execution through the generic `ParallelJob[ItemTypeVar, ResultTypeVar]` interface and `WorkerPool`. Dynamically sizes worker counts against `DeviceMemory.free_bytes()`, uses a `spawn` `ProcessPoolExecutor` with round-robin item slicing (`items[worker::number_of_workers]`), and coordinates graceful `SIGINT`/`SIGTERM` shutdown via a shared `EventProxy`, actively powering `krrood/parametrization/trials` campaigns and starting-state generation.

> **Module docstring:** Working through items in several worker processes at once, as many as fit into the
memory of the host, stopping cleanly when asked to.

## Contents

- **Classes:** [`ParallelJob`](#class-paralleljob) (1 methods), [`WorkerPool`](#class-workerpool) (4 methods)

## Classes

### Class `ParallelJob`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L38-L54`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L38-L54) | **Bases:** `Generic[ItemTypeVar, ResultTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Work that is divided among worker processes running in parallel, each working
through a share of the items.

It is sent to each worker's process, so it holds only what can be pickled.

#### `ParallelJob.work_through_items`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L47-L54`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L47-L54) (8 LOC)

```python
@abstractmethod
def work_through_items(self, *, items: list[ItemTypeVar], stop: EventProxy) -> list[ResultTypeVar]
```

**Explanation:** Abstract method implemented by picklable job subclasses to process their worker slice `items` in order while checking `stop` (`EventProxy`) before each item so `SIGINT`/`SIGTERM` halts work cleanly without discarding completed results.

**Parameters:**
- `items`: `list[ItemTypeVar]` — The share of the items of one worker, in order.
- `stop`: `EventProxy` — Set when the job is to stop; checked before each item.

**Returns:** `list[ResultTypeVar]` — The result of every item worked through, in order.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.parametrization.trials.campaigns.TrialCampaign.work_through_items`, `krrood.parametrization.trials.starting_states.StartingStateRecipe.work_through_items`
- Intra-package callers: `domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:126 (WorkerPool.run)`, `domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:118 (WorkerPool.run)`

### Class `WorkerPool`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L61-L172`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L61-L172) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 14 test

Runs a job in as many worker processes as fit into the free memory of the host.

An interrupt or a termination signal to this process lets every worker finish its
current item and stop, keeping what is done.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_workers` | `int` | `1` | How many processes work at once at most; a single worker works in this process. |
| `memory_per_worker` | `int \| None` | `None` | How much memory a worker needs at most, in bytes; `None` when the workers are not sized by memory. |
| `memory` | `DeviceMemory` | `field(default_factory=HostMemory)` | The memory the workers share, such as a `BudgetedMemory` of the host to leave room for other processes. |

#### `WorkerPool.workers_that_fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L86-L100`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L86-L100) (15 LOC)

```python
def workers_that_fit(self) -> int
```

**Explanation:** Computes the effective worker concurrency as `min(self.number_of_workers, free_bytes // self.memory_per_worker)` using `self.memory.free_bytes()`, or returns `self.number_of_workers` directly when `memory_per_worker is None`. If memory sizing yields zero fitting workers, it raises `NotEnoughMemoryForWorkers` with both `memory_per_worker` and `free_bytes`. Called internally by `WorkerPool.run` and externally by `TrialCampaign.run` and `StartingStateRecipe.reach_and_store` in `krrood-probabilistic`.

**Returns:** `int` — How many workers run: `number_of_workers`, or fewer where not that many fit into the free bytes of `memory`.

**Implementation Details:**
- Key calls: `NotEnoughMemoryForWorkers`, `min`, `self.memory.free_bytes`
- Raises: `NotEnoughMemoryForWorkers` (If not even one worker fits.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:131 (TrialCampaign.run)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:102 (StartingStateRecipe.reach_and_store)`
- Intra-package callers: `domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:111 (WorkerPool.run)`
- Test references: `test/krrood_compute_resources_test/test_workers.py:59 (test_the_workers_are_as_many_as_fit_into_the_free_memory)`, `test/krrood_compute_resources_test/test_workers.py:69 (test_no_more_workers_run_than_asked_for)`

#### `WorkerPool.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L102-L132`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L102-L132) (31 LOC)

```python
def run(self, *, job: ParallelJob[ItemTypeVar, ResultTypeVar], items: list[ItemTypeVar]) -> list[ResultTypeVar]
```

**Explanation:** Executes a `ParallelJob` over `items` across up to `workers_that_fit()` processes using a `spawn` multiprocessing context and a shared `manager.Event()` wrapped in `stopping_on_signals`. When only one worker fits or is configured, it runs `job.work_through_items` directly in the current process; otherwise it spawns a `ProcessPoolExecutor` with `initializer=self.ignore_interrupts`, distributes items round-robin via `items[worker::number_of_workers]`, and flattens each worker's ordered result list. Used by `TrialCampaign.run` and `StartingStateRecipe.reach_and_store` in `krrood-probabilistic`.

**Parameters:**
- `job`: `ParallelJob[ItemTypeVar, ResultTypeVar]` — The job to run.
- `items`: `list[ItemTypeVar]` — What the job works through; each worker gets every n-th item.

**Returns:** `list[ResultTypeVar]` — The results of every item worked through, worker by worker.

**Implementation Details:**
- Key calls: `context.Manager`, `self.stopping_on_signals`, `manager.Event`, `job.work_through_items`, `ProcessPoolExecutor`, `pool.submit`, `range`, `worker.result`, `get_context`, `self.workers_that_fit`
- Raises: `NotEnoughMemoryForWorkers` (If not even one worker fits.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:136 (TrialCampaign.run)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:139 (TrialCampaign.run)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/starting_states.py:104 (StartingStateRecipe.reach_and_store)`
- Test references: `test/krrood_compute_resources_test/test_workers.py:30 (test_a_single_worker_works_through_every_item_in_order)`, `test/krrood_compute_resources_test/test_workers.py:41 (test_several_workers_work_through_every_item)`, `test/krrood_compute_resources_test/test_workers.py:81 (test_a_pool_whose_worker_does_not_fit_is_refused)`, `test/krrood_compute_resources_test/test_workers.py:95 (run_pool)`

#### `WorkerPool.stopping_on_signals`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L136-L164`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L136-L164) (29 LOC)

```python
@staticmethod
@contextmanager
def stopping_on_signals(*, stop: EventProxy) -> Iterator[EventProxy]
```

**Explanation:** Static context manager that temporarily installs a signal handler for `SIGINT` and `SIGTERM` which sets the shared `stop` `EventProxy` instead of aborting the process, restoring the prior handlers in a `finally` block. When called outside `threading.main_thread()`, where Python prohibits signal registration, it yields `stop` unchanged without touching signal handlers. Used by `WorkerPool.run` to coordinate cooperative shutdown across worker processes.

**Parameters:**
- `stop`: `EventProxy` — Set once this process is interrupted or asked to terminate.

**Returns:** `Iterator[EventProxy]` — A context in which the interrupt and the termination signal set `stop` instead of ending the process; outside the main thread, where no signal can be handled, they keep their handling.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `previous_handlers.items`, `signal.signal`, `signal.getsignal`, `threading.current_thread`, `threading.main_thread`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:115 (WorkerPool.run)`

##### `WorkerPool.stopping_on_signals.<locals>.request_stop`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L152-L156`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L152-L156) (5 LOC)

```python
def request_stop(signal_number: int, frame: Any) -> None
```

**Explanation:** Handles a signal by asking the job to stop.

**Parameters:**
- `signal_number`: `int`
- `frame`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `stop.set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `stopping_on_signals` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorkerPool.ignore_interrupts`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:L167-L172`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py#L167-L172) (6 LOC)

```python
@staticmethod
def ignore_interrupts() -> None
```

**Explanation:** Static `ProcessPoolExecutor` initializer that sets `signal.SIGINT` to `signal.SIG_IGN` in spawned worker processes. Because terminal interrupts are delivered to the entire process group, ignoring `SIGINT` in children ensures only the parent's `stopping_on_signals` handler coordinates shutdown via the shared `stop` event.

**Contract (Docstring):** Lets a worker process ignore interrupts, which reach every process of a
terminal, so that only this process decides when the workers stop.

**Returns:** `None`

**Implementation Details:**
- Key calls: `signal.signal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_compute_resources/src/krrood_compute_resources/workers.py:122 (WorkerPool.run)`
