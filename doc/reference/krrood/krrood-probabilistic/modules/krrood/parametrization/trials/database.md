[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.trials.database`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py) (88 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (4 active, 1 test-only, 0 unreferenced)

## Overview

Implements `DatabaseTrialStore`, an abstract `TrialStore` backed by SQLAlchemy and ORMatic `DataAccessObject` classes. Manages per-worker `Session` creation, schema table creation via `prepare()`, transactional per-trial commits stamped with `starting_state_id`, and ordered retrieval of stored trials via `stored_trials()`.

> **Module docstring:** Keeping trials in a database through ormatic, as episodes of the state they started
from.

## Contents

- **Classes:** [`DatabaseTrialStore`](#class-databasetrialstore) (5 methods)

## Classes

### Class `DatabaseTrialStore`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:L24-L88`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py#L24-L88) | **Bases:** `TrialStore[TrialTypeVar]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Keeps the trials of one starting state in a database through ormatic, each in a
transaction of its own, so that workers in other processes can keep theirs at once.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `database_url` | `str` | *(required)* | Where the database is, as SQLAlchemy names it. |
| `starting_state_id` | `int \| None` | `None` | The database id of the state every trial kept here started from; `None` for trials of a state that is not stored. |

#### `DatabaseTrialStore.data_access_object_class`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:L43-L50`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py#L43-L50) (8 LOC)

```python
@property
@abstractmethod
def data_access_object_class(self) -> type[DataAccessObject]
```

**Explanation:** The class ormatic generated for the trials.

> **Note:**
    Import the generated interface inside this property, so each worker
    process loads it before converting its first trial.

**Returns:** `type[DataAccessObject]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:65 (DatabaseTrialStore.prepare)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:74 (DatabaseTrialStore.add)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:82 (DatabaseTrialStore.stored_trials)`

#### `DatabaseTrialStore.session`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:L53-L57`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py#L53-L57) (5 LOC)

```python
@cached_property
def session(self) -> Session
```

**Explanation:** The session the trials are kept and read in, opened in the process that uses it.

**Returns:** `Session` — Returns `Session(create_engine(self.database_url))`.

**Implementation Details:**
- Key calls: `Session`, `create_engine`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 22, tests: 8)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:74 (DatabaseTrialStore.add)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:75 (DatabaseTrialStore.add)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:88 (DatabaseTrialStore.stored_trials)`
- Test references: `test/krrood_test/dataset/throwing_trials.py:158 (CourtsInADatabase.add)`, `test/krrood_test/dataset/throwing_trials.py:159 (CourtsInADatabase.add)`, `test/krrood_test/dataset/throwing_trials.py:169 (CourtsInADatabase.stored_court)`, `test/krrood_test/test_ormatic/test_multiple_inheritance.py:569 (test_a_limited_query_loads_the_objects_it_selected_when_joining_its_selection.rename_the_first_item_after_the_selection)`, `test/krrood_test/test_ripple_down_rules/test_rdr_alchemy.py:57 (TestAlchemyRDR.setUpClass)` (+3 more)

#### `DatabaseTrialStore.prepare`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:L59-L66`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py#L59-L66) (8 LOC)

```python
def prepare(self) -> None
```

**Explanation:** Unlike `TrialStore.prepare`, creates the tables of the trials, unless they
exist.

**Returns:** `None`

**Implementation Details:**
- Key calls: `engine.dispose`, `self.data_access_object_class.metadata.create_all`, `create_engine`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.trials.campaigns.TrialStore.prepare) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.trials.campaigns.TrialStore.prepare`

#### `DatabaseTrialStore.add`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:L68-L75`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py#L68-L75) (8 LOC)

```python
def add(self, *, trial: TrialTypeVar) -> None
```

**Explanation:** Unlike `TrialStore.add`, the trial is first marked as started from
`starting_state_id`.

**Parameters:**
- `trial`: `TrialTypeVar` — The trial to keep.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.session.commit`, `self.session.add`, `self.data_access_object_class.to_dao`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.parametrization.trials.campaigns.TrialStore.add) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.parametrization.trials.campaigns.TrialStore.add`

#### `DatabaseTrialStore.stored_trials`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:L77-L88`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py#L77-L88) (12 LOC)

```python
def stored_trials(self) -> list[TrialTypeVar]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[TrialTypeVar]` — Every trial kept from `starting_state_id`, in the order they were kept.

**Implementation Details:**
- Key calls: `stored.from_dao`, `self.session.scalars`, `select(trial_class).where(trial_class.starting_state_id == self.starting_state_id).order_by`, `select(trial_class).where`, `select`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (10 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Test references: `test/krrood_test/test_underspecified_knowledge/test_trials.py:176 (test_a_trial_round_trips_through_the_database)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:196 (test_trials_are_read_back_by_the_state_they_started_from)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:197 (test_trials_are_read_back_by_the_state_they_started_from)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:235 (test_trials_start_from_a_state_the_recipe_kept)`, `test/krrood_test/test_underspecified_knowledge/test_trials.py:264 (test_a_single_worker_keeps_every_trial_it_tries)` (+5 more)
