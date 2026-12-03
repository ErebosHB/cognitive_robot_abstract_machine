[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.posterior_widget`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py) (365 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 13 total functions/methods (12 active, 0 test-only, 1 unreferenced)

## Overview

Implements `PosteriorWidget`, the GUI page for computing and browsing 1D marginal posterior distributions given evidence. Pairs a multi-select query variable list with dynamic `VariableConstraintWidget` evidence rows, calls `controller.calculate_posterior`, marginalizes one selected variable at a time, and renders it in `ProbabilisticModelPlotWidget` with prev/next pagination.

> **Module docstring:** The page of the model GUI that computes posteriors given evidence.

## Contents

- **Classes:** [`PosteriorWidget`](#class-posteriorwidget) (13 methods)

## Classes

### Class `PosteriorWidget`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L30-L365`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L30-L365) | **Bases:** `QWidget` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

The Posterior page widget of the GUI.

Allows calculating and viewing posterior distributions given evidence.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `controller` | `ModelController` | *(required)* | The model controller. |
| `parent` | `InitVar[QWidget \| None]` | `None` | The parent widget. |
| `evidence_widgets` | `list[VariableConstraintWidget]` | `field(default_factory=list, init=False, repr=False, compare=False)` | The list of variable constraint widgets for the evidence. |
| `current_posterior_model` | `ProbabilisticModel \| None` | `field(default=None, init=False, repr=False, compare=False)` | The current posterior model after calculation. |
| `query_vars` | `list[str]` | `field(default_factory=list, init=False, repr=False, compare=False)` | The list of selected variables to plot. |
| `current_var_index` | `int` | `field(default=0, init=False, repr=False, compare=False)` | The index of the currently plotted variable. |
| `calculate_button` | `QPushButton` | `field(init=False, repr=False, compare=False)` | The button to calculate the posterior. |
| `query_vars_list` | `QListWidget` | `field(init=False, repr=False, compare=False)` | The list widget to select query variables. |
| `evidence_container` | `QWidget` | `field(init=False, repr=False, compare=False)` | The container for evidence variable rows. |
| `evidence_layout` | `QVBoxLayout` | `field(init=False, repr=False, compare=False)` | The layout for evidence variable rows. |
| `prev_button` | `QPushButton` | `field(init=False, repr=False, compare=False)` | The button to show the previous plot. |
| `next_button` | `QPushButton` | `field(init=False, repr=False, compare=False)` | The button to show the next plot. |
| `plot_container` | `QVBoxLayout` | `field(init=False, repr=False, compare=False)` | The layout container for the plot and title. |
| `plot_title` | `QLabel` | `field(init=False, repr=False, compare=False)` | The label displaying the plot title. |
| `plot_widget` | `ProbabilisticModelPlotWidget` | `field(init=False, repr=False, compare=False)` | The widget that renders the distribution plots. |

#### `PosteriorWidget.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L120-L122`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L120-L122) (3 LOC)

```python
def __post_init__(self, parent: QWidget | None)
```

**Explanation:** Dataclass post-initialization hook for `PosteriorWidget` that initializes the `QWidget` superclass with `parent` and constructs the posterior-query interface via `self.init_ui()`.

**Parameters:**
- `parent`: `QWidget | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.init_ui`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PosteriorWidget.init_ui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L124-L182`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L124-L182) (59 LOC)

```python
def init_ui(self)
```

**Explanation:** Constructs the `PosteriorWidget` vertical layout: a top horizontal split containing the multi-select query variables list (`create_query_vars_section`) and evidence builder (`create_evidence_section`) separated by a vertical sunken frame line, a `Calculate Posterior` push button connected to `on_calculate`, and a bottom plot viewer pairing `ProbabilisticModelPlotWidget` with prev/next variable navigation buttons.

**Implementation Details:**
- Mutates state: `self.calculate_button`, `self.next_button`, `self.plot_container`, `self.plot_title`, `self.plot_widget`, `self.prev_button`
- Key calls: `main_layout.addLayout`, `result_area.addWidget`, `self.next_button.setEnabled`, `self.next_button.clicked.connect`, `self.next_button.setFixedWidth`, `self.next_button.setIcon`, `QIcon`, `QPushButton`, `result_area.addLayout`, `self.plot_container.addWidget` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:122 (PosteriorWidget.__post_init__)`

