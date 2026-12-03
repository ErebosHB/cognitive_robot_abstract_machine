[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.home_widget`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py) (142 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `HomeWidget`, the landing page of the desktop GUI displaying the package logo and a scrollable summary of every model variable alongside its numeric interval or discrete domain support derived from `controller.priors`.

> **Module docstring:** The home page of the model GUI: the logo of the package and the variables of the model.

## Contents

- **Classes:** [`HomeWidget`](#class-homewidget) (4 methods)

## Classes

### Class `HomeWidget`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:L19-L142`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py#L19-L142) | **Bases:** `QWidget` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

The Home page widget of the GUI.

Displays the model logo and a list of variables with their support.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `controller` | `ModelController` | *(required)* | The model controller. |
| `parent` | `InitVar[QWidget \| None]` | `None` | The parent widget. |
| `variable_list_container` | `QWidget` | `field(init=False)` | Container for the list of variables. |
| `variable_list_layout` | `QVBoxLayout` | `field(init=False)` | Layout for the list of variables. |

#### `HomeWidget.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:L46-L48`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py#L46-L48) (3 LOC)

```python
def __post_init__(self, parent: QWidget | None)
```

**Explanation:** Dataclass post-initialization hook for `HomeWidget` that initializes the `QWidget` superclass with `parent` and invokes `self.init_ui()` to construct the logo and variable-support listing.

**Parameters:**
- `parent`: `QWidget | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.init_ui`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HomeWidget.get_logo_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:L50-L55`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py#L50-L55) (6 LOC)

```python
def get_logo_path(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The absolute path of `doc/Logo.svg` in the distribution's directory.

**Implementation Details:**
- Key calls: `str`, `Path(__file__).resolve`, `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:66 (HomeWidget.init_ui)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_homepage.py:41 (test_home_widget_logo_exists)`

#### `HomeWidget.init_ui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:L57-L94`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py#L57-L94) (38 LOC)

```python
def init_ui(self)
```

**Explanation:** Constructs the `HomeWidget` vertical layout containing the centered package logo (loaded from `self.get_logo_path()`, scaled smoothly to height 350 px, or `[Logo]` fallback text if missing) above a frameless `QScrollArea` holding `self.variable_list_container`, then calls `self.refresh_variable_list()`.

**Contract (Docstring):** Initializes the user interface.

**Implementation Details:**
- Mutates state: `self.variable_list_container`, `self.variable_list_layout`
- Key calls: `self.refresh_variable_list`, `layout.addWidget`, `scroll_area.setFrameShape`, `scroll_area.setWidget`, `scroll_area.setWidgetResizable`, `QScrollArea`, `self.variable_list_layout.setAlignment`, `QVBoxLayout`, `QWidget`, `logo_label.setAlignment` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:48 (HomeWidget.__post_init__)`

#### `HomeWidget.refresh_variable_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:L96-L142`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py#L96-L142) (47 LOC)

```python
def refresh_variable_list(self)
```

**Explanation:** Clears all existing rows from `self.variable_list_layout` and repopulates one horizontal row per `(variable, distribution)` in `self.controller.priors`, formatting numeric domains as `[min, max]` rounded to 3 decimals and discrete domains as `list(support.all_elements)`.

**Contract (Docstring):** Refreshes the list of variables and their supports.

**Implementation Details:**
- Key calls: `self.controller.priors.items`, `QHBoxLayout`, `row_layout.setAlignment`, `QLabel`, `name_label.setStyleSheet`, `in_label.setStyleSheet`, `round`, `str`, `list`, `support_label.setStyleSheet` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/home_widget.py:94 (HomeWidget.init_ui)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:183 (MainWindow.refresh_widgets)`
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_homepage.py:36 (test_home_widget_lists_the_variables_of_a_model_set_later)`
