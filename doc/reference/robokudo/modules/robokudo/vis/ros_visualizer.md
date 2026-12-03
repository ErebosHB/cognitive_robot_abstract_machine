[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.vis.ros_visualizer`

- **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py) (205 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 7 total functions/methods (5 active, 0 test-only, 2 unreferenced)

## Overview

Implements ROS 2 image-topic visualization backends: `SharedROSVisualizer` (publishes the currently selected active annotator's labeled image on a single shared topic) and `AllAnnotatorROSVisualizer` (dynamically creates and publishes per-annotator ROS 2 image topics for all annotators in a pipeline).

> **Module docstring:** ROS-based visualization for RoboKudo pipelines.

This module provides ROS-based visualization capabilities for RoboKudo pipelines.
It handles:

* Image publishing to ROS topics
* Single and multi-view visualization
* Pipeline state visualization
* Dynamic topic management
* Image format conversion

## Contents

- **Classes:** [`SharedROSVisualizer`](#class-sharedrosvisualizer) (3 methods), [`AllAnnotatorROSVisualizer`](#class-allannotatorrosvisualizer) (4 methods)

## Classes

### Class `SharedROSVisualizer`

**Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L26-L113`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L26-L113) | **Bases:** `Visualizer`, `Visualizer.Observer`, `Node` | **Class references:** 4 prod, 4 test

A single-view ROS Image Publisher.

It publishes the active annotator from the SharedState.

#### `SharedROSVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L33-L54`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L33-L54) (22 LOC)

```python
def __init__(self, *args: Any, **kwargs: Any) -> None
```

**Explanation:** Initialize the shared ROS visualizer.

> **Note:**
    This Visualizer works with a shared state and needs notifications

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.ros_image_cv_bridge`, `self.ros_image_publisher`
- Key calls: `CvBridge`, `self.create_publisher`, `self.shared_visualizer_state.register_observer`, `Node.__init__`, `Visualizer.__init__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/ros_visualizer.py:137 (AllAnnotatorROSVisualizer.__init__)`, `robokudo/src/robokudo/vis/visualizer_manager.py:39 (VisualizationManager.__init__)`

#### `SharedROSVisualizer.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L56-L100`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L56-L100) (45 LOC)

```python
def tick(self) -> None
```

**Explanation:** Publishes the 2D visualization image of the pipeline's currently focused `active_annotator` onto a single shared ROS 2 image topic whenever new data is flagged. Falls back to a blank 640x480 image if the active annotator has no output entry, draws its name in green text at `(15, 15)`, converts the frame via `ros_image_cv_bridge.cv2_to_imgmsg`, and publishes it on `self.ros_image_publisher`.

**Contract (Docstring):** Update the visualization display.

This method:

* Gets current annotator outputs
* Updates display if needed
* Renders annotator name overlay
* Publishes image to ROS topic

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.update_output`
- Key calls: `np.zeros`, `cv2.putText`, `self.ros_image_publisher.publish`, `self.ros_image_cv_bridge.cv2_to_imgmsg`, `self.update_output_flag_for_new_data`, `self.get_visualized_annotator_outputs_for_pipeline`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:165 (VisualizationManager.update)`

#### `SharedROSVisualizer.notify`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L102-L113`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L102-L113) (12 LOC)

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

### Class `AllAnnotatorROSVisualizer`

**Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L116-L205`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L116-L205) | **Bases:** `Visualizer`, `Node` | **Class references:** 4 prod, 11 test

A ROS Image Publisher that publishes the output of all images in the given Pipeline.

This class provides visualization of all annotator outputs in a pipeline
through separate ROS image topics. It supports:

* Multiple image topic publishing
* Dynamic topic creation
* Image format conversion
* Per-annotator output streams

> **Note:**
    This Visualizer works with a shared state and needs notifications

#### `AllAnnotatorROSVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L132-L146`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L132-L146) (15 LOC)

```python
def __init__(self, *args: Any, **kwargs: Any) -> None
```

**Explanation:** Initialize the multi-view ROS visualizer.

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.ros_image_cv_bridge`, `self.ros_image_publishers`
- Key calls: `CvBridge`, `Node.__init__`, `Visualizer.__init__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/ros_visualizer.py:41 (SharedROSVisualizer.__init__)`, `robokudo/src/robokudo/vis/visualizer_manager.py:39 (VisualizationManager.__init__)`

#### `AllAnnotatorROSVisualizer.update_ros_image_publishers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L148-L166`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L148-L166) (19 LOC)

```python
def update_ros_image_publishers(self) -> None
```

**Explanation:** Update ROS publishers for all annotators.

This method:

* Gets current list of annotators
* Creates publishers for new annotators
* Maintains existing publishers

TODO: Consider removing publishers for non-existing annotators. May not be
 worth the cost if re-instantiation is frequent due to changing annotator lists.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.create_publisher`, `self.pipeline.get_annotators`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/ros_visualizer.py:186 (AllAnnotatorROSVisualizer.tick)`

#### `AllAnnotatorROSVisualizer.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L168-L192`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L168-L192) (25 LOC)

```python
def tick(self) -> None
```

**Explanation:** Publishes every annotator's latest 2D visualization image onto its own per-annotator ROS 2 topic whenever `update_output` is set. Refreshes dynamically discovered publisher entries via `update_ros_image_publishers()`, iterates `annotator_outputs.outputs.items()`, converts each image with `ros_image_cv_bridge.cv2_to_imgmsg`, and publishes it on `self.ros_image_publishers[annotator_name]`.

**Contract (Docstring):** Update all visualization displays.

This method:

* Gets current annotator outputs
* Updates publishers if needed
* Publishes all annotator images to ROS topics

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.update_output`
- Key calls: `self.update_ros_image_publishers`, `annotator_outputs.outputs.items`, `self.ros_image_publishers[annotator_name].publish`, `self.ros_image_cv_bridge.cv2_to_imgmsg`, `self.update_output_flag_for_new_data`, `self.get_visualized_annotator_outputs_for_pipeline`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.vis.visualizer.Visualizer.tick`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/visualizer_manager.py:165 (VisualizationManager.update)`

#### `AllAnnotatorROSVisualizer.notify`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/vis/ros_visualizer.py:L194-L205`](../../../../../../robokudo/src/robokudo/vis/ros_visualizer.py#L194-L205) (12 LOC)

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

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
