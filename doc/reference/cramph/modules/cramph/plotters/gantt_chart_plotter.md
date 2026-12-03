[Master Index](../../../../README.md) / [Package Guide (`cramph`)](../../../README.md)

# Module `cramph.plotters.gantt_chart_plotter`

- **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py) (555 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 2 classes, 0 top-level functions, 20 total functions/methods (19 active, 0 test-only, 1 unreferenced)

## Overview

Renders a `Statechart`'s `StateHistory` as a two-panel Matplotlib Gantt chart (`HistoryGanttChartPlotter` and `StateSpan`). Plots each node in hierarchical preorder with ASCII tree-glyph labels (`├─`, `└─`, `│`), drawing dual split horizontal bars per row (life-cycle state on top, observation state on bottom) across either tick counts or wall/simulation seconds, paired with a dedicated fixed-width `final` state summary column on the right.

> **Module docstring:** Gantt charts of the life cycle and observation states each node of a statechart went
through.

## Contents

- **Classes:** [`StateSpan`](#class-statespan) (0 methods), [`HistoryGanttChartPlotter`](#class-historyganttchartplotter) (20 methods)

## Classes

### Class `StateSpan`

**Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L31-L50`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L31-L50) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 3 test

A stretch of ticks over which a node kept one state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `state` | `LifeCycleValue \| ObservationStateValue` | *(required)* | The state the node kept. |
| `start_tick` | `int` | *(required)* | The tick of the first snapshot showing the node in `state`. |
| `end_tick` | `int` | *(required)* | The tick of the snapshot showing the node's next state, or the last recorded tick if the node kept `state` until then. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HistoryGanttChartPlotter`

**Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L57-L555`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L57-L555) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 14 test

Plot a hierarchy of a Statechart as a Gantt chart.

Each node is represented by two horizontal bars:
    Top bar is life cycle state.
    Bottom bar is observation state.
At the end, there is a final short bar plot highlighting the final state of each node,
because they may be difficult to see otherwise.

Shows parent-child relationships of Goals by ordering rows in
preorder and by prefixing labels with tree glyphs (├─, └─, │).
Optional background bands and goal outlines emphasize grouping.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | Plots history of this statechart. |
| `context` | `StatechartContext \| None` | `None` | Optional context to use for time conversion.  If not provided, ticks are used instead of seconds. |
| `second_width_in_cm` | `float` | `2.0` | Width of a second in cm. |
| `final_state_band_height_in_cm` | `float` | `0.5` | Height of the final state band in cm. |
| `gap_between_axes_in_inches` | `float` | `0.25` | Horizontal gap between the main timeline and the final state column. |

#### `HistoryGanttChartPlotter.x_width_per_tick`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L100-L107`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L100-L107) (8 LOC)

```python
@property
def x_width_per_tick(self) -> float
```

**Explanation:** Computes and returns the `x_width_per_tick` value via `self.context.require_tick_duration`.

**Returns:** `float` — The width of one tick on the time axis, which is the tick duration of the context, or 1 without a context.

**Implementation Details:**
- Key calls: `self.context.require_tick_duration`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:189 (HistoryGanttChartPlotter.time_span_seconds)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:386 (HistoryGanttChartPlotter._plot_spans)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:385 (HistoryGanttChartPlotter._plot_spans)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:457 (HistoryGanttChartPlotter._format_axes)`

#### `HistoryGanttChartPlotter.total_ticks`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L110-L114`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L110-L114) (5 LOC)

```python
@property
def total_ticks(self) -> int
```

**Explanation:** Read-only property returning `self.statechart.state_history.latest_item.tick_count`.

**Returns:** `int` — The number of ticks the history of the statechart covers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:164 (HistoryGanttChartPlotter._merge_into_spans)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:181 (HistoryGanttChartPlotter.figure_width)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:189 (HistoryGanttChartPlotter.time_span_seconds)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:261 (HistoryGanttChartPlotter._build_subplots)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:459 (HistoryGanttChartPlotter._format_axes)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:458 (HistoryGanttChartPlotter._format_axes)`

#### `HistoryGanttChartPlotter.num_bars`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L117-L121`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L117-L121) (5 LOC)

