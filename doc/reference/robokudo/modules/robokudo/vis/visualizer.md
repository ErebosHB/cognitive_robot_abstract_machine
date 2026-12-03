[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.vis.visualizer`

- **Source:** [`robokudo/src/robokudo/vis/visualizer.py`](../../../../../../robokudo/src/robokudo/vis/visualizer.py) (263 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 4 classes, 0 top-level functions, 20 total functions/methods (14 active, 2 test-only, 4 unreferenced)

## Overview

Defines the abstract `Visualizer` base class along with its `Observable`, `Observer`, and `SharedState` coordination primitives, global visualizer instance registry (`new_visualizer_instance`, `clear_visualizer_instances`), and lifecycle hooks (`pre_tick`, `tick`, `post_tick`, `static_post_tick`).

> **Module docstring:** Base visualization interface for RoboKudo pipelines.

This module provides the base visualization interface and shared state management
for RoboKudo pipeline visualization. It implements:

* Observer pattern for state updates
* Shared visualization state
* Visualizer lifecycle management
* Pipeline data access
* Common visualization utilities

## Contents

- **Classes:** [`Visualizer`](#class-visualizer) (15 methods), [`Visualizer.Observable`](#class-visualizerobservable) (3 methods), [`Visualizer.Observer`](#class-visualizerobserver) (1 methods), [`Visualizer.SharedState`](#class-visualizersharedstate) (1 methods)

## Classes

### Class `Visualizer`

**Source:** [`robokudo/src/robokudo/vis/visualizer.py:L23-L263`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L23-L263) | **Bases:** `object` | **Class references:** 24 prod, 13 test

Base class for RoboKudo pipeline visualizers.

This class provides the foundation for implementing pipeline visualizers. It includes:

* Observer pattern for state updates
* Shared visualization state
* Visualizer lifecycle management
* Pipeline data access
* Common visualization utilities

> **Note:**
Do not instantiate this class directly. Use `new_visualizer_instance`
to properly register visualizers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instances` | `list[Visualizer]` | `[]` | List of all active visualizer instances |

#### `Visualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L103-L141`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L103-L141) (39 LOC)

```python
def __init__(self, pipeline: Pipeline, shared_visualizer_state: Visualizer.SharedState | None=None) -> None
```

**Explanation:** Base constructor for all RoboKudo visualization backends (`CVVisualizer`, `O3DVisualizer`, `SharedROSVisualizer`, `AllAnnotatorROSVisualizer`). Binds the target `pipeline` and shared observer `shared_visualizer_state`, initializes redraw/termination flags (`update_output = True`, `new_data = False`, `indicate_termination_var = False`), and defaults `shared_visualizer_state.active_annotator` to `pipeline.get_annotators()[0]` if no annotator is active yet.

**Contract (Docstring):** Initialize the visualizer.

Do not use this constructor directly. Use `new_visualizer_instance`
to properly register visualizers.

**Parameters:**
- `pipeline`: `Pipeline` — Pipeline to visualize
- `shared_visualizer_state`: `Visualizer.SharedState | None` = `None` — Shared state object for coordinating between visualizers

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.indicate_termination_var`, `self.new_data`, `self.pipeline`, `self.shared_visualizer_state`, `self.update_output`
- Key calls: `self.pipeline.get_annotators`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 4, tests: 0)
- Overridden by: `robokudo.vis.cv_visualizer.CVVisualizer.__init__`, `robokudo.vis.multiprocessed_o3d_visualizer.O3DVisualizer.__init__`, `robokudo.vis.o3d_visualizer.O3DVisualizer.__init__`, `robokudo.vis.ros_visualizer.SharedROSVisualizer.__init__`, `robokudo.vis.ros_visualizer.AllAnnotatorROSVisualizer.__init__`
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:50 (CVVisualizer.__init__)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:65 (O3DVisualizer.__init__)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:46 (O3DVisualizer.__init__)`, `robokudo/src/robokudo/vis/ros_visualizer.py:40 (SharedROSVisualizer.__init__)`, `robokudo/src/robokudo/vis/ros_visualizer.py:136 (AllAnnotatorROSVisualizer.__init__)`

#### `Visualizer.identifier`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L143-L145`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L143-L145) (3 LOC)

```python
def identifier(self) -> str
```

**Explanation:** Get a unique identifier for this visualizer.

**Returns:** `str` — Returns `'RoboKudo/' + self.pipeline.name`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:143 (CVVisualizer.window_title)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:131 (O3DVisualizer.window_title)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:117 (O3DVisualizer.window_title)`

#### `Visualizer.pre_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L147-L152`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L147-L152) (6 LOC)

```python
def pre_tick(self) -> None
```

**Explanation:** Prepare for visualization update.

Called before `tick`. Override to implement pre-update logic.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:160 (VisualizationManager.update)`

#### `Visualizer.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L154-L160`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L154-L160) (7 LOC)

```python
def tick(self) -> None
```

**Explanation:** Update the visualization display.

This is the main method for visualizers. Override to implement
visualization logic.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overridden by: `robokudo.vis.cv_visualizer.CVVisualizer.tick`, `robokudo.vis.multiprocessed_o3d_visualizer.O3DVisualizer.tick`, `robokudo.vis.o3d_visualizer.O3DVisualizer.tick`, `robokudo.vis.ros_visualizer.SharedROSVisualizer.tick`, `robokudo.vis.ros_visualizer.AllAnnotatorROSVisualizer.tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:123 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1360 (MultiprocessedViewer3DClient.run)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:107 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/visualizer_manager.py:165 (VisualizationManager.update)`

#### `Visualizer.post_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L162-L167`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L162-L167) (6 LOC)

```python
def post_tick(self) -> None
```

**Explanation:** Clean up after visualization update.

Called after `tick`. Override to implement post-update logic.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:169 (VisualizationManager.update)`

#### `Visualizer.static_post_tick`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L170-L176`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L170-L176) (7 LOC)

