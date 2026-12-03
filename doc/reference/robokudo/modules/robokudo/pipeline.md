[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.pipeline`

- **Source:** [`robokudo/src/robokudo/pipeline.py`](../../../../../robokudo/src/robokudo/pipeline.py) (208 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 10 total functions/methods (9 active, 1 test-only, 0 unreferenced)

## Overview

Defines `Pipeline`, a `py_trees` `Sequence(memory=True)` composite that owns the per-tick `CAS`, monotonic `_cas_counter`, and target `semantic_digital_twin` `World` for its annotators. Supports nested pipelines, discovers child annotators, triggers blackboard visualization `redraw` on `Status.SUCCESS`, and logs total cycle timing.

> **Module docstring:** The RoboKudo `Pipeline`, a py_trees sequence of annotators that owns a Common
Analysis Structure (CAS) for each iteration and the world its annotators perceive into,
visualizes the outputs of its annotators and can be nested.

## Contents

- **Classes:** [`Pipeline`](#class-pipeline) (10 methods)

## Classes

### Class `Pipeline`

**Source:** [`robokudo/src/robokudo/pipeline.py:L33-L208`](../../../../../robokudo/src/robokudo/pipeline.py#L33-L208) | **Bases:** `Sequence` | **Class references:** 50 prod, 50 test

A RoboKudo pipeline composed of annotators with its own CAS.

A Pipeline is a specialized sequence behavior that manages a Common Analysis
Structure (CAS) for its annotators. It provides visualization capabilities and
helper methods for accessing annotators and CAS data.

#### `Pipeline.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/pipeline.py:L42-L73`](../../../../../robokudo/src/robokudo/pipeline.py#L42-L73) (32 LOC)

```python
def __init__(self, name: str='Sequence', children: list[Behaviour] | None=None, **kwargs: Any) -> None
```

**Explanation:** Initializes a RoboKudo `Pipeline`, a `py_trees.composites.Sequence` configured with `memory=True` that owns the shared `CAS` and target `semantic_digital_twin` `World` for its descendant annotators. Allocates a fresh default `World()` (overridden later by `RoboKudo.start` or parent pipelines), resets `cas` and the local monotonic `_cas_counter`, records `processing_start_time`, and invokes `create_new_cas()` so annotators always observe a valid initial CAS.

**Contract (Docstring):** Initialize the pipeline.

**Parameters:**
- `name`: `str` = `'Sequence'` — Name of the pipeline, defaults to "Sequence"
- `children`: `list[Behaviour] | None` = `None` — List of child behaviors, defaults to None
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._cas_counter`, `self._world`, `self.cas`, `self.processing_start_time`
- Key calls: `self.create_new_cas`, `timeit.default_timer`, `World`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 4)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/clear_annotator_outputs.py:31 (ClearAnnotatorOutputs.__post_init__)`, `robokudo/src/robokudo/gui.py:40 (SetPipelineRedraw.__init__)`, `robokudo/src/robokudo/vis/visualizer.py:92 (SharedState.__init__)`, `robokudo/src/robokudo/vis/visualizer_manager.py:39 (VisualizationManager.__init__)`
- Test references: `test/robokudo_test/_perception_process.py:57 (FindsAnObjectInView.__init__)`, `test/robokudo_test/test_pipeline_world.py:21 (ReadsItsWorld.__init__)`, `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`, `test/robokudo_test/test_tree_components.py:27 (DummyBehaviour.__init__)`

#### `Pipeline.create_new_cas`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/pipeline.py:L75-L84`](../../../../../robokudo/src/robokudo/pipeline.py#L75-L84) (10 LOC)

```python
def create_new_cas(self, *, acquired_cas: cas.CAS | None=None) -> None
```

**Explanation:** Begin a processing cycle with a fresh or successfully acquired CAS.

Also restarts the measurement of the processing duration.

**Parameters:**
- `acquired_cas`: `cas.CAS | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._cas_counter`, `self.cas`, `self.processing_start_time`
- Key calls: `timeit.default_timer`, `cas.CAS`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/collection_reader.py:136 (CollectionReaderAnnotator.update)`, `robokudo/src/robokudo/pipeline.py:73 (Pipeline.__init__)`
- Test references: `test/robokudo_test/test_foundation_pose.py:261 (FlatSurfaceScene.next_frame)`

#### `Pipeline.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/pipeline.py:L86-L106`](../../../../../robokudo/src/robokudo/pipeline.py#L86-L106) (21 LOC)

```python
def setup(self, **kwargs: Any) -> bool
```

**Explanation:** Set up the pipeline and its annotator outputs.

Creates output structures for all annotators in the pipeline and marks them for
initial rendering.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `bool` — Returns `True`.

**Implementation Details:**
- Key calls: `a.add_self_to_annotator_output_struct`, `self.get_annotators`, `robokudo.annotators.outputs.AnnotatorOutputs`, `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/robokudo_test/test_annotation_source.py:55 (_add_to_pipeline)`, `test/robokudo_test/test_cluster_position.py:44 (test_position_requires_nonempty_cloud)`, `test/robokudo_test/test_foundation_pose.py:313 (annotator)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:111 (test_rectified_depth_preprocessor_preserves_metric_pointcloud)`, `test/robokudo_test/test_static_object_detector.py:48 (detector_on_half_resolution_depth)` (+2 more)

#### `Pipeline.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/pipeline.py:L109-L118`](../../../../../robokudo/src/robokudo/pipeline.py#L109-L118) (10 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** The world the annotators of this pipeline perceive into.

A pipeline nested in another one perceives into the world of the outer pipeline.

**Returns:** `World`

**Implementation Details:**
- Key calls: `robokudo.utils.tree.find_parent_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 7, tests: 69)
- Intra-package callers: `robokudo/src/robokudo/annotators/collection_reader.py:132 (CollectionReaderAnnotator.update)`, `robokudo/src/robokudo/annotators/core.py:240 (BaseAnnotator.world)`
- Test references: `test/robokudo_test/_perception_process.py:62 (FindsAnObjectInView.update)`, `test/robokudo_test/_perception_process.py:127 (put_pass_into_world)`, `test/robokudo_test/test_collection_reader.py:178 (test_collection_reader_populates_fresh_cas)`, `test/robokudo_test/test_collection_reader.py:319 (TestCameraPoseOfAFrame.test_camera_is_placed_in_the_world_of_the_pipeline)`, `test/robokudo_test/test_collection_reader.py:334 (TestCameraPoseOfAFrame.test_camera_measured_against_a_frame_the_world_lacks_is_not_placed)` (+64 more)

