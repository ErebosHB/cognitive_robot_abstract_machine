[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.plotting`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py) (340 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 9 total functions/methods (8 active, 0 test-only, 1 unreferenced)

## Overview

Implements `InteractiveChartView` (a rubber-band/wheel-zoomable `QChartView`) and `ProbabilisticModelPlotWidget` for rendering 1D symbolic distributions as exploded-mode pie charts and 1D numeric distributions as combined PDF, CDF, expectation, and mode QtCharts line plots with dark/light theme adaptation.

> **Module docstring:** Interactive plots of a probabilistic model in the model GUI.

## Contents

- **Classes:** [`InteractiveChartView`](#class-interactivechartview) (3 methods), [`ProbabilisticModelPlotWidget`](#class-probabilisticmodelplotwidget) (6 methods)

## Classes

### Class `InteractiveChartView`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L51-L75`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L51-L75) | **Bases:** `QChartView` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A custom QChartView that supports zooming and resetting.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `InitVar[QWidget \| None]` | `None` | The parent widget. |

#### `InteractiveChartView.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L61-L64`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L61-L64) (4 LOC)

```python
def __post_init__(self, parent: QWidget | None)
```

**Explanation:** Dataclass post-initialization hook for `InteractiveChartView` (`QChartView`) that initializes the Qt parent widget, enables rectangular rubber-band click-and-drag zooming (`RectangleRubberBand`), and turns on `QPainter.RenderHint.Antialiasing`.

**Parameters:**
- `parent`: `QWidget | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.setRenderHint`, `self.setRubberBand`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InteractiveChartView.mousePressEvent`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L66-L70`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L66-L70) (5 LOC)

```python
def mousePressEvent(self, event: QMouseEvent)
```

**Explanation:** Qt mouse event override on `InteractiveChartView` that resets chart zoom (`self.chart().zoomReset()`) on right-click while delegating all other mouse buttons to `super().mousePressEvent(event)`.

**Parameters:**
- `event`: `QMouseEvent`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `event.button`, `self.chart().zoomReset`, `self.chart`, `super().mousePressEvent`, `super`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InteractiveChartView.wheelEvent`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L72-L75`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L72-L75) (4 LOC)

```python
def wheelEvent(self, event)
```

**Explanation:** Qt mouse-wheel handler on `InteractiveChartView` that zooms the underlying `QChart` in by `1.1x` on upward scroll (`angleDelta().y() > 0`) or out by `0.9x` on downward scroll before forwarding the event to `super().wheelEvent(event)`.

**Parameters:**
- `event`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().wheelEvent`, `super`, `self.chart().zoom`, `self.chart`, `event.angleDelta().y`, `event.angleDelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/statechart_inspector.py:73 (SvgGrahpicsView.wheelEvent)`

### Class `ProbabilisticModelPlotWidget`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L79-L340`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L79-L340) | **Bases:** `QWidget` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A widget for plotting 1D probabilistic models using QtCharts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `InitVar[QWidget \| None]` | `None` | The parent widget. |
| `layout` | `QVBoxLayout` | `field(init=False)` | The main layout of the widget. |
| `chart_view` | `InteractiveChartView` | `field(init=False)` | The chart view that displays the plot. |

#### `ProbabilisticModelPlotWidget.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L99-L104`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L99-L104) (6 LOC)

```python
def __post_init__(self, parent: QWidget | None)
```

**Explanation:** Dataclass post-initialization hook that initializes the `QWidget` parent, creates a `QVBoxLayout`, instantiates a transparently styled `InteractiveChartView`, and mounts it as the widget's chart display area.

**Parameters:**
- `parent`: `QWidget | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.chart_view`, `self.layout`
- Key calls: `self.layout.addWidget`, `self.chart_view.setStyleSheet`, `InteractiveChartView`, `QVBoxLayout`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProbabilisticModelPlotWidget.on_line_hovered`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L106-L115`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L106-L115) (10 LOC)

```python
def on_line_hovered(self, point: QPointF, state: bool)
```

**Explanation:** Shows a tooltip when a point on a line series is hovered.