#### `PosteriorWidget.create_query_vars_section`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L184-L201`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L184-L201) (18 LOC)

```python
def create_query_vars_section(self) -> QWidget
```

**Explanation:** Creates the left-hand `Query Variables` panel holding a `MultiSelection` `QListWidget` populated with the alphabetically sorted names of all variables in `self.controller.model.variables`.

**Returns:** `QWidget`

**Implementation Details:**
- Mutates state: `self.query_vars_list`
- Key calls: `layout.addWidget`, `sorted`, `self.query_vars_list.addItem`, `self.query_vars_list.setSelectionMode`, `QListWidget`, `header_label.setStyleSheet`, `QLabel`, `QVBoxLayout`, `QWidget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:131 (PosteriorWidget.init_ui)`

#### `PosteriorWidget.create_evidence_section`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L203-L232`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L203-L232) (30 LOC)

```python
def create_evidence_section(self) -> QWidget
```

**Explanation:** Creates the right-hand `Evidence` panel with a bold header, an add-row button wired to `self.add_evidence_row`, and a scrollable vertical container (`self.evidence_layout`), immediately adding one starter evidence row.

**Returns:** `QWidget`

**Implementation Details:**
- Mutates state: `self.evidence_container`, `self.evidence_layout`
- Key calls: `self.add_evidence_row`, `layout.addWidget`, `scroll_area.setWidget`, `self.evidence_layout.setAlignment`, `QVBoxLayout`, `QWidget`, `scroll_area.setWidgetResizable`, `QScrollArea`, `layout.addLayout`, `header_layout.addWidget` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:141 (PosteriorWidget.init_ui)`

#### `PosteriorWidget.add_evidence_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L234-L249`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L234-L249) (16 LOC)

```python
def add_evidence_row(self)
```

**Explanation:** Instantiates a `VariableConstraintWidget` for `controller.model.variables` and `controller.priors`, connects its `changed` and `removed` signals to `update_variable_options` and `remove_evidence_row`, appends it to `self.evidence_widgets` and `self.evidence_layout`, and refreshes dropdown options.

**Implementation Details:**
- Key calls: `self.update_variable_options`, `self.evidence_layout.addWidget`, `self.evidence_widgets.append`, `var_widget.removed.connect`, `self.remove_evidence_row`, `var_widget.changed.connect`, `VariableConstraintWidget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:215 (PosteriorWidget.create_evidence_section)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:230 (PosteriorWidget.create_evidence_section)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:361 (PosteriorWidget.refresh)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_posteriorpage.py:22 (test_posterior_widget_adds_and_removes_evidence_rows)`

#### `PosteriorWidget.remove_evidence_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L251-L256`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L251-L256) (6 LOC)

```python
def remove_evidence_row(self, row_widget: QWidget, var_widget: VariableConstraintWidget)
```

**Explanation:** Removes `var_widget` from `self.evidence_widgets`, schedules `row_widget.deleteLater()` for Qt widget cleanup, and updates remaining variable selectors via `self.update_variable_options()`.

**Parameters:**
- `row_widget`: `QWidget`
- `var_widget`: `VariableConstraintWidget`

**Implementation Details:**
- Key calls: `self.update_variable_options`, `row_widget.deleteLater`, `self.evidence_widgets.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:243 (PosteriorWidget.add_evidence_row)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_posteriorpage.py:26 (test_posterior_widget_adds_and_removes_evidence_rows)`

#### `PosteriorWidget.update_variable_options`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L258-L268`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L258-L268) (11 LOC)

```python
def update_variable_options(self)
```

**Explanation:** Updates the available variables in all evidence widgets.

