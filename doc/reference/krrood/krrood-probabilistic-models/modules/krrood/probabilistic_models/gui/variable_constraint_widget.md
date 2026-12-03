[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.variable_constraint_widget`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py) (710 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 18 total functions/methods (18 active, 0 test-only, 0 unreferenced)

## Overview

Implements `NumericIntervalWidget` (synchronized min/max spin boxes plus a `superqt` range slider) and `VariableConstraintWidget`, the reusable card widget used across Query, Posterior, and Mode pages to select a variable and constrain it via multi-interval numeric ranges or multi-select discrete categories (with programmatic `set_constraint` and `set_read_only` modes).

> **Module docstring:** Widgets that restrict a variable to a set of values in the model GUI.

## Contents

- **Classes:** [`NumericIntervalWidget`](#class-numericintervalwidget) (7 methods), [`VariableConstraintWidget`](#class-variableconstraintwidget) (11 methods)

## Classes

### Class `NumericIntervalWidget`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L38-L223`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L38-L223) | **Bases:** `QWidget` | **Decorators:** `@dataclass(init=False, eq=False, repr=False)` | **Class references:** 4 prod, 0 test

A widget representing a single interval for a numeric variable.

Includes spin boxes for precise input and a range slider for visual adjustment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* | The variable this widget represents. |
| `minimum_bound` | `float` | *(required)* | The minimum value allowed for the variable. |
| `maximum_bound` | `float` | *(required)* | The maximum value allowed for the variable. |
| `initial_values` | `tuple[float, float]` | *(required)* | The initial values for the lower and upper bounds of the interval. |
| `minimum_spin_box` | `QDoubleSpinBox \| QSpinBox` | *(required)* | The spin box for the minimum interval value. |
| `maximum_spin_box` | `QDoubleSpinBox \| QSpinBox` | *(required)* | The spin box for the maximum interval value. |
| `slider` | `QDoubleRangeSlider \| QRangeSlider` | *(required)* | The range slider for visual adjustment of the interval. |
| `remove_button` | `QPushButton` | *(required)* | The button to remove this interval row. |

#### `NumericIntervalWidget.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L88-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L88-L101) (14 LOC)

```python
def __init__(self, variable: Variable, minimum_bound: float, maximum_bound: float, initial_values: tuple[float, float], parent: QWidget | None=None)
```

**Explanation:** Initializes a `NumericIntervalWidget` representing one numeric interval `[low, high]` for `variable` bounded within `[minimum_bound, maximum_bound]` and initialized to `initial_values`, then invokes `self.init_ui()`.

**Parameters:**
- `variable`: `Variable`
- `minimum_bound`: `float`
- `maximum_bound`: `float`
- `initial_values`: `tuple[float, float]`
- `parent`: `QWidget | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.initial_values`, `self.maximum_bound`, `self.minimum_bound`, `self.variable`
- Key calls: `self.init_ui`, `float`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:313 (VariableConstraintWidget.__init__)`

#### `NumericIntervalWidget.init_ui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L103-L179`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L103-L179) (77 LOC)

```python
def init_ui(self)
```

**Explanation:** Builds the horizontal range-editor row: selects `QDoubleSpinBox` + `QDoubleRangeSlider` (3 decimals, 1% step) for `Continuous` variables or `QSpinBox` + `QRangeSlider` for `Integer` variables, applies custom theme-colored handle/groove/bar CSS, connects bidirectional slider and spin-box change signals, and adds a row-removal icon button.

**Implementation Details:**
- Mutates state: `self.maximum_spin_box`, `self.minimum_spin_box`, `self.remove_button`, `self.slider`
- Key calls: `layout.addWidget`, `self.remove_button.clicked.connect`, `self.remove_button.setFixedWidth`, `self.remove_button.setIcon`, `QIcon`, `QPushButton`, `self.maximum_spin_box.valueChanged.connect`, `self.minimum_spin_box.valueChanged.connect`, `self.slider.sliderReleased.connect`, `self.slider.sliderPressed.connect` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:101 (NumericIntervalWidget.__init__)`

