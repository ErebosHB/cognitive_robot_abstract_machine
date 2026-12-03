[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.datastructures.event_plotter`

- **Source:** [`segmind/src/segmind/datastructures/event_plotter.py`](../../../../../../segmind/src/segmind/datastructures/event_plotter.py) (115 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `EventPlotter`, a visualization helper that converts a list of `DetectionEvent` records into a normalized `pandas.DataFrame` (timestamps shifted relative to the earliest event) and renders an interactive Plotly Express timeline (`px.timeline`) showing event type, tracked object names, and secondary object names on hover. Supports displaying interactively via `fig.show()` or exporting to standalone HTML via `_save_plot`, invoked by `EventLogger.plot_events`.

## Contents

- **Classes:** [`EventPlotter`](#class-eventplotter) (5 methods)

## Classes

### Class `EventPlotter`

**Source:** [`segmind/src/segmind/datastructures/event_plotter.py:L20-L115`](../../../../../../segmind/src/segmind/datastructures/event_plotter.py#L20-L115) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A class responsible for plotting events from a timeline.

#### `EventPlotter.plot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/event_plotter.py:L25-L44`](../../../../../../segmind/src/segmind/datastructures/event_plotter.py#L25-L44) (20 LOC)

```python
def plot(self, events: list[DetectionEvent], show: bool=True, save_path: str | None=None) -> None
```

**Explanation:** Plot the given events in a timeline.

**Parameters:**
- `events`: `list[DetectionEvent]` — The list of events to plot.
- `show`: `bool` = `True` — Whether to show the plot.
- `save_path`: `str | None` = `None` — The path to save the HTML plot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._save_plot`, `fig.show`, `self._create_figure`, `self._create_dataframe`, `self._prepare_data`, `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_logger.py:179 (EventLogger.plot_events)`

#### `EventPlotter._prepare_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/event_plotter.py:L46-L65`](../../../../../../segmind/src/segmind/datastructures/event_plotter.py#L46-L65) (20 LOC)

```python
def _prepare_data(self, events: list[DetectionEvent]) -> dict
```

**Explanation:** Prepare the data for the plot from the list of events.

**Parameters:**
- `events`: `list[DetectionEvent]`

**Returns:** `dict` — Returns `data_dict`.

**Implementation Details:**
- Key calls: `data_dict['event'].append`, `data_dict['start'].append`, `event.timestamp.timestamp`, `data_dict['end'].append`, `isinstance`, `', '.join`, `str`, `data_dict['object'].append`, `data_dict['with_object'].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/datastructures/event_plotter.py:37 (EventPlotter.plot)`

#### `EventPlotter._create_dataframe`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/event_plotter.py:L68-L75`](../../../../../../segmind/src/segmind/datastructures/event_plotter.py#L68-L75) (8 LOC)

```python
def _create_dataframe(self, data_dict: dict) -> pd.DataFrame
```

**Explanation:** Create a pandas DataFrame and normalize timestamps.

**Parameters:**
- `data_dict`: `dict`

**Returns:** `pd.DataFrame` — Returns `pd.DataFrame(data_dict)`.

**Implementation Details:**
- Key calls: `pd.DataFrame`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/datastructures/event_plotter.py:38 (EventPlotter.plot)`

#### `EventPlotter._create_figure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/event_plotter.py:L77-L103`](../../../../../../segmind/src/segmind/datastructures/event_plotter.py#L77-L103) (27 LOC)

```python
def _create_figure(self, df: pd.DataFrame) -> px.timeline
```

**Explanation:** Builds and styles the Plotly Express timeline figure (`px.timeline`) from a normalized event DataFrame containing `start`, `end`, `event`, `object`, and `with_object` columns. Converts numeric second offsets into `datetime` x-axis coordinates via `pd.to_datetime(..., unit='s')`, groups and colors rows by `event`, attaches `object` and `with_object` to hover tooltips, and applies custom second-based tick formatting, light-pink horizontal grid lines, and Courier New / Times New Roman typography. Called internally by `EventPlotter.plot`.

**Contract (Docstring):** Create the plotly timeline figure.

**Parameters:**
- `df`: `pd.DataFrame`

**Returns:** `px.timeline`

**Implementation Details:**
- Key calls: `fig.update_layout`, `fig.update_yaxes`, `fig.update_xaxes`, `px.timeline`, `pd.to_datetime`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/datastructures/event_plotter.py:39 (EventPlotter.plot)`

#### `EventPlotter._save_plot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/event_plotter.py:L105-L115`](../../../../../../segmind/src/segmind/datastructures/event_plotter.py#L105-L115) (11 LOC)

```python
def _save_plot(self, fig: px.timeline, save_path: str) -> None
```

**Explanation:** Save the plot to an HTML file.

**Parameters:**
- `fig`: `px.timeline`
- `save_path`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`, `fig.write_html`, `abspath`, `save_path.endswith`, `os.path.exists`, `dirname`, `os.makedirs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/datastructures/event_plotter.py:44 (EventPlotter.plot)`