```python
@property
def num_bars(self) -> int
```

**Explanation:** Read-only property returning `len(self.statechart.nodes)`.

**Returns:** `int` — The number of rows of the chart, one per node of the statechart.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:176 (HistoryGanttChartPlotter.figure_height)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:470 (HistoryGanttChartPlotter._format_axes)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:116 (test_the_chart_has_a_row_for_every_node_the_statechart_holds_at_the_end)`

#### `HistoryGanttChartPlotter.life_cycle_spans`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L123-L133`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L123-L133) (11 LOC)

```python
def life_cycle_spans(self, *, node: StatechartNode) -> list[StateSpan]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `list[StateSpan]` — The life cycle states `node` went through since it joined the statechart, in order; empty if no snapshot records it.

**Implementation Details:**
- Key calls: `self._merge_into_spans`, `self.statechart.state_history.items_recording`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:223 (HistoryGanttChartPlotter.plot_gantt_chart)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:59 (test_the_bars_of_a_late_node_span_the_ticks_it_was_recorded_at)`, `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:102 (test_a_node_no_snapshot_records_has_no_bars)`

#### `HistoryGanttChartPlotter.observation_spans`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L135-L145`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L135-L145) (11 LOC)

```python
def observation_spans(self, *, node: StatechartNode) -> list[StateSpan]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `list[StateSpan]` — The observation states `node` went through since it joined the statechart, in order; empty if no snapshot records it.

**Implementation Details:**
- Key calls: `self._merge_into_spans`, `self.statechart.state_history.items_recording`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:229 (HistoryGanttChartPlotter.plot_gantt_chart)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:82 (test_the_observation_bars_of_a_late_node_start_when_it_joined)`, `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:103 (test_a_node_no_snapshot_records_has_no_bars)`

#### `HistoryGanttChartPlotter._merge_into_spans`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L147-L168`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L147-L168) (22 LOC)

```python
def _merge_into_spans(self, *, ticks: list[int], states: list[LifeCycleValue] | list[ObservationStateValue]) -> list[StateSpan]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `ticks`: `list[int]` — The tick of every snapshot recording a node, in order.
- `states`: `list[LifeCycleValue] | list[ObservationStateValue]` — The state of that node in each of those snapshots.

**Returns:** `list[StateSpan]` — One span per run of equal consecutive states, the last one reaching the last recorded tick.

**Implementation Details:**
- Key calls: `StateSpan`, `zip`, `range`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:130 (HistoryGanttChartPlotter.life_cycle_spans)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:142 (HistoryGanttChartPlotter.observation_spans)`

#### `HistoryGanttChartPlotter.use_seconds_for_x_axis`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L171-L172`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L171-L172) (2 LOC)

```python
@property
def use_seconds_for_x_axis(self) -> bool
```

**Explanation:** Returns `True` when `self.context is not None`, switching the timeline x-axis from raw tick indices to elapsed seconds (`tick * tick_duration`).

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:180 (HistoryGanttChartPlotter.figure_width)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:261 (HistoryGanttChartPlotter._build_subplots)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:451 (HistoryGanttChartPlotter._format_axes)`

#### `HistoryGanttChartPlotter.figure_height`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L175-L176`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L175-L176) (2 LOC)

```python
@property
def figure_height(self) -> float
```

**Explanation:** Computes total Matplotlib figure height in inches as `0.7 + self.num_bars * 0.25`, scaling linearly with the number of statechart nodes.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:284 (HistoryGanttChartPlotter._build_subplots)`

#### `HistoryGanttChartPlotter.figure_width`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L179-L184`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L179-L184) (6 LOC)

```python
@property
def figure_width(self) -> float
```

**Explanation:** Computes figure width in inches—either `0.5 * (total_ticks + 1)` in tick mode or `(second_width_in_cm / 2.54) * time_span_seconds` in seconds mode. Currently unreferenced because `_build_subplots` computes exact physical axis widths plus adaptive label margins directly.

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HistoryGanttChartPlotter.time_span_seconds`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L187-L190`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L187-L190) (4 LOC)

