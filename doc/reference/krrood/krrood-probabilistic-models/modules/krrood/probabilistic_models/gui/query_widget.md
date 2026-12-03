[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.query_widget`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py) (237 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (8 active, 0 test-only, 1 unreferenced)

## Overview

Implements `QueryWidget`, the GUI page for conditional probability queries $P(Q \mid E)$. Provides side-by-side `Query` and `Evidence` constraint builders whose changes automatically re-trigger `controller.calculate_probability` and update the displayed probability readout.

> **Module docstring:** The page of the model GUI that computes the probability of an event.

## Contents

- **Classes:** [`QueryWidget`](#class-querywidget) (9 methods)

## Classes

### Class `QueryWidget`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L26-L233`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L26-L233) | **Bases:** `QWidget` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

The Query page widget of the GUI.

Allows constructing queries and evidence to calculate probabilities.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `controller` | `ModelController` | *(required)* | The model controller. |
| `parent` | `InitVar[QWidget \| None]` | `None` | The parent widget. |
| `query_widgets` | `list[VariableConstraintWidget]` | `field(default_factory=list, init=False, repr=False, compare=False)` | The list of variable constraint widgets for the query. |
| `evidence_widgets` | `list[VariableConstraintWidget]` | `field(default_factory=list, init=False, repr=False, compare=False)` | The list of variable constraint widgets for the evidence. |
| `calculate_button` | `QPushButton` | `field(init=False, repr=False, compare=False)` | The button to calculate the probability. |
| `result_label` | `QLabel` | `field(init=False, repr=False, compare=False)` | The label to display the calculation result. |

#### `QueryWidget.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L67-L69`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L67-L69) (3 LOC)

```python
def __post_init__(self, parent: QWidget | None)
```

**Explanation:** Dataclass post-initialization hook for `QueryWidget` that initializes the `QWidget` parent and constructs the probability query interface via `self.init_ui()`.

**Parameters:**
- `parent`: `QWidget | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.init_ui`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QueryWidget.init_ui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L71-L103`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L71-L103) (33 LOC)

```python
def init_ui(self)
```

**Explanation:** Constructs the `QueryWidget` layout: side-by-side `Query` and `Evidence` constraint sections created via `create_section` separated by a vertical `QFrame`, above a bottom result bar containing the `Calculate Probability` button (`on_calculate`) and the bold `P(Q | E) = ...` result label.

**Implementation Details:**
- Mutates state: `self.calculate_button`, `self.result_label`
- Key calls: `main_layout.addLayout`, `result_layout.addWidget`, `self.result_label.setStyleSheet`, `QLabel`, `self.calculate_button.clicked.connect`, `QPushButton`, `QHBoxLayout`, `content_layout.addWidget`, `self.create_section`, `line.setFrameShadow` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:69 (QueryWidget.__post_init__)`

#### `QueryWidget.create_section`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L105-L138`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L105-L138) (34 LOC)

```python
def create_section(self, title: str, widgets_list: list[VariableConstraintWidget]) -> QWidget
```

**Explanation:** Builds a titled (`Query` or `Evidence`) scrollable constraint-row panel with an add-row button wired to `add_variable_row(widgets_list, layout_container)`, and seeds it with one initial row.

**Parameters:**
- `title`: `str`
- `widgets_list`: `list[VariableConstraintWidget]`

**Returns:** `QWidget`

