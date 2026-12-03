[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.mode_widget`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py) (352 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 14 total functions/methods (13 active, 0 test-only, 1 unreferenced)

## Overview

Implements `ModeWidget`, the GUI page for maximum a posteriori (MAP/mode) inference given user-entered variable evidence constraints. Builds composite evidence events from dynamic `VariableConstraintWidget` rows, queries `controller.calculate_mode`, and lets users paginate through tied mode regions rendered via read-only constraint widgets.

> **Module docstring:** The page of the model GUI that computes the mode of the model.

## Contents

- **Classes:** [`ModeWidget`](#class-modewidget) (14 methods)

## Classes

### Class `ModeWidget`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L27-L352`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L27-L352) | **Bases:** `QWidget` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

The Mode page widget of the GUI.

Calculates and displays the Most Probable Explanation (MPE).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `controller` | `ModelController` | *(required)* | The model controller. |
| `parent` | `InitVar[QWidget \| None]` | `None` | The parent widget. |
| `evidence_widgets` | `list[VariableConstraintWidget]` | `field(default_factory=list, init=False, repr=False, compare=False)` | The list of variable constraint widgets for the evidence. |
| `modes` | `list[SimpleEvent]` | `field(default_factory=list, init=False, repr=False, compare=False)` | The list of simple events representing the calculated modes. |
| `likelihood` | `float` | `field(default=0.0, init=False, repr=False, compare=False)` | The maximum likelihood value of the modes. |
| `current_mode_index` | `int` | `field(default=0, init=False, repr=False, compare=False)` | The index of the currently displayed mode. |
| `calculate_button` | `QPushButton` | `field(init=False, repr=False, compare=False)` | The button to calculate the mode. |
| `result_container` | `QWidget` | `field(init=False, repr=False, compare=False)` | The widget containing the results and navigation. |
| `result_layout` | `QVBoxLayout` | `field(init=False, repr=False, compare=False)` | The layout for the results. |
| `prev_button` | `QPushButton` | `field(init=False, repr=False, compare=False)` | The button to navigate to the previous mode. |
| `next_button` | `QPushButton` | `field(init=False, repr=False, compare=False)` | The button to navigate to the next mode. |
| `mode_info_label` | `QLabel` | `field(init=False, repr=False, compare=False)` | The label displaying mode information and likelihood. |
| `mode_details_scroll` | `QScrollArea` | `field(init=False, repr=False, compare=False)` | The scroll area for mode details. |
| `mode_details_container` | `QWidget` | `field(init=False, repr=False, compare=False)` | The widget container for mode rows. |
| `mode_details_layout` | `QVBoxLayout` | `field(init=False, repr=False, compare=False)` | The layout for the mode rows. |

#### `ModeWidget.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L113-L115`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L113-L115) (3 LOC)

```python
def __post_init__(self, parent: QWidget | None)
```

**Explanation:** Dataclass post-initialization hook for `ModeWidget` that initializes `QWidget` with `parent` and builds the mode-inference interface via `self.init_ui()`.

**Parameters:**
- `parent`: `QWidget | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.init_ui`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ModeWidget.init_ui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L117-L166`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L117-L166) (50 LOC)

```python
def init_ui(self)
```

**Explanation:** Constructs the `ModeWidget` vertical layout comprising the evidence builder section (`create_evidence_section`), a `Calculate Mode` button wired to `on_calculate`, previous/next navigation buttons with a status label for stepping through tied modes, and a scrollable `mode_details_container` displaying variable assignments.

**Implementation Details:**
- Mutates state: `self.calculate_button`, `self.mode_details_container`, `self.mode_details_layout`, `self.mode_details_scroll`, `self.mode_info_label`, `self.next_button`, `self.prev_button`, `self.result_container`, `self.result_layout`
- Key calls: `main_layout.addWidget`, `self.result_layout.addWidget`, `self.mode_details_scroll.setWidget`, `self.mode_details_layout.setAlignment`, `QVBoxLayout`, `QWidget`, `self.mode_details_scroll.setWidgetResizable`, `QScrollArea`, `self.result_layout.addLayout`, `nav_layout.addWidget` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:115 (ModeWidget.__post_init__)`

