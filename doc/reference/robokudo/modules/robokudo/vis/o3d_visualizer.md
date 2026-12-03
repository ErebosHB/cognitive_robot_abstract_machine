[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.vis.o3d_visualizer`

- **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py) (265 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 9 total functions/methods (8 active, 0 test-only, 1 unreferenced)

## Overview

Implements the in-process Open3D 3D visualizer (`O3DVisualizer` and `Viewer3D`) wrapping `open3d.visualization.O3DVisualizer` and `gui.Application`. Manages initial camera setup, a persistent 0.3 m origin coordinate frame, and geometry replacement per annotator update; also reused inside `MultiprocessedViewer3DClient`.

> **Module docstring:** Open3D-based visualization for RoboKudo pipelines.

This module provides 3D visualization capabilities for RoboKudo pipelines using Open3D.
It handles:

* 3D geometry visualization
* Point cloud rendering
* Camera control
* Coordinate frame display
* Window management

## Contents

- **Classes:** [`O3DVisualizer`](#class-o3dvisualizer) (4 methods), [`Viewer3D`](#class-viewer3d) (3 methods)

## Classes

### Class `O3DVisualizer`

**Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L25-L117`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L25-L117) | **Bases:** `Visualizer`, `Visualizer.Observer` | **Class references:** 2 prod, 3 test

Open3D-based visualizer for 3D geometry data.

This class provides visualization of 3D geometry data from pipeline annotators using
Open3D windows. It supports:

* 3D geometry visualization
* Point cloud rendering
* Camera control
* Coordinate frame display
* Shared visualization state

> **Note:**
    This Visualizer works with a shared state and needs notifications

#### `O3DVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L42-L52`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L42-L52) (11 LOC)

```python
def __init__(self, *args: Any, **kwargs: Any) -> None
```

**Explanation:** Initialize the Open3D visualizer.

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.viewer3d`
- Key calls: `self.shared_visualizer_state.register_observer`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:39 (VisualizationManager.__init__)`

#### `O3DVisualizer.notify`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L54-L65`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L54-L65) (12 LOC)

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

#### `O3DVisualizer.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L67-L111`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L67-L111) (45 LOC)

```python
def tick(self) -> None
```

**Explanation:** Updates the in-process Open3D 3D visualizer window (`Viewer3D`) for the currently selected `active_annotator`. Lazily instantiates `Viewer3D(self.window_title() + "_3D")`, checks `update_output_flag_for_new_data()`, pushes the active annotator's `geometries` to `self.viewer3d.update_cloud` when updated, ticks the Open3D GUI loop, and sets `indicate_termination_var = True` if the user closes the window.

**Contract (Docstring):** Update the visualization display.

This method:

* Initializes viewer if needed
* Gets current annotator outputs
* Updates display if needed
* Handles viewer lifecycle

**Returns:** `None` — False if visualization should terminate, True otherwise

**Implementation Details:**
- Mutates state: `self.indicate_termination_var`, `self.update_output`, `self.viewer3d`
- Key calls: `self.viewer3d.tick`, `self.viewer3d.update_cloud`, `self.update_output_flag_for_new_data`, `self.get_visualized_annotator_outputs_for_pipeline`, `Viewer3D`, `self.window_title`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:165 (VisualizationManager.update)`

#### `O3DVisualizer.window_title`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L113-L117`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L113-L117) (5 LOC)

```python
def window_title(self) -> str
```

**Explanation:** Get the window title for this visualizer.

**Returns:** `str` — Returns `self.identifier()`.

**Implementation Details:**
- Key calls: `self.identifier`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/o3d_visualizer.py:81 (O3DVisualizer.tick)`

### Class `Viewer3D`

**Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L120-L265`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L120-L265) | **Bases:** `object` | **Class references:** 4 prod, 0 test

Open3D viewer wrapper for 3D visualization.

This class wraps the Open3D visualization functionality to provide:

* Window management
* Geometry updates
* Camera control
* Coordinate frame display

#### `Viewer3D.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L132-L172`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L132-L172) (41 LOC)