```python
@staticmethod
def static_post_tick() -> None
```

**Explanation:** Perform static post-update operations.

This method is called once per visualizer type, regardless of how many
instances exist. Override to implement static post-update logic.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `robokudo.vis.cv_visualizer.CVVisualizer.static_post_tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:173 (VisualizationManager.update)`
- Test references: `test/robokudo_test/test_gui.py:93 (TestVisualizerObject.test_visualizer_instantiation_call_static_post_tick)`

#### `Visualizer.new_visualizer_instance`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L179-L194`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L179-L194) (16 LOC)

```python
@classmethod
def new_visualizer_instance(cls, *, pipeline: Pipeline, shared_visualizer_state: Visualizer.SharedState | None=None) -> Visualizer
```

**Explanation:** Create and register a new visualizer instance.

**Parameters:**
- `pipeline`: `Pipeline` — Pipeline to visualize
- `shared_visualizer_state`: `Visualizer.SharedState | None` = `None` — Shared state object for coordinating between visualizers

**Returns:** `Visualizer` — New visualizer instance

**Implementation Details:**
- Key calls: `Visualizer.instances.append`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 16)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:72 (VisualizationManager.create_visualizers_for_pipeline)`
- Test references: `test/robokudo_test/test_gui.py:39 (TestVisualizerObject.test_visualizer_instantiation_unique_objects)`, `test/robokudo_test/test_gui.py:40 (TestVisualizerObject.test_visualizer_instantiation_unique_objects)`, `test/robokudo_test/test_gui.py:47 (TestVisualizerObject.test_visualizer_instantiation_bookkeeping)`, `test/robokudo_test/test_gui.py:48 (TestVisualizerObject.test_visualizer_instantiation_bookkeeping)`, `test/robokudo_test/test_gui.py:56 (TestVisualizerObject.test_visualizer_instantiation_subtypes)` (+11 more)

#### `Visualizer.clear_visualizer_instances`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L197-L199`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L197-L199) (3 LOC)

```python
@staticmethod
def clear_visualizer_instances() -> None
```

**Explanation:** Remove all registered visualizer instances.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Visualizer.instances.clear`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_gui.py:19 (function_setup)`

#### `Visualizer.insert_input`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L201-L206`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L201-L206) (6 LOC)

```python
def insert_input(self) -> None
```

**Explanation:** Handle input insertion.

Override to implement input handling logic.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Visualizer.activate_update_output`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L208-L213`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L208-L213) (6 LOC)

```python
def activate_update_output(self) -> None
```

**Explanation:** Mark visualizer for update.

Sets the update flag to trigger a redraw.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.update_output`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Visualizer.new_data_available`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L215-L220`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L215-L220) (6 LOC)

```python
def new_data_available(self) -> None
```

**Explanation:** Signal that new data is available.

Called by external code to indicate new data is ready for visualization.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.new_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:150 (VisualizationManager.update)`

#### `Visualizer.indicate_termination`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L222-L227`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L222-L227) (6 LOC)

```python
def indicate_termination(self) -> bool
```

**Explanation:** Check if visualization should terminate.

**Returns:** `bool` — True if visualization should terminate, False otherwise

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:177 (VisualizationManager.update)`

#### `Visualizer.get_unique_types_of_visualizer_instances`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L230-L235`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L230-L235) (6 LOC)

```python
@staticmethod
def get_unique_types_of_visualizer_instances() -> set[type]
```

**Explanation:** Get set of unique visualizer types.

**Returns:** `set[type]` — Set of visualizer classes that have instances