**Parameters:**
- `point`: `QPointF`
- `state`: `bool`

**Implementation Details:**
- Key calls: `QToolTip.showText`, `QCursor.pos`, `point.x`, `point.y`, `QToolTip.hideText`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:248 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:260 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:286 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:307 (ProbabilisticModelPlotWidget.plot_1d_numeric)`

#### `ProbabilisticModelPlotWidget.on_slice_hovered`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L117-L128`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L117-L128) (12 LOC)

```python
def on_slice_hovered(self, slice: QPieSlice, state: bool)
```

**Explanation:** Shows a tooltip when a pie slice is hovered.

**Parameters:**
- `slice`: `QPieSlice`
- `state`: `bool`

**Implementation Details:**
- Key calls: `QToolTip.showText`, `QCursor.pos`, `slice.label`, `slice.percentage`, `slice.value`, `QToolTip.hideText`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:192 (ProbabilisticModelPlotWidget.plot_1d_symbolic)`

#### `ProbabilisticModelPlotWidget.set_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L130-L145`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L130-L145) (16 LOC)

```python
def set_model(self, model: ProbabilisticModel, number_of_samples: int=1000)
```

**Explanation:** Sets the model to be plotted and updates the chart.

**Parameters:**
- `model`: `ProbabilisticModel` — The probabilistic model to plot.
- `number_of_samples`: `int` = `1000` — The number of samples to use for numeric plots.

**Implementation Details:**
- Key calls: `self.plot_1d_numeric`, `self.plot_1d_symbolic`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:323 (PosteriorWidget.update_plot)`

#### `ProbabilisticModelPlotWidget.plot_1d_symbolic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L147-L198`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L147-L198) (52 LOC)

```python
def plot_1d_symbolic(self, model: ProbabilisticModel)
```

**Explanation:** Renders a 1D `Symbolic` `ProbabilisticModel` as an interactive `QPieSeries` chart styled for the current dark/light theme. It evaluates `model.probability_of_simple_event` for every element of `variable.domain`, adds slices for positive probabilities, explodes and highlights maximum-probability mode slices using `get_primary_color(MODE_TRACE_COLOR)`, cycles Plotly qualitative colors for non-mode slices, and wires `series.hovered` to `on_slice_hovered`.

**Contract (Docstring):** Plots a 1D symbolic model using a pie chart.

**Parameters:**
- `model`: `ProbabilisticModel`

**Implementation Details:**
- Key calls: `self.chart_view.setChart`, `chart.legend().setAlignment`, `chart.legend`, `chart.legend().setVisible`, `chart.addSeries`, `series.hovered.connect`, `probabilities.items`, `series.append`, `slice.setExploded`, `slice.setLabelVisible` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:145 (ProbabilisticModelPlotWidget.set_model)`

#### `ProbabilisticModelPlotWidget.plot_1d_numeric`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:L200-L340`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py#L200-L340) (141 LOC)

```python
def plot_1d_numeric(self, model: ProbabilisticModel, number_of_samples: int)
```

**Explanation:** Renders a 1D continuous or integer `ProbabilisticModel` as a multi-series `QChart` line plot. It draws `number_of_samples` samples augmented with `neighbouring_points` around finite support boundaries and 5% margin padding, plots PDF (`model.likelihood`), CDF (`model.cumulative_distribution_function`, raising `UndefinedOperationError` if unavailable), vertical expectation line, and rectangular mode interval traces, then binds X/Y `QValueAxis` axes and theme-derived colors.

**Contract (Docstring):** Plots a 1D numeric model using a line chart.

**Parameters:**
- `model`: `ProbabilisticModel`
- `number_of_samples`: `int`

**Implementation Details:**
- Key calls: `self.chart_view.setChart`, `chart.series`, `series.name`, `series.setColor`, `QColor`, `get_primary_text_color`, `get_primary_light_color`, `get_primary_color`, `series.attachAxis`, `chart.addAxis` (+15 more)
- Raises: `UndefinedOperationError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:143 (ProbabilisticModelPlotWidget.set_model)`