**Implementation Details:**
- Mutates state: `self.rows_layout`
- Key calls: `self.add_variable_row`, `layout.addWidget`, `scroll_area.setWidget`, `self.rows_layout.setAlignment`, `QVBoxLayout`, `QWidget`, `scroll_area.setWidgetResizable`, `QScrollArea`, `layout.addLayout`, `header_layout.addWidget` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:78 (QueryWidget.init_ui)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:88 (QueryWidget.init_ui)`

#### `QueryWidget.add_variable_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L140-L160`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L140-L160) (21 LOC)

```python
def add_variable_row(self, widgets_list: list[VariableConstraintWidget], container: QWidget)
```

**Explanation:** Appends a new `VariableConstraintWidget` into `container`'s layout and `widgets_list`, connecting its `changed` signal to both `update_variable_options` and live `on_calculate` recalculation, and its `removed` signal to `remove_variable_row`.

**Parameters:**
- `widgets_list`: `list[VariableConstraintWidget]`
- `container`: `QWidget`

**Implementation Details:**
- Key calls: `self.update_variable_options`, `container.layout().addWidget`, `container.layout`, `widgets_list.append`, `var_widget.removed.connect`, `self.remove_variable_row`, `var_widget.changed.connect`, `VariableConstraintWidget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:120 (QueryWidget.create_section)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:136 (QueryWidget.create_section)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:86 (test_query_widget_adds_and_removes_rows)`

#### `QueryWidget.remove_variable_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L162-L171`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L162-L171) (10 LOC)

```python
def remove_variable_row(self, row_widget: QWidget, var_widget: VariableConstraintWidget, widgets_list: list[VariableConstraintWidget])
```

**Explanation:** Removes `var_widget` from `widgets_list`, schedules `row_widget.deleteLater()`, updates available variable options in the remaining rows, and immediately recomputes the displayed probability via `self.on_calculate()`.

**Parameters:**
- `row_widget`: `QWidget`
- `var_widget`: `VariableConstraintWidget`
- `widgets_list`: `list[VariableConstraintWidget]`

**Implementation Details:**
- Key calls: `self.on_calculate`, `self.update_variable_options`, `row_widget.deleteLater`, `widgets_list.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:154 (QueryWidget.add_variable_row)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:92 (test_query_widget_adds_and_removes_rows)`

#### `QueryWidget.update_variable_options`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L173-L183`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L173-L183) (11 LOC)

```python
def update_variable_options(self, widgets_list: list[VariableConstraintWidget])
```

**Explanation:** Updates the available variables in all widgets of the list.

**Parameters:**
- `widgets_list`: `list[VariableConstraintWidget]`

**Implementation Details:**
- Key calls: `w.update_available_variables`, `w.variable_combo.currentData`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:149 (QueryWidget.add_variable_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:160 (QueryWidget.add_variable_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:170 (QueryWidget.remove_variable_row)`

#### `QueryWidget.on_calculate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L185-L198`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L185-L198) (14 LOC)

```python
def on_calculate(self)
```

**Explanation:** Computes and displays $P(Q \mid E)$ whenever the user clicks Calculate or modifies a constraint row. Builds `query_event` and `evidence_event` via `build_event`, handles missing models or empty query events gracefully, invokes `controller.calculate_probability`, and formats the result to 5 decimal places.

**Implementation Details:**
- Key calls: `self.result_label.setText`, `self.controller.calculate_probability`, `self.build_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:96 (QueryWidget.init_ui)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:151 (QueryWidget.add_variable_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:171 (QueryWidget.remove_variable_row)`

#### `QueryWidget.build_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L200-L220`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L200-L220) (21 LOC)

```python
def build_event(self, widgets_list: list[VariableConstraintWidget]) -> Event
```

**Explanation:** Constructs a `random_events.product_algebra.Event` from a list of `VariableConstraintWidget` rows, combining repeated constraints on the same variable using `union_with` and returning an empty `Event()` when no variable is constrained.

**Parameters:**
- `widgets_list`: `list[VariableConstraintWidget]`

**Returns:** `Event`

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `Event`, `widget.get_constraint`, `simple_event[var].union_with`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:190 (QueryWidget.on_calculate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:191 (QueryWidget.on_calculate)`

#### `QueryWidget.refresh`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:L222-L233`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py#L222-L233) (12 LOC)

```python
def refresh(self)
```

**Explanation:** Called when a new model is loaded.

**Implementation Details:**
- Key calls: `self.evidence_widgets.clear`, `w.parentWidget().deleteLater`, `w.parentWidget`, `self.query_widgets.clear`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