```python
@property
def time_span_seconds(self) -> float | None
```

**Explanation:** Returns `self.total_ticks * self.x_width_per_tick` when `x_width_per_tick` is truthy (or `None` otherwise), giving the total x-axis span used for axis sizing and tick generation.

**Returns:** `float | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:184 (HistoryGanttChartPlotter.figure_width)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:261 (HistoryGanttChartPlotter._build_subplots)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:454 (HistoryGanttChartPlotter._format_axes)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:453 (HistoryGanttChartPlotter._format_axes)`

#### `HistoryGanttChartPlotter.plot_gantt_chart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L192-L237`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L192-L237) (46 LOC)

```python
def plot_gantt_chart(self, *, file_name: Path) -> None
```

**Explanation:** Top-level Gantt chart rendering routine that logs a warning and returns early if the statechart has no nodes or an empty `StateHistory`. Orders nodes hierarchically via `_sort_nodes_by_parents()`, builds the dual timeline/final axes with `_build_subplots()`, draws life-cycle spans (top half), observation spans (bottom half), and the final-state column for every row, formats axes via `_format_axes()`, and writes the image to `file_name` via `_save_figure()`.

**Contract (Docstring):** Render the Gantt chart and save it.

The chart shows life cycle (top half) and observation state (bottom half)
per node over time. If a context is provided, the x-axis is in seconds; otherwise, ticks are used.

This renders two side-by-side plots:
- Left: the normal timeline over ticks or seconds
- Right: a compact column showing only the final state for each node, with the x label "final"
Y-axis labels are shown only once on the right plot.

**Parameters:**
- `file_name`: `Path` — File name to save the plot to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._save_figure`, `self._format_axes`, `enumerate`, `self._plot_spans`, `self.life_cycle_spans`, `self.observation_spans`, `self._plot_final_state_column`, `self._build_subplots`, `self._sort_nodes_by_parents`, `logger.warning` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/statechart.py:1102 (Statechart.plot_gantt_chart)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:67 (_render_and_capture_axes)`, `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:104 (test_a_node_no_snapshot_records_has_no_bars)`

#### `HistoryGanttChartPlotter._build_subplots`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L239-L314`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L239-L314) (76 LOC)

```python
def _build_subplots(self, *, ordered_nodes: list[StatechartNode]) -> tuple[plt.Axes, plt.Axes]
```

**Explanation:** Calculates physical widths in inches for the main timeline axis (scaled by `second_width_in_cm`) and fixed-width final-state column, measures required right-margin width for tree-formatted labels via `_measure_labels_width_in()`, and manually positions `ax_main` and `ax_final` (with `sharey=ax_main`) inside a new `plt.figure` so timeline scale remains independent of label length.

**Contract (Docstring):** Builds a subplot layout with a main axis and a fixed-width final-state axis for
the visualization of statechart nodes. Adaptively calculates layout dimensions,
padding, and margins to ensure proper alignment and display of node labels.

**Parameters:**
- `ordered_nodes`: `list[StatechartNode]` — The nodes to be plotted, in the order they appear on the y-axis.

**Returns:** `tuple[plt.Axes, plt.Axes]` — A tuple containing the main axis and the fixed-width final-state axis.

**Implementation Details:**
- Key calls: `fig.add_axes`, `ax_main.grid`, `plt.figure`, `max`, `self._measure_labels_width_in`, `float`, `enumerate`, `node_names.append`, `self._make_label`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:217 (HistoryGanttChartPlotter.plot_gantt_chart)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:58 (_render_and_capture_axes)`

#### `HistoryGanttChartPlotter._sort_nodes_by_parents`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L316-L328`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L316-L328) (13 LOC)

```python
def _sort_nodes_by_parents(self) -> list[StatechartNode]
```

**Explanation:** Orders the nodes of the statechart so that each one is followed by its own
subtree, reversed because bars are plotted bottom to top.

