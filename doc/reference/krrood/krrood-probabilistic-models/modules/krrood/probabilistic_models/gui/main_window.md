[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.main_window`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py) (198 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `MainWindow` (`QMainWindow`), hosting the top navigation toolbar (model file loader plus exclusive Home/Query/Posterior/Mode page switcher) and a `QStackedWidget` managing `HomeWidget`, `QueryWidget`, `PosteriorWidget`, and `ModeWidget` connected to a shared `ModelController`.

> **Module docstring:** The main window of the model GUI, holding a page per kind of query.

## Contents

- **Classes:** [`MainWindow`](#class-mainwindow) (5 methods)

## Classes

### Class `MainWindow`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:L27-L198`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py#L27-L198) | **Bases:** `QMainWindow` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Main Window of the Probabilistic Model GUI.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel \| None` | `None` | The initial probabilistic model (optional). |
| `parent` | `InitVar[QWidget \| None]` | `None` | The parent widget. |
| `controller` | `ModelController` | `field(init=False)` | The model controller. |
| `home_widget` | `HomeWidget` | `field(init=False)` | The home page widget. |
| `query_widget` | `QueryWidget` | `field(init=False)` | The query page widget. |
| `posterior_widget` | `PosteriorWidget` | `field(init=False)` | The posterior page widget. |
| `mode_widget` | `ModeWidget` | `field(init=False)` | The mode page widget. |
| `central_stack` | `QStackedWidget` | `field(init=False)` | The stacked widget for the pages. |
| `navigation_group` | `QActionGroup` | `field(init=False)` | The action group for toolbar navigation. |

#### `MainWindow.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:L77-L85`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py#L77-L85) (9 LOC)

```python
def __post_init__(self, parent: QWidget | None)
```

**Explanation:** Dataclass post-initialization hook for `MainWindow` that configures the `QMainWindow` title (`Probabilistic Model GUI`) and default size (`1000x700`), creates a `ModelController(model=self.model)`, initializes the UI via `self.init_ui()`, and immediately calls `self.refresh_widgets()` if a model was supplied.

**Parameters:**
- `parent`: `QWidget | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.controller`
- Key calls: `self.refresh_widgets`, `self.init_ui`, `ModelController`, `self.resize`, `self.setWindowTitle`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MainWindow.init_ui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:L87-L149`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py#L87-L149) (63 LOC)

```python
def init_ui(self)
```

**Explanation:** Builds the main window chrome: a top `QToolBar` with a `Load Model` action (`self.load_model`) and an exclusive checkable `QActionGroup` toggling between `Home`, `Query`, `Posterior`, and `Mode` pages, paired with a central `QStackedWidget` containing `HomeWidget`, `QueryWidget`, `PosteriorWidget`, and `ModeWidget` wired to `self.on_page_changed`.

**Contract (Docstring):** Initializes the user interface.

**Implementation Details:**
- Mutates state: `self.central_stack`, `self.home_widget`, `self.mode_widget`, `self.navigation_group`, `self.posterior_widget`, `self.query_widget`
- Key calls: `self.central_stack.addWidget`, `ModeWidget`, `PosteriorWidget`, `QueryWidget`, `HomeWidget`, `self.setCentralWidget`, `self.central_stack.currentChanged.connect`, `QStackedWidget`, `toolbar.addAction`, `mode_action.triggered.connect` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:83 (MainWindow.__post_init__)`

#### `MainWindow.on_page_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:L151-L164`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py#L151-L164) (14 LOC)

```python
def on_page_changed(self, index: int)
```

**Explanation:** Updates the toolbar when the page changes.

**Parameters:**
- `index`: `int`

**Implementation Details:**
- Key calls: `self.navigation_group.actions`, `action.text`, `action.setChecked`, `self.central_stack.widget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:138 (MainWindow.init_ui)`

#### `MainWindow.load_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:L166-L177`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py#L166-L177) (12 LOC)

```python
def load_model(self)
```

**Explanation:** Opens a file dialog to load a model.

**Implementation Details:**
- Key calls: `file_dialog.exec`, `file_dialog.selectedFiles`, `self.controller.load_model_from_json_file`, `self.refresh_widgets`, `file_dialog.setNameFilter`, `file_dialog.setFileMode`, `QFileDialog`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:96 (MainWindow.init_ui)`

#### `MainWindow.refresh_widgets`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:L179-L198`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py#L179-L198) (20 LOC)

```python
def refresh_widgets(self)
```

**Explanation:** Refreshes all widgets when a new model is loaded.

**Implementation Details:**
- Mutates state: `self.mode_widget`, `self.posterior_widget`, `self.query_widget`
- Key calls: `self.central_stack.addWidget`, `ModeWidget`, `self.mode_widget.deleteLater`, `self.central_stack.removeWidget`, `PosteriorWidget`, `self.posterior_widget.deleteLater`, `QueryWidget`, `self.query_widget.deleteLater`, `self.home_widget.refresh_variable_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:85 (MainWindow.__post_init__)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/main_window.py:177 (MainWindow.load_model)`
