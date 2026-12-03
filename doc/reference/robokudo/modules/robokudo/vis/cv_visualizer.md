[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.vis.cv_visualizer`

- **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py) (270 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (7 active, 0 test-only, 1 unreferenced)

## Overview

Implements `CVVisualizer`, the interactive OpenCV 2D window visualizer for RoboKudo pipelines. Renders the active annotator's output image with a name overlay, routes mouse clicks to `active_annotator.mouse_callback`, resolves focused X11 windows via `xprop` in `static_post_tick`, and handles keyboard navigation (`Left`/`Right`/`p`/`n`/`j`/`k`, `Space` pipeline trigger, `ESC` quit).

> **Module docstring:** OpenCV-based visualization for RoboKudo pipelines.

This module provides OpenCV-based visualization capabilities for RoboKudo pipelines.
It handles:

* 2D image visualization with annotator overlays
* Mouse interaction handling
* Keyboard controls for navigation and control
* Window management
* Pipeline state visualization

## Contents

- **Classes:** [`CVVisualizer`](#class-cvvisualizer) (8 methods)

## Classes

### Class `CVVisualizer`

**Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L29-L270`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L29-L270) | **Bases:** `Visualizer`, `Visualizer.Observer` | **Class references:** 4 prod, 11 test

OpenCV-based visualizer for 2D image data.

This class provides visualization of 2D image data from pipeline annotators using
OpenCV windows. It supports:

* Image display with annotator overlays
* Mouse interaction handling
* Keyboard navigation between annotators
* Window management
* Shared visualization state

> **Note:**
    This Visualizer works with a shared state and needs notifications

#### `CVVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L46-L51`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L46-L51) (6 LOC)

```python
def __init__(self, *args: Any, **kwargs: Any) -> None
```

**Explanation:** Initialize the OpenCV visualizer.

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.shared_visualizer_state.register_observer`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:39 (VisualizationManager.__init__)`

#### `CVVisualizer.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L53-L113`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L53-L113) (61 LOC)

```python
def tick(self) -> None
```

**Explanation:** Updates the OpenCV 2D visualization window for the pipeline's currently selected `active_annotator`. Calls `update_output_flag_for_new_data()`; when `self.update_output` is set, retrieves the active annotator's output image from `annotator_outputs.outputs` (falling back to a black 640x480 canvas if missing), overlays the annotator name in green text at `(15, 15)`, ensures the named window and `mouse_callback_cv` are registered, and renders via `cv2.imshow`.

**Contract (Docstring):** Update the visualization display.

This method:

* Gets current annotator outputs
* Updates display if needed
* Renders annotator name overlay
* Manages OpenCV window

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.update_output`
- Key calls: `np.zeros`, `cv2.putText`, `self.window_title`, `cv2.namedWindow`, `cv2.setMouseCallback`, `cv2.imshow`, `self.update_output_flag_for_new_data`, `self.get_visualized_annotator_outputs_for_pipeline`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:165 (VisualizationManager.update)`

#### `CVVisualizer.mouse_callback_cv`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L116-L137`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L116-L137) (22 LOC)

```python
@called_positionally
def mouse_callback_cv(self, event: int, x: int, y: int, flags: int, param: Any) -> None
```

**Explanation:** Mouse callback for the 2D Visualizer.

Prints double click events and forwards every event to the active annotator.

**Parameters:**
- `event`: `int` — OpenCV mouse event type
- `x`: `int` — X coordinate of mouse event
- `y`: `int` — Y coordinate of mouse event
- `flags`: `int` — OpenCV event flags
- `param`: `Any` — Additional parameters (unused)

**Returns:** `None`

**Implementation Details:**
- Key calls: `active_annotator_instance.mouse_callback`, `print`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:112 (CVVisualizer.tick)`

#### `CVVisualizer.window_title`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L139-L143`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L139-L143) (5 LOC)

```python
def window_title(self) -> str
```

**Explanation:** Get the window title for this visualizer.

**Returns:** `str` — Returns `self.identifier()`.

**Implementation Details:**
- Key calls: `self.identifier`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:109 (CVVisualizer.tick)`

#### `CVVisualizer.notify`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L145-L156`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L145-L156) (12 LOC)