**Returns:** `list[StatechartNode]` — The nodes of the statechart, bottom bar first.

**Implementation Details:**
- Key calls: `list`, `reversed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:215 (HistoryGanttChartPlotter.plot_gantt_chart)`

#### `HistoryGanttChartPlotter._plot_final_state_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L330-L363`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L330-L363) (34 LOC)

```python
def _plot_final_state_column(self, *, axis: plt.Axes, node: StatechartNode, node_idx: int, column_padding: float=0.1) -> None
```

**Explanation:** Fetches all snapshots recording `node` via `state_history.items_recording(node=node)` (skipping nodes never recorded) and draws two stacked blocks at `node_idx` in the final-state axis—upper half colored by the node's final `life_cycle_state`, lower half by its final `observation_state`, inset by `column_padding` on both sides.

**Contract (Docstring):** Draw the last recorded life cycle state (upper half) and observation state
(lower half) of a node; nothing if no snapshot records it.

**Parameters:**
- `axis`: `plt.Axes` — The axis to draw on.
- `node`: `StatechartNode` — The node whose final state is drawn.
- `node_idx`: `int` — The row of the node.
- `column_padding`: `float` = `0.1` — The space left free on each side of the column, as a fraction of its width.

**Returns:** `None`

**Implementation Details:**
- Key calls: `zip`, `self._draw_block`, `max`, `self.statechart.state_history.items_recording`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:232 (HistoryGanttChartPlotter.plot_gantt_chart)`

#### `HistoryGanttChartPlotter._plot_spans`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L365-L389`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L365-L389) (25 LOC)

```python
def _plot_spans(self, *, axis: plt.Axes, node_idx: int, spans: list[StateSpan], top: bool) -> None
```

**Explanation:** Iterates over merged `StateSpan` intervals for a node and draws each as a horizontal bar via `_draw_block`, scaling `start_tick` and `(end_tick - start_tick)` by `self.x_width_per_tick` and coloring each span with `span.state.color` in either the upper (`top=True`) or lower (`top=False`) half of row `node_idx`.

**Contract (Docstring):** Draw one block per span, in the color of its state.

**Parameters:**
- `axis`: `plt.Axes` — The axis to draw on.
- `node_idx`: `int` — The row of the node the spans belong to.
- `spans`: `list[StateSpan]` — The spans to draw.
- `top`: `bool` — Whether to draw in the upper half of the row instead of the lower.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._draw_block`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:226 (HistoryGanttChartPlotter.plot_gantt_chart)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:220 (HistoryGanttChartPlotter.plot_gantt_chart)`

#### `HistoryGanttChartPlotter._draw_block`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L391-L426`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L391-L426) (36 LOC)

```python
def _draw_block(self, *, axis: plt.Axes, node_idx, block_start, block_width, color: Color, top: bool, bar_height: float=0.8)
```

**Explanation:** Draws a single colored horizontal bar segment on `axis` via `axis.barh` with height `bar_height / 2`, vertical center offset by `+bar_height / 4` (`top=True`) or `-bar_height / 4` (`top=False`) around `node_idx`, horizontal origin `block_start`, width `block_width`, and fill `color.to_hex()`.

**Contract (Docstring):** Draws a block in a horizontal bar chart with specified parameters.

**Parameters:**
- `axis`: `plt.Axes` — The matplotlib Axes object where the block will be drawn.
- `node_idx` — The y-axis index position of the node on the chart.
- `block_start` — The starting position of the block along the x-axis.
- `block_width` — The width of the block along the x-axis.
- `color`: `Color` — The fill color of the block.
- `top`: `bool` — A flag indicating whether the block should be positioned above the baseline (True) or below it (False).
- `bar_height`: `float` = `0.8` — The total height of the bar containing the block. Defaults to 0.8.

