[Master Index](../../../../README.md) / [Package Guide (`cramph`)](../../../README.md)

# Module `cramph.plotters.statechart_inspector`

- **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py) (428 lines)
- **Package / Subpackage:** `cramph`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 1 top-level functions, 25 total functions/methods (23 active, 0 test-only, 2 unreferenced)

## Overview

Standalone PyQt5 + ROS 2 live inspector GUI (`DotGraphViewer`, `SvgGrahpicsView`, `main`) and the sole ROS-dependent module in `cramph`. Discovers and subscribes to `json_msgs/action/JsonAction_FeedbackMessage` topics via `semantic_digital_twin.adapters.ros.background_node`, reconstructs remote server statecharts incrementally through `ReportedStatechart`, renders each update with `StatechartGraphviz`, and provides interactive zoom/pan SVG viewing and keyboard/button timeline navigation across goals and updates.

> **Module docstring:** A window following the statecharts a ROS action server reports in its feedback.

> **Note:** Needs ROS, `json_msgs` and PyQt5, which only this tool uses.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`SvgGrahpicsView`](#class-svggrahpicsview) (3 methods), [`DotGraphViewer`](#class-dotgraphviewer) (21 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L414-L424`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L414-L424) (11 LOC)

```python
def main() -> None
```

**Explanation:** Standalone CLI entry point (`if __name__ == "__main__"`) that creates a `QApplication`, installs a `SIGINT` handler calling `app.quit()`, instantiates and shows `DotGraphViewer`, and runs the Qt event loop via `sys.exit(app.exec_())`.

**Contract (Docstring):** Opens the inspector window and runs it until it is closed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sys.exit`, `app.exec_`, `viewer.show`, `DotGraphViewer`, `signal.signal`, `app.quit`, `QApplication`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:428 (<module>)`

## Classes

### Class `SvgGrahpicsView`

**Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L42-L80`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L42-L80) | **Bases:** `QGraphicsView` | **Class references:** 1 prod, 0 test

#### `SvgGrahpicsView.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L43-L56`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L43-L56) (14 LOC)

```python
def __init__(self, *args)
```

**Explanation:** Initializes the custom PyQt5 `QGraphicsView` with a `QMutex` for thread-safe SVG reloads, creates a `QGraphicsScene` hosting a single `QGraphicsSvgItem`, enables `ScrollHandDrag` panning and `Antialiasing`, and anchors zoom transformations under the mouse cursor (`AnchorUnderMouse`).

**Parameters:**
- `*args`

**Implementation Details:**
- Mutates state: `self.mutex`, `self.scene`, `self.svg_item`
- Key calls: `self.setTransformationAnchor`, `self.setRenderHint`, `self.setDragMode`, `self.scene.addItem`, `QGraphicsSvgItem`, `self.setScene`, `QGraphicsScene`, `QMutex`, `QGraphicsView.__init__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/statechart_inspector.py:91 (DotGraphViewer.__init__)`

#### `SvgGrahpicsView.wheelEvent`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L58-L73`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L58-L73) (16 LOC)

```python
def wheelEvent(self, event)
```

**Explanation:** Qt wheel-event override enabling ergonomic graph navigation: zooms smoothly (`1.0 + angleDelta().y() / 1200`) when `Ctrl` is held, scrolls horizontally when `Shift` is held, and delegates unmodified vertical scrolling to `super().wheelEvent(event)`.

**Parameters:**
- `event`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `event.modifiers`, `event.angleDelta().y`, `event.angleDelta`, `self.transform`, `transform.scale`, `self.setTransform`, `self.horizontalScrollBar().setValue`, `self.horizontalScrollBar`, `self.horizontalScrollBar().value`, `super().wheelEvent` (+1 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SvgGrahpicsView.load`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L75-L80`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L75-L80) (6 LOC)

```python
def load(self, *, svg_path)
```

**Explanation:** Acquires `self.mutex` via `QMutexLocker`, constructs a `QSvgRenderer` from `svg_path`, binds it to `self.svg_item`, updates the `QGraphicsScene` bounding rect, and calls `fitInView(..., Qt.KeepAspectRatio)`. Invoked by `DotGraphViewer.display_graph` on every displayed snapshot.

**Parameters:**
- `svg_path`

