[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.outputs`

- **Source:** [`robokudo/src/robokudo/annotators/outputs.py`](../../../../../../robokudo/src/robokudo/annotators/outputs.py) (116 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines the per-annotator and per-pipeline visualization output containers (`AnnotatorOutputStruct` holding 2D `image` and 3D `geometries`, `AnnotatorOutputs` managing all annotators and a `redraw` flag within one pipeline, and `AnnotatorOutputPerPipelineMap` stored on the `py_trees` blackboard as double buffers).

> **Module docstring:** Output management for RoboKudo annotators.

This module provides classes for managing annotator outputs across pipelines.
It supports:

* Per-pipeline output organization
* Structured output storage
* Output type management
* Pipeline-specific output mapping
* Dynamic output initialization

The module is used for:

* Output data organization
* Pipeline result management
* Cross-pipeline data handling
* Output type safety

## Contents

- **Classes:** [`AnnotatorOutputStruct`](#class-annotatoroutputstruct) (3 methods), [`AnnotatorOutputs`](#class-annotatoroutputs) (3 methods), [`AnnotatorOutputPerPipelineMap`](#class-annotatoroutputperpipelinemap) (1 methods)

## Classes

### Class `AnnotatorOutputStruct`

**Source:** [`robokudo/src/robokudo/annotators/outputs.py:L32-L70`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L32-L70) | **Class references:** 4 prod, 0 test

Container for annotator-specific outputs. These will get consumed by the GUI after the pipeline is run,
or you have used the SetPipelineRedraw Behaviour. Check out the GUI-related classes for more details.

This class stores and manages different types of outputs
(e.g., images, point clouds) for a single annotator.

#### `AnnotatorOutputStruct.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outputs.py:L41-L50`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L41-L50) (10 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize an empty output structure.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.geometries`, `self.image`, `self.render_next_time`
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/core.py:149 (BaseAnnotator.__init__)`

#### `AnnotatorOutputStruct.set_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outputs.py:L52-L58`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L52-L58) (7 LOC)

```python
def set_image(self, *, img: npt.NDArray[np.uint8]) -> None
```

**Explanation:** Set the image in this AnnotatorOutputStruct and instruct the GUI to render it next time.

**Parameters:**
- `img`: `npt.NDArray[np.uint8]` — The image to be displayed on the next GUI update.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.image`, `self.render_next_time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (25 sites) (cross-pkg: 0, intra-pkg: 25, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/blur.py:124 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/byte_track_annotator.py:187 (ByteTrackAnnotator.visualize)`, `robokudo/src/robokudo/annotators/cluster_color.py:394 (ClusterColorAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_color_histogram.py:120 (ClusterColorHistogramAnnotator.update)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1087 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/human_and_pose.py:518 (HumanAndPoseAnnotator._visualize)` (+19 more)
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:258 (test_detect_objects_creates_classified_hypotheses_without_publishing)`

#### `AnnotatorOutputStruct.set_geometries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outputs.py:L60-L70`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L60-L70) (11 LOC)

```python
def set_geometries(self, *, geometries: list[dict[str, Any]]) -> None
```

**Explanation:** Set the geometries in this AnnotatorOutputStruct and instruct the GUI to render it next time.

which means that you can either pass a drawable geometry, a dict with a drawable geometry
(see
https://github.com/isl-org/Open3D/blob/73bbddc8851b1670b7e74b7cf7af969360f48317/examples/python/visualization/draw.py#L123
for an example) or a list of both.

**Parameters:**
- `geometries`: `list[dict[str, Any]]` — This parameter holds the geometries to be drawn. It should behave like o3d.visualization.draw,

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.geometries`, `self.render_next_time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (27 sites) (cross-pkg: 0, intra-pkg: 27, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/blur.py:123 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py:72 (CameraViewpointVisualizer.update)`, `robokudo/src/robokudo/annotators/cluster_color.py:393 (ClusterColorAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_color_histogram.py:119 (ClusterColorHistogramAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_pose_bb.py:300 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_pose_pca.py:154 (ClusterPosePCAAnnotator.update)` (+21 more)

### Class `AnnotatorOutputs`

**Source:** [`robokudo/src/robokudo/annotators/outputs.py:L73-L102`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L73-L102) | **Class references:** 6 prod, 4 test

Container for all annotator outputs in a pipeline.

This class manages output structures for multiple annotators
within a single pipeline.

#### `AnnotatorOutputs.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outputs.py:L80-L87`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L80-L87) (8 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize an empty outputs container.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.outputs`, `self.redraw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/core.py:149 (BaseAnnotator.__init__)`, `robokudo/src/robokudo/vis/visualizer.py:92 (SharedState.__init__)`

#### `AnnotatorOutputs.init_annotator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outputs.py:L89-L94`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L89-L94) (6 LOC)

```python
def init_annotator(self, *, annotator_name: str) -> None
```

**Explanation:** Initialize the output structure for an annotator.

**Parameters:**
- `annotator_name`: `str` — Name of the annotator

**Returns:** `None`

**Implementation Details:**
- Key calls: `AnnotatorOutputStruct`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/outputs.py:102 (AnnotatorOutputs.clear_outputs)`

#### `AnnotatorOutputs.clear_outputs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outputs.py:L96-L102`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L96-L102) (7 LOC)

```python
def clear_outputs(self) -> None
```

**Explanation:** Reset the output of every annotator registered so far, keeping their entries.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.init_annotator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/clear_annotator_outputs.py:44 (ClearAnnotatorOutputs.update)`

### Class `AnnotatorOutputPerPipelineMap`

**Source:** [`robokudo/src/robokudo/annotators/outputs.py:L105-L116`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L105-L116) | **Class references:** 4 prod, 27 test

Container for annotator outputs across multiple pipelines.

This class manages output structures for all annotators across
all pipelines in the system.

#### `AnnotatorOutputPerPipelineMap.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outputs.py:L112-L116`](../../../../../../robokudo/src/robokudo/annotators/outputs.py#L112-L116) (5 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize an empty pipeline map.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.map`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/core.py:149 (BaseAnnotator.__init__)`
