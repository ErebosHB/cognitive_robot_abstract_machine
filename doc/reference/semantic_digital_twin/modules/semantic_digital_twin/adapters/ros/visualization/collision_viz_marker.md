[Master Index](../../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.visualization.collision_viz_marker`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py) (342 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CollisionVisualizationMarkerPublisher`, `ClassifiedContact`, and `ContactProximity` to publish closest-point collision segments (`LINE_LIST`) and distance text labels to RViz as a `CollisionManager` consumer.

## Contents

- **Classes:** [`ContactProximity`](#class-contactproximity) (1 methods), [`ClassifiedContact`](#class-classifiedcontact) (2 methods), [`CollisionVisualizationMarkerPublisher`](#class-collisionvisualizationmarkerpublisher) (11 methods)

## Classes

### Class `ContactProximity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L29-L59`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L29-L59) | **Bases:** `IntEnum` | **Class references:** 6 prod, 5 test

How close the bodies of a contact are relative to the distances of their collision
rule.

#### `ContactProximity.color`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L51-L59`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L51-L59) (9 LOC)

```python
@property
def color(self) -> ColorRGBA
```

**Explanation:** Computes and returns the `color` value via `ColorRGBA`.

**Returns:** `ColorRGBA` — The color a contact in this situation is drawn with.

**Implementation Details:**
- Key calls: `ColorRGBA`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:318 (CollisionVisualizationMarkerPublisher._build_label_marker)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_collision_viz_marker.py:107 (test_color_yellow_when_inside_buffer_zone)`, `test/semantic_digital_twin_test/test_ros/test_collision_viz_marker.py:128 (test_color_red_when_violated)`, `test/semantic_digital_twin_test/test_ros/test_collision_viz_marker.py:129 (test_color_red_when_violated)`, `test/semantic_digital_twin_test/test_ros/test_collision_viz_marker.py:235 (test_label_is_colored_like_the_contact_it_names)`

### Class `ClassifiedContact`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L63-L96`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L63-L96) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

A contact together with how close its bodies are relative to their collision rule.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `contact` | `ClosestPoints` | *(required)* | The closest points reported for the checked body pair. |
| `proximity` | `ContactProximity` | *(required)* | How close the bodies of the contact are. |

#### `ClassifiedContact.label`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L79-L87`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L79-L87) (9 LOC)

```python
@property
def label(self) -> str
```

**Explanation:** Read-only property returning `f'{self.contact.body_a.name}\n{self.contact.body_b.name}\n{self.contact.distance:.3f}'`.

**Returns:** `str` — The names of both bodies and their distance, one per line.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 11, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:316 (CollisionVisualizationMarkerPublisher._build_label_marker)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:322 (plot_runs)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:335 (plot_runs)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:356 (assert_every_goal_reached)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:345 (test_compile_collects_the_spatial_debug_expressions_of_each_node)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:811 (test_executor_with_motion_control_publishes_the_running_tasks)` (+2 more)

#### `ClassifiedContact.root_P_midpoint`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L90-L96`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L90-L96) (7 LOC)

```python
@property
def root_P_midpoint(self) -> np.ndarray
```

**Explanation:** Read-only property returning `(self.contact.root_P_point_on_body_a + self.contact.root_P_point_on_body_b) / 2`.

**Returns:** `np.ndarray` — The point halfway between the closest points, in the world root frame.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:319 (CollisionVisualizationMarkerPublisher._build_label_marker)`

### Class `CollisionVisualizationMarkerPublisher`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L103-L342`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L103-L342) | **Bases:** `CollisionConsumer`, `HasROS2Node` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 15 test

Publishes the closest-points results of collision checks as an RViz marker.

Each contact is drawn as a line segment between the two closest points of the
checked body pair, colored by distance, and every contact that is at most a buffer
zone away is labeled with the names of both bodies and their distance. This consumer
is notified on every collision check via the `CollisionConsumer` observer
pattern, so the visualization stays live without any manual publishing.

> **Warning:** To see something in Rviz add a MarkerArray plugin, set the topic
    name, and make sure the fixed frame is the tf root.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | `'/semworld/viz_marker'` | The name of the topic to which the closest-points marker should be published. |