#### `NumericIntervalWidget._on_slider_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L181-L187`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L181-L187) (7 LOC)

```python
def _on_slider_changed(self, values: tuple[float, float])
```

**Explanation:** Updates the spin boxes when the slider values change.

**Parameters:**
- `values`: `tuple[float, float]`

**Implementation Details:**
- Key calls: `self.changed.emit`, `self.maximum_spin_box.setValue`, `self.minimum_spin_box.setValue`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:165 (NumericIntervalWidget.init_ui)`

#### `NumericIntervalWidget._on_slider_pressed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L189-L194`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L189-L194) (6 LOC)

```python
def _on_slider_pressed(self)
```

**Explanation:** Blocks signals from spin boxes when the slider is pressed.

**Implementation Details:**
- Key calls: `self.maximum_spin_box.blockSignals`, `self.minimum_spin_box.blockSignals`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:166 (NumericIntervalWidget.init_ui)`

#### `NumericIntervalWidget._on_slider_released`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L196-L202`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L196-L202) (7 LOC)

```python
def _on_slider_released(self)
```

**Explanation:** Unblocks signals from spin boxes and emits changed when the slider is released.

**Implementation Details:**
- Key calls: `self.changed.emit`, `self.maximum_spin_box.blockSignals`, `self.minimum_spin_box.blockSignals`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:167 (NumericIntervalWidget.init_ui)`

#### `NumericIntervalWidget._on_spin_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L204-L217`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L204-L217) (14 LOC)

```python
def _on_spin_changed(self)
```

**Explanation:** Updates the slider when the spin box values change.

**Implementation Details:**
- Key calls: `self.changed.emit`, `self.slider.blockSignals`, `self.slider.setValue`, `min`, `max`, `self.maximum_spin_box.value`, `self.minimum_spin_box.value`, `self.minimum_spin_box.signalsBlocked`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:168 (NumericIntervalWidget.init_ui)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:169 (NumericIntervalWidget.init_ui)`

#### `NumericIntervalWidget.value`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L219-L223`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L219-L223) (5 LOC)

```python
def value(self) -> tuple[float, float]
```

**Explanation:** Returns the current `(low, high)` numeric interval bounds as a 2-tuple read from `(self.minimum_spin_box.value(), self.maximum_spin_box.value())`.

**Contract (Docstring):** Returns the current low and high values of the interval.

**Returns:** `tuple[float, float]`

