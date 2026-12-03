[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.live_session.session`

- **Source:** [`experiments/src/experiments/live_session/session.py`](../../../../../../experiments/src/experiments/live_session/session.py) (224 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 4 classes, 0 top-level functions, 9 total functions/methods (6 active, 3 test-only, 0 unreferenced)

## Overview

Implements `LiveSession`, the stateful interactive MuJoCo robot-driving controller used in IPython live sessions and the `cram-live-session` skill. Tracks executed `Cell` steps in `history` (`PerformedCell`) alongside automatic pre-cell `MujocoSimulationSnapshot` captures, logs formatted `StepReport` lines (`StepStatus` / `PlanOutcome`), and supports named snapshots (`take_snapshot`, `restore_snapshot`), single-step undo (`revert_last_cell`), and deterministic partial replay (`replay`).

> **Module docstring:** A live session: the cells performed so far, what each reported, and the moments of the
simulation a developer can go back to.

## Contents

- **Classes:** [`StepStatus`](#class-stepstatus) (0 methods), [`StepReport`](#class-stepreport) (2 methods), [`PerformedCell`](#class-performedcell) (0 methods), [`LiveSession`](#class-livesession) (7 methods)

## Classes

### Class `StepStatus`

**Source:** [`experiments/src/experiments/live_session/session.py:L24-L38`](../../../../../../experiments/src/experiments/live_session/session.py#L24-L38) | **Bases:** `StrEnum` | **Class references:** 2 prod, 4 test

How a reported step ended, unless a plan it ran failed; a failed plan's status is the
name of its failure's class.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StepReport`

**Source:** [`experiments/src/experiments/live_session/session.py:L42-L73`](../../../../../../experiments/src/experiments/live_session/session.py#L42-L73) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

What a developer is told after a step about how its plan ended.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `label` | `str` | *(required)* | What the step did. |
| `outcome` | `PlanOutcome \| None` | *(required)* | How the plan the step ran ended; `None` if it ran none. |

#### `StepReport.status`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/live_session/session.py:L58-L66`](../../../../../../experiments/src/experiments/live_session/session.py#L58-L66) (9 LOC)

```python
@property
def status(self) -> str
```

**Explanation:** A `StepStatus`, or the name of the failure of the plan the step ran.

**Returns:** `str`

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `experiments/src/experiments/live_session/session.py:73 (StepReport.to_line)`
- Test references: `test/experiments_test/live_session_test/test_session.py:52 (test_a_report_tells_how_its_plan_ended)`

#### `StepReport.to_line`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/live_session/session.py:L68-L73`](../../../../../../experiments/src/experiments/live_session/session.py#L68-L73) (6 LOC)

```python
def to_line(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The label and the status as one line of text, the statuses aligned with every other report's.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/live_session/session.py:143 (LiveSession.report)`
- Test references: `test/experiments_test/live_session_test/test_session.py:30 (test_a_report_shows_its_label_and_status)`, `test/experiments_test/live_session_test/test_session.py:36 (test_a_report_line_aligns_the_status_after_the_label)`

### Class `PerformedCell`

**Source:** [`experiments/src/experiments/live_session/session.py:L80-L103`](../../../../../../experiments/src/experiments/live_session/session.py#L80-L103) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A cell a session performed, and the moment before it, to go back to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cell` | `Cell` | *(required)* | The cell. |
| `snapshot_before` | `MujocoSimulationSnapshot` | *(required)* | The simulation just before the cell was performed. |
| `reports` | `list[StepReport]` | `field(default_factory=list)` | What the cell reported, in order. |
| `finished` | `bool` | `False` | Whether the cell ran to its end; a cell that raised stays unfinished. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LiveSession`

**Source:** [`experiments/src/experiments/live_session/session.py:L110-L224`](../../../../../../experiments/src/experiments/live_session/session.py#L110-L224) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

A developer driving a simulated robot one cell at a time, with every moment before a
cell kept, so any step can be undone, retried or replayed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulation` | `MujocoSim` | *(required)* | The stepped simulation the robot acts in. |
| `snapshots` | `dict[str, MujocoSimulationSnapshot]` | `field(default_factory=dict)` | The moments the developer named, to go back to. |
| `history` | `list[PerformedCell]` | `field(default_factory=list)` | The cells performed, first to last. |

#### `LiveSession.report`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`experiments/src/experiments/live_session/session.py:L131-L144`](../../../../../../experiments/src/experiments/live_session/session.py#L131-L144) (14 LOC)

```python
def report(self, *, label: str, outcome: PlanOutcome | None=None) -> StepReport
```

**Explanation:** Creates a `StepReport(label=label, outcome=outcome)`, appends it to the currently active unfinished `PerformedCell` in `self.history` (if any), prints the column-aligned summary line (`to_line()`), and returns the report. Active cross-package API called by `.claude/skills/cram-live-session/templates/robocasa_session.py` and user cells to report robot action outcomes.

**Contract (Docstring):** Tell the developer how a step ended, and keep how it ended with the cell being
performed.

**Parameters:**
- `label`: `str` — What the step did.
- `outcome`: `PlanOutcome | None` = `None` — How the plan the step ran ended, if it ran one.

**Returns:** `StepReport` — The report.

**Implementation Details:**
- Key calls: `print`, `report.to_line`, `self.history[-1].reports.append`, `StepReport`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:69 (<module>)`
- Test references: `test/experiments_test/live_session_test/test_session.py:28 (test_a_report_shows_its_label_and_status)`, `test/experiments_test/live_session_test/test_session.py:50 (test_a_report_tells_how_its_plan_ended)`

#### `LiveSession.take_snapshot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`experiments/src/experiments/live_session/session.py:L146-L156`](../../../../../../experiments/src/experiments/live_session/session.py#L146-L156) (11 LOC)

```python
def take_snapshot(self, *, name: str) -> MujocoSimulationSnapshot
```

**Explanation:** Captures the current MuJoCo physics state via `self.simulation.take_snapshot()`, stores (or overwrites) it in `self.snapshots[name]`, and returns the `MujocoSimulationSnapshot`. Active cross-package API used by `.claude/skills/cram-live-session/templates/robocasa_session.py` to bookmark named scene checkpoints for instant restoration.

**Contract (Docstring):** Keep the current moment of the simulation under a name.

**Parameters:**
- `name`: `str` — The name to restore it by; an earlier snapshot of that name is replaced.

**Returns:** `MujocoSimulationSnapshot` — The snapshot.

**Implementation Details:**
- Key calls: `self.simulation.take_snapshot`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:68 (<module>)`
- Test references: `test/experiments_test/live_session_test/test_session.py:64 (test_restoring_a_named_snapshot_puts_the_hinge_back)`

#### `LiveSession.restore_snapshot`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/live_session/session.py:L158-L169`](../../../../../../experiments/src/experiments/live_session/session.py#L158-L169) (12 LOC)

```python
def restore_snapshot(self, *, name: str) -> None
```

**Explanation:** Put the simulation back to a moment kept by `take_snapshot`.

**Parameters:**
- `name`: `str` — The name the moment was kept under.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.simulation.restore_snapshot`, `UnknownSnapshotError`, `list`
- Raises: `UnknownSnapshotError` (If no moment was kept under that name.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/live_session_test/test_session.py:68 (test_restoring_a_named_snapshot_puts_the_hinge_back)`, `test/experiments_test/live_session_test/test_session.py:75 (test_restoring_an_unknown_snapshot_is_refused)`

#### `LiveSession.perform`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/live_session/session.py:L171-L184`](../../../../../../experiments/src/experiments/live_session/session.py#L171-L184) (14 LOC)

```python
def perform(self, *, cell: Cell, namespace: dict[str, Any]) -> None
```

**Explanation:** Run a cell and keep it in `history`, together with the moment before it.

**Parameters:**
- `cell`: `Cell` — The cell.
- `namespace`: `dict[str, Any]` — The names the cell's code runs with; names it defines are added to it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `exec`, `compile`, `self.history.append`, `PerformedCell`, `self.simulation.take_snapshot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `experiments/src/experiments/live_session/session.py:212 (LiveSession.replay)`
- Test references: `test/experiments_test/live_session_test/test_session.py:63 (test_restoring_a_named_snapshot_puts_the_hinge_back)`, `test/experiments_test/live_session_test/test_session.py:66 (test_restoring_a_named_snapshot_puts_the_hinge_back)`, `test/experiments_test/live_session_test/test_session.py:87 (test_a_performed_cell_is_kept_with_its_reports)`, `test/experiments_test/live_session_test/test_session.py:100 (test_a_cell_is_performed_in_the_namespace_it_is_given)`, `test/experiments_test/live_session_test/test_session.py:112 (test_a_cell_that_raises_is_kept_unfinished)` (+3 more)

#### `LiveSession.revert_last_cell`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/live_session/session.py:L186-L196`](../../../../../../experiments/src/experiments/live_session/session.py#L186-L196) (11 LOC)

```python
def revert_last_cell(self) -> Cell
```

**Explanation:** Put the simulation back to the moment before the last cell and drop that cell.

**Returns:** `Cell` — The cell that was dropped.

**Implementation Details:**
- Key calls: `self.history.pop`, `self.simulation.restore_snapshot`, `self._performed_cell`, `len`
- Raises: `NoPerformedCellError` (If no cell has been performed.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/experiments_test/live_session_test/test_session.py:131 (test_reverting_the_last_cell_returns_to_the_moment_before_it)`

#### `LiveSession.replay`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/live_session/session.py:L198-L212`](../../../../../../experiments/src/experiments/live_session/session.py#L198-L212) (15 LOC)

```python
def replay(self, *, first_cell: int, namespace: dict[str, Any]) -> None
```

**Explanation:** Put the simulation back to the moment before a cell and perform that cell and
every cell after it again.

**Parameters:**
- `first_cell`: `int` — The position in `history` of the first cell to replay.
- `namespace`: `dict[str, Any]` — The names the cells' code runs with.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.perform`, `self.simulation.restore_snapshot`, `self._performed_cell`
- Raises: `NoPerformedCellError` (If no cell was performed at that position.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/live_session_test/test_session.py:147 (test_replaying_the_cells_ends_where_they_ended_before)`, `test/experiments_test/live_session_test/test_session.py:159 (test_replaying_from_a_cell_that_was_never_performed_is_refused)`

#### `LiveSession._performed_cell`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/live_session/session.py:L214-L224`](../../../../../../experiments/src/experiments/live_session/session.py#L214-L224) (11 LOC)

```python
def _performed_cell(self, *, cell_index: int) -> PerformedCell
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cell_index`: `int` — A position in `history`.

**Returns:** `PerformedCell` — The cell performed at that position.

**Implementation Details:**
- Key calls: `len`, `NoPerformedCellError`
- Raises: `NoPerformedCellError` (If no cell was performed at that position.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/live_session/session.py:193 (LiveSession.revert_last_cell)`, `experiments/src/experiments/live_session/session.py:207 (LiveSession.replay)`