#### `Pipeline.world[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/pipeline.py:L121-L122`](../../../../../robokudo/src/robokudo/pipeline.py#L121-L122) (2 LOC)

```python
@world.setter
def world(self, world: World) -> None
```

**Explanation:** Assigns the `semantic_digital_twin` `World` instance perceived into by this `Pipeline` and its child annotators (unless overridden by an enclosing parent `Pipeline`). Invoked by `RoboKudo.start` for every `Pipeline` in an analysis engine tree and extensively by tests to inject fixture worlds.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 8, tests: 69)
- Intra-package callers: `robokudo/src/robokudo/annotators/collection_reader.py:132 (CollectionReaderAnnotator.update)`, `robokudo/src/robokudo/annotators/core.py:240 (BaseAnnotator.world)`
- Test references: `test/robokudo_test/_perception_process.py:62 (FindsAnObjectInView.update)`, `test/robokudo_test/_perception_process.py:127 (put_pass_into_world)`, `test/robokudo_test/test_collection_reader.py:178 (test_collection_reader_populates_fresh_cas)`, `test/robokudo_test/test_collection_reader.py:319 (TestCameraPoseOfAFrame.test_camera_is_placed_in_the_world_of_the_pipeline)`, `test/robokudo_test/test_collection_reader.py:334 (TestCameraPoseOfAFrame.test_camera_measured_against_a_frame_the_world_lacks_is_not_placed)` (+64 more)

#### `Pipeline.get_cas`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/pipeline.py:L124-L130`](../../../../../robokudo/src/robokudo/pipeline.py#L124-L130) (7 LOC)

