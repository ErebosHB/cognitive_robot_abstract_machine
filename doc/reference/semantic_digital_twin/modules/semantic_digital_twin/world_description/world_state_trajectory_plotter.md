[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.world_state_trajectory_plotter`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py) (508 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WorldStateTrajectoryPlotter` to render multi-derivative Matplotlib time-series plots of recorded `WorldStateTrajectory` data with adaptive tick spacing, physical width scaling, and auto-sized legends.

> **Module docstring:** Plots how the degrees of freedom of a world moved over a recorded trajectory.

## Contents

- **Classes:** [`TickSpacing`](#class-tickspacing) (0 methods), [`TimeAxisTickSpacing`](#class-timeaxistickspacing) (0 methods), [`WorldStateTrajectoryPlotter`](#class-worldstatetrajectoryplotter) (13 methods)

## Classes

### Class `TickSpacing`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L31-L45`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L31-L45) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Where the time axis of a trajectory plot puts its ticks and grid lines.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seconds_between_numbered_ticks` | `float` | *(required)* | The time between two ticks that carry a number. |
| `seconds_between_grid_lines` | `float` | *(required)* | The time between two vertical grid lines; those between the numbered ticks carry no number. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TimeAxisTickSpacing`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L48-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L48-L60) | **Bases:** `TickSpacing`, `Enum` | **Class references:** 2 prod, 5 test

The spacings a trajectory plot chooses its time axis from, finest first.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldStateTrajectoryPlotter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L67-L508`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L67-L508) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 19 test

Plot a trajectory of world states with one subplot per derivative.

Subplots share the x-axis (time in seconds, normalized so that the first time maps
to 0).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_state_trajectory` | `WorldStateTrajectory` | `field(init=False)` | The trajectory of the robot's world state. |
| `derivatives_to_plot` | `list[Derivatives]` | `field(default_factory=lambda: [Derivatives.position, Derivatives.velocity, Derivatives.acceleration, Derivatives.jerk])` | A plot will be generated for each entry in this list. |
| `subplot_height_in_cm` | `float` | `6.0` | Height of each derivative subplot in cm. |
| `legend` | `bool` | `True` | If True, a legend will be added to the plot. |
| `sort_degrees_of_freedom` | `bool` | `True` | If True, the degrees of freedom will be sorted by name before plotting. |
| `second_width_in_cm` | `float` | `0.5` | Width of a second in cm, unless the plot would be narrower than `minimum_plot_width_in_cm`. |
| `minimum_plot_width_in_cm` | `float` | `10.0` | The narrowest the subplots are drawn; a shorter trajectory gets wider seconds. |
| `minimum_distance_between_numbered_ticks_in_cm` | `float` | `2.5` | How close two numbered ticks of the time axis may come; the axis takes the finest `TimeAxisTickSpacing` that keeps them this far apart. |
| `unnumbered_grid_line_width` | `float` | `0.4` | The width, in points, of a vertical grid line without a numbered tick. |
| `unnumbered_grid_line_opacity` | `float` | `0.4` | The opacity of a vertical grid line without a numbered tick, from 0 to 1. |
| `y_label` | `dict[Derivatives, str]` | `field(default_factory=lambda: {Derivatives.position: 'rad or m', Derivatives.velocity: 'rad/s or m/s', Derivatives.acceleration: 'rad/s² or m/s²', Derivatives.jerk: 'rad/s³ or m/s³'})` | Label of the y-axis. |
| `center_positions` | `bool` | `False` | If True, the position plots will be centered, such that they start at 0 instead of the initial value.  This may be useful if continues joints are used, because they can achieve very large values. |
| `plot_constant_lines` | `bool` | `False` | If False, lines of degrees of freedom that are constant 0 will not be plotted to reduce clutter.  For positions this suppresses lines that are always equal to the initial value. |
| `line_styles` | `list[str]` | `field(default_factory=lambda: ['-', '--', '-.', ':'])` | The matplotlib line styles that tell lines of the same color apart, each used with every color before the next. |
| `color_map` | `dict[UUID, str] \| None` | `None` | A color map to use for plotting the trajectory.  Use can use matplotlib styles, like 'r:' for dotted red lines. It should map the UUIDs of degrees of freedom in the world state trajectory to colors. If None, a default color map will be used.  Each degree of freedom will have the same color in each subplot. |

#### `WorldStateTrajectoryPlotter.reset`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L180-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L180-L183) (4 LOC)

```python
def reset(self, initial_state: WorldState, time: float=0.0)
```

**Explanation:** Reinitializes `self.world_state_trajectory` from `initial_state` at timestamp `time` (default `0.0`) via `WorldStateTrajectory.from_world_state`.

**Parameters:**
- `initial_state`: `WorldState`
- `time`: `float` = `0.0`

**Implementation Details:**
- Mutates state: `self.world_state_trajectory`
- Key calls: `WorldStateTrajectory.from_world_state`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 1, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_control.py:249 (WorldStateTrajectoryRecording.start_trajectory)`, `giskardpy/src/giskardpy/motion_control.py:274 (WorldStateTrajectoryRecording.after_tick)`
- Test references: `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:381 (test_a_trajectory_of_one_state_is_not_plotted)`

#### `WorldStateTrajectoryPlotter._widened_second_width_in_cm`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L185-L191`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L185-L191) (7 LOC)

```python
def _widened_second_width_in_cm(self, *, duration: float) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `duration`: `float`

**Returns:** `float` — The width of a second in a plot of `duration` seconds: `second_width_in_cm`, widened until the plot is `minimum_plot_width_in_cm` wide.

**Implementation Details:**
- Key calls: `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:199 (WorldStateTrajectoryPlotter._tick_spacing)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:224 (WorldStateTrajectoryPlotter._build_figure)`

#### `WorldStateTrajectoryPlotter._tick_spacing`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L193-L209`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L193-L209) (17 LOC)