**Implementation Details:**
- Key calls: `self.minimum_spin_box.value`, `self.maximum_spin_box.value`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 16, tests: 10)
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/statechart_inspector.py:69 (SvgGrahpicsView.wheelEvent)`, `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:196 (MixtureSetting.learning_method)`, `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:220 (TreeSetting.learning_method)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:192 (ListOfMembers.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:306 (ComplementOf.python_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/naming.py:330 (Restriction.property_name)` (+10 more)
- Test references: `test/krrood_test/test_ontomatic/test_extraction.py:177 (test_an_anonymous_union_superclass_is_a_description_of_the_class)`, `test/krrood_test/test_ontomatic/test_extraction.py:193 (test_an_expression_under_a_named_class_describes_it)`, `test/krrood_test/test_ontomatic/test_extraction.py:210 (test_an_expression_over_a_named_class_describes_it)`, `test/krrood_test/test_ontomatic/test_extraction.py:227 (test_a_definition_describes_the_class_it_defines)`, `test/krrood_test/test_ontomatic/test_extraction.py:244 (test_an_intersection_describing_no_class_is_under_its_named_members)` (+5 more)

### Class `VariableConstraintWidget`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L227-L710`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L227-L710) | **Bases:** `QFrame` | **Decorators:** `@dataclass(init=False, eq=False, repr=False)` | **Class references:** 20 prod, 6 test

A widget that allows selecting a variable and defining its constraints.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[Variable]` | *(required)* | The list of variables to select from. |
| `priors` | `VariableMap \| None` | *(required)* | The prior distributions for the variables (optional). |
| `main_layout` | `QVBoxLayout` | *(required)* | The main layout of the widget. |
| `variable_combo` | `QComboBox` | *(required)* | The combo box to select a variable. |
| `remove_button` | `QPushButton` | *(required)* | The button to remove this variable constraint widget. |
| `constraint_container` | `QWidget` | *(required)* | The container widget for constraints. |
| `constraint_layout` | `QVBoxLayout` | *(required)* | The layout for the constraint container. |
| `constraint_widget` | `QScrollArea \| QListWidget \| None` | *(required)* | The widget used for defining constraints (QScrollArea or QListWidget). |
| `intervals_container` | `QWidget` | *(required)* | The container for numeric interval rows. |
| `intervals_layout` | `QVBoxLayout` | *(required)* | The layout for the numeric intervals container. |
| `add_range_button` | `QPushButton` | *(required)* | The button to add a new numeric interval. |
| `scroll_area` | `QScrollArea` | *(required)* | The scroll area for numeric intervals. |
| `interval_widgets` | `list[NumericIntervalWidget]` | *(required)* | The list of numeric interval widgets. |
| `value_label` | `QLabel` | *(required)* | The label displaying the range of the variable. |
| `_read_only` | `bool` | `False` |  |

#### `VariableConstraintWidget.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L307-L316`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L307-L316) (10 LOC)

```python
def __init__(self, variables: list[Variable], priors: VariableMap | None=None, parent: QWidget | None=None)
```

**Explanation:** Initializes a `VariableConstraintWidget` card (`QFrame`) holding alphabetically sorted `variables` and optional `priors` (`VariableMap`) used to infer slider bounds, then builds the header and container via `self.init_ui()`.

**Parameters:**
- `variables`: `list[Variable]`
- `priors`: `VariableMap | None` = `None`
- `parent`: `QWidget | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.priors`, `self.variables`
- Key calls: `self.init_ui`, `sorted`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:114 (ModeWidget.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:121 (PosteriorWidget.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:68 (QueryWidget.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:96 (NumericIntervalWidget.__init__)`

#### `VariableConstraintWidget.init_ui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L318-L373`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L318-L373) (56 LOC)

```python
def init_ui(self)
```

**Explanation:** Creates the styled card frame for `VariableConstraintWidget`: a header row containing a `QComboBox` listing all variables (`on_variable_changed`), a muted range summary label, and a close/remove button (`removed.emit`), above an initially empty `constraint_container` layout for variable-type-specific controls.

**Implementation Details:**
- Mutates state: `self.constraint_container`, `self.constraint_layout`, `self.constraint_widget`, `self.main_layout`, `self.remove_button`, `self.value_label`, `self.variable_combo`
- Key calls: `self.constraint_layout.setEnabled`, `self.main_layout.addWidget`, `self.constraint_layout.setContentsMargins`, `QVBoxLayout`, `QWidget`, `self.main_layout.addLayout`, `header_layout.addWidget`, `self.remove_button.clicked.connect`, `self.remove_button.setFixedWidth`, `self.remove_button.setIcon` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:316 (VariableConstraintWidget.__init__)`

#### `VariableConstraintWidget.on_variable_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L375-L410`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L375-L410) (36 LOC)

```python
def on_variable_changed(self)
```

**Explanation:** Slot triggered when the selected variable changes in `variable_combo`. Temporarily disables layout recalculation while disconnecting, hiding, and scheduling `deleteLater()` on all prior constraint widgets and sub-layouts, constructs the new editor via `create_constraint_widget` if a variable is selected, reapplies `_read_only` mode if active, and emits `self.changed`.

**Implementation Details:**
- Mutates state: `self.constraint_widget`
- Key calls: `self.changed.emit`, `self.constraint_layout.count`, `self.constraint_layout.takeAt`, `item.widget`, `widget.blockSignals`, `widget.hide`, `widget.deleteLater`, `item.layout`, `sub_layout.count`, `sub_layout.takeAt` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:346 (VariableConstraintWidget.init_ui)`

#### `VariableConstraintWidget.update_available_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L412-L430`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L412-L430) (19 LOC)

```python
def update_available_variables(self, excluded_variables: set[Variable])
```

**Explanation:** Disables variables in the combo box that are in the excluded_variables set,
except for the currently selected variable.

**Parameters:**
- `excluded_variables`: `set[Variable]` — A set of variables that are selected elsewhere.

**Implementation Details:**
- Key calls: `range`, `self.variable_combo.count`, `self.variable_combo.itemData`, `model.item`, `item.setEnabled`, `self.variable_combo.model`, `self.variable_combo.currentData`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:235 (ModeWidget.update_variable_options)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:268 (PosteriorWidget.update_variable_options)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:183 (QueryWidget.update_variable_options)`

#### `VariableConstraintWidget.create_constraint_widget`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L432-L507`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L432-L507) (76 LOC)