**Implementation Details:**
- Key calls: `QMutexLocker`, `QSvgRenderer`, `self.svg_item.setSharedRenderer`, `self.scene.setSceneRect`, `self.svg_item.boundingRect`, `self.fitInView`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `DotGraphViewer`

**Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L83-L408`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L83-L408) | **Bases:** `QWidget` | **Class references:** 1 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `new_message_signal` | `pyqtSignal` | `pyqtSignal(object)` |  |
| `last_goal_id` | `int \| None` | *(required)* |  |
| `graphs_by_goal` | `dict[int, list[Any]]` | *(required)* |  |
| `reported_statechart` | `ReportedStatechart` | *(required)* |  |

#### `DotGraphViewer.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L90-L107`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L90-L107) (18 LOC)

```python
def __init__(self)
```

**Explanation:** Constructs the top-level inspector `QWidget`, initializes a `ReportedStatechart` accumulator, connects the cross-thread `new_message_signal` to `handle_new_message`, initializes the ROS 2 background node (`"statechart_inspector"`), builds the Qt UI and topic timer via `setup_qt()`, and initializes per-goal graph history tracking (`graphs_by_goal`, `goals`, and cursor indices).

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.current_goal_index`, `self.current_message_index`, `self.goals`, `self.graphs_by_goal`, `self.last_goal_id`, `self.reported_statechart`
- Key calls: `self.setup_qt`, `background_node.init_node`, `self.new_message_signal.connect`, `ReportedStatechart`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/statechart_inspector.py:44 (SvgGrahpicsView.__init__)`

#### `DotGraphViewer.setup_qt`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L109-L113`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L109-L113) (5 LOC)

```python
def setup_qt(self)
```

**Explanation:** Orchestrates Qt window setup in order: instantiates widgets (`setup_gui_components`), registers keyboard navigation shortcuts (`add_keyboard_shortcuts`), arranges layouts and window geometry (`setup_layout`), and starts periodic ROS topic discovery (`setup_topic_refresh_timer`).

**Implementation Details:**
- Key calls: `self.setup_topic_refresh_timer`, `self.setup_layout`, `self.add_keyboard_shortcuts`, `self.setup_gui_components`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:101 (DotGraphViewer.__init__)`

#### `DotGraphViewer.setup_topic_refresh_timer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L115-L119`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L115-L119) (5 LOC)

```python
def setup_topic_refresh_timer(self)
```

**Explanation:** Creates a 1000 ms `QTimer` connected to `self.refresh_topics`, starts it, and immediately triggers an initial `refresh_topics()` scan so available ROS feedback topics populate on launch.

**Implementation Details:**
- Mutates state: `self.topic_refresh_timer`
- Key calls: `self.refresh_topics`, `self.topic_refresh_timer.start`, `self.topic_refresh_timer.timeout.connect`, `QTimer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:113 (DotGraphViewer.setup_qt)`

#### `DotGraphViewer.setup_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L121-L144`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L121-L144) (24 LOC)

```python
def setup_layout(self)
```

**Explanation:** Assembles the window's `QVBoxLayout` with a top `QHBoxLayout` for `topic_selector`, the central expanding `svg_widget`, and a bottom navigation `QHBoxLayout` containing First, Prev Goal, `<`, `position_label`, `>`, Next Goal, and Last buttons; sets the window title to `"Statechart Inspector"` and resizes to `800x600`.

**Implementation Details:**
- Key calls: `self.resize`, `self.setWindowTitle`, `self.setLayout`, `layout.addLayout`, `layout.addWidget`, `QVBoxLayout`, `nav_layout.addWidget`, `QHBoxLayout`, `top_layout.addWidget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:112 (DotGraphViewer.setup_qt)`

#### `DotGraphViewer.setup_gui_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L146-L155`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L146-L155) (10 LOC)

```python
def setup_gui_components(self)
```

**Explanation:** Instantiates `self.svg_widget` (`SvgGrahpicsView`, minimum `600x400`, expanding policy), `self.topic_selector` (`QComboBox` wired to `on_topic_selector_clicked`), `self.position_label` (`QLabel`), and delegates button creation to `setup_navigation_buttons()`.

**Implementation Details:**
- Mutates state: `self.position_label`, `self.svg_widget`, `self.topic_selector`
- Key calls: `self.setup_navigation_buttons`, `QLabel`, `self.topic_selector.activated.connect`, `QComboBox`, `self.svg_widget.setMinimumSize`, `self.svg_widget.setSizePolicy`, `SvgGrahpicsView`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:110 (DotGraphViewer.setup_qt)`

