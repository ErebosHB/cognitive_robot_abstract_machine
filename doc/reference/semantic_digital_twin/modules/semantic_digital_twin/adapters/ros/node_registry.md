[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.node_registry`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py) (78 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements the process-local singleton `ROSNodeRegistry` (`register`, `get`, `clear`) providing lifecycle-neutral access to an application-owned ROS 2 `Node` across `background_node` and `robokudo`.

> **Module docstring:** Process-local access to an application-owned ROS node.

## Contents

- **Classes:** [`ROSNodeRegistry`](#class-rosnoderegistry) (4 methods)

## Classes

### Class `ROSNodeRegistry`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py:L18-L78`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py#L18-L78) | **Decorators:** `@dataclass` | **Class references:** 17 prod, 28 test

Stores the shared ROS node borrowed from this process's lifecycle owner.

Exactly one node may be registered per process. Consumers may create and use ROS
entities through that node while its registration is stable. They must not destroy
the node, change its executor ownership, or shut down its ROS context.

The lifecycle owner serializes calls to `register` and `clear`. It must
stop users of the node before clearing the registration, and clear it before
destroying the node. This registry does not initialize ROS, create or spin an
executor, destroy the node, or shut down its context.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_node` | `Node \| None` | `field(default=None, init=False, repr=False)` | The application-owned node currently shared within this process. |

#### `ROSNodeRegistry.has_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py:L37-L43`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py#L37-L43) (7 LOC)

```python
def has_node(self) -> bool
```

**Explanation:** Return whether a shared node is registered.

**Returns:** `bool` — Whether `get` can return a node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:94 (init_node)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:124 (shutdown)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_background_node.py:51 (test_shutdown_clears_the_node_registration)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:49 (test_new_registry_has_no_node)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:90 (test_clear_without_expected_node_removes_registration)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:99 (test_clear_matching_node_removes_registration)`

#### `ROSNodeRegistry.register`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py:L45-L53`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py#L45-L53) (9 LOC)

```python
def register(self, node: Node) -> None
```

**Explanation:** Stores an application-owned ROS 2 `Node` in the process-local singleton `ROSNodeRegistry` without taking ownership of its lifecycle, replacing any previous registration. Used by `background_node.init_node` and `robokudo` entry points.

**Contract (Docstring):** Register the application-owned node for shared access.

Replaces an earlier registration without changing either node's lifecycle.

**Parameters:**
- `node`: `Node` — The node to share within this process.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 1, tests: 10)
- Cross-package callers: `robokudo/src/robokudo/scripts/main.py:152 (main)`, `robokudo/src/robokudo/scripts/query_test_client.py:286 (main_cli)`, `robokudo/src/robokudo/scripts/query_test_client.py:326 (main)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:99 (init_node)`
- Test references: `test/robokudo_test/conftest.py:151 (node)`, `test/robokudo_test/test_camera_interface_ros_node.py:64 (test_ros_camera_interface_uses_registered_node)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:65 (test_registered_node_is_returned)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:73 (test_register_replaces_the_previous_node)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:75 (test_register_replaces_the_previous_node)` (+5 more)

#### `ROSNodeRegistry.get`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py:L55-L64`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py#L55-L64) (10 LOC)

```python
def get(self) -> Node
```

**Explanation:** Returns the currently registered shared ROS 2 `Node` from `ROSNodeRegistry`, raising `ROSNodeNotRegisteredError` if `_node` is `None`. Used directly by `robokudo` and via `background_node.get_node()` across CRAM.

**Contract (Docstring):** Return the registered shared node.

**Returns:** `Node` — The registered node.

**Implementation Details:**
- Key calls: `ROSNodeNotRegisteredError`
- Raises: `ROSNodeNotRegisteredError` (If no node is registered.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 3, dynamic: 0, tests: 7)
- Cross-package callers: `robokudo/src/robokudo/annotators/annotation_writer.py:141 (AnnotationPublisherWriter.setup)`, `robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:115 (OutlierRemovalOnObjectHypothesisAnnotator.__init__)`, `robokudo/src/robokudo/io/camera_interface.py:462 (ROSCameraInterface.__init__)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:54 (get_node)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:124 (shutdown)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:108 (RosGraph)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_background_node.py:31 (test_init_node_registers_giskards_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:37 (test_init_node_does_not_replace_an_initialized_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:41 (test_init_node_does_not_replace_an_initialized_node)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:56 (test_get_without_registration_raises_specific_error)`, `test/semantic_digital_twin_test/test_ros/test_node_registry.py:67 (test_registered_node_is_returned)` (+2 more)

#### `ROSNodeRegistry.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py:L66-L78`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/node_registry.py#L66-L78) (13 LOC)

```python
def clear(self, expected_node: Node | None=None) -> None
```

**Explanation:** Clears the registered node from `ROSNodeRegistry` without destroying it. When `expected_node` is provided, it only clears if `self._node is expected_node`, preventing an earlier lifecycle owner from clearing a newer replacement node.

**Contract (Docstring):** Remove the registration without changing the node's lifecycle.

When an expected node is supplied, the registration is removed only if it still
refers to that node. This prevents an earlier lifecycle owner from clearing a
replacement registered later.

**Parameters:**
- `expected_node`: `Node | None` = `None` — The node that must be registered, or `None` to clear any registration.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 10)
- Cross-package callers: `robokudo/src/robokudo/scripts/main.py:219 (main)`, `robokudo/src/robokudo/scripts/query_test_client.py:302 (main_cli)`, `robokudo/src/robokudo/scripts/query_test_client.py:357 (main)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:135 (shutdown)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_background_node.py:21 (initialized_background_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:25 (initialized_background_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:46 (test_shutdown_clears_the_node_registration)`, `test/robokudo_test/conftest.py:153 (node)`, `test/robokudo_test/test_camera_interface_ros_node.py:55 (node_registry)` (+5 more)
