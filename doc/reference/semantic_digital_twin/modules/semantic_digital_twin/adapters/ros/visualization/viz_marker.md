[Master Index](../../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.visualization.viz_marker`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py) (309 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `VizMarkerPublisher`, `ShapeSource`, and `RvizLoadableMeshes` (splitting high-face-count meshes to work around RViz's 16-bit index bug) to publish full `World` body and region geometry to RViz.

## Contents

- **Classes:** [`ShapeSource`](#class-shapesource) (0 methods), [`RvizLoadableMeshes`](#class-rvizloadablemeshes) (3 methods), [`VizMarkerPublisher`](#class-vizmarkerpublisher) (7 methods)

## Classes

### Class `ShapeSource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L28-L46`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L28-L46) | **Bases:** `Enum` | **Class references:** 7 prod, 4 test

Enum to specify which shapes to use for visualization.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RvizLoadableMeshes`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L50-L112`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L50-L112) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Replaces each mesh RViz cannot load with parts it can.

RViz counts the faces of a mesh with fewer than 65536 vertices with a 16 bit counter
(ros2/rviz#1913), so it crashes on such a mesh with more faces.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `part_filenames` | `dict[str, list[str]]` | `field(default_factory=dict)` | The files of the parts of every mesh file looked at so far, by the mesh's file name, empty for a mesh RViz loads as it is. |

#### `RvizLoadableMeshes.largest_16_bit_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L65-L70`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L65-L70) (6 LOC)

```python
@classproperty
def largest_16_bit_count(cls) -> int
```

**Explanation:** Class-level property returning `2 ** 16 - 1`.

**Returns:** `int` — The most vertices a mesh RViz gives 16 bit indices can have, and the most faces RViz counts in such a mesh.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:104 (RvizLoadableMeshes._part_filenames)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:102 (RvizLoadableMeshes._part_filenames)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:101 (RvizLoadableMeshes._part_filenames)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:529 (test_no_marker_mesh_has_more_faces_than_rviz_counts_with_16_bits)`

#### `RvizLoadableMeshes.loadable_shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L72-L85`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L72-L85) (14 LOC)

```python
def loadable_shapes(self, *, shapes: list[Shape]) -> list[Shape]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `shapes`: `list[Shape]` — The shapes to show.

**Returns:** `list[Shape]` — `shapes`, with every mesh RViz cannot load replaced by its parts, each keeping the mesh's origin, scale, color and texture.

**Implementation Details:**
- Key calls: `isinstance`, `self._part_filenames`, `loadable.append`, `loadable.extend`, `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:298 (VizMarkerPublisher._add_markers_for_shapes)`

#### `RvizLoadableMeshes._part_filenames`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L87-L112`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L87-L112) (26 LOC)

```python
def _part_filenames(self, *, mesh: Mesh) -> list[str]
```

**Explanation:** Checks whether a `Mesh`'s stored file triggers RViz/Ogre's 16-bit index bug (`face_count > largest_16_bit_count` while `len(vertices) <= largest_16_bit_count`) and, if so, splits faces into submeshes with at most `largest_16_bit_count` faces and caches the temporary submesh filenames by `mesh.filename`.

**Parameters:**
- `mesh`: `Mesh` — The mesh to split.

**Returns:** `list[str]` — The files of the parts of `mesh`, each with at most `largest_16_bit_count` faces, or none if RViz loads it as it is.

**Implementation Details:**
- Key calls: `len`, `math.ceil`, `Mesh.from_trimesh`, `stored_mesh.submesh`, `np.array_split`, `np.arange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:80 (RvizLoadableMeshes.loadable_shapes)`

### Class `VizMarkerPublisher`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L116-L309`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L116-L309) | **Bases:** `ModelChangeCallback`, `HasROS2Node` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 32 prod, 46 test

Publishes the world model as a visualization marker.

Markers are stamped with, and namespaced by, the frame names the world's tf
publisher hands out, so equally named bodies are told apart the same way in both.
> **Warning:** Relies on the tf tree to correctly position the markers.
> **Warning:** To see something in Rviz you must:
    1. add a MarkerArray plugin,
    2. set the current topic name,
    3. set DurabilityPolicy.TRANSIENT_LOCAL,
    4. make sure that the fixed frame is the tf root.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | `'/semworld/viz_marker'` | The name of the topic to which the Visualization Marker should be published. |