```python
def __init__(self, title: str) -> None
```

**Explanation:** Initializes an Open3D `gui.Application` singleton window (`open3d.visualization.O3DVisualizer(title)`) for in-process or child-process 3D rendering. Sets `first_cloud = True` and `CLOUD_NAME = "Viewer3D"`, calls `app.initialize()` and `app.add_window(self.main_vis)`, logs startup diagnostics (warning about Docker GPU passthrough if stalled), and prepares `visualized_geometries` to track dynamic scene items.

**Contract (Docstring):** Initialize the 3D viewer.

**Parameters:**
- `title`: `str` — Window title for the viewer

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.CLOUD_NAME`, `self.first_cloud`, `self.main_vis`, `self.visualized_geometries`
- Key calls: `app.add_window`, `logger.info`, `o3d.visualization.O3DVisualizer`, `app.initialize`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Viewer3D.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L174-L184`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L174-L184) (11 LOC)

```python
def tick(self) -> Any
```

**Explanation:** Update the viewer display.

**Returns:** `Any` — False if visualization should terminate, True otherwise

**Implementation Details:**
- Key calls: `self.main_vis.post_redraw`, `app.run_one_tick`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:123 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1360 (MultiprocessedViewer3DClient.run)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:107 (O3DVisualizer.tick)`

#### `Viewer3D.update_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L186-L265`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L186-L265) (80 LOC)

```python
def update_cloud(self, *, geometries: o3d.geometry.Geometry | dict | list | None) -> None
```

**Explanation:** Replaces the currently displayed 3D scene geometries in `self.main_vis` with `geometries` (supporting a single Open3D geometry, an Open3D draw-convention `dict`, or a list). On the first call (`first_cloud == True`), adds all geometries, resets and configures the camera (`fov=60`, gaze `[0, 0, 3]`, eye `[0, 0, -1.5]`, up `[0, -1, 0]`), and installs a persistent 0.3 m `"origin"` coordinate frame; on subsequent calls, removes every geometry tracked in `visualized_geometries` before adding the new set.

**Contract (Docstring):** Update the displayed geometries.

This method updates the Open3D visualizer based on the outputs of the annotators.
For the first update, it also sets up the camera and coordinate frame.

> **Note:**
    The dict format follows Open3D's draw() convention. See:
    https://github.com/isl-org/Open3D/blob/master/examples/python/visualization/draw.py

**Parameters:**
- `geometries`: `o3d.geometry.Geometry | dict | list | None` — Geometries to display. Can be:

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.first_cloud`
- Key calls: `add_first_cloud`, `update_with_cloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:120 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1388 (MultiprocessedViewer3DClient.update_geometry)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:104 (O3DVisualizer.tick)`

##### `Viewer3D.update_cloud.<locals>.add`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L206-L218`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L206-L218) (13 LOC)

```python
def add(g: o3d.geometry.PointCloud | dict | list, n: int) -> None
```

**Explanation:** Local helper inside `Viewer3D.update_cloud` that filters out zero-point `PointCloud` instances, adds either a metadata `dict` or an auto-named `"Object <n>"` geometry to `self.main_vis`, and records its name in `self.visualized_geometries` for teardown on the next update.

**Parameters:**
- `g`: `o3d.geometry.PointCloud | dict | list`
- `n`: `int`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.visualized_geometries.append`, `isinstance`, `self.main_vis.add_geometry`, `str`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `update_cloud` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `Viewer3D.update_cloud.<locals>.add_all`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/o3d_visualizer.py:L222-L231`](../../../../../../robokudo/src/robokudo/vis/o3d_visualizer.py#L222-L231) (10 LOC)

```python
def add_all(geometries_to_add: o3d.geometry.Geometry | dict | list) -> None
```

**Explanation:** Local helper inside `Viewer3D.update_cloud` that dispatches either a list of geometries (numbering them sequentially starting at `1`) or a single non-`None` geometry/dict to the inner `add(g, n)` closure.

**Parameters:**
- `geometries_to_add`: `o3d.geometry.Geometry | dict | list`

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `update_cloud` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