| `namespace` | `str` | `'__closest_points__'` | The namespace of the marker. |
| `label_namespace` | `str` | `'__closest_points_labels__'` | The namespace of the contact labels.  Labels have a namespace of their own so that they can be hidden in Rviz while the contact lines stay visible. |
| `throttle` | `int` | `field(kw_only=True, default=1)` | Publish only on every nth collision check to reduce ROS traffic. |
| `line_width` | `float` | `field(kw_only=True, default=0.005)` | Width of the contact line segments in meters. |
| `publish_labels` | `bool` | `field(kw_only=True, default=False)` | Label every contact that is at most a buffer zone away.  Off by default because each label is a marker of its own, so the published message grows with the number of contacts near the robot. |
| `label_height` | `float` | `field(kw_only=True, default=0.03)` | Height of the label text in meters. |
| `world` | `World` | `field(kw_only=True)` | The world where this publisher will be added to. |
| `qos_profile` | `QoSProfile` | `field(default_factory=lambda: QoSProfile(depth=10, durability=DurabilityPolicy.TRANSIENT_LOCAL))` | QoS profile for the publisher.  Uses TRANSIENT_LOCAL because it shares a topic with the VizMarkerPublisher. |
| `_root_frame_name` | `str` | `field(init=False, default='')` | Name of the tf frame the contact points are expressed in (the world root). |
| `_call_counter` | `int` | `field(init=False, default=0)` | Counts collision checks to implement throttling. |
| `_published_label_count` | `int` | `field(init=False, default=0)` | Number of labels of the previous publish, whose surplus ids have to be deleted. |
| `_publisher` | `Publisher` | `field(init=False)` | The ROS publisher for the marker. |

#### `CollisionVisualizationMarkerPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L194-L199`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L194-L199) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Creates a `MarkerArray` publisher on `self.topic_name` with `self.qos_profile`, briefly sleeps (`0.2s`) for ROS 2 discovery, and registers `self` as a collision consumer on `self.world.collision_manager`.

**Implementation Details:**
- Mutates state: `self._publisher`
- Key calls: `self.world.collision_manager.add_collision_consumer`, `time.sleep`, `self.node.create_publisher`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CollisionVisualizationMarkerPublisher.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L201-L208`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L201-L208) (8 LOC)

```python
def stop(self)
```

**Explanation:** Stop consuming collision results.

The consumer publishes on a node that may already be gone once the world it is
registered on outlives it.

**Implementation Details:**
- Key calls: `self.world.collision_manager.remove_collision_consumer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:237 (VizMarkerPublisher.stop)`

#### `CollisionVisualizationMarkerPublisher.on_world_model_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L210-L211`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L210-L211) (2 LOC)

```python
def on_world_model_update(self, world: World)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_world_model_update`):** Called when the world model changes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — Reference to the updated world.

**Implementation Details:**
- Mutates state: `self._root_frame_name`
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_world_model_update`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:168 (CollisionManager.on_model_change)`

#### `CollisionVisualizationMarkerPublisher.on_collision_matrix_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L213-L214`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L213-L214) (2 LOC)

```python
def on_collision_matrix_update(self)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_collision_matrix_update`):** Called when the collision matrix is updated.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_collision_matrix_update`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:301 (CollisionManager.update_collision_matrix)`

#### `CollisionVisualizationMarkerPublisher.on_compute_collisions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L216-L229`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L216-L229) (14 LOC)

```python
def on_compute_collisions(self, collision_results: CollisionCheckingResult)
```

**Explanation (Inherited from `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_compute_collisions`):** Called when collision checking is finished.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `collision_results`: `CollisionCheckingResult`

**Implementation Details:**
- Mutates state: `self._call_counter`
- Key calls: `self._publisher.publish`, `marker_array.markers.extend`, `self._build_label_markers`, `marker_array.markers.append`, `self._build_contact_marker`, `MarkerArray`, `ClassifiedContact`, `self._classify_proximity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.collision_checking.collision_manager.CollisionConsumer.on_compute_collisions`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:327 (CollisionManager.compute_collisions)`

#### `CollisionVisualizationMarkerPublisher._classify_proximity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L231-L244`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L231-L244) (14 LOC)

```python
def _classify_proximity(self, contact: ClosestPoints) -> ContactProximity
```

**Explanation:** Compares the distance of a contact against the distances of the rule that
applies to its body pair.

**Parameters:**
- `contact`: `ClosestPoints`

**Returns:** `ContactProximity`