| `shape_source` | `ShapeSource` | `field(kw_only=True, default=ShapeSource.VISUAL_WITH_COLLISION_BACKUP)` | Which shapes to use for each body |
| `alpha` | `float` | `field(kw_only=True, default=1.0)` | Marker transparency in [0.0, 1.0]. 0.0 is fully transparent. |
| `region_alpha` | `float` | `field(kw_only=True, default=0.2)` | Marker transparency forced onto every Region marker, in [0.0, 1.0]. Regions are always rendered at this alpha, regardless of the color their shapes were assigned. |
| `markers` | `MarkerArray` | `field(init=False, default_factory=MarkerArray)` | Maker message to be published. |
| `qos_profile` | `QoSProfile` | `field(default_factory=lambda: QoSProfile(depth=10, durability=DurabilityPolicy.TRANSIENT_LOCAL))` | QoS profile for the publisher. |
| `tf_publisher` | `TFPublisher \| None` | `field(default=None, kw_only=True)` | The publisher of the tf tree the markers are positioned in.  Defaults to whatever already publishes the tf tree of the world, and to a publisher started here while nothing does. |
| `_collision_publisher` | `CollisionVisualizationMarkerPublisher \| None` | `field(init=False, default=None)` | Reference to a collision marker publisher created by this class. |
| `_started_tf_publisher` | `TFPublisher \| None` | `field(init=False, default=None)` | The tf publisher started here, which is therefore stopped here as well.  Stays empty for a publisher that was given or that already published the tf tree of the world, since those outlive this one. |
| `_publisher` | `Publisher` | `field(init=False)` | The ROS publisher for the marker. |
| `_rviz_loadable_meshes` | `RvizLoadableMeshes` | `field(init=False, default_factory=RvizLoadableMeshes)` | The parts RViz can load of the meshes published so far. |

#### `VizMarkerPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L197-L210`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L197-L210) (14 LOC)

```python
def __post_init__(self)
```

**Explanation:** Registers on world model changes via `super().__post_init__()`, finds or spawns a `TFPublisher` via `_tf_publisher_of_world()`, creates the `MarkerArray` publisher, triggers an initial `notify_model_change()` to publish all bodies and regions, and logs the fixed frame.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.publisher`, `self.tf_publisher`
- Key calls: `time.sleep`, `logger.info`, `self.notify_model_change`, `self.node.create_publisher`, `self._tf_publisher_of_world`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `VizMarkerPublisher._tf_publisher_of_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L212-L227`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L212-L227) (16 LOC)

```python
def _tf_publisher_of_world(self) -> TFPublisher
```

**Explanation:** Implementation defined in source.

**Returns:** `TFPublisher` — the publisher of the world's tf tree, started here while nothing publishes it.

**Implementation Details:**
- Mutates state: `self._started_tf_publisher`
- Key calls: `TFPublisher`, `len`, `WorldHasMultipleTfPublishersError`, `TFPublisher.all_callbacks_of_this_type_from_world`
- Raises: `WorldHasMultipleTfPublishersError` (If several publishers publish the tf tree of the world.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:201 (VizMarkerPublisher.__post_init__)`

#### `VizMarkerPublisher.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L229-L240`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L229-L240) (12 LOC)

```python
def stop(self)
```

**Explanation:** Stops any attached `_collision_publisher` and any `_started_tf_publisher` created by this instance, then deregisters from the world via `super().stop()`. Actively called across `cramph`, `giskardpy`, `robokudo`, and `experiments`.

**Contract (Docstring):** Deregister this publisher and stop the publishers it started.

