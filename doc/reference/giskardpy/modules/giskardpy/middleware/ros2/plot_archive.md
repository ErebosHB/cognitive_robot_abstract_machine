[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.plot_archive`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/plot_archive.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/plot_archive.py) (104 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Manages per-user temporary debug plot storage (`PlotArchive`, `RunPlotDirectory`, `GoalPlotKind`) under `<tempdir>/giskard_<user>/<timestamp>_<pid>/`, organizing PDFs into `trajectories/`, `gantt_charts/`, and `motion_statecharts/` folders and pruning expired run directories older than a configurable `retention` period (default 1 week).

> **Module docstring:** Where Giskard keeps the debug plots of its goals.

## Contents

- **Classes:** [`GoalPlotKind`](#class-goalplotkind) (0 methods), [`RunPlotDirectory`](#class-runplotdirectory) (1 methods), [`PlotArchive`](#class-plotarchive) (2 methods)

## Classes

### Class `GoalPlotKind`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/plot_archive.py:L18-L37`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/plot_archive.py#L18-L37) | **Bases:** `StrEnum` | **Class references:** 6 prod, 8 test

The kinds of debug plot Giskard writes per goal, each named after the folder that
holds them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RunPlotDirectory`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/plot_archive.py:L41-L59`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/plot_archive.py#L41-L59) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 4 test

The directory that holds the debug plots of one Giskard run, one folder per
`GoalPlotKind` and one pdf per goal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | The directory; it is created with the first plot. |

#### `RunPlotDirectory.goal_plot_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/plot_archive.py:L52-L59`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/plot_archive.py#L52-L59) (8 LOC)

```python
def goal_plot_path(self, *, plot_kind: GoalPlotKind, goal_id: int) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plot_kind`: `GoalPlotKind`
- `goal_id`: `int`

**Returns:** `Path` — The pdf of the `plot_kind` of the goal with id `goal_id`; its folder is created if missing.

**Implementation Details:**
- Key calls: `directory.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:345 (MotionServer.write_trajectory_plot)`, `giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:52 (GoalGanttChartPlotter.plot)`, `giskardpy/src/giskardpy/middleware/ros2/post_goal_plotters.py:70 (MotionStatechartPlotter.plot)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1075 (TestTrajectoryPlot.trajectory_plot_file)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:23 (write_plot)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:53 (test_every_run_gets_its_own_directory)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:51 (test_every_run_gets_its_own_directory)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:64 (test_each_plot_kind_gets_its_own_file)` (+1 more)

### Class `PlotArchive`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/plot_archive.py:L63-L104`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/plot_archive.py#L63-L104) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

The directory of one user that holds a `RunPlotDirectory` per Giskard run,
and deletes the runs whose plots are all older than `retention`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | `field(default_factory=lambda: Path(tempfile.gettempdir()) / f'giskard_{getpass.getuser()}')` | The directory; it is created with the first plot. |
| `retention` | `timedelta` | `timedelta(weeks=1)` | How long the plots of a run are kept after its last plot was written. |

#### `PlotArchive.start_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/plot_archive.py:L83-L90`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/plot_archive.py#L83-L90) (8 LOC)

```python
def start_run(self) -> RunPlotDirectory
```

**Explanation:** Delete the expired runs and name the directory of a new one, distinct from that
of every other run, also of another process.

**Returns:** `RunPlotDirectory` — Returns `RunPlotDirectory(path=self.path / f'{started}_{os.getpid()}')`.

**Implementation Details:**
- Key calls: `RunPlotDirectory`, `os.getpid`, `datetime.now().strftime`, `datetime.now`, `self.delete_expired_runs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:129 (MotionServer)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:48 (test_every_run_gets_its_own_directory)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:49 (test_every_run_gets_its_own_directory)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:60 (test_each_plot_kind_gets_its_own_file)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:75 (test_starting_a_run_deletes_runs_older_than_the_retention)`, `test/giskardpy_test/test_ros2_stuff/test_plot_archive.py:81 (test_starting_a_run_deletes_runs_older_than_the_retention)` (+3 more)

#### `PlotArchive.delete_expired_runs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/plot_archive.py:L92-L104`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/plot_archive.py#L92-L104) (13 LOC)

```python
def delete_expired_runs(self) -> None
```

**Explanation:** Delete every run whose newest file or folder is older than `retention`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.path.iterdir`, `run.is_dir`, `run.rglob`, `max`, `entry.stat`, `shutil.rmtree`, `time.time`, `self.retention.total_seconds`, `self.path.is_dir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/plot_archive.py:88 (PlotArchive.start_run)`
