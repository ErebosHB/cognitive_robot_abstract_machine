[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.shelf_generation_experiments.preprocessing.record_writer`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py) (74 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BatchedRecordWriter`, a streaming SQLAlchemy ORM writer that converts processed records via `to_dao()`, commits every `commit_batch_size` (500) rows, and calls `session.expunge_all()` after each commit so large corpus preprocessing stays within bounded RAM.

## Contents

- **Classes:** [`BatchedRecordWriter`](#class-batchedrecordwriter) (4 methods)

## Classes

### Class `BatchedRecordWriter`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:L14-L74`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py#L14-L74) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Stores records one at a time, committing and detaching them periodically.

Detaching, rather than only expiring, is what lets a stored record be released: an
expired instance stays registered with the session and so stays alive for the whole
run.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `session` | `Session` | *(required)* | Session on the processed database. |
| `label` | `str` | *(required)* | Name used in the progress output. |
| `stored_count` | `int` | `0` | Records stored so far. |
| `commit_batch_size` | `float` | `500` | How many records to stage before committing and detaching them. |

#### `BatchedRecordWriter.store`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:L43-L53`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py#L43-L53) (11 LOC)

```python
def store(self, record: Any) -> None
```

**Explanation:** Convert *record* to its data access object and stage it for the next commit.

**Parameters:**
- `record`: `Any` — The processed record to persist.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.stored_count`
- Key calls: `self._commit`, `print`, `self.session.add`, `to_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1066 (Sage10kPreprocessingRun._process_room_shard)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:62 (BatchedRecordWriter.store_all)`

#### `BatchedRecordWriter.store_all`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:L55-L63`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py#L55-L63) (9 LOC)

```python
def store_all(self, records: Iterable[Any]) -> None
```

**Explanation:** Store every record in *records* and commit what is left over.

**Parameters:**
- `records`: `Iterable[Any]` — The processed records to persist.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.finish`, `self.store`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1077 (Sage10kPreprocessingRun._process_room_shard)`

#### `BatchedRecordWriter.finish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:L65-L70`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py#L65-L70) (6 LOC)

```python
def finish(self) -> None
```

**Explanation:** Commit whatever has not been committed yet and report the total.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `self._commit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:1067 (Sage10kPreprocessingRun._process_room_shard)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:63 (BatchedRecordWriter.store_all)`

#### `BatchedRecordWriter._commit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:L72-L74`](../../../../../../../experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py#L72-L74) (3 LOC)

```python
def _commit(self) -> None
```

**Explanation:** Commits all staged ORM DAO rows on `self.session` and immediately calls `self.session.expunge_all()` to detach them from the SQLAlchemy identity map so memory stays bounded during multi-hundred-thousand-object ETL runs.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.session.expunge_all`, `self.session.commit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:52 (BatchedRecordWriter.store)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:69 (BatchedRecordWriter.finish)`