Anything left running publishes on a node that may already be gone, and a world
outliving this publisher would keep notifying it.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().stop`, `super`, `self._started_tf_publisher.stop`, `self._collision_publisher.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.stop`, `semantic_digital_twin.callbacks.callback.Callback.stop`
- Cross-package callers: `cramph/src/cramph/visualization.py:197 (RvizVisualization._stop_publisher)`, `experiments/src/experiments/sage_10k/sage10k_demo.py:69 (run_demo)`, `giskardpy/src/giskardpy/middleware/ros2/giskard.py:389 (Giskard.close_world_model_ros_interface)`, `robokudo/src/robokudo/process.py:288 (RoboKudo.close)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:433 (test_a_stopped_marker_publisher_is_no_longer_notified)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:442 (test_stopping_the_marker_publisher_stops_the_tf_publisher_it_started)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:452 (test_stopping_the_marker_publisher_keeps_the_tf_publisher_it_was_given)`

#### `VizMarkerPublisher.with_collision_visualization`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L242-L250`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L242-L250) (9 LOC)

```python
def with_collision_visualization(self, **kwargs)
```

**Explanation:** Attaches and starts a companion `CollisionVisualizationMarkerPublisher` on `self.node` and `self._world` (forwarding `**kwargs`) to visualize closest-point collision contacts alongside world geometry markers.

**Contract (Docstring):** Launches a publisher for closest-points collision results alongside the VizMarkerPublisher.

**Parameters:**
- `**kwargs` — Forwarded to `CollisionVisualizationMarkerPublisher`.

**Implementation Details:**
- Mutates state: `self._collision_publisher`
- Key calls: `CollisionVisualizationMarkerPublisher`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `cramph/src/cramph/visualization.py:169 (RvizVisualization._start)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:795 (test_avoid_self_collision_with_l_arm)`, `test/semantic_digital_twin_test/test_ros/test_collision_viz_marker.py:175 (test_with_collision_visualization_wires_consumer)`

#### `VizMarkerPublisher._select_shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L252-L259`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L252-L259) (8 LOC)

```python
def _select_shapes(self, body)
```

**Explanation:** Returns the shapes to visualize for `body` according to `self.shape_source` (`VISUAL_ONLY`, `COLLISION_ONLY`, or `VISUAL_WITH_COLLISION_BACKUP`), raising `ValueError` for unknown enum values.

**Parameters:**
- `body`

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:266 (VizMarkerPublisher.on_model_change)`

#### `VizMarkerPublisher.on_model_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L261-L279`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L261-L279) (19 LOC)

```python
def on_model_change(self, **kwargs)
```

**Explanation:** Rebuilds `self.markers` as a fresh `MarkerArray` across all `world.bodies` (using `_select_shapes`) and `world.regions` (with `self.region_alpha`) using TF frame names from `self.tf_publisher`, and publishes it on `self.publisher`.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Mutates state: `self.markers`
- Key calls: `self.publisher.publish`, `self._add_markers_for_shapes`, `frame_names.assign`, `self._select_shapes`, `MarkerArray`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`
- Cross-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:201 (_start_rviz_publisher)`

#### `VizMarkerPublisher._add_markers_for_shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:L281-L309`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py#L281-L309) (29 LOC)

```python
def _add_markers_for_shapes(self, *, shapes: list[Shape], marker_ns: str, frame_names: TfFrameNames, force_alpha: float | None=None) -> None
```

**Explanation:** Splits RViz-incompatible meshes via `_rviz_loadable_meshes.loadable_shapes`, converts each `Shape` to a ROS `Marker` via `SemDTToRos2Converter.convert`, assigns `frame_id`, transparency (`force_alpha` or `self.alpha`), `frame_locked=True`, sequential `id`, and `marker_ns`, and appends to `self.markers`.

**Contract (Docstring):** Adds a marker for every shape to `markers`, a mesh RViz cannot load as one
marker per part it can.

**Parameters:**
- `shapes`: `list[Shape]` — The shapes to add markers for.
- `marker_ns`: `str` — The namespace of the markers.
- `frame_names`: `TfFrameNames` — The tf frame names the markers are positioned in.
- `force_alpha`: `float | None` = `None` — The transparency of every marker, instead of the shapes' own.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `SemDTToRos2Converter.convert`, `frame_names.assign`, `self.markers.markers.append`, `self._rviz_loadable_meshes.loadable_shapes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:265 (VizMarkerPublisher.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:272 (VizMarkerPublisher.on_model_change)`