#### `ModeWidget.create_evidence_section`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L168-L199`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L168-L199) (32 LOC)

```python
def create_evidence_section(self) -> QWidget
```

**Explanation:** Creates the collapsible `Evidence` panel widget with a bold header, an add-row icon button connected to `self.add_evidence_row`, and a `QScrollArea` capped at 200 px height (`evidence_rows_layout`), pre-populating one initial row if a model is already loaded.

**Returns:** `QWidget`

**Implementation Details:**
- Mutates state: `self.evidence_container`, `self.evidence_rows_layout`, `self.evidence_scroll_area`
- Key calls: `self.add_evidence_row`, `layout.addWidget`, `self.evidence_scroll_area.setWidget`, `self.evidence_rows_layout.setAlignment`, `QVBoxLayout`, `QWidget`, `self.evidence_scroll_area.setMaximumHeight`, `self.evidence_scroll_area.setWidgetResizable`, `QScrollArea`, `layout.addLayout` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:121 (ModeWidget.init_ui)`

#### `ModeWidget.add_evidence_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L201-L216`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L201-L216) (16 LOC)

```python
def add_evidence_row(self)
```

**Explanation:** Appends a new `VariableConstraintWidget` configured with `controller.model.variables` and `controller.priors` into `self.evidence_rows_layout`, wires its `changed` and `removed` signals to `update_variable_options` and `remove_evidence_row`, and refreshes available variable choices.

**Implementation Details:**
- Key calls: `self.update_variable_options`, `self.evidence_rows_layout.addWidget`, `self.evidence_widgets.append`, `var_widget.removed.connect`, `self.remove_evidence_row`, `var_widget.changed.connect`, `VariableConstraintWidget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:180 (ModeWidget.create_evidence_section)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:197 (ModeWidget.create_evidence_section)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:352 (ModeWidget.refresh)`

#### `ModeWidget.remove_evidence_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L218-L223`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L218-L223) (6 LOC)

```python
def remove_evidence_row(self, row_widget: QWidget, var_widget: VariableConstraintWidget)
```

**Explanation:** Detaches `var_widget` from `self.evidence_widgets`, schedules `row_widget.deleteLater()` for Qt cleanup, and updates the remaining rows' variable dropdown options via `self.update_variable_options()`.

**Parameters:**
- `row_widget`: `QWidget`
- `var_widget`: `VariableConstraintWidget`

**Implementation Details:**
- Key calls: `self.update_variable_options`, `row_widget.deleteLater`, `self.evidence_widgets.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:210 (ModeWidget.add_evidence_row)`

#### `ModeWidget.update_variable_options`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L225-L235`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L225-L235) (11 LOC)

```python
def update_variable_options(self)
```

**Explanation:** Updates the available variables in all evidence widgets.