**Implementation Details:**
- Key calls: `set`, `type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_gui.py:79 (TestVisualizerObject.test_visualizer_instantiation_get_unique_visualizer_types)`

#### `Visualizer.update_output_flag_for_new_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L237-L244`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L237-L244) (8 LOC)

```python
def update_output_flag_for_new_data(self) -> None
```

**Explanation:** Update flags when new data arrives.

Sets update flag and clears new data flag when new data is available.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.new_data`, `self.update_output`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:74 (CVVisualizer.tick)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:105 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:89 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/ros_visualizer.py:74 (SharedROSVisualizer.tick)`, `robokudo/src/robokudo/vis/ros_visualizer.py:180 (AllAnnotatorROSVisualizer.tick)`

#### `Visualizer.get_visualized_annotator_outputs_for_pipeline`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L246-L263`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L246-L263) (18 LOC)

```python
def get_visualized_annotator_outputs_for_pipeline(self) -> AnnotatorOutputs
```

**Explanation:** Get annotator outputs for visualization.

**Returns:** `AnnotatorOutputs` — Annotator outputs for the current pipeline

**Implementation Details:**
- Key calls: `isinstance`, `blackboard.get`, `Blackboard`
- Raises: `AssertionError` (If outputs are not of the expected type)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:65 (CVVisualizer.tick)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:99 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:83 (O3DVisualizer.tick)`, `robokudo/src/robokudo/vis/ros_visualizer.py:67 (SharedROSVisualizer.tick)`, `robokudo/src/robokudo/vis/ros_visualizer.py:178 (AllAnnotatorROSVisualizer.tick)`

### Class `Visualizer.Observable`

**Source:** [`robokudo/src/robokudo/vis/visualizer.py:L40-L60`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L40-L60) | **Class references:** 1 prod, 0 test

Base class for objects that can be observed.

This class implements the Observable part of the Observer pattern.

#### `Visualizer.Observable.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L46-L48`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L46-L48) (3 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize the observable object.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._observers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer.py:92 (SharedState.__init__)`

#### `Visualizer.Observable.register_observer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L50-L55`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L50-L55) (6 LOC)

```python
def register_observer(self, *, observer: Visualizer.Observer) -> None
```

**Explanation:** Register an observer to receive notifications.

**Parameters:**
- `observer`: `Visualizer.Observer` — The observer to register

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._observers.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/cv_visualizer.py:51 (CVVisualizer.__init__)`, `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:70 (O3DVisualizer.__init__)`, `robokudo/src/robokudo/vis/o3d_visualizer.py:52 (O3DVisualizer.__init__)`, `robokudo/src/robokudo/vis/ros_visualizer.py:43 (SharedROSVisualizer.__init__)`

#### `Visualizer.Observable.notify_observers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L57-L60`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L57-L60) (4 LOC)

```python
def notify_observers(self, **kwargs: Any) -> None
```

**Explanation:** Notify all registered observers.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `obs.notify`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/cv_visualizer.py:249 (CVVisualizer.handle_keycallback)`, `robokudo/src/robokudo/vis/cv_visualizer.py:260 (CVVisualizer.handle_keycallback)`

### Class `Visualizer.Observer`

**Source:** [`robokudo/src/robokudo/vis/visualizer.py:L62-L77`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L62-L77) | **Class references:** 0 prod, 0 test

Base class for objects that observe state changes.

This class implements the Observer part of the Observer pattern.

#### `Visualizer.Observer.notify`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L68-L77`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L68-L77) (10 LOC)

```python
def notify(self, *, observable: Visualizer.Observable, **kwargs: Any) -> None
```

**Explanation:** Handle notification of state changes.

**Parameters:**
- `observable`: `Visualizer.Observable` — The object that sent the notification
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `Exception`
- Raises: `Exception` (If not implemented by subclass)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `robokudo.vis.cv_visualizer.CVVisualizer.notify`, `robokudo.vis.multiprocessed_o3d_visualizer.O3DVisualizer.notify`, `robokudo.vis.o3d_visualizer.O3DVisualizer.notify`, `robokudo.vis.ros_visualizer.SharedROSVisualizer.notify`

### Class `Visualizer.SharedState`

**Source:** [`robokudo/src/robokudo/vis/visualizer.py:L79-L98`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L79-L98) | **Bases:** `Observable` | **Class references:** 0 prod, 0 test

Shared state for single-view visualizers.

This class manages state shared between visualizers, particularly for
single-view visualizers that switch between annotators. It uses the
Observer pattern to notify visualizers of state changes.

> **Note:**
The Observer pattern is used for state changes, not for new data.

#### `Visualizer.SharedState.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/vis/visualizer.py:L90-L98`](../../../../../../robokudo/src/robokudo/vis/visualizer.py#L90-L98) (9 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize shared state.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.active_annotator`, `self.active_annotator_i`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
