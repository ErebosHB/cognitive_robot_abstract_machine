[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.core`

- **Source:** [`robokudo/src/robokudo/annotators/core.py`](../../../../../../robokudo/src/robokudo/annotators/core.py) (597 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 6 classes, 0 top-level functions, 33 total functions/methods (29 active, 1 test-only, 3 unreferenced)

## Overview

Defines the foundational `py_trees`-based annotator hierarchy: `BaseAnnotator` (with nested `Descriptor`/`Parameters`/`Capabilities`, `CAS` and `world` accessors, blackboard `AnnotatorOutputStruct` registration, `get_data_from_analysis_scope`, timing hooks, and optional ROS `JointState` variable publishing), `Worker` (future-backed thread runner), and `ThreadedAnnotator` (asynchronous background `compute()` executor returning `Status.RUNNING` while active).

> **Module docstring:** Core annotator classes for RoboKudo.

This module provides base classes for implementing annotators in RoboKudo.

:Classes:
    * BaseAnnotator - Core functionality for CAS access, tree structure, and GUI result handling
    * ThreadedAnnotator - Extends BaseAnnotator for long-running operations that should not block the main thread

:Features:
    * Common Analysis Structure (CAS) access
    * Tree structure navigation
    * GUI result handling
    * Thread-safe operation
    * Variable publishing
    * Action client integration

## Contents

- **Classes:** [`BaseAnnotator`](#class-baseannotator) (22 methods), [`BaseAnnotator.Descriptor`](#class-baseannotatordescriptor) (1 methods), [`BaseAnnotator.Descriptor.Parameters`](#class-baseannotatordescriptorparameters) (0 methods), [`BaseAnnotator.Descriptor.Capabilities`](#class-baseannotatordescriptorcapabilities) (1 methods), [`Worker`](#class-worker) (3 methods), [`ThreadedAnnotator`](#class-threadedannotator) (5 methods)

## Classes

### Class `BaseAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/core.py:L59-L452`](../../../../../../robokudo/src/robokudo/annotators/core.py#L59-L452) | **Bases:** `Behaviour` | **Class references:** 50 prod, 45 test

Base class for all RoboKudo annotators.

This class provides core functionality for CAS access, tree structure navigation,
and GUI result handling. It serves as the foundation for implementing annotators in
the RoboKudo framework.

Annotators may obtain RoboKudo's shared ROS node at any point in their lifecycle,
including while its executor is spinning, and may create and use ROS entities on it.
The application owns that node; annotators must not destroy it or shut down its
context.

#### `BaseAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L136-L154`](../../../../../../robokudo/src/robokudo/annotators/core.py#L136-L154) (19 LOC)

```python
def __init__(self, name: str='Annotator', descriptor: BaseAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the BaseAnnotator.

Performs minimal one-time initialization of the annotator.

**Parameters:**
- `name`: `str` = `'Annotator'` — Name of the annotator instance
- `descriptor`: `BaseAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.descriptor`
- Key calls: `logger.debug`, `self.Descriptor`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (41 sites) (cross-pkg: 0, intra-pkg: 41, dynamic: 3, tests: 6)
- Overridden by: `robokudo.annotators.annotation_writer.AnnotationStorageWriter.__init__`, `robokudo.annotators.annotation_writer.AnnotationPublisherWriter.__init__`, `robokudo.annotators.blur.BlurAnnotator.__init__`, `robokudo.annotators.byte_track_annotator.ByteTrackAnnotator.__init__`, `robokudo.annotators.camera_viewpoint_visualizer.CameraViewpointVisualizer.__init__`, `robokudo.annotators.cas_check.CASCheckFunc.__init__`, `robokudo.annotators.cas_check.CASCheckAnnotationTypeExists.__init__`, `robokudo.annotators.cas_check.CASCheckOHExists.__init__` (+50 more)
- Intra-package callers: `robokudo/src/robokudo/annotators/annotation_writer.py:58 (AnnotationStorageWriter.__init__)`, `robokudo/src/robokudo/annotators/annotation_writer.py:128 (AnnotationPublisherWriter.__init__)`, `robokudo/src/robokudo/annotators/blur.py:70 (BlurAnnotator.__init__)`, `robokudo/src/robokudo/annotators/byte_track_annotator.py:41 (ByteTrackAnnotator.__init__)`, `robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py:37 (CameraViewpointVisualizer.__init__)`, `robokudo/src/robokudo/annotators/cas_check.py:54 (CASCheckFunc.__init__)` (+35 more)
- Test references: `test/robokudo_test/_perception_process.py:57 (FindsAnObjectInView.__init__)`, `test/robokudo_test/test_pipeline_world.py:21 (ReadsItsWorld.__init__)`, `test/robokudo_test/test_utils_decorators.py:19 (DummyTimerClass.__init__)`, `test/robokudo_test/test_utils_decorators.py:36 (DummyAnnotator.__init__)`, `test/robokudo_test/test_utils_error_handling.py:20 (DummyAnnotator.__init__)` (+1 more)

#### `BaseAnnotator.setup`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L156-L168`](../../../../../../robokudo/src/robokudo/annotators/core.py#L156-L168) (13 LOC)

```python
def setup(self, **kwargs: Any) -> bool
```

**Explanation:** Perform delayed initialization.

This method is called for initialization tasks after the constructor has been
called. Setup may run after the shared ROS node's executor has started. An
annotator may obtain that node with
`semantic_digital_twin.adapters.ros.node_registry.ROSNodeRegistry.get`
and create or use ROS entities on it. See `BaseAnnotator` for its
ownership contract.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `bool` — Returns `True`.

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Overrides: `Behaviour.setup`
- Overridden by: `robokudo.annotators.annotation_writer.AnnotationPublisherWriter.setup`, `robokudo.annotators.human_and_pose.HumanAndPoseAnnotator.setup`, `robokudo.annotators.query.QueryAnnotator.setup`, `robokudo.annotators.storage.StorageWriter.setup`, `robokudo.annotators.testing.FakeCollectionReaderAnnotator.setup`, `robokudo.annotators.yolo_annotator.YoloAnnotator.setup`, `robokudo.tree_components.query_based_task_scheduler.QueryBasedScheduler.setup`
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:311 (HumanAndPoseAnnotator.setup)`, `robokudo/src/robokudo/annotators/storage.py:99 (StorageWriter.setup)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:285 (YoloAnnotator.setup)`
- Test references: `test/robokudo_test/test_yolo/_black_wall_scene.py:80 (BlackWallScene.place_in_pipeline)`

#### `BaseAnnotator.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L170-L176`](../../../../../../robokudo/src/robokudo/annotators/core.py#L170-L176) (7 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize the annotator state.

Called when first tick is received and anytime status is not running.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.initialise`
- Overridden by: `robokudo.annotators.collection_reader.CollectionReaderAnnotator.initialise`, `robokudo.annotators.core.ThreadedAnnotator.initialise`, `robokudo.annotators.query.QueryAnnotator.initialise`, `robokudo.annotators.query.QueryReply.initialise`, `robokudo.annotators.testing.FailingAnnotator.initialise`, `robokudo.annotators.testing.FakeCollectionReaderAnnotator.initialise`, `robokudo.descriptors.analysis_engines.query_test.PrintNumbers.initialise`

#### `BaseAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L178-L186`](../../../../../../robokudo/src/robokudo/annotators/core.py#L178-L186) (9 LOC)

```python
def update(self) -> Status
```

**Explanation:** Update the annotator state.

Called every time the behavior is ticked.

**Returns:** `Status` — Status of the behavior after update

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`
- Overridden by: `robokudo.annotators.annotation_writer.AnnotationStorageWriter.update`, `robokudo.annotators.annotation_writer.AnnotationPublisherWriter.update`, `robokudo.annotators.blur.BlurAnnotator.update`, `robokudo.annotators.byte_track_annotator.ByteTrackAnnotator.update`, `robokudo.annotators.camera_viewpoint_visualizer.CameraViewpointVisualizer.update`, `robokudo.annotators.cas_check.CASCheckFunc.update`, `robokudo.annotators.cluster_color.ClusterColorAnnotator.update`, `robokudo.annotators.cluster_color_histogram.ClusterColorHistogramAnnotator.update` (+33 more)

#### `BaseAnnotator.terminate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L189-L200`](../../../../../../robokudo/src/robokudo/annotators/core.py#L189-L200) (12 LOC)

```python
@called_positionally
def terminate(self, new_status: Status) -> None
```

**Explanation:** Handle annotator termination.

Called whenever behavior switches to a non-RUNNING state.

**Parameters:**
- `new_status`: `Status` — New status of the behavior (SUCCESS, FAILURE, or INVALID)

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `Behaviour.terminate`
- Overridden by: `robokudo.annotators.core.ThreadedAnnotator.terminate`, `robokudo.annotators.testing.FakeCollectionReaderAnnotator.terminate`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1599 (MultiprocessedViewer3D.close)`

#### `BaseAnnotator.key_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L202-L208`](../../../../../../robokudo/src/robokudo/annotators/core.py#L202-L208) (7 LOC)

```python
def key_callback(self, *, key: int) -> None
```

**Explanation:** Handle keyboard input events.

**Parameters:**
- `key`: `int` — Key code of the pressed key

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.annotators.image_cluster_extractor.ImageClusterExtractor.key_callback`, `robokudo.annotators.image_preprocessor.ImagePreprocessorAnnotator.key_callback`
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:269 (CVVisualizer.handle_keycallback)`

#### `BaseAnnotator.mouse_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L210-L225`](../../../../../../robokudo/src/robokudo/annotators/core.py#L210-L225) (16 LOC)

```python
def mouse_callback(self, *, event: int, x: int, y: int, flags: int, param: int) -> None
```

**Explanation:** Handle mouse interaction events in the visualizer window.

**Parameters:**
- `event`: `int` — The event type (see cv2.EVENT_* constants)
- `x`: `int` — The x coordinate of the mouse click
- `y`: `int` — The y coordinate of the mouse click
- `flags`: `int` — Flags passed by OpenCV
- `param`: `int` — Parameters passed by OpenCV

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/cv_visualizer.py:135 (CVVisualizer.mouse_callback_cv)`

#### `BaseAnnotator.get_cas`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L227-L233`](../../../../../../robokudo/src/robokudo/annotators/core.py#L227-L233) (7 LOC)

```python
def get_cas(self) -> CAS
```

**Explanation:** Get the CAS from the parent RoboKudo pipeline.

**Returns:** `CAS` — The Common Analysis Structure (CAS) instance or None if not found

**Implementation Details:**
- Key calls: `self.get_parent_pipeline`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (148 sites) (cross-pkg: 0, intra-pkg: 148, dynamic: 0, tests: 58)
- Intra-package callers: `robokudo/src/robokudo/annotators/annotation_writer.py:75 (AnnotationStorageWriter.update)`, `robokudo/src/robokudo/annotators/annotation_writer.py:157 (AnnotationPublisherWriter.update)`, `robokudo/src/robokudo/annotators/blur.py:100 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/blur.py:101 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/byte_track_annotator.py:68 (ByteTrackAnnotator.update)`, `robokudo/src/robokudo/annotators/byte_track_annotator.py:163 (ByteTrackAnnotator.visualize)` (+142 more)
- Test references: `test/robokudo_test/_perception_process.py:61 (FindsAnObjectInView.update)`, `test/robokudo_test/test_filter_annotator.py:19 (test_filter_annotator_keeps_annotations_when_no_function_is_configured)`, `test/robokudo_test/test_filter_annotator.py:24 (test_filter_annotator_keeps_annotations_when_no_function_is_configured)`, `test/robokudo_test/test_filter_annotator.py:31 (test_filter_annotator_keeps_only_annotations_matching_configured_function)`, `test/robokudo_test/test_filter_annotator.py:39 (test_filter_annotator_keeps_only_annotations_matching_configured_function)` (+53 more)

#### `BaseAnnotator.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L236-L240`](../../../../../../robokudo/src/robokudo/annotators/core.py#L236-L240) (5 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** The world this annotator perceives into: the world of its pipeline.

**Returns:** `World` — Returns `self.get_parent_pipeline().world`.

**Implementation Details:**
- Key calls: `self.get_parent_pipeline`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (30 sites) (cross-pkg: 0, intra-pkg: 30, dynamic: 1, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/annotators/location.py:110 (LocationAnnotator.add_location_in_object_hypotheses)`, `robokudo/src/robokudo/annotators/location.py:146 (LocationAnnotator.compute)`, `robokudo/src/robokudo/annotators/region_filter.py:101 (RegionFilter.compute)`, `robokudo/src/robokudo/annotators/region_filter.py:143 (RegionFilter.compute)`, `robokudo/src/robokudo/annotators/static_object_detector.py:385 (StaticObjectDetectorAnnotator.update)`, `robokudo/src/robokudo/annotators/storage.py:131 (StorageWriter.update)` (+24 more)
- Test references: `test/robokudo_test/_perception_process.py:62 (FindsAnObjectInView.update)`, `test/robokudo_test/_perception_process.py:127 (put_pass_into_world)`, `test/robokudo_test/test_pipeline_world.py:63 (TestWorldOfAPipeline.test_nested_pipeline_perceives_into_the_world_of_the_outer_one)`, `test/robokudo_test/test_pipeline_world.py:79 (TestWorldOfAnAnnotator.test_annotator_perceives_into_the_world_of_its_pipeline)`, `test/robokudo_test/test_pipeline_world.py:90 (TestWorldOfAnAnnotator.test_annotator_below_a_sequence_perceives_into_the_world_of_its_pipeline)` (+4 more)

#### `BaseAnnotator.get_parent_pipeline`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L242-L248`](../../../../../../robokudo/src/robokudo/annotators/core.py#L242-L248) (7 LOC)

```python
def get_parent_pipeline(self) -> robokudo.pipeline.Pipeline | None
```

**Explanation:** Get the pipeline containing this annotator.

**Returns:** `robokudo.pipeline.Pipeline | None` — The parent pipeline instance or None if not found

**Implementation Details:**
- Key calls: `find_parent_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/collection_reader.py:124 (CollectionReaderAnnotator.update)`, `robokudo/src/robokudo/annotators/core.py:233 (BaseAnnotator.get_cas)`, `robokudo/src/robokudo/annotators/core.py:240 (BaseAnnotator.world)`, `robokudo/src/robokudo/annotators/core.py:262 (BaseAnnotator.get_annotator_outputs)`, `robokudo/src/robokudo/annotators/core.py:298 (BaseAnnotator.add_self_to_annotator_output_struct)`, `robokudo/src/robokudo/annotators/vis.py:57 (Redraw.update)`
- Test references: `test/robokudo_test/test_foundation_pose.py:261 (FlatSurfaceScene.next_frame)`

#### `BaseAnnotator.get_annotator_outputs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L250-L265`](../../../../../../robokudo/src/robokudo/annotators/core.py#L250-L265) (16 LOC)

```python
def get_annotator_outputs(self) -> AnnotatorOutputs
```

**Explanation:** Get the outputs container for all annotators in the current pipeline.

**Returns:** `AnnotatorOutputs` — Container for all annotator outputs in the pipeline

**Implementation Details:**
- Key calls: `self.get_parent_pipeline`, `blackboard.get`, `Blackboard`
- Raises: `InvalidAnalysisData` (If output container types are invalid)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:277 (BaseAnnotator.get_annotator_output_struct)`, `robokudo/src/robokudo/annotators/core.py:285 (BaseAnnotator.get_annotator_output_struct)`

#### `BaseAnnotator.get_annotator_output_struct`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L267-L285`](../../../../../../robokudo/src/robokudo/annotators/core.py#L267-L285) (19 LOC)

```python
def get_annotator_output_struct(self) -> AnnotatorOutputStruct
```

**Explanation:** Get the output structure for this specific annotator.

Dynamically adds the annotator to the output structure if not already present.

**Returns:** `AnnotatorOutputStruct` — Output structure for this annotator

**Implementation Details:**
- Key calls: `self.get_annotator_outputs`, `logger.debug`, `self.add_self_to_annotator_output_struct`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (51 sites) (cross-pkg: 0, intra-pkg: 51, dynamic: 0, tests: 7)
- Intra-package callers: `robokudo/src/robokudo/annotators/blur.py:123 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/blur.py:124 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/byte_track_annotator.py:187 (ByteTrackAnnotator.visualize)`, `robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py:72 (CameraViewpointVisualizer.update)`, `robokudo/src/robokudo/annotators/cluster_color.py:393 (ClusterColorAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_color.py:394 (ClusterColorAnnotator.update)` (+45 more)
- Test references: `test/robokudo_test/test_foundation_pose.py:1032 (test_posed_objects_are_drawn_and_named_in_the_3d_view)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:258 (test_detect_objects_creates_classified_hypotheses_without_publishing)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:600 (test_visualization_shows_detections_drawn_by_model)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:611 (test_visualization_shows_point_clouds_of_hypotheses)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:623 (test_visualization_without_depth_shows_no_point_clouds)` (+2 more)

#### `BaseAnnotator.add_self_to_annotator_output_struct`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L287-L299`](../../../../../../robokudo/src/robokudo/annotators/core.py#L287-L299) (13 LOC)

```python
def add_self_to_annotator_output_struct(self) -> None
```

**Explanation:** Add this annotator to the output structure.

Called when the annotator is not yet present in the output structure.

**Returns:** `None`

**Implementation Details:**
- Key calls: `annotator_output_pipeline_map_buffer.map[self.get_parent_pipeline().name].init_annotator`, `self.get_parent_pipeline`, `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:284 (BaseAnnotator.get_annotator_output_struct)`

#### `BaseAnnotator.get_class_name`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L302-L307`](../../../../../../robokudo/src/robokudo/annotators/core.py#L302-L307) (6 LOC)

```python
@classmethod
def get_class_name(cls) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The name of this annotator's class, which annotations record as their source. Unlike `name`, it cannot be customized per instance.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (26 sites) (cross-pkg: 0, intra-pkg: 26, dynamic: 0, tests: 18)
- Intra-package callers: `robokudo/src/robokudo/annotators/clip_annotator.py:193 (CLIPAnnotator.classify)`, `robokudo/src/robokudo/annotators/cluster_color.py:479 (ClusterColorAnnotator.create_color_annotations)`, `robokudo/src/robokudo/annotators/cluster_pose_bb.py:288 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_pose_bb.py:269 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_pose_pca.py:140 (ClusterPosePCAAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_position.py:163 (ClusterPositionAnnotator.position_annotation_from_centroid)` (+20 more)
- Test references: `test/robokudo_test/test_annotation_source.py:104 (test_class_name_is_readable_from_annotator_class)`, `test/robokudo_test/test_annotation_source.py:115 (test_class_name_ignores_custom_annotator_name)`, `test/robokudo_test/test_annotation_source.py:135 (test_static_object_detector_classification_names_detector_class)`, `test/robokudo_test/test_annotation_source.py:165 (test_renamed_cluster_color_annotator_names_its_class)`, `test/robokudo_test/test_annotation_source.py:191 (test_renamed_shape_estimator_names_its_class)` (+13 more)

#### `BaseAnnotator.get_data_from_analysis_scope`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L309-L359`](../../../../../../robokudo/src/robokudo/annotators/core.py#L309-L359) (51 LOC)

```python
def get_data_from_analysis_scope(self, *, analysis_scope: list[str | type]) -> dict[str | type, Any]
```

**Explanation:** Resolves a heterogeneous `analysis_scope` list containing `CASViews` string identifiers and/or `Annotation` subclasses into a dictionary mapping each entry to its retrieved CAS view or filtered annotation list. Warns on unrecognized view strings, logs errors for unsupported types, and raises `EmptyAnalysisScope` if no entries resolve to valid data.

**Contract (Docstring):** Look up data to analyze based on a list of Types or String constants.

Retrieves data from the CAS based on specified types or CASView constants.
Can be used to analyze data at different levels (Scene, ObjectHypothesis, etc.)
based on the current perception task context.

Example::

    get_data_from_analysis_scope([CASViews.COLOR_IMAGE])
    =>
    {
        CASViews.COLOR_IMAGE : numpy.array([.. image data...])
    }

    get_data_from_analysis_scope([robokudo.types.scene.ObjectHypothesis])
    =>
    {
        robokudo.types.scene.ObjectHypothesis : [ObjectHypothesis1, ... ObjectHypothesisN]
    }

**Parameters:**
- `analysis_scope`: `list[str | type]` — List of data types to target (CASView attributes or Annotation subclasses)

**Returns:** `dict[str | type, Any]` — Dict mapping requested types to corresponding data

**Implementation Details:**
- Key calls: `len`, `EmptyAnalysisScope`, `isinstance`, `logger.warning`, `self.get_cas().get`, `self.get_cas`, `issubclass`, `self.get_cas().filter_annotations_by_type`, `logger.error`
- Raises: `EmptyAnalysisScope`; `ValueError` (If result would be empty)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/testing.py:357 (ScopedAnnotator.update)`

#### `BaseAnnotator.init_time_recording`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L361-L366`](../../../../../../robokudo/src/robokudo/annotators/core.py#L361-L366) (6 LOC)

```python
def init_time_recording(self) -> None
```

**Explanation:** Initialize the time recording dictionary for performance measurement.

**Returns:** `None`

**Implementation Details:**
- Key calls: `hasattr`, `setattr`, `defaultdict`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BaseAnnotator.set_time_recording`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L368-L376`](../../../../../../robokudo/src/robokudo/annotators/core.py#L368-L376) (9 LOC)

```python
def set_time_recording(self, *, value: float, func: str='update') -> None
```

**Explanation:** Record timing information for a function.

**Parameters:**
- `value`: `float` — The timing value to record
- `func`: `str` = `'update'` — The function name to associate with the timing

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BaseAnnotator.shall_publish_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L380-L389`](../../../../../../robokudo/src/robokudo/annotators/core.py#L380-L389) (10 LOC)

```python
def shall_publish_variables(self) -> bool
```

**Explanation:** Check if variables should be published based on descriptor settings.

**Returns:** `bool` — True if variables should be published, False otherwise

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:397 (BaseAnnotator.setup_published_variables)`, `robokudo/src/robokudo/annotators/core.py:436 (BaseAnnotator.publish_variables)`

#### `BaseAnnotator.setup_published_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L391-L404`](../../../../../../robokudo/src/robokudo/annotators/core.py#L391-L404) (14 LOC)

```python
def setup_published_variables(self) -> None
```

**Explanation:** Setup the ROS Publisher and internal data structure if data shall be published.

**Returns:** `None` — None

**Implementation Details:**
- Mutates state: `self.published_variables`, `self.variable_publisher`
- Key calls: `self.shall_publish_variables`, `self.create_publisher`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:438 (BaseAnnotator.publish_variables)`

#### `BaseAnnotator.update_published_variable`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L406-L415`](../../../../../../robokudo/src/robokudo/annotators/core.py#L406-L415) (10 LOC)

```python
def update_published_variable(self, *, name: str, value: float) -> None
```

**Explanation:** Store a value that shall be published whenever self.publish_variables() is
called.

**Parameters:**
- `name`: `str` — Identifier of the variable
- `value`: `float` — The actual value (must be a float)

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.setup_done_for_published_variables`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BaseAnnotator.setup_done_for_published_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L417-L425`](../../../../../../robokudo/src/robokudo/annotators/core.py#L417-L425) (9 LOC)

```python
def setup_done_for_published_variables(self) -> bool
```

**Explanation:** Check if variable publishing setup is complete.

**Returns:** `bool` — True if setup is complete, False otherwise

**Implementation Details:**
- Key calls: `hasattr`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:414 (BaseAnnotator.update_published_variable)`, `robokudo/src/robokudo/annotators/core.py:437 (BaseAnnotator.publish_variables)`

#### `BaseAnnotator.publish_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L427-L452`](../../../../../../robokudo/src/robokudo/annotators/core.py#L427-L452) (26 LOC)

```python
def publish_variables(self) -> None
```

**Explanation:** Publishes accumulated diagnostic scalar metrics from `self.published_variables` as a ROS 2 `sensor_msgs.msg.JointState` message stamped with the current `CameraObservation.timestamp_nanoseconds`. Only executes when `self.shall_publish_variables()` is `True`, lazily initializing the ROS publisher via `setup_published_variables()` on first call; typically invoked automatically via the `@publish_variables` decorator.

**Contract (Docstring):** Publish all collected variable updates at once.

Use this function as a decorator (i.e. @robokudo.utils.decorators.publish_variables) on your update or
compute method to automatically publish variables whenever the method is returning.

This method will only work if you've set self.publish_variables = True in the Descriptor of your Annotator

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.shall_publish_variables`, `self.setup_done_for_published_variables`, `self.setup_published_variables`, `JointState`, `self.get_cas().require_camera_observation`, `self.get_cas`, `Time(nanoseconds=timestamp_nanoseconds).to_msg`, `Time`, `self.published_variables.items`, `msg.name.append` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/decorators.py:111 (publish_variables.wrapper)`

### Class `BaseAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/core.py:L73-L134`](../../../../../../robokudo/src/robokudo/annotators/core.py#L73-L134) | **Class references:** 0 prod, 0 test

Configuration descriptor for annotator parameters and capabilities.

This class defines the structure for specifying annotator parameters and
capabilities.

#### `BaseAnnotator.Descriptor.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L108-L134`](../../../../../../robokudo/src/robokudo/annotators/core.py#L108-L134) (27 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Instantiates `self.parameters` and `self.capabilities` on an annotator descriptor while monkey-patching `__getattr__` on the descriptor's `Parameters` class so any attribute lookup starting with `"global_"` transparently resolves against `AnnotatorPredefinedParameters`. Unknown non-global parameter names raise `AttributeError`.

**Contract (Docstring):** Initialize the descriptor with parameters and capabilities.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.capabilities`, `self.parameters`
- Key calls: `self.Capabilities`, `param_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `robokudo.annotators.collection_reader.CollectionReaderAnnotator.Descriptor.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/core.py:149 (BaseAnnotator.__init__)`

##### `BaseAnnotator.Descriptor.__init__.<locals>.get_attr_with_predefined_parameters`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L115-L129`](../../../../../../robokudo/src/robokudo/annotators/core.py#L115-L129) (15 LOC)

```python
def get_attr_with_predefined_parameters(self, name: str) -> Any
```

**Explanation:** Custom attribute getter for accessing global parameters.

**Parameters:**
- `name`: `str` — Name of the parameter to access

**Returns:** `Any` — Value of the global parameter

**Implementation Details:**
- Key calls: `name.startswith`, `getattr`, `AttributeError`
- Raises: `AttributeError` (If parameter name is unknown)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `__init__` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `BaseAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/core.py:L81-L88`](../../../../../../robokudo/src/robokudo/annotators/core.py#L81-L88) | **Class references:** 0 prod, 0 test

Container for annotator parameters.

Subclasses declare the parameters of their annotation operation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BaseAnnotator.Descriptor.Capabilities`

**Source:** [`robokudo/src/robokudo/annotators/core.py:L90-L106`](../../../../../../robokudo/src/robokudo/annotators/core.py#L90-L106) | **Class references:** 0 prod, 0 test

Defines the input and output capabilities of an annotator.

#### `BaseAnnotator.Descriptor.Capabilities.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L95-L106`](../../../../../../robokudo/src/robokudo/annotators/core.py#L95-L106) (12 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize capabilities with empty input/output definitions.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.inputs`, `self.outputs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/core.py:149 (BaseAnnotator.__init__)`

### Class `Worker`

**Source:** [`robokudo/src/robokudo/annotators/core.py:L456-L497`](../../../../../../robokudo/src/robokudo/annotators/core.py#L456-L497) | **Bases:** `object` | **Class references:** 3 prod, 2 test

Worker class for executing functions asynchronously.

This class provides a way to run functions in a separate thread and optionally
execute a callback when the function completes.

#### `Worker.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L464-L473`](../../../../../../robokudo/src/robokudo/annotators/core.py#L464-L473) (10 LOC)

```python
def __init__(self, fn: Callable, args: tuple=()) -> None
```

**Explanation:** Initialize the worker.

**Parameters:**
- `fn`: `Callable` — The function to execute
- `args`: `tuple` = `()` — Arguments to pass to the function

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._args`, `self._fn`, `self.future`
- Key calls: `Future`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/core.py:149 (BaseAnnotator.__init__)`

#### `Worker.start`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/annotators/core.py:L475-L485`](../../../../../../robokudo/src/robokudo/annotators/core.py#L475-L485) (11 LOC)

```python
def start(self, *, callback: Callable | None=None) -> threading.Thread
```

**Explanation:** Start executing the function in a separate thread.

**Parameters:**
- `callback`: `Callable | None` = `None` — Function to call when execution completes

**Returns:** `threading.Thread` — Returns `thread`.

**Implementation Details:**
- Mutates state: `self._callback`
- Key calls: `thread.start`, `threading.Thread`, `self.future.set_running_or_notify_cancel`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_cas_color2depth_ratio.py:79 (test_sift_worker_missing_ratio_returns_failure)`

#### `Worker.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L487-L497`](../../../../../../robokudo/src/robokudo/annotators/core.py#L487-L497) (11 LOC)

```python
def run(self) -> None
```

**Explanation:** Execute the function and store its result in the future object.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._callback`, `self.future.result`, `self.future.set_result`, `self._fn`, `self.future.set_exception`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:483 (Worker.start)`

### Class `ThreadedAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/core.py:L500-L597`](../../../../../../robokudo/src/robokudo/annotators/core.py#L500-L597) | **Bases:** `BaseAnnotator` | **Class references:** 31 prod, 2 test

Base class for annotators that perform long-running operations.

This class extends BaseAnnotator to support operations that should not block the
main thread. It provides functionality to run computations asynchronously and handle
their results.

#### `ThreadedAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L509-L524`](../../../../../../robokudo/src/robokudo/annotators/core.py#L509-L524) (16 LOC)

```python
def __init__(self, name: str='ThreadedAnnotator', descriptor: BaseAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the ThreadedAnnotator.

**Parameters:**
- `name`: `str` = `'ThreadedAnnotator'` — Name of the annotator instance
- `descriptor`: `BaseAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.compute_worker`, `self.compute_worker_started`, `self.compute_worker_thread`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (17 sites) (cross-pkg: 0, intra-pkg: 17, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Overridden by: `robokudo.annotators.clip_annotator.CLIPAnnotator.__init__`, `robokudo.annotators.human_and_pose.HumanAndPoseAnnotator.__init__`, `robokudo.annotators.icp_pose_refinement.ICPPoseRefinementAnnotator.__init__`, `robokudo.annotators.location.LocationAnnotator.__init__`, `robokudo.annotators.plane.PlaneAnnotator.__init__`, `robokudo.annotators.pointcloud_cluster_extractor.PointCloudClusterExtractor.__init__`, `robokudo.annotators.pointcloud_cluster_extractor.NaivePointCloudClusterExtractor.__init__`, `robokudo.annotators.region_filter.RegionFilter.__init__` (+7 more)
- Intra-package callers: `robokudo/src/robokudo/annotators/clip_annotator.py:76 (CLIPAnnotator.__init__)`, `robokudo/src/robokudo/annotators/foundation_pose.py:835 (FoundationPoseAnnotator.__post_init__)`, `robokudo/src/robokudo/annotators/human_and_pose.py:290 (HumanAndPoseAnnotator.__init__)`, `robokudo/src/robokudo/annotators/icp_pose_refinement.py:94 (ICPPoseRefinementAnnotator.__init__)`, `robokudo/src/robokudo/annotators/location.py:87 (LocationAnnotator.__init__)`, `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:185 (OpenVocabularyObjectDetectionAnnotator.__post_init__)` (+11 more)

#### `ThreadedAnnotator.initialise`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L526-L533`](../../../../../../robokudo/src/robokudo/annotators/core.py#L526-L533) (8 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize the annotator state.

Called when first tick is received and anytime status is not running.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.compute_worker`
- Key calls: `Worker`, `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.initialise`, `Behaviour.initialise`
- Overridden by: `robokudo.annotators.testing.FailingAnnotator.initialise`
- Intra-package callers: `robokudo/src/robokudo/annotators/testing.py:162 (FailingAnnotator.initialise)`

#### `ThreadedAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L535-L566`](../../../../../../robokudo/src/robokudo/annotators/core.py#L535-L566) (32 LOC)

```python
def update(self) -> Status
```

**Explanation:** Coordinates non-blocking execution of `self.compute` across behavior-tree ticks using a background `Worker` thread and its `Future`. Launches the worker on the first tick and returns `Status.RUNNING` while `future.running()` is true; once finished, joins the worker thread, resets `compute_worker_started`, extracts and returns `future.result()` (defaulting to `Status.SUCCESS` with an error log if `compute` returned `None`).

**Contract (Docstring):** Update the annotator state.

Manages the asynchronous computation and returns appropriate status:
- RUNNING if computation is ongoing
- SUCCESS/FAILURE based on computation result
- INVALID if computation failed with an exception

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Mutates state: `self.compute_worker`, `self.compute_worker_started`, `self.compute_worker_thread`
- Key calls: `logger.error`, `self.compute_worker.future.result`, `self.compute_worker_thread.join`, `self.compute_worker.future.running`, `Worker`, `self.compute_worker.start`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

#### `ThreadedAnnotator.compute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L568-L582`](../../../../../../robokudo/src/robokudo/annotators/core.py#L568-L582) (15 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Perform the main computation of the annotator.

This method should be overridden by subclasses to implement the actual
computation logic.

**Returns:** `Status` — Returns `Status.SUCCESS`.

**Implementation Details:**
- Key calls: `logger.debug`, `time.sleep`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `robokudo.annotators.foundation_pose.FoundationPoseAnnotator.compute`, `robokudo.annotators.human_and_pose.HumanAndPoseAnnotator.compute`, `robokudo.annotators.icp_pose_refinement.ICPPoseRefinementAnnotator.compute`, `robokudo.annotators.location.LocationAnnotator.compute`, `robokudo.annotators.open_vocabulary_object_detection_annotator.OpenVocabularyObjectDetectionAnnotator.compute`, `robokudo.annotators.plane.PlaneAnnotator.compute`, `robokudo.annotators.pointcloud_cluster_extractor.PointCloudClusterExtractor.compute`, `robokudo.annotators.pointcloud_cluster_extractor.NaivePointCloudClusterExtractor.compute` (+9 more)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:533 (ThreadedAnnotator.initialise)`, `robokudo/src/robokudo/annotators/core.py:550 (ThreadedAnnotator.update)`

#### `ThreadedAnnotator.terminate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/core.py:L585-L597`](../../../../../../robokudo/src/robokudo/annotators/core.py#L585-L597) (13 LOC)

```python
@called_positionally
def terminate(self, new_status: Status) -> None
```

**Explanation:** Handle annotator termination.

Called whenever behavior switches to !RUNNING state. new_status can be SUCCESS,
FAILURE, or INVALID

**Parameters:**
- `new_status`: `Status` — New status of the behavior (SUCCESS, FAILURE, or INVALID)

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.terminate`, `Behaviour.terminate`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/vis/multiprocessed_o3d_visualizer.py:1599 (MultiprocessedViewer3D.close)`