#### `DotGraphViewer.setup_navigation_buttons`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L157-L180`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L157-L180) (24 LOC)

```python
def setup_navigation_buttons(self)
```

**Explanation:** Creates the six timeline navigation `QPushButton` controls (`First`, `Prev Goal`, `<`, `>`, `Next Goal`, `Last`), binds each `clicked` signal to its corresponding viewer slot, and sets tooltips documenting the matching keyboard shortcuts.

**Implementation Details:**
- Mutates state: `self.first_button`, `self.latest_button`, `self.next_button`, `self.next_goal_button`, `self.prev_button`, `self.prev_goal_button`
- Key calls: `self.latest_button.setToolTip`, `self.latest_button.clicked.connect`, `QPushButton`, `self.next_goal_button.setToolTip`, `self.next_goal_button.clicked.connect`, `self.next_button.setToolTip`, `self.next_button.clicked.connect`, `self.prev_button.setToolTip`, `self.prev_button.clicked.connect`, `self.prev_goal_button.setToolTip` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:155 (DotGraphViewer.setup_gui_components)`

#### `DotGraphViewer.add_keyboard_shortcuts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L182-L218`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L182-L218) (37 LOC)

```python
def add_keyboard_shortcuts(self)
```

**Explanation:** Registers twelve `QShortcut` bindings on the window: `Left`/`PageDown` and `Right`/`PageUp` step between updates, `Ctrl+Left`/`Ctrl+PageDown` and `Ctrl+Right`/`Ctrl+PageUp` jump across goals, and `Home`/`Shift+Left` and `End`/`Shift+Right` jump to the first or latest snapshot.

**Implementation Details:**
- Mutates state: `self.control_left_shortcut`, `self.control_page_down_shortcut`, `self.control_page_up_shortcut`, `self.control_right_shortcut`, `self.end_shortcut`, `self.left_shortcut`, `self.page_down_shortcut`, `self.page_up_shortcut`, `self.pos1_shortcut`, `self.right_shortcut` ...
- Key calls: `self.end_shortcut.activated.connect`, `QShortcut`, `QKeySequence`, `self.pos1_shortcut.activated.connect`, `self.shift_right_shortcut.activated.connect`, `self.shift_left_shortcut.activated.connect`, `self.control_page_up_shortcut.activated.connect`, `self.control_page_down_shortcut.activated.connect`, `self.control_right_shortcut.activated.connect`, `self.control_left_shortcut.activated.connect` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:111 (DotGraphViewer.setup_qt)`

#### `DotGraphViewer.refresh_topics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L220-L232`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L220-L232) (13 LOC)

```python
def refresh_topics(self) -> None
```

**Explanation:** While no topic is currently selected (`currentText() == ""`), queries `background_node.get_node().get_topic_names_and_types()` for topics carrying `json_msgs/action/JsonAction_FeedbackMessage`, repopulates `topic_selector`, and automatically subscribes to the first discovered topic via `on_topic_selected(index=0)`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.topic_selector.currentText`, `background_node.get_node().get_topic_names_and_types`, `background_node.get_node`, `self.topic_selector.clear`, `self.topic_selector.addItems`, `len`, `self.on_topic_selected`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:117 (DotGraphViewer.setup_topic_refresh_timer)`, `cramph/src/cramph/plotters/statechart_inspector.py:119 (DotGraphViewer.setup_topic_refresh_timer)`

#### `DotGraphViewer.on_topic_selector_clicked`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L234-L238`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L234-L238) (5 LOC)

```python
def on_topic_selector_clicked(self) -> None
```

**Explanation:** Slot triggered when the user picks a topic from `topic_selector`: if `currentIndex() != -1`, stops `topic_refresh_timer` and calls `on_topic_selected` to subscribe to the chosen ROS feedback stream.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.topic_selector.currentIndex`, `self.topic_refresh_timer.stop`, `self.on_topic_selected`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:152 (DotGraphViewer.setup_gui_components)`

#### `DotGraphViewer.on_topic_selected`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L240-L248`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L240-L248) (9 LOC)

```python
def on_topic_selected(self, *, index: int) -> None
```

