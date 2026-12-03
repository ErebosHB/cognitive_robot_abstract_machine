[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.tfwrapper`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py) (305 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 16 total functions/methods (13 active, 0 test-only, 3 unreferenced)

## Overview

Implements `TFWrapper`, a convenience wrapper around `tf2_ros.Buffer` and `TransformListener` providing `wait_for_transform`, `lookup_transform`, TF frame listing, and root frame discovery.

## Contents

- **Classes:** [`TFWrapper`](#class-tfwrapper) (16 methods)

## Classes

### Class `TFWrapper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L33-L305`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L33-L305) | **Bases:** `HasROS2Node` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 27 test

A wrapper for ROS2's very beautiful tf library.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tf_buffer_size` | `Duration \| None` | `None` | The size of the tf buffer.  If None, the default buffer size is used. |
| `tf_buffer` | `Buffer` | `field(init=False)` | The tf buffer used by this TFWrapper. |
| `tf_listener` | `TransformListener` | `field(init=False)` | The tf listener used by this TFWrapper. |

#### `TFWrapper.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L55-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L55-L61) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the TF2 `Buffer` with `self.tf_buffer_size`, attaches a `TransformListener` on `self.node`, and attempts to resolve the TF tree root via `self.get_tf_root()` (logging a warning if unavailable yet).

**Implementation Details:**
- Mutates state: `self.tf_buffer`, `self.tf_listener`
- Key calls: `self.get_tf_root`, `logger.warning`, `str`, `TransformListener`, `Buffer`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TFWrapper.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L63-L67`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L63-L67) (5 LOC)

```python
def stop(self) -> None
```

**Explanation:** Stop listening to tf, so `tf_buffer` receives no further transforms.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.tf_listener.unregister`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:370 (TFPublisher.create_with_ignore_existing_tf)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:370 (test_a_stopped_tf_wrapper_no_longer_listens)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:438 (test_a_listener_joining_later_still_receives_the_fixed_transforms)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:456 (test_a_fixed_body_added_later_reaches_a_listener_joining_afterwards)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:643 (test_a_body_named_after_a_path_keeps_its_slashes_in_its_frame)`

#### `TFWrapper.get_tf_roots`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L69-L74`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L69-L74) (6 LOC)

```python
def get_tf_roots(self) -> list[str]
```

**Explanation:** Returns a list of all tf roots in the tf tree.

**Returns:** `list[str]` — Returns `[node for node in graph.nodes() if not list(graph.predecessors(node))]`.

**Implementation Details:**
- Key calls: `graph.nodes`, `list`, `graph.predecessors`, `self.get_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:93 (TFWrapper.get_tf_root)`

#### `TFWrapper.get_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L76-L87`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L76-L87) (12 LOC)

```python
def get_graph(self) -> MultiDiGraph
```

**Explanation:** Returns a networkx MultiDiGraph representation of the tf tree.

**Returns:** `MultiDiGraph` — Returns `graph`.

**Implementation Details:**
- Key calls: `read_dot`, `io.StringIO`, `dot_string.replace`, `self.tf_buffer._allFramesAsDot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:73 (TFWrapper.get_tf_roots)`

#### `TFWrapper.get_tf_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L89-L96`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L89-L96) (8 LOC)

```python
def get_tf_root(self) -> str
```

**Explanation:** Returns the tf root.

**Returns:** `str` — Returns `tf_roots.pop()`.

**Implementation Details:**
- Key calls: `tf_roots.pop`, `len`, `self.get_tf_roots`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:59 (TFWrapper.__post_init__)`

#### `TFWrapper.get_full_frame_names`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L98-L118`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L98-L118) (21 LOC)

```python
def get_full_frame_names(self, frame_name: str) -> list[str]
```

**Explanation:** Search for namespaced frames that include frame_name.

**Parameters:**
- `frame_name`: `str` — The frame name to search for.

**Returns:** `list[str]` — A list of frames that include frame_name.

**Implementation Details:**
- Key calls: `len`, `KeyError`, `tf_frame.index`, `ret.append`, `self.tf_buffer._getFrameStrings`, `list`
- Raises: `KeyError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TFWrapper.get_tf_frames`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L120-L126`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L120-L126) (7 LOC)

```python
def get_tf_frames(self) -> list[str]
```

**Explanation:** Get all frames in the tf buffer.

**Returns:** `list[str]` — A list of frames.

**Implementation Details:**
- Key calls: `self.tf_buffer._getFrameStrings`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:369 (TFPublisher.create_with_ignore_existing_tf)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:611 (test_two_equally_named_bodies_reach_the_tree_as_two_frames)`

#### `TFWrapper.wait_for_transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L128-L140`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L128-L140) (13 LOC)

```python
def wait_for_transform(self, target_frame: str, source_frame: str, time: Time, timeout: Duration) -> bool
```

**Explanation:** Delegates to `self.tf_buffer.can_transform(target_frame, source_frame, time, timeout)` to block until a TF2 transform between `source_frame` and `target_frame` is available or `timeout` expires.

**Contract (Docstring):** Wait for a transform to become available.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `source_frame`: `str` — The source frame.
- `time`: `Time` — The time at which the transform is requested.
- `timeout`: `Duration` — The maximum time to wait for the transform.

**Returns:** `bool` — True if the transform is available, False otherwise.

**Implementation Details:**
- Key calls: `self.tf_buffer.can_transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 26)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/camera_interface.py:552 (ROSCameraInterface.lookup_transform)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:34 (test_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:61 (test_clear)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:83 (test_clear)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:102 (test_tf_publisher_ignore_robot)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:109 (test_tf_publisher_ignore_robot)` (+21 more)

#### `TFWrapper.lookup_transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L142-L169`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L142-L169) (28 LOC)