**Implementation Details:**
- Key calls: `self.collision_manager.get_buffer_zone_distance`, `self.collision_manager.get_violated_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:222 (CollisionVisualizationMarkerPublisher.on_compute_collisions)`

#### `CollisionVisualizationMarkerPublisher._build_contact_marker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L246-L271`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L246-L271) (26 LOC)

```python
def _build_contact_marker(self, classified_contacts: list[ClassifiedContact]) -> Marker
```

**Explanation:** Builds a single `Marker.LINE_LIST` (fixed namespace and `id=0`, frame-locked to `_root_frame_name`) containing one colored line segment per `ClassifiedContact` between `root_P_point_on_body_a` and `root_P_point_on_body_b` so each publish atomically overwrites stale contact lines in RViz.

**Contract (Docstring):** Builds a single `LINE_LIST` marker holding one segment per contact.

The marker uses a fixed namespace and id so that each publish fully overwrites
the previous one, clearing stale contacts.

**Parameters:**
- `classified_contacts`: `list[ClassifiedContact]`

**Returns:** `Marker`

**Implementation Details:**
- Key calls: `marker.points.append`, `self._to_ros_point`, `marker.colors.append`, `Marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:227 (CollisionVisualizationMarkerPublisher.on_compute_collisions)`

#### `CollisionVisualizationMarkerPublisher._build_label_markers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L273-L301`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L273-L301) (29 LOC)

```python
def _build_label_markers(self, classified_contacts: list[ClassifiedContact]) -> list[Marker]
```

**Explanation:** Generates RViz text markers for non-`CLEAR` `ClassifiedContact`s when `self.publish_labels` is enabled, followed by `DELETE` markers for any surplus IDs up to `self._published_label_count` so stale distance labels are removed even when labels are toggled off.

**Contract (Docstring):** Builds one text marker per contact that is at most a buffer zone away, followed
by deletion markers for the labels of the previous publish that are now surplus.

Builds only the deletion markers while labels are switched off, so labels of an
earlier publish do not linger in Rviz.

**Parameters:**
- `classified_contacts`: `list[ClassifiedContact]`

**Returns:** `list[Marker]`

**Implementation Details:**
- Mutates state: `self._published_label_count`
- Key calls: `len`, `markers.extend`, `self._build_label_deletion_marker`, `range`, `self._build_label_marker`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:228 (CollisionVisualizationMarkerPublisher.on_compute_collisions)`

#### `CollisionVisualizationMarkerPublisher._build_label_marker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L303-L321`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L303-L321) (19 LOC)

```python
def _build_label_marker(self, classified_contact: ClassifiedContact, marker_id: int) -> Marker
```

**Explanation:** Builds the label of a contact, placed halfway between its closest points.

**Parameters:**
- `classified_contact`: `ClassifiedContact`
- `marker_id`: `int`

**Returns:** `Marker` — Returns `marker`.

**Implementation Details:**
- Key calls: `self._to_ros_point`, `Marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:293 (CollisionVisualizationMarkerPublisher._build_label_markers)`

#### `CollisionVisualizationMarkerPublisher._build_label_deletion_marker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L323-L331`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L323-L331) (9 LOC)

```python
def _build_label_deletion_marker(self, marker_id: int) -> Marker
```

**Explanation:** Builds a marker that removes the label with the given id from Rviz.

**Parameters:**
- `marker_id`: `int`

**Returns:** `Marker` — Returns `marker`.

**Implementation Details:**
- Key calls: `Marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:297 (CollisionVisualizationMarkerPublisher._build_label_markers)`

#### `CollisionVisualizationMarkerPublisher._to_ros_point`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:L334-L342`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py#L334-L342) (9 LOC)

```python
@staticmethod
def _to_ros_point(root_point: np.ndarray) -> RosPoint
```

**Explanation:** Converts a homogeneous root-frame point into a `RosPoint`.

**Parameters:**
- `root_point`: `np.ndarray`

**Returns:** `RosPoint` — Returns `RosPoint(x=float(root_point[0]), y=float(root_point[1]), z=float(root_point[2]))`.

**Implementation Details:**
- Key calls: `RosPoint`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:268 (CollisionVisualizationMarkerPublisher._build_contact_marker)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:267 (CollisionVisualizationMarkerPublisher._build_contact_marker)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/collision_viz_marker.py:319 (CollisionVisualizationMarkerPublisher._build_label_marker)`