**Explanation:** Reads the selected topic name from `topic_selector` and registers a ROS 2 subscription (`JsonAction_FeedbackMessage`, `qos_profile=10`) on `background_node.get_node()` forwarding incoming feedback messages to `on_new_message_received`.

**Parameters:**
- `index`: `int`

**Returns:** `None`

**Implementation Details:**
- Key calls: `background_node.get_node().create_subscription`, `background_node.get_node`, `self.topic_selector.currentText`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:232 (DotGraphViewer.refresh_topics)`, `cramph/src/cramph/plotters/statechart_inspector.py:238 (DotGraphViewer.on_topic_selector_clicked)`

#### `DotGraphViewer.on_new_message_received`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L251-L252`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L251-L252) (2 LOC)

```python
@called_positionally
def on_new_message_received(self, msg: JsonAction.Feedback) -> None
```

**Explanation:** ROS 2 subscription callback executed on the ROS spin thread; marshals each received `JsonAction.Feedback` safely onto the Qt main thread by emitting `self.new_message_signal.emit(msg)`.

**Parameters:**
- `msg`: `JsonAction.Feedback`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.new_message_signal.emit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:246 (DotGraphViewer.on_topic_selected)`

#### `DotGraphViewer.handle_new_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L255-L300`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L255-L300) (46 LOC)

```python
@called_positionally
def handle_new_message(self, msg: JsonAction_FeedbackMessage) -> None
```

**Explanation:** Qt main-thread slot that parses `msg.feedback.feedback` JSON, extracts `GOAL_ID`, applies incremental state/structure updates via `self.reported_statechart.take_over(payload=json_data)`, groups snapshots by goal ID into `graphs_by_goal`, renders a new `pydot` graph via `plot_motion_statechart()`, updates `position_label`, and auto-advances the live display if the user was viewing the latest update (`at_last_msg`).

**Contract (Docstring):** Take over the statechart `msg` reports and draw it, showing the drawing if the
newest one was shown before. Runs in the Qt main thread.

**Parameters:**
- `msg`: `JsonAction_FeedbackMessage` — A feedback message of the followed action server.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_goal_index`, `self.current_message_index`, `self.last_goal_id`
- Key calls: `self.display_graph`, `self.update_position_label`, `len`, `self.plot_motion_statechart`, `self.goals.append`, `self.reported_statechart.take_over`, `json.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:96 (DotGraphViewer.__init__)`

#### `DotGraphViewer.plot_motion_statechart`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L302-L311`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L302-L311) (10 LOC)

```python
def plot_motion_statechart(self, *, goal_id: int) -> None
```

**Explanation:** Draw the reported statechart as the newest drawing of `goal_id`.

**Parameters:**
- `goal_id`: `int` — The goal, numbered in the order the goals arrived.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.graphs_by_goal[goal_id].append`, `StatechartGraphviz(statechart=self.reported_statechart.statechart).to_dot_graph`, `StatechartGraphviz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:286 (DotGraphViewer.handle_new_message)`

#### `DotGraphViewer.display_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L313-L326`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L313-L326) (14 LOC)

```python
def display_graph(self, *, goal_index: int, message_index: int, update_position_label: bool=True) -> None
```

**Explanation:** Retrieves `graphs_by_goal[goal_id][message_index]`, optionally refreshes `position_label`, writes the Graphviz graph to local `graph.svg` and `graph.pdf` files, and reloads `self.svg_widget` from `graph.svg`.

**Parameters:**
- `goal_index`: `int`
- `message_index`: `int`
- `update_position_label`: `bool` = `True`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.svg_widget.load`, `graph.write_pdf`, `graph.write_svg`, `self.update_position_label`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:296 (DotGraphViewer.handle_new_message)`, `cramph/src/cramph/plotters/statechart_inspector.py:344 (DotGraphViewer.show_first_image)`, `cramph/src/cramph/plotters/statechart_inspector.py:360 (DotGraphViewer.show_previous_image)`, `cramph/src/cramph/plotters/statechart_inspector.py:376 (DotGraphViewer.show_next_image)`, `cramph/src/cramph/plotters/statechart_inspector.py:385 (DotGraphViewer.show_prev_goal)`, `cramph/src/cramph/plotters/statechart_inspector.py:394 (DotGraphViewer.show_next_goal)` (+1 more)

#### `DotGraphViewer.update_position_label`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L328-L338`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L328-L338) (11 LOC)

