[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.controller_manager`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py) (168 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 4 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides `ControllerManager` and the `ros2_control` vocabulary enums (`ControllerType`, `ControllerState`, `ControllerParameter`) for introspecting active hardware controllers at startup. It queries `<controller_manager>/list_controllers` via `RosGraph`, validates whitelisted controllers are loaded and active, reads each controller's `joints` parameter for exact command ordering, and discovers command and `/joint_states` topics.

> **Module docstring:** Reading what a ros2_control controller manager knows about the robot it drives.

## Contents

- **Classes:** [`ControllerType`](#class-controllertype) (0 methods), [`ControllerState`](#class-controllerstate) (0 methods), [`ControllerParameter`](#class-controllerparameter) (0 methods), [`ControllerManager`](#class-controllermanager) (6 methods)

## Classes

### Class `ControllerType`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L27-L35`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L27-L35) | **Bases:** `StrEnum` | **Class references:** 4 prod, 17 test

The kinds of ros2_control controllers Giskard can talk to, as the controller manager
names them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ControllerState`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L38-L44`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L38-L44) | **Bases:** `StrEnum` | **Class references:** 2 prod, 7 test

The lifecycle states of a controller, as the controller manager names them.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ControllerParameter`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L47-L55`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L47-L55) | **Bases:** `StrEnum` | **Class references:** 1 prod, 2 test

Parameters Giskard reads from a controller.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ControllerManager`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L62-L168`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L62-L168) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

A ros2_control controller manager and the controllers it loaded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `'controller_manager'` | The name of the controller manager node, including the namespace it runs in. |
| `ros_graph` | `RosGraph` | `field(default_factory=RosGraph, kw_only=True)` | The graph the controller manager and its controllers are looked up in. |

#### `ControllerManager.node_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L78-L82`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L78-L82) (5 LOC)

```python
@property
def node_name(self) -> str
```

**Explanation:** Property extracting the bare controller manager node name from `self.name` by stripping leading/trailing slashes and taking the final path segment (`self.name.strip('/').rpartition('/')[2]`).

**Contract (Docstring):** The name of the controller manager node without its namespace.

**Returns:** `str`

**Implementation Details:**
- Key calls: `self.name.strip('/').rpartition`, `self.name.strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:140 (RealRunner.running_robot)`, `experiments/src/experiments/control_loop_experiments/scenarios.py:727 (IsolatedBenchmarkSession.__enter__)`, `giskardpy/src/giskardpy/middleware/ros2/exceptions.py:192 (ClientDisconnectedError.error_message)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:442 (GiskardClientExecutorNode.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:305 (MotionServer.wait_for_required_world_updates)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:295 (MotionServer.wait_for_required_world_updates)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:123 (ControllerManagerMimic.__post_init__)`

#### `ControllerManager.namespace`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L85-L89`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L85-L89) (5 LOC)

```python
@property
def namespace(self) -> str
```

**Explanation:** The namespace the controller manager and its controllers run in.

**Returns:** `str` — Returns `'/' + self.name.strip('/').rpartition('/')[0]`.

**Implementation Details:**
- Key calls: `self.name.strip('/').rpartition`, `self.name.strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:142 (ControllerManager.joints_of)`, `giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:157 (ControllerManager.command_topic_of)`, `giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:167 (ControllerManager.joint_state_topic_of)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:123 (ControllerManagerMimic.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:139 (ControllerManagerMimic.create_controller_node)`

#### `ControllerManager.active_controllers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L91-L134`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L91-L134) (44 LOC)

```python
def active_controllers(self, *, whitelist: list[str] | None=None) -> list[ControllerStateMessage]
```

**Explanation:** Calls the `<name>/list_controllers` ROS 2 service via `self.ros_graph.call_service` to enumerate controllers managed by `ros2_control`. If `whitelist` is supplied, it verifies all whitelisted controllers are loaded (raising `ControllersNotLoadedError` otherwise) and active (raising `ControllersNotActiveError` otherwise), and returns the filtered list of `ControllerState.ACTIVE` controller state messages.

**Parameters:**
- `whitelist`: `list[str] | None` = `None` — The names of the controllers to consider, all if `None`.

**Returns:** `list[ControllerStateMessage]` — The controllers that currently run.

**Implementation Details:**
- Key calls: `ControllersNotLoadedError`, `ControllersNotActiveError`, `self.ros_graph.call_service`, `ListControllers.Request`
- Raises: `ControllersNotActiveError` (If the whitelist names a controller that is loaded but does not run.); `ControllersNotLoadedError` (If the whitelist names a controller the manager did not load.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:358 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`

#### `ControllerManager.joints_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L136-L147`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L136-L147) (12 LOC)

```python
def joints_of(self, *, controller_name: str) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `controller_name`: `str`

**Returns:** `list[str]` — The joints the controller commands, in the order of its command layout.

**Implementation Details:**
- Key calls: `self.ros_graph.get_parameters`, `self.namespace.rstrip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:373 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`

#### `ControllerManager.command_topic_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L149-L158`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L149-L158) (10 LOC)

```python
def command_topic_of(self, *, controller_name: str, message_type: type) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `controller_name`: `str`
- `message_type`: `type` — The message type the controller receives its commands in.

**Returns:** `str` — The topic the controller receives its commands on.

**Implementation Details:**
- Key calls: `self.ros_graph.subscriber_of_node_with_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:381 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`, `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:369 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:361 (joints_by_command_topic)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:705 (test_tracy_does_not_command_a_velocity_controller_of_a_gripper)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:803 (test_daisy_does_not_command_a_velocity_controller_of_a_gripper)`

#### `ControllerManager.joint_state_topic_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:L160-L168`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/controller_manager.py#L160-L168) (9 LOC)

```python
def joint_state_topic_of(self, *, controller_name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `controller_name`: `str`

**Returns:** `str` — The topic a joint state broadcaster publishes on.

**Implementation Details:**
- Key calls: `self.ros_graph.publisher_of_node_with_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:362 (ClosedLoopRobotInterfaceConfig.discover_interfaces_from_controller_manager)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:586 (test_discovering_everything_reads_the_topic_of_the_joint_state_broadcaster)`
