[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.trials.campaigns`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py) (165 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 4 classes, 0 top-level functions, 8 total functions/methods (7 active, 1 test-only, 0 unreferenced)

## Overview

Defines the parallel trial execution framework (`TrialPerformer`, `TrialStore`, `TrialSetup`, and `TrialCampaign`), subclassing `krrood_compute_resources.workers.ParallelJob`. Orchestrates memory-checked worker pools, optional in-process pilot trials that abort early via `OutcomeDidNotVaryInPilot` if success never varies, and incremental per-trial persistence across repetitions.

> **Module docstring:** Trying trials of a behaviour and keeping them, many at once in worker processes.

## Contents

- **Classes:** [`TrialPerformer`](#class-trialperformer) (1 methods), [`TrialStore`](#class-trialstore) (2 methods), [`TrialSetup`](#class-trialsetup) (2 methods), [`TrialCampaign`](#class-trialcampaign) (3 methods)

## Classes

### Class `TrialPerformer`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L24-L36`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L24-L36) | **Bases:** `Generic[ParametersTypeVar, TrialTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Tries a behaviour with given parameters, each time from the same starting state.

#### `TrialPerformer.perform`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L32-L36`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L32-L36) (5 LOC)

```python
@abstractmethod
def perform(self, *, parameters: ParametersTypeVar) -> TrialTypeVar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `parameters`: `ParametersTypeVar` — The parameters to try.

**Returns:** `TrialTypeVar` — The trial, with what came of it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:150 (TrialCampaign.work_through_items)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:158 (throw)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:191 (test_trials_are_read_back_by_the_state_they_started_from)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:496 (throws_in_the_wind)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:598 (drawn_throws)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:612 (test_the_next_campaign_drawn_near_the_successes_succeeds_more_often)` (+1 more)

### Class `TrialStore`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L40-L55`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L40-L55) | **Bases:** `Generic[TrialTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Keeps trials, each as soon as it is tried.

#### `TrialStore.prepare`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L45-L49`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L45-L49) (5 LOC)

```python
def prepare(self) -> None
```

**Explanation:** Makes the store ready for workers to keep trials in at once, such as by creating
its tables; by default there is nothing to make ready.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.parametrization.trials.database.DatabaseTrialStore.prepare`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:132 (TrialCampaign.run)`

#### `TrialStore.add`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L52-L55`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L52-L55) (4 LOC)

```python
@abstractmethod
def add(self, *, trial: TrialTypeVar) -> None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `trial`: `TrialTypeVar` — The trial to keep.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.parametrization.trials.database.DatabaseTrialStore.add`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:151 (TrialCampaign.work_through_items)`

### Class `TrialSetup`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L59-L78`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L59-L78) | **Bases:** `Generic[ParametersTypeVar, TrialTypeVar]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Everything a worker of a campaign tries trials with; it is sent to each worker's
process, so it holds only what can be pickled and builds the rest there.

#### `TrialSetup.performing`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L66-L72`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L66-L72) (7 LOC)

```python
@abstractmethod
def performing(self) -> AbstractContextManager[TrialPerformer[ParametersTypeVar, TrialTypeVar]]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `AbstractContextManager[TrialPerformer[ParametersTypeVar, TrialTypeVar]]` — A context in which the performer can try trials, such as a running simulation of the starting state, closed once the worker is done.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:146 (TrialCampaign.work_through_items)`

#### `TrialSetup.create_store`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L75-L78`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L75-L78) (4 LOC)

```python
@abstractmethod
def create_store(self) -> TrialStore[TrialTypeVar]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `TrialStore[TrialTypeVar]` — Where the worker keeps its trials.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:132 (TrialCampaign.run)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:144 (TrialCampaign.work_through_items)`
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:215 (test_only_the_states_wanted_are_kept)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:235 (test_trials_start_from_a_state_the_recipe_kept)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:264 (test_a_single_worker_keeps_every_trial_it_tries)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:283 (test_several_workers_keep_every_trial_of_their_share)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:333 (test_a_campaign_whose_pilot_trials_all_fail_stops_after_them)` (+3 more)

### Class `TrialCampaign`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L85-L165`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L85-L165) | **Bases:** `ParallelJob[ParametersTypeVar, bool]`, `Generic[ParametersTypeVar, TrialTypeVar]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 10 test

Tries the parameters of a source, each `repetitions` times, in several worker
processes at once, keeping every trial as soon as it is tried.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `setup` | `TrialSetup[ParametersTypeVar, TrialTypeVar]` | *(required)* | What every worker tries its trials with. |
| `parameter_source` | `ParameterSource[ParametersTypeVar]` | *(required)* | Gives the parameters to try. |
| `repetitions` | `int` | `1` | How often each parameters is tried, so that a success rate is learned for it where the same parameters do not always lead to the same outcome.  Every parameters is tried once before any is tried again. |
| `pilot_trials` | `int` | `0` | How many of the first trials are tried in this process before any worker starts, to make sure their outcome varies; none when `0`. |
| `worker_pool` | `WorkerPool` | `field(default_factory=WorkerPool)` | The workers that try the trials after the pilot. |

#### `TrialCampaign.run`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L122-L139`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L122-L139) (18 LOC)

```python
def run(self) -> int
```

**Explanation:** Implementation defined in source.

**Returns:** `int` — How many trials were kept; fewer than given when the campaign was stopped.

**Implementation Details:**
- Key calls: `len`, `self.worker_pool.run`, `WorkerPool().run`, `WorkerPool`, `self.raise_unless_the_outcome_varies`, `self.parameter_source.parameters_to_try`, `self.setup.create_store().prepare`, `self.setup.create_store`, `self.worker_pool.workers_that_fit`
- Raises: `NotEnoughMemoryForWorkers` (If not even one worker fits into the working memory.); `OutcomeDidNotVaryInPilot` (If every pilot trial came out the same.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:233 (test_trials_start_from_a_state_the_recipe_kept)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:261 (test_a_single_worker_keeps_every_trial_it_tries)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:282 (test_several_workers_keep_every_trial_of_their_share)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:304 (test_workers_that_need_more_memory_than_is_free_are_refused)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:331 (test_a_campaign_whose_pilot_trials_all_fail_stops_after_them)` (+4 more)

#### `TrialCampaign.work_through_items`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L141-L153`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L141-L153) (13 LOC)

```python
def work_through_items(self, *, items: list[ParametersTypeVar], stop: EventProxy) -> list[bool]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `items`: `list[ParametersTypeVar]` — The share of the items of one worker, in order.
- `stop`: `EventProxy` — Set when the job is to stop; checked before each item.

**Returns:** `list[bool]` — The result of every item worked through, in order.

**Implementation Details:**
- Key calls: `self.setup.performing`, `stop.is_set`, `performer.perform`, `store.add`, `successes.append`, `self.setup.create_store`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_compute_resources.workers.ParallelJob.work_through_items) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_compute_resources.workers.ParallelJob.work_through_items`

#### `TrialCampaign.raise_unless_the_outcome_varies`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:L156-L165`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py#L156-L165) (10 LOC)

```python
@staticmethod
def raise_unless_the_outcome_varies(*, successes: list[bool]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `successes`: `list[bool]` — Whether each pilot trial succeeded.

**Returns:** `None`

**Implementation Details:**
- Key calls: `OutcomeDidNotVaryInPilot`, `len`, `set`
- Raises: `OutcomeDidNotVaryInPilot` (If every pilot trial came out the same.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/campaigns.py:137 (TrialCampaign.run)`
