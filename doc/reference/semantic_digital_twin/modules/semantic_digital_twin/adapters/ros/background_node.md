[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.background_node`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py) (140 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 5 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Manages the process-local shared ROS 2 node, `MultiThreadedExecutor`, and daemon spin thread via `init_node`, `get_node`, and `shutdown`; `get_node` is the highest-traffic cross-package API in `adapters/` (60 production refs across CRAM).

> **Module docstring:** A process-local ROS node with its own executor and spin thread, shared by every library
in the process.

This module owns the node's lifecycle, for applications that do not run a node of their
own: it creates, registers, spins and shuts it down. Finding topics, waiting for messages
and calling services through a node belongs to
`semantic_digital_twin.adapters.ros.ros_graph.RosGraph`.

## Contents

- **Top-Level Functions:** [`_patched_action_client_init`](#_patched_action_client_init), [`get_node`](#get_node), [`spinner_thread_target`](#spinner_thread_target), [`init_node`](#init_node), [`shutdown`](#shutdown)

## Top-Level Functions

### `_patched_action_client_init`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:L34-L37`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py#L34-L37) (4 LOC)

```python
@functools.wraps(_original_action_client_init)
def _patched_action_client_init(self, *args, **kwargs)
```

**Explanation:** Monkey-patch wrapper around `rclpy.action.ActionClient.__init__` that ensures `self._lock = RLock()` exists before invoking `_original_action_client_init`, avoiding thread-safety initialization issues when action clients are constructed on the shared background ROS node.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Mutates state: `self._lock`
- Key calls: `_original_action_client_init`, `hasattr`, `RLock`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:40 (<module>)`

### `get_node`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:L43-L54`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py#L43-L54) (12 LOC)

```python
def get_node() -> Node
```

**Explanation:** Returns the process-local shared ROS 2 `Node` registered in `ROSNodeRegistry`, raising `ROSNodeNotRegisteredError` if `init_node` (or an application owner) has not registered one. This is the single most widely used cross-package API in `adapters/` (60 production call sites across `cramph`, `giskardpy`, `robokudo`, `coraplex`, and `experiments`).

**Contract (Docstring):** Return the process-local ROS node started by `init_node`.

The node is stored in the lifecycle-neutral semantic digital twin registry so that
all libraries in this process resolve the same object. Consumers may use the node,
but must not destroy it, change its executor ownership, or shut down its context.

**Returns:** `Node` — The registered ROS node.

**Implementation Details:**
- Key calls: `ROSNodeRegistry().get`, `ROSNodeRegistry`
- Raises: `ROSNodeNotRegisteredError` (If `init_node` has not registered a node.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (60 sites) (cross-pkg: 60, intra-pkg: 0, dynamic: 0, tests: 49)
- Cross-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:223 (DotGraphViewer.refresh_topics)`, `cramph/src/cramph/plotters/statechart_inspector.py:243 (DotGraphViewer.on_topic_selected)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:123 (SelfCollisionMatrixInterface.load_urdf)`, `giskardpy/src/giskardpy/middleware/ros2/action_server.py:158 (ActionServerHandler.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/action_server.py:185 (ActionServerHandler.loginfo)`, `giskardpy/src/giskardpy/middleware/ros2/command_publishing.py:374 (TwistStampedFormat.create_message)` (+54 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:310 (client_of_server_never_answering)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:339 (client_of_server_accepting_late)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:370 (test_an_error_of_the_feedback_callback_is_raised_to_the_sender_of_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:386 (test_a_goal_whose_feedback_callback_failed_is_canceled)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:31 (test_init_node_registers_giskards_node)` (+44 more)

### `spinner_thread_target`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:L57-L79`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py#L57-L79) (23 LOC)

```python
def spinner_thread_target(node: Node, own_executor: MultiThreadedExecutor) -> None
```

**Explanation:** Thread that runs a multithreaded executor in the background, until ROS is shut down
or `shutdown` takes the executor away.

**Parameters:**
- `node`: `Node` — The node registered for shared access.
- `own_executor`: `MultiThreadedExecutor` — The executor that spins the node, registered as `executor`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `node.get_logger().info`, `node.get_logger`, `node.get_name`, `rclpy.ok`, `own_executor.spin_once`, `sleep`, `traceback.print_exc`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:105 (init_node)`

### `init_node`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:L82-L110`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py#L82-L110) (29 LOC)

```python
def init_node(node_name: str) -> None
```

**Explanation:** Initializes the process-local ROS 2 runtime once: if `ROSNodeRegistry` already holds a node, it returns immediately; otherwise it initializes `rclpy` if needed, creates `Node(node_name)`, registers it in `ROSNodeRegistry`, adds it to a `MultiThreadedExecutor`, and starts a daemon spin thread. Actively called across `cramph`, `giskardpy`, and `experiments`.

**Contract (Docstring):** Initialize the shared ROS node, executor, and spin thread once.

This module owns the complete lifecycle. The node is registered before consumers can
access it and remains registered until `shutdown` stops the executor. Calling
this function again while the node is registered is a no-op.

**Parameters:**
- `node_name`: `str` — Name of the node to create.

**Returns:** `None`

**Implementation Details:**
- Key calls: `spinner_thread.start`, `Thread`, `node.get_name`, `executor.add_node`, `MultiThreadedExecutor`, `registry.register`, `Node`, `rclpy.ok`, `rclpy.init`, `registry.has_node` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:99 (DotGraphViewer.__init__)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:727 (IsolatedBenchmarkSession.__enter__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:966 (<module>)`, `giskardpy/src/giskardpy/middleware/ros2/giskard.py:195 (Giskard.launch)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py:28 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:62 (main)` (+3 more)
- Test references: `test/conftest.py:1164 (init_background_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:22 (initialized_background_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:39 (test_init_node_does_not_replace_an_initialized_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:47 (test_shutdown_clears_the_node_registration)`, `test/semantic_digital_twin_test/test_ros/test_background_node.py:16 (test_the_spin_thread_has_ended_before_ros_is_shut_down)` (+1 more)

### `shutdown`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py:L113-L140`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/background_node.py#L113-L140) (28 LOC)

```python
def shutdown() -> None
```

**Explanation:** Cleanly tears down the shared ROS 2 runtime started by `init_node`. It clears the module-level `executor` reference so the spin thread exits, joins `spinner_thread` for up to 2 seconds, shuts down the executor, clears the node from `ROSNodeRegistry` before calling `destroy_node()`, and shuts down `rclpy` if active.

**Contract (Docstring):** Cleanly shut down the ROS runtime started by `init_node`.

Node users must already have stopped. The registration is cleared before the node is
destroyed, as required by the shared-node contract. This also avoids invalid handles
on subsequent initializations.

**Returns:** `None`

**Implementation Details:**
- Key calls: `rclpy.ok`, `rclpy.shutdown`, `registry.clear`, `node.destroy_node`, `spun_executor.shutdown`, `spinner_thread.join`, `registry.has_node`, `registry.get`, `ROSNodeRegistry`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:731 (IsolatedBenchmarkSession.__exit__)`, `giskardpy/scripts/ros2-tools/collision_matrix_tool.py:981 (<module>)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:49 (main)`
- Test references: `test/conftest.py:1170 (init_background_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:24 (initialized_background_node)`, `test/giskardpy_test/test_ros2_stuff/test_background_node.py:49 (test_shutdown_clears_the_node_registration)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_launching.py:83 (shut_ros_down_afterwards)`, `test/semantic_digital_twin_test/test_ros/test_background_node.py:26 (test_the_spin_thread_has_ended_before_ros_is_shut_down)` (+1 more)