```python
def update_position_label(self) -> None
```

**Explanation:** Updates `self.position_label` with `"goal X/N, update Y/M"` (1-indexed) for the currently displayed snapshot, or `"goal 0/0, update 0/0"` before any feedback messages arrive.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.position_label.setText`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:293 (DotGraphViewer.handle_new_message)`, `cramph/src/cramph/plotters/statechart_inspector.py:321 (DotGraphViewer.display_graph)`

#### `DotGraphViewer.show_first_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L340-L347`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L340-L347) (8 LOC)

```python
def show_first_image(self) -> None
```

**Explanation:** Jumps the viewer cursor to the very first update of the first goal (`current_goal_index = 0`, `current_message_index = 0`) when at least one goal exists and renders it via `display_graph()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_goal_index`, `self.current_message_index`
- Key calls: `self.display_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:159 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:210 (DotGraphViewer.add_keyboard_shortcuts)`, `cramph/src/cramph/plotters/statechart_inspector.py:216 (DotGraphViewer.add_keyboard_shortcuts)`

#### `DotGraphViewer.show_previous_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L349-L363`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L349-L363) (15 LOC)

```python
def show_previous_image(self) -> None
```

**Explanation:** Steps backward by one update within the current goal, or wraps to the last update of the preceding goal when at index 0 of a later goal, then refreshes the view with `display_graph()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_goal_index`, `self.current_message_index`
- Key calls: `len`, `self.display_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:167 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:184 (DotGraphViewer.add_keyboard_shortcuts)`, `cramph/src/cramph/plotters/statechart_inspector.py:188 (DotGraphViewer.add_keyboard_shortcuts)`

#### `DotGraphViewer.show_next_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L365-L379`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L365-L379) (15 LOC)

```python
def show_next_image(self) -> None
```

**Explanation:** Steps forward by one update within the current goal, or advances to update 0 of the next goal when at the end of the current goal, then refreshes the view with `display_graph()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_goal_index`, `self.current_message_index`
- Key calls: `len`, `self.display_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:171 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:186 (DotGraphViewer.add_keyboard_shortcuts)`, `cramph/src/cramph/plotters/statechart_inspector.py:190 (DotGraphViewer.add_keyboard_shortcuts)`

#### `DotGraphViewer.show_prev_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L381-L388`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L381-L388) (8 LOC)

```python
def show_prev_goal(self) -> None
```

**Explanation:** Moves back to the first update (`current_message_index = 0`) of the previous goal when `current_goal_index > 0` and redraws via `display_graph()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_goal_index`, `self.current_message_index`
- Key calls: `self.display_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:163 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:195 (DotGraphViewer.add_keyboard_shortcuts)`, `cramph/src/cramph/plotters/statechart_inspector.py:203 (DotGraphViewer.add_keyboard_shortcuts)`

#### `DotGraphViewer.show_next_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L390-L397`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L390-L397) (8 LOC)

```python
def show_next_goal(self) -> None
```

**Explanation:** Advances to the first update (`current_message_index = 0`) of the next goal when `current_goal_index < len(self.goals) - 1` and redraws via `display_graph()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_goal_index`, `self.current_message_index`
- Key calls: `len`, `self.display_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:175 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:199 (DotGraphViewer.add_keyboard_shortcuts)`, `cramph/src/cramph/plotters/statechart_inspector.py:207 (DotGraphViewer.add_keyboard_shortcuts)`

#### `DotGraphViewer.show_latest_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/statechart_inspector.py:L399-L408`](../../../../../../cramph/src/cramph/plotters/statechart_inspector.py#L399-L408) (10 LOC)

```python
def show_latest_image(self) -> None
```

**Explanation:** Jumps directly to the newest update of the newest goal (`len(goals) - 1`, last message index), re-engaging live auto-follow behavior on subsequent incoming ROS feedback messages, and redraws via `display_graph()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_goal_index`, `self.current_message_index`
- Key calls: `len`, `self.display_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:179 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:214 (DotGraphViewer.add_keyboard_shortcuts)`, `cramph/src/cramph/plotters/statechart_inspector.py:218 (DotGraphViewer.add_keyboard_shortcuts)`