```python
def notify(self, *, observable: Visualizer.Observable, **kwargs: Any) -> None
```

**Explanation:** Handle notification of state changes.

**Parameters:**
- `observable`: `Visualizer.Observable` — The object that sent the notification
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.update_output`
- Raises: `Exception` (If not implemented by subclass)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.Observer.notify`

#### `CVVisualizer.static_post_tick`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L159-L183`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L159-L183) (25 LOC)

```python
@staticmethod
def static_post_tick() -> None
```

**Explanation:** Class-level post-tick input dispatcher executed once after all `CVVisualizer` instances tick. Polls `cv2.waitKey(1)` for keyboard input, resolves which pipeline's OpenCV window currently holds X11 focus via `get_gui_handler_for_detected_key()`, forwards the key to `handle_keycallback(key=key)`, and marks `indicate_termination_var = True` if the handler requests shutdown (e.g., ESC).

**Contract (Docstring):** Handle keyboard input after visualization update.

This method:

* Checks for keyboard input
* Routes input to appropriate visualizer
* Handles termination requests

**Returns:** `None`

**Implementation Details:**
- Key calls: `cv_visualizer_for_key.handle_keycallback`, `print`, `CVVisualizer.get_gui_handler_for_detected_key`, `cv2.waitKey`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `robokudo.vis.visualizer.Visualizer.static_post_tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:173 (VisualizationManager.update)`
- Test references: `test/robokudo_test/test_gui.py:93 (TestVisualizerObject.test_visualizer_instantiation_call_static_post_tick)`

#### `CVVisualizer.get_gui_handler_for_detected_key`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L186-L215`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L186-L215) (30 LOC)

```python
@staticmethod
def get_gui_handler_for_detected_key() -> CVVisualizer | None
```

**Explanation:** Identifies which active `CVVisualizer` instance corresponds to the currently focused X11 desktop window. Shells out to `xprop` to read `_NET_ACTIVE_WINDOW` and its `WM_NAME` (exiting the process on command failure), strips the `"RoboKudo/"` title prefix to recover the pipeline name, and matches it against all `CVVisualizer` entries in `Visualizer.instances`.

**Contract (Docstring):** Get the visualizer instance for the focused window.

**Returns:** `CVVisualizer | None` — The visualizer instance for the focused window, or None if not found

**Implementation Details:**
- Key calls: `isinstance`, `imshow_title.strip().replace`, `imshow_title.strip`, `get_imshow_title.stdout.strip().decode`, `get_imshow_title.stdout.strip`, `print`, `get_imshow_title.stderr.decode`, `sys.exit`, `subprocess.run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:176 (CVVisualizer.static_post_tick)`

#### `CVVisualizer.handle_keycallback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/cv_visualizer.py:L217-L270`](../../../../../../robokudo/src/robokudo/vis/cv_visualizer.py#L217-L270) (54 LOC)

```python
def handle_keycallback(self, *, key: int) -> bool
```

**Explanation:** Processes keyboard shortcuts inside a focused `CVVisualizer` window. Returns `False` on ESC (`27`) to request shutdown; cycles `shared_visualizer_state.active_annotator` backward on Left Arrow/`p`/`j` (`81`, `112`, `106`) and forward on Right Arrow/`n`/`k` (`83`, `110`, `107`) while clamping indices for dynamic pipelines and calling `notify_observers()`; sets blackboard `pipeline_trigger = True` on Space (`32`); and forwards all other keys to `active_annotator_instance.key_callback(key=key)`.

**Contract (Docstring):** Handle a key-press that happened in the corresponding GUI of this GUIHandler.

**Parameters:**
- `key`: `int` — An ASCII char

**Returns:** `bool` — false if GUI reports abort (right now this only happens when ESC is pressed)

**Implementation Details:**
- Key calls: `active_annotator_instance.key_callback`, `Blackboard`, `blackboard.set`, `len`, `self.shared_visualizer_state.notify_observers`, `self.pipeline.get_annotators`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:182 (CVVisualizer.static_post_tick)`