```python
def create_constraint_widget(self, variable: Variable)
```

**Explanation:** Populates `constraint_layout` with the appropriate editor for `variable`: for numeric variables it creates an add-range header, 5 evenly spaced tick mark labels across `_get_variable_bounds(variable)`, and a scrollable container seeded with one full-range `NumericIntervalWidget`; for `Symbolic` variables it creates a multi-select `QListWidget` over `variable.domain.all_elements` with all items initially selected.

**Parameters:**
- `variable`: `Variable`

**Implementation Details:**
- Mutates state: `self.add_range_button`, `self.constraint_widget`, `self.interval_widgets`, `self.intervals_container`, `self.intervals_layout`, `self.scroll_area`
- Key calls: `self.constraint_layout.addWidget`, `QWidget`, `QVBoxLayout`, `self.intervals_layout.setContentsMargins`, `self.intervals_layout.setAlignment`, `QHBoxLayout`, `header_layout.setContentsMargins`, `header_layout.addStretch`, `QPushButton`, `self.add_range_button.setIcon` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:403 (VariableConstraintWidget.on_variable_changed)`

#### `VariableConstraintWidget._get_variable_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L509-L547`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L509-L547) (39 LOC)

```python
def _get_variable_bounds(self, variable: Variable) -> tuple[float, float]
```

**Explanation:** Determines finite `(minimum, maximum)` slider bounds for a numeric `variable`. It reads the variable's `domain` bounds first, overrides them with tighter `self.priors[variable].support` bounds when available, clamps `-inf`/`+inf` to `[-100.0, 100.0]`, and expands degenerate point intervals (`minimum == maximum`) by `+-1.0`.

**Contract (Docstring):** Calculates the minimum and maximum bounds for the variable based on its domain
and priors.

**Parameters:**
- `variable`: `Variable`

**Returns:** `tuple[float, float]`

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:469 (VariableConstraintWidget.create_constraint_widget)`

#### `VariableConstraintWidget.add_numeric_interval`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L549-L584`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L549-L584) (36 LOC)

```python
def add_numeric_interval(self, variable: Variable, values: tuple[float, float] | None=None)
```

**Explanation:** Adds a new `NumericIntervalWidget` row to `self.intervals_layout` and `self.interval_widgets`. When `values` is omitted, it places the new interval slightly after the last existing interval's upper bound (or near the end of the range if <10% remains, or across `[slider_min, slider_max]` if it is the first row), connects `changed`/`removed` signals, and emits `self.changed`.

**Contract (Docstring):** Adds a new numeric interval row.

**Parameters:**
- `variable`: `Variable`
- `values`: `tuple[float, float] | None` = `None`

**Implementation Details:**
- Key calls: `self.changed.emit`, `self.intervals_layout.addWidget`, `self.interval_widgets.append`, `interval_widget.removed.connect`, `self.remove_numeric_interval`, `interval_widget.changed.connect`, `NumericIntervalWidget`, `self.interval_widgets[-1].value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:488 (VariableConstraintWidget.create_constraint_widget)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:451 (VariableConstraintWidget.create_constraint_widget)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:698 (VariableConstraintWidget.set_constraint)`

#### `VariableConstraintWidget.remove_numeric_interval`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L586-L593`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L586-L593) (8 LOC)

```python
def remove_numeric_interval(self, widget: NumericIntervalWidget)
```

**Explanation:** Removes a numeric interval row.