**Implementation Details:**
- Key calls: `w.update_available_variables`, `w.variable_combo.currentData`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:241 (PosteriorWidget.add_evidence_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:249 (PosteriorWidget.add_evidence_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:256 (PosteriorWidget.remove_evidence_row)`

#### `PosteriorWidget.on_calculate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L270-L288`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L270-L288) (19 LOC)

```python
def on_calculate(self)
```

**Explanation:** Handles clicks on `Calculate Posterior`: converts `self.evidence_widgets` into an `Event` via `build_event`, computes `self.current_posterior_model = controller.calculate_posterior(evidence_event)`, records the selected `query_vars` names from `query_vars_list`, resets `current_var_index = 0`, and calls `self.update_plot()`.

**Implementation Details:**
- Mutates state: `self.current_posterior_model`, `self.current_var_index`, `self.query_vars`
- Key calls: `self.update_plot`, `item.text`, `self.query_vars_list.selectedItems`, `self.controller.calculate_posterior`, `self.build_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:148 (PosteriorWidget.init_ui)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_posteriorpage.py:33 (test_posterior_widget_queries_the_selected_variables)`

#### `PosteriorWidget.build_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L290-L305`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L290-L305) (16 LOC)

```python
def build_event(self, widgets_list: list[VariableConstraintWidget]) -> Event
```

**Explanation:** Collects active variable constraints from `widgets_list` into a single `Event`, combining multiple constraint rows targeting the same variable via `union_with` and returning an empty `Event()` if no constraints are populated.

**Parameters:**
- `widgets_list`: `list[VariableConstraintWidget]`

**Returns:** `Event`

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `Event`, `widget.get_constraint`, `simple_event[var].union_with`, `SimpleEvent`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:274 (PosteriorWidget.on_calculate)`

#### `PosteriorWidget.update_plot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L307-L332`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L307-L332) (26 LOC)

```python
def update_plot(self)
```

**Explanation:** Renders the posterior marginal for `self.query_vars[self.current_var_index]` in `self.plot_widget`. If no posterior model or query variables exist it clears the title and disables pagination; otherwise it looks up the `Variable` in `controller.variable_map`, calls `current_posterior_model.marginal([variable])`, passes it to `plot_widget.set_model`, and updates prev/next button states.

**Implementation Details:**
- Key calls: `self.next_button.setEnabled`, `len`, `self.prev_button.setEnabled`, `self.current_posterior_model.marginal`, `self.plot_widget.set_model`, `print`, `traceback.print_exc`, `self.plot_title.setText`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:288 (PosteriorWidget.on_calculate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:337 (PosteriorWidget.show_previous)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:342 (PosteriorWidget.show_next)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:365 (PosteriorWidget.refresh)`

#### `PosteriorWidget.show_previous`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L334-L337`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L334-L337) (4 LOC)

```python
def show_previous(self)
```

**Explanation:** Decrements `self.current_var_index` when greater than `0` and updates the posterior marginal chart via `self.update_plot()`.

**Implementation Details:**
- Mutates state: `self.current_var_index`
- Key calls: `self.update_plot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:158 (PosteriorWidget.init_ui)`

#### `PosteriorWidget.show_next`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L339-L342`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L339-L342) (4 LOC)

```python
def show_next(self)
```

**Explanation:** Increments `self.current_var_index` when less than `len(self.query_vars) - 1` and updates the posterior marginal chart via `self.update_plot()`.

**Implementation Details:**
- Mutates state: `self.current_var_index`
- Key calls: `len`, `self.update_plot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:178 (PosteriorWidget.init_ui)`

#### `PosteriorWidget.refresh`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:L344-L365`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py#L344-L365) (22 LOC)

```python
def refresh(self)
```

**Explanation:** Called when a new model is loaded.

**Implementation Details:**
- Mutates state: `self.current_posterior_model`, `self.query_vars`
- Key calls: `self.update_plot`, `self.add_evidence_row`, `self.evidence_widgets.clear`, `w.parentWidget().deleteLater`, `w.parentWidget`, `sorted`, `self.query_vars_list.addItem`, `self.query_vars_list.clear`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