```python
def lookup_transform(self, target_frame: str, source_frame: str, time: Time | None=None, timeout: float=5.0) -> TransformStamped
```

**Explanation:** Looks up the `TransformStamped` from `source_frame` to `target_frame` at `time` (defaulting to latest `Time()`) with `timeout` seconds via `self.tf_buffer.lookup_transform`, raising `InvalidArgumentException` if either frame name is empty.

**Contract (Docstring):** Look up a transform between two frames.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `source_frame`: `str` — The source frame.
- `time`: `Time | None` = `None` — The time at which the transform is requested.
- `timeout`: `float` = `5.0` — The maximum time to wait for the transform.

**Returns:** `TransformStamped` — The transform between the two frames.

**Implementation Details:**
- Key calls: `self.tf_buffer.lookup_transform`, `str`, `Duration`, `Time`, `InvalidArgumentException`
- Raises: `InvalidArgumentException`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:206 (TFWrapper.transform_pose)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:225 (TFWrapper.transform_vector)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:264 (TFWrapper.transform_point)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:299 (TFWrapper.lookup_point)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:40 (test_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:51 (test_tf_publisher)`, `test/semantic_digital_twin_test/test_ros/test_tf_publisher.py:115 (test_tf_publisher_ignore_robot)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:87 (test_visualization_marker)`

#### `TFWrapper.transform_msg`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L171-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L171-L191) (21 LOC)

```python
def transform_msg(self, target_frame: str, msg: TransformableMsg, timeout: float=5) -> TransformableMsg
```

**Explanation:** Transforms a message into a different target frame.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `msg`: `TransformableMsg` — The message to transform.
- `timeout`: `float` = `5` — The maximum time to wait for the transform.

**Returns:** `TransformableMsg` — The transformed message.

**Implementation Details:**
- Key calls: `isinstance`, `self.transform_pose`, `self.transform_point`, `self.transform_vector`, `self.transform_quaternion`, `NotImplementedError`, `type`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TFWrapper.transform_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L193-L210`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L193-L210) (18 LOC)

```python
def transform_pose(self, target_frame: str, pose: PoseStamped, timeout: float=5.0) -> PoseStamped
```

**Explanation:** Transforms a pose stamped into a different target frame.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `pose`: `PoseStamped` — The pose to transform.
- `timeout`: `float` = `5.0` — The maximum time to wait for the transform.

**Returns:** `PoseStamped` — The transformed pose.

**Implementation Details:**
- Key calls: `do_transform_pose_stamped`, `self.lookup_transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:183 (TFWrapper.transform_msg)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:245 (TFWrapper.transform_quaternion)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:286 (TFWrapper.lookup_pose)`

#### `TFWrapper.transform_vector`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L212-L229`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L212-L229) (18 LOC)

```python
def transform_vector(self, target_frame: str, vector: Vector3Stamped, timeout: float=5) -> Vector3Stamped
```

**Explanation:** Transforms a vector stamped into a different target frame.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `vector`: `Vector3Stamped` — The vector to transform.
- `timeout`: `float` = `5` — The maximum time to wait for the transform.

**Returns:** `Vector3Stamped` — The transformed vector.

**Implementation Details:**
- Key calls: `do_transform_vector3`, `self.lookup_transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:187 (TFWrapper.transform_msg)`

#### `TFWrapper.transform_quaternion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L231-L249`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L231-L249) (19 LOC)

```python
def transform_quaternion(self, target_frame: str, quaternion: QuaternionStamped, timeout: float=5) -> QuaternionStamped
```

**Explanation:** Transforms a quaternion stamped into a different target frame.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `quaternion`: `QuaternionStamped` — The quaternion to transform.
- `timeout`: `float` = `5` — The maximum time to wait for the transform.

**Returns:** `QuaternionStamped` — The transformed quaternion.

**Implementation Details:**
- Key calls: `QuaternionStamped`, `self.transform_pose`, `PoseStamped`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:189 (TFWrapper.transform_msg)`

#### `TFWrapper.transform_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L251-L268`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L251-L268) (18 LOC)

```python
def transform_point(self, target_frame: str, point: PointStamped, timeout: float=5) -> PointStamped
```

**Explanation:** Transforms a point stamped into a different target frame.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `point`: `PointStamped` — The point to transform.
- `timeout`: `float` = `5` — The maximum time to wait for the transform.

**Returns:** `PointStamped` — The transformed point.

**Implementation Details:**
- Key calls: `do_transform_point`, `self.lookup_transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:185 (TFWrapper.transform_msg)`

#### `TFWrapper.lookup_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L270-L286`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L270-L286) (17 LOC)

```python
def lookup_pose(self, target_frame: str, source_frame: str, time: Time | None=None) -> PoseStamped
```

**Explanation:** Look up a pose between two frames.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `source_frame`: `str` — The source frame.
- `time`: `Time | None` = `None` — The time at which the transform is requested.

**Returns:** `PoseStamped` — The pose in the target frame.

**Implementation Details:**
- Key calls: `self.transform_pose`, `str`, `PoseStamped`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/input_synchronization.py:264 (TfFrameSynchronizer.apply)`

#### `TFWrapper.lookup_point`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py:L288-L305`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tfwrapper.py#L288-L305) (18 LOC)

```python
def lookup_point(self, target_frame: str, source_frame: str, time: Time | None=None) -> PointStamped
```

**Explanation:** Look up a point between two frames.

**Parameters:**
- `target_frame`: `str` — The target frame.
- `source_frame`: `str` — The source frame.
- `time`: `Time | None` = `None` — The time at which the transform is requested.

**Returns:** `PointStamped` — The point in the target frame.

**Implementation Details:**
- Key calls: `PointStamped`, `self.lookup_transform`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