```python
def _tick_spacing(self, *, duration: float) -> TimeAxisTickSpacing
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `duration`: `float`

**Returns:** `TimeAxisTickSpacing` — The finest spacing that keeps the numbered ticks of a plot of `duration` seconds `minimum_distance_between_numbered_ticks_in_cm` apart, or the coarsest one if none does.

**Implementation Details:**
- Key calls: `next`, `list`, `self._widened_second_width_in_cm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:484 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter._build_figure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L211-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L211-L264) (54 LOC)

```python
def _build_figure(self, *, duration: float, number_of_subplots: int) -> tuple[plt.Figure, list[plt.Axes]]
```

**Explanation:** Creates a vertically stacked Matplotlib subplot figure sized in physical inches from `duration` and `subplot_height_in_cm`, configuring explicit margins (`left`, `right`, `top`, `bottom`) via `subplots_adjust` and storing layout metadata for dynamic legend resizing.

**Contract (Docstring):** Create a stacked subplot figure sized so the inner axes width matches duration_s
in physical units.

**Parameters:**
- `duration`: `float` — Duration of the trajectory in seconds.
- `number_of_subplots`: `int` — Number of subplots to create.

**Returns:** `tuple[plt.Figure, list[plt.Axes]]` — The figure and list of subplot axes.

**Implementation Details:**
- Mutates state: `self._layout_meta`, `self._margins`
- Key calls: `fig.subplots_adjust`, `plt.subplots`, `max`, `self._widened_second_width_in_cm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:468 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter._times_up_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L266-L271`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L266-L271) (6 LOC)

```python
def _times_up_to(self, *, duration: float, step: float) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `duration`: `float`
- `step`: `float`

**Returns:** `np.ndarray` — The times from 0 to `duration` seconds, `step` seconds apart, including `duration` itself when it falls on a step.

**Implementation Details:**
- Key calls: `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:485 (WorldStateTrajectoryPlotter.plot_trajectory)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:491 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter._sort_degrees_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L273-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L273-L285) (13 LOC)

```python
def _sort_degrees_of_freedom(self, traj: WorldStateTrajectory) -> list[UUID]
```

**Explanation:** Return DOF ids ordered based on self.sort_degrees_of_freedom.

**Parameters:**
- `traj`: `WorldStateTrajectory` — The trajectory to sort.

**Returns:** `list[UUID]` — Degrees of freedom, either sorted by name or in original order

**Implementation Details:**
- Key calls: `dof_ids.sort`, `str`, `traj.world.get_degree_of_freedom_by_id`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:474 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter._should_plot_series`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L287-L297`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L287-L297) (11 LOC)

```python
def _should_plot_series(self, series: np.ndarray) -> bool
```

**Explanation:** Decide whether to plot a DOF series according to suppression rules.

**Parameters:**
- `series`: `np.ndarray` — Data to be plotted.

**Returns:** `bool` — whether to plot the series.

**Implementation Details:**
- Key calls: `np.all`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:308 (WorldStateTrajectoryPlotter._is_drawn)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:433 (WorldStateTrajectoryPlotter._plot_derivatives)`

#### `WorldStateTrajectoryPlotter._is_drawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L299-L310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L299-L310) (12 LOC)

```python
def _is_drawn(self, *, trajectory: WorldStateTrajectory, degree_of_freedom_id: UUID) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `trajectory`: `WorldStateTrajectory`
- `degree_of_freedom_id`: `UUID`

**Returns:** `bool` — Whether any subplot draws the degree of freedom with `degree_of_freedom_id`.

**Implementation Details:**
- Key calls: `any`, `self._should_plot_series`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:475 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter._create_styles_for_degrees_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L312-L335`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L312-L335) (24 LOC)

```python
def _create_styles_for_degrees_of_freedom(self, *, degree_of_freedom_ids: list[UUID]) -> dict[UUID, dict]
```

**Explanation:** Give each degree of freedom the format `color_map` assigns it, or else the
next unused combination of a color and one of `line_styles`; the
combinations repeat only once all are taken.