**Implementation Details:**
- Key calls: `w.update_available_variables`, `w.variable_combo.currentData`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:208 (ModeWidget.add_evidence_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:216 (ModeWidget.add_evidence_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:223 (ModeWidget.remove_evidence_row)`

#### `ModeWidget.build_evidence_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L237-L252`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L237-L252) (16 LOC)

```python
def build_evidence_event(self) -> Event
```

**Explanation:** Aggregates all active `VariableConstraintWidget` selections in `self.evidence_widgets` into a single `Event`, merging multiple constraints on the same variable by set union (`union_with`) and returning an empty `Event()` when no constraints are specified.

**Returns:** `Event`

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `Event`, `widget.get_constraint`, `simple_event[var].union_with`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:259 (ModeWidget.on_calculate)`

#### `ModeWidget.on_calculate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L254-L274`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L254-L274) (21 LOC)

```python
def on_calculate(self)
```

**Explanation:** Executes MAP/mode inference when the user clicks `Calculate Mode`: builds the evidence `Event` via `build_evidence_event`, queries `controller.calculate_mode`, handles missing models or unsatisfiable evidence by resetting the display and disabling pagination, or otherwise stores `result.event.simple_sets` and `result.likelihood` and renders the first mode via `update_mode_display`.

**Implementation Details:**
- Mutates state: `self.current_mode_index`, `self.likelihood`, `self.modes`
- Key calls: `self.update_mode_display`, `self.mode_info_label.setText`, `self.clear_mode_details`, `self.prev_button.setEnabled`, `self.next_button.setEnabled`, `self.controller.calculate_mode`, `self.build_evidence_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:127 (ModeWidget.init_ui)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_modepage.py:22 (test_mode_widget_shows_the_mode_of_the_model)`, `test/krrood_probabilistic_models_test/test_gui/test_modepage.py:37 (test_mode_widget_reports_impossible_evidence)`

#### `ModeWidget.update_mode_display`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L276-L286`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L276-L286) (11 LOC)

```python
def update_mode_display(self)
```

**Explanation:** Updates `mode_info_label` with `Result <idx>/<total> (Likelihood: <val>)`, toggles the enabled states of `prev_button` and `next_button` based on `current_mode_index`, and renders the selected mode's `SimpleEvent` via `self.display_mode`.

**Implementation Details:**
- Key calls: `self.display_mode`, `self.next_button.setEnabled`, `len`, `self.prev_button.setEnabled`, `self.mode_info_label.setText`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:274 (ModeWidget.on_calculate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:327 (ModeWidget.show_prev_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:332 (ModeWidget.show_next_mode)`

#### `ModeWidget.clear_mode_details`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L288-L293`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L288-L293) (6 LOC)

```python
def clear_mode_details(self)
```

**Explanation:** Removes and schedules `deleteLater()` on every child widget currently inside `self.mode_details_layout` before rendering a new mode result or clearing an unsatisfiable query.

**Implementation Details:**
- Key calls: `self.mode_details_layout.count`, `self.mode_details_layout.takeAt`, `item.widget`, `widget.deleteLater`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:264 (ModeWidget.on_calculate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:296 (ModeWidget.display_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:345 (ModeWidget.refresh)`

#### `ModeWidget.display_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L295-L322`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L295-L322) (28 LOC)

```python
def display_mode(self, simple_event: SimpleEvent)
```

**Explanation:** Renders a single `SimpleEvent` mode result into `self.mode_details_layout` by sorting variables alphabetically by name and creating a styled `QFrame` row per variable containing its bold name label and a read-only `VariableConstraintWidget` set to the mode's value/interval restriction.

**Parameters:**
- `simple_event`: `SimpleEvent`

**Implementation Details:**
- Key calls: `QFrame`, `row.setFrameShape`, `QHBoxLayout`, `QLabel`, `var_label.setFixedWidth`, `var_label.setStyleSheet`, `row_layout.addWidget`, `VariableConstraintWidget`, `display_widget.set_constraint`, `display_widget.set_read_only` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:286 (ModeWidget.update_mode_display)`

#### `ModeWidget.show_prev_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L324-L327`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L324-L327) (4 LOC)

```python
def show_prev_mode(self)
```

**Explanation:** Decrements `self.current_mode_index` when greater than `0` and refreshes the mode view via `self.update_mode_display()`.

**Implementation Details:**
- Mutates state: `self.current_mode_index`
- Key calls: `self.update_mode_display`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:139 (ModeWidget.init_ui)`

#### `ModeWidget.show_next_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L329-L332`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L329-L332) (4 LOC)

```python
def show_next_mode(self)
```

**Explanation:** Increments `self.current_mode_index` when below `len(self.modes) - 1` and refreshes the mode view via `self.update_mode_display()`.

**Implementation Details:**
- Mutates state: `self.current_mode_index`
- Key calls: `len`, `self.update_mode_display`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:151 (ModeWidget.init_ui)`

#### `ModeWidget.refresh`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:L334-L352`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py#L334-L352) (19 LOC)

```python
def refresh(self)
```

**Explanation:** Called when a new model is loaded.

**Implementation Details:**
- Mutates state: `self.modes`
- Key calls: `self.add_evidence_row`, `self.next_button.setEnabled`, `self.prev_button.setEnabled`, `self.mode_info_label.setText`, `self.clear_mode_details`, `self.evidence_widgets.clear`, `w.parentWidget().deleteLater`, `w.parentWidget`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