**Parameters:**
- `widget`: `NumericIntervalWidget`

**Implementation Details:**
- Key calls: `len`, `self.interval_widgets.remove`, `widget.deleteLater`, `self.changed.emit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:579 (VariableConstraintWidget.add_numeric_interval)`

#### `VariableConstraintWidget.set_read_only`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L595-L631`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L595-L631) (37 LOC)

```python
def set_read_only(self, read_only: bool)
```

**Explanation:** Switches the constraint card between editable and read-only display mode (used by `ModeWidget.display_mode`). Disables the variable combo box, hides remove/add buttons, strips `ItemIsSelectable` from `QListWidget` items without clearing visible selection highlights for symbolic variables, and locks spin boxes and range sliders for numeric variables.

**Contract (Docstring):** Sets the widget to read-only mode.

In read-only mode, the user cannot change the variable or its constraints, but
can still view them (and scroll if necessary).

**Parameters:**
- `read_only`: `bool`

**Implementation Details:**
- Mutates state: `self._read_only`
- Key calls: `isinstance`, `range`, `self.constraint_widget.count`, `self.constraint_widget.item`, `item.setFlags`, `item.flags`, `hasattr`, `self.add_range_button.setVisible`, `widget.minimum_spin_box.setReadOnly`, `widget.maximum_spin_box.setReadOnly` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:406 (VariableConstraintWidget.on_variable_changed)`

#### `VariableConstraintWidget.get_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L633-L674`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L633-L674) (42 LOC)

```python
def get_constraint(self) -> tuple[Variable, Interval | Set] | None
```

**Explanation:** Reads the user's current UI selection and returns `(variable, Interval | Set)` or `None` if no variable is selected. For numeric variables it builds closed `SimpleInterval` objects from each `NumericIntervalWidget` and combines them into an `Interval` (defaulting to `variable.domain` if empty); for `Symbolic` variables it matches selected item strings back to `variable.domain.all_elements` and constructs a `Set` of `SetElement`s.

**Returns:** `tuple[Variable, Interval | Set] | None`

**Implementation Details:**
- Key calls: `isinstance`, `widget.value`, `min`, `max`, `intervals.append`, `SimpleInterval.from_data`, `Interval.from_simple_sets`, `list_widget.selectedItems`, `item.text`, `str` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:240 (ModeWidget.build_evidence_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:293 (PosteriorWidget.build_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:203 (QueryWidget.build_event)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_modepage.py:50 (test_constraint_widget_returns_the_constraint_it_was_set_to)`, `test/krrood_probabilistic_models_test/test_gui/test_modepage.py:57 (test_constraint_widget_returns_the_constraint_it_was_set_to)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:34 (test_selecting_a_continuous_variable_constrains_it_with_the_slider)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:45 (test_selecting_a_symbolic_variable_constrains_it_to_a_set)`

#### `VariableConstraintWidget.set_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:L676-L710`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py#L676-L710) (35 LOC)

```python
def set_constraint(self, variable: Variable, constraint: Interval | Set)
```

**Explanation:** Programmatically selects `variable` in `variable_combo` and populates the child editor with `constraint`. For numeric variables it clears existing interval rows and recreates one `NumericIntervalWidget` per sorted `SimpleInterval`; for `Symbolic` variables it toggles `QListWidget` item selections matching the stringified elements of `constraint.simple_sets`.

**Contract (Docstring):** Sets the variable and its constraint programmatically.

**Parameters:**
- `variable`: `Variable`
- `constraint`: `Interval | Set`

**Implementation Details:**
- Key calls: `isinstance`, `widget.deleteLater`, `self.interval_widgets.clear`, `sorted`, `self.add_numeric_interval`, `str`, `range`, `list_widget.count`, `list_widget.item`, `item.setSelected` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:318 (ModeWidget.display_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_modepage.py:49 (test_constraint_widget_returns_the_constraint_it_was_set_to)`, `test/krrood_probabilistic_models_test/test_gui/test_modepage.py:56 (test_constraint_widget_returns_the_constraint_it_was_set_to)`