**Implementation Details:**
- Key calls: `axis.barh`, `color.to_hex`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:356 (HistoryGanttChartPlotter._plot_final_state_column)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:382 (HistoryGanttChartPlotter._plot_spans)`

#### `HistoryGanttChartPlotter._format_axes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L428-L490`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L428-L490) (63 LOC)

```python
def _format_axes(self, *, main_axis: plt.Axes, final_state_axis: plt.Axes, ordered_nodes: list[StatechartNode])
```

**Explanation:** Configures x-axis labels, limits, and tick marks for `main_axis` (0.5 s increments in `Time [s]` mode or integer steps in `Tick` mode) and `final_state_axis` (single `final` tick), hides left y-ticks on `main_axis`, sets shared y-limits, and renders hierarchical tree-glyph labels on the right side of `final_state_axis`.

**Contract (Docstring):** Configure and format axes for visualizing statechart nodes.

This function modifies the provided matplotlib axes to display a timeline and
statechart information for a simulation or experiment. Additionally, it prepares
the axes to show details such as time units, tick labels, final-state
configurations, and node-specific labels, enabling clear visual representation
of the statechart.

**Parameters:**
- `main_axis`: `plt.Axes` — Matplotlib Axes object used for the main timeline display.
- `final_state_axis`: `plt.Axes` — Matplotlib Axes object used for the final-state representation.
- `ordered_nodes`: `list[StatechartNode]` — List of StatechartNode objects to determine the y-axis labels and structure.

**Implementation Details:**
- Key calls: `final_state_axis.tick_params`, `final_state_axis.yaxis.set_ticks_position`, `final_state_axis.set_ylabel`, `final_state_axis.set_yticklabels`, `final_state_axis.set_yticks`, `main_axis.set_ylabel`, `main_axis.tick_params`, `list`, `range`, `len` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:234 (HistoryGanttChartPlotter.plot_gantt_chart)`

#### `HistoryGanttChartPlotter._make_label`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L492-L514`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L492-L514) (23 LOC)

```python
def _make_label(self, *, node: StatechartNode, prev_depth: int) -> str
```

**Explanation:** Generates a formatted label for a given node in a statechart by incorporating
its depth and using ASCII art for hierarchical representation.

**Parameters:**
- `node`: `StatechartNode` — The statechart node for which the label is created.
- `prev_depth`: `int` — The depth of the previously processed node in the hierarchy.

**Returns:** `str` — A string representing the hierarchical label of the node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:255 (HistoryGanttChartPlotter._build_subplots)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:476 (HistoryGanttChartPlotter._format_axes)`

#### `HistoryGanttChartPlotter._measure_labels_width_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L516-L543`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L516-L543) (28 LOC)

```python
def _measure_labels_width_in(self, *, labels: list[str]) -> float
```

**Explanation:** Creates a temporary `2x2` Matplotlib figure, forces a canvas draw to obtain a text renderer, measures the bounding-box pixel width of every label string via `get_window_extent`, converts the maximum width to inches (`max_width_px / fig.dpi`), and closes the temporary figure in a `finally` block.

**Contract (Docstring):** Measures the maximum width of a list of text labels when rendered in a temporary
figure. This is useful to determine the required space for labels in a plot.

**Parameters:**
- `labels`: `list[str]` — A list of strings representing the text labels whose widths need to be measured.

**Returns:** `float` — The maximum width of the rendered labels in the figure's DPI units.

**Implementation Details:**
- Key calls: `fig.canvas.draw`, `fig.canvas.get_renderer`, `fig.text`, `temp_texts.append`, `t.get_window_extent`, `t.remove`, `plt.close`, `plt.figure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:273 (HistoryGanttChartPlotter._build_subplots)`

#### `HistoryGanttChartPlotter._save_figure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/gantt_chart_plotter.py:L545-L555`](../../../../../../cramph/src/cramph/plotters/gantt_chart_plotter.py#L545-L555) (11 LOC)

```python
def _save_figure(self, *, file_name: Path) -> None
```

**Explanation:** Saves the current figure to the specified file.

**Parameters:**
- `file_name`: `Path` — The complete path and file name where the figure should be saved.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `plt.close`, `plt.savefig`, `file_name.parent.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:237 (HistoryGanttChartPlotter.plot_gantt_chart)`