```python
def get_cas(self) -> cas.CAS
```

**Explanation:** Get the pipeline's Common Analysis Structure.

**Returns:** `cas.CAS` — The pipeline's CAS

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (14 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 14)
- Test references: `test/robokudo_test/_perception_process.py:61 (FindsAnObjectInView.update)`, `test/robokudo_test/test_filter_annotator.py:19 (test_filter_annotator_keeps_annotations_when_no_function_is_configured)`, `test/robokudo_test/test_filter_annotator.py:24 (test_filter_annotator_keeps_annotations_when_no_function_is_configured)`, `test/robokudo_test/test_filter_annotator.py:31 (test_filter_annotator_keeps_only_annotations_matching_configured_function)`, `test/robokudo_test/test_filter_annotator.py:39 (test_filter_annotator_keeps_only_annotations_matching_configured_function)` (+9 more)

#### `Pipeline.get_annotators`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/pipeline.py:L132-L145`](../../../../../robokudo/src/robokudo/pipeline.py#L132-L145) (14 LOC)

```python
def get_annotators(self) -> list[robokudo.annotators.core.BaseAnnotator]
```

**Explanation:** Get all annotators in this pipeline.

Returns a list of all annotators in this pipeline, including those nested in
other behaviors (except other pipelines).

**Returns:** `list[robokudo.annotators.core.BaseAnnotator]` — List of annotators

**Implementation Details:**
- Key calls: `self.pipeline_children`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/pipeline.py:102 (Pipeline.setup)`
- Test references: `test/robokudo_test/test_pipeline.py:68 (TestPipeline.test_get_annotators_nested)`

#### `Pipeline.pipeline_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/pipeline.py:L147-L161`](../../../../../robokudo/src/robokudo/pipeline.py#L147-L161) (15 LOC)

```python
def pipeline_children(self) -> list[Behaviour]
```

**Explanation:** Get all children of this pipeline.

Returns a list of all children in this pipeline, stopping at nested Pipeline
objects. The order is given by utils.tree.behavior_iterate_except_type.

**Returns:** `list[Behaviour]` — List of child behaviors

**Implementation Details:**
- Key calls: `robokudo.utils.tree.behavior_iterate_except_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/pipeline.py:143 (Pipeline.get_annotators)`
- Test references: `test/robokudo_test/test_pipeline.py:83 (TestPipeline.test_pipeline_children1)`, `test/robokudo_test/test_pipeline.py:103 (TestPipeline.test_pipeline_children2)`, `test/robokudo_test/test_pipeline.py:119 (TestPipeline.test_pipeline_children3)`

#### `Pipeline.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/pipeline.py:L163-L179`](../../../../../robokudo/src/robokudo/pipeline.py#L163-L179) (17 LOC)

```python
def update(self) -> None
```

**Explanation:** Update the pipeline's state.

Handles pipeline execution status and triggers GUI updates on failure.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `Blackboard`, `blackboard.get`, `super().update`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Pipeline.terminate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/pipeline.py:L182-L208`](../../../../../robokudo/src/robokudo/pipeline.py#L182-L208) (27 LOC)

```python
@called_positionally
def terminate(self, new_status: Status) -> None
```

**Explanation:** Behavior-tree lifecycle hook invoked whenever `Pipeline` transitions out of `Status.RUNNING`. On `Status.SUCCESS`, flags `redraw = True` for `self.name` inside the blackboard's `annotator_output_pipeline_map_buffer` so GUI visualizers refresh with the completed pass's outputs. On either `Status.SUCCESS` or `Status.FAILURE`, computes and records total cycle duration in `feedback_message` and resets `processing_start_time`.

**Contract (Docstring):** Handle pipeline termination.

Called when the pipeline switches to a non-RUNNING state. Updates GUI on success
and logs execution time statistics.

**Parameters:**
- `new_status`: `Status` — New execution status

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.feedback_message`, `self.processing_start_time`
- Key calls: `timeit.default_timer`, `logger.debug`, `Blackboard`, `blackboard.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1599 (MultiprocessedViewer3D.close)`