**Parameters:**
- `degree_of_freedom_ids`: `list[UUID]`

**Returns:** `dict[UUID, dict]` — The matplotlib style of each of `degree_of_freedom_ids`.

**Implementation Details:**
- Key calls: `next`, `itertools.cycle`, `itertools.product`, `plt.rcParams['axes.prop_cycle'].by_key`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:479 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter._create_legend`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L337-L393`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L337-L393) (57 LOC)

```python
def _create_legend(self, figure: plt.Figure, axes: list[plt.Axes])
```

**Explanation:** Places a single shared legend outside the top-right of the stacked subplots, measures its rendered pixel width, and dynamically widens the Matplotlib figure and right margin if needed while keeping the inner drawable plot width constant.

**Parameters:**
- `figure`: `plt.Figure`
- `axes`: `list[plt.Axes]`

**Implementation Details:**
- Key calls: `figure.set_size_inches`, `figure.subplots_adjust`, `temp_leg.remove`, `figure.legend`, `float`, `self._layout_meta.get`, `figure.get_figheight`, `self._margins.get`, `figure.canvas.draw`, `temp_leg.get_window_extent` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:504 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter._plot_derivatives`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L395-L444`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L395-L444) (50 LOC)

```python
def _plot_derivatives(self, axes: list[plt.Axes], styles: dict[UUID, dict], dof_ids: list[UUID], traj: WorldStateTrajectory, t: np.ndarray)
```

**Explanation:** Plots each selected DOF's trajectory series onto the corresponding subplot for every derivative in `self.derivatives_to_plot`, optionally zero-centering positions (`self.center_positions`), skipping filtered/flat series via `_should_plot_series`, applying per-DOF styles, and configuring grids and labels.

**Contract (Docstring):** Actually plots the derivatives.

**Parameters:**
- `axes`: `list[plt.Axes]` — List of matplotlib Axes objects where the trajectory data for different derivatives will be plotted.
- `styles`: `dict[UUID, dict]` — Dictionary mapping DOF UUIDs to plot style definitions (e.g., line formats). Key is a UUID, value is a dictionary with style attributes.
- `dof_ids`: `list[UUID]` — List of UUIDs representing degrees of freedom for which trajectory data will be plotted.
- `traj`: `WorldStateTrajectory` — WorldStateTrajectory object that contains trajectory data for plotting.
- `t`: `np.ndarray` — Numpy array representing the time steps corresponding to the trajectory data.

**Implementation Details:**
- Key calls: `zip`, `axis.grid`, `traj.data[:, derivative, col].astype`, `float`, `self._should_plot_series`, `styles.get`, `str`, `traj.world.get_degree_of_freedom_by_id`, `axis.plot`, `axis.set_title` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:482 (WorldStateTrajectoryPlotter.plot_trajectory)`

#### `WorldStateTrajectoryPlotter.has_trajectory_to_plot`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L447-L452`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L447-L452) (6 LOC)

```python
@property
def has_trajectory_to_plot(self) -> bool
```

**Explanation:** Property returning `True` when `self.world_state_trajectory.times` has more than one sample (`len(...) > 1`), since plotting requires a non-zero time span.

**Contract (Docstring):** Whether the recorded trajectory spans time, which a plot needs; a single state
does not.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:342 (MotionServer.write_trajectory_plot)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:462 (WorldStateTrajectoryPlotter.plot_trajectory)`
- Test references: `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:386 (test_a_trajectory_of_one_state_is_not_plotted)`

#### `WorldStateTrajectoryPlotter.plot_trajectory`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:L454-L508`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py#L454-L508) (55 LOC)

```python
def plot_trajectory(self, *, file_name: Path) -> None
```

**Explanation:** End-to-end plotting entry point: returns early if `not self.has_trajectory_to_plot`, normalizes timestamps to start at `0.0`, builds the stacked figure, filters and sorts DOFs, plots derivatives, configures major/minor time ticks and optional legend, creates parent directories, saves to `file_name`, closes the figure, and logs the output path.

**Contract (Docstring):** Plot the recorded trajectory, one subplot per derivative in
`derivatives_to_plot`, save it to `file_name` and log where; nothing is
plotted unless `has_trajectory_to_plot`.

**Parameters:**
- `file_name`: `Path` — The path the plot is saved to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `plt.close`, `plt.savefig`, `file_name.parent.mkdir`, `self._create_legend`, `axis.set_xlabel`, `axes[-1].set_xlabel`, `axes[-1].set_xticklabels`, `abs`, `int` (+12 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:349 (MotionServer.write_trajectory_plot)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:319 (test_bowl_and_cup_are_moved_from_the_drawer_onto_the_kitchen_island)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:154 (_render_plot)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:345 (test_the_plot_logs_the_file_it_was_saved_to)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:384 (test_a_trajectory_of_one_state_is_not_plotted)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2027 (test_world_state_trajectory)`
