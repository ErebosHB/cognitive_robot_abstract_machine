[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.giskard`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py) (434 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Defines the top-level `Giskard` motion server facade that assembles a `semantic_digital_twin.world.World`, a `cramph.executor.StatechartExecutor` extended with `RosNodeAccess`, `MotionControl`, `WorldStateTrajectoryRecording`, and `DebugExpressionPublishing`, ROS 2 world synchronization/visualization publishers (`WorldSynchronizer`, `ModelReloadSynchronizer`, `FetchWorldServer`, `TFPublisher`, `VizMarkerPublisher`, `CollisionVisualizationMarkerPublisher`), `MotionServer`, and `RobotInterfaceConfig`. Provides `Giskard.standalone(...)` and `Giskard.launch(...)` factory/entry methods used by all robot launch scripts.

> **Module docstring:** Giskard, the motion server of one robot, assembled from the configs of its setup.

## Contents

- **Classes:** [`Giskard`](#class-giskard) (12 methods)

## Classes

### Class `Giskard`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L78-L434`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L78-L434) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 45 test

A motion server for one robot.

Instantiate it with the configs of the setup and call `live`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_source` | `WorldSource` | *(required)* | Describes the world Giskard controls, including the robot in it. |
| `server_config` | `GiskardServerConfig` | *(required)* | The goal lifecycle and the debug output of the motion server. |
| `robot_interface_config` | `RobotInterfaceConfig` | *(required)* | How Giskard talks to the robot, which also decides whether a motion is simulated or executed. |
| `qp_controller_config` | `QPControllerConfig` | `field(default_factory=QPControllerConfig)` | The control frequency and the tuning of the controller. |
| `world` | `World` | `field(init=False)` | The world Giskard controls, created from `world_source` during `setup`. |
| `executor` | `StatechartExecutor` | `field(init=False)` | Runs the motion statecharts of the goals. |
| `debug_expression_publishing` | `DebugExpressionPublishing` | `field(init=False)` | Publishes the debug expressions of the goals that ask for them. |
| `trajectory_recording` | `WorldStateTrajectoryRecording` | `field(init=False)` | Records the trajectories of the goals that ask for their plot. |
| `motion_server` | `MotionServer \| None` | `field(init=False, default=None)` | Accepts goals and executes them. |
| `world_synchronizer` | `WorldSynchronizer \| None` | `field(init=False, default=None)` | Shares changes of the world with other processes. |
| `tf_publisher` | `TFPublisher \| None` | `field(init=False, default=None)` | Publishes the frames of the world on tf. |
| `viz_marker_publisher` | `VizMarkerPublisher \| None` | `field(init=False, default=None)` | Publishes the world as visualization markers. |
| `collision_marker_publisher` | `CollisionVisualizationMarkerPublisher` | `field(init=False)` | Publishes the closest points of the collision checks as visualization markers. |
| `model_reload_synchronizer` | `ModelReloadSynchronizer \| None` | `field(init=False, default=None)` | Reloads the world from the database when another process asks for it, `None` without a database. |
| `world_fetcher` | `FetchWorldServer \| None` | `field(init=False, default=None)` | Serves the whole world to processes that join later. |

#### `Giskard.standalone`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L167-L182`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L167-L182) (16 LOC)

```python
@classmethod
def standalone(cls, *, world_source: WorldSource, qp_controller_config: QPControllerConfig) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world_source`: `WorldSource` — Describes the world Giskard controls, including the robot in it.
- `qp_controller_config`: `QPControllerConfig` — The control frequency and the tuning of the controller.

**Returns:** `Self` — A Giskard that simulates the robot instead of commanding it.

**Implementation Details:**
- Key calls: `cls`, `StandAloneRobotInterfaceConfig`, `GiskardServerConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:26 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:19 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/pr2/pr2_standalone.py:19 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/stretch_standalone.py:21 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py:26 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py:18 (create_giskard)` (+1 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_launching.py:35 (test_a_standalone_giskard_simulates_the_robot_of_its_world)`

#### `Giskard.launch`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L185-L196`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L185-L196) (12 LOC)

```python
@classmethod
def launch(cls, *, create_giskard: Callable[[Node], Giskard], node_name: str='giskard') -> None
```

**Explanation:** Run a Giskard as a ros node until ROS shuts down.

**Parameters:**
- `create_giskard`: `Callable[[Node], Giskard]` — Builds the Giskard to run from the ros node it runs on. The node already spins, so the builder can read from its topics.
- `node_name`: `str` = `'giskard'` — The name of the ros node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `create_giskard(background_node.get_node()).live`, `create_giskard`, `background_node.get_node`, `background_node.init_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:64 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:62 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_velocity.py:45 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:31 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:45 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/pr2/pr2_standalone.py:31 (main)` (+7 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_launching.py:92 (test_launching_builds_giskard_on_its_node_and_runs_it_until_shutdown)`

#### `Giskard.setup`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L198-L231`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L198-L231) (34 LOC)

```python
def setup(self)
```

**Explanation:** Builds the `World` from `self.world_source`, clears memoization caches, and constructs the `StatechartExecutor` with `RosNodeAccess`, `MotionControl`, `WorldStateTrajectoryRecording`, and `DebugExpressionPublishing` extensions using the pacer from `robot_interface_config`. It then initializes all ROS 2 world/TF/marker interfaces, creates `self.motion_server`, attaches and connects `robot_interface_config`, and runs `sanity_check()` to confirm controlled joints exist.

**Contract (Docstring):** Initialize the world, the ros interfaces and the motion server.

You usually don't need to call this.

**Implementation Details:**
- Mutates state: `self.debug_expression_publishing`, `self.executor`, `self.motion_server`, `self.trajectory_recording`, `self.world`
- Key calls: `self.sanity_check`, `self.robot_interface_config.connect`, `self.robot_interface_config.attach`, `node_logger.info`, `self.create_motion_server`, `self.setup_world_model_ros_interface`, `self.world.modify_world`, `clear_memoization_cache`, `StatechartExecutor`, `StatechartContext` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 29)
- Overridden by: `giskardpy.middleware.ros2.scripts.other_robots.garmi.garmi_velocity.GarmiGiskard.setup`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:424 (Giskard.live)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:51 (GiskardTester.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:42 (GarmiGiskard.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:391 (test_a_controller_manager_in_a_namespace_yields_its_velocity_controller)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:419 (test_an_inactive_velocity_controller_is_not_commanded)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:448 (test_a_whitelist_limits_the_commanded_controllers)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:476 (test_a_whitelisted_controller_that_is_not_loaded_raises)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:498 (test_a_whitelisted_controller_that_is_not_active_raises)` (+24 more)

#### `Giskard.create_motion_server`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L233-L286`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L233-L286) (54 LOC)

```python
def create_motion_server(self) -> MotionServer
```

**Explanation:** Assembles the full goal-handling stack around `self.executor`: creates an `ActionServerHandler` on `<node_name>/command` (`JsonAction`), a `ClientWatchdog` backed by `HeartbeatPresence`, `OutgoingWorldUpdates`, `ActionFeedbackPublisher` with a `NodeStatesPublisher`, `CycleCounter`, `IncomingWorldUpdates`, child-choice subscription via `receive_child_choices`, and `ControlLoop`, returning the wired `MotionServer`.

**Contract (Docstring):** Build the goal lifecycle around the executor.

**Returns:** `MotionServer`

**Implementation Details:**
- Key calls: `MotionServer`, `WorldStateInputs`, `ControlLoop`, `self.receive_child_choices`, `IncomingWorldUpdates`, `CycleCounter`, `ActionFeedbackPublisher`, `NodeStatesPublisher`, `OutgoingWorldUpdates`, `ClientWatchdog` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:227 (Giskard.setup)`

#### `Giskard.receive_child_choices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L288-L309`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L288-L309) (22 LOC)

```python
def receive_child_choices(self, *, world_updates: IncomingWorldUpdates, action_server: ActionServerHandler) -> None
```

**Explanation:** Let the nodes of a goal that choose their child run the children the client
sends for them.

**Parameters:**
- `world_updates`: `IncomingWorldUpdates`
- `action_server`: `ActionServerHandler`

**Returns:** `None`

**Implementation Details:**
- Key calls: `node.create_subscription`, `child_choices_topic`, `node.get_name`, `chooser.receive`, `ChildChoiceMessage.from_json`, `json.loads`, `background_node.get_node`, `self.executor.context.add_extension`, `ChildChooserAccess`, `ChildSentByClient`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:261 (Giskard.create_motion_server)`

#### `Giskard.setup_world_model_ros_interface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L311-L363`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L311-L363) (53 LOC)

```python
def setup_world_model_ros_interface(self)
```

**Explanation:** Optionally initializes `ModelReloadSynchronizer` if `SEMANTIC_DIGITAL_TWIN_DATABASE_URI` is set in the environment (logging a warning and disabling reloads otherwise), then sets up `WorldSynchronizer` (with `defer_incoming_updates=True` so control cycles stay atomic), `FetchWorldServer`, `TFPublisher` (ignoring preexisting TF frames), `VizMarkerPublisher`, and a throttled `CollisionVisualizationMarkerPublisher`.

**Contract (Docstring):** Sets up reloading the world model from the database named by
`SEMANTIC_DIGITAL_TWIN_DATABASE_URI`; without it, model reloads are disabled.

**Implementation Details:**
- Mutates state: `self.collision_marker_publisher`, `self.model_reload_synchronizer`, `self.tf_publisher`, `self.viz_marker_publisher`, `self.world_fetcher`, `self.world_synchronizer`
- Key calls: `CollisionVisualizationMarkerPublisher`, `background_node.get_node`, `VizMarkerPublisher`, `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `TFPublisher.create_with_ignore_existing_tf`, `FetchWorldServer`, `WorldSynchronizer`, `os.environ.get`, `create_engine` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:226 (Giskard.setup)`

#### `Giskard.close_world_model_ros_interface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L365-L389`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L365-L389) (25 LOC)

```python
def close_world_model_ros_interface(self)
```

**Explanation:** Tears down every ROS 2 entity and world callback created during `setup()` (guarded with `None` checks in case startup failed partway): closes `world_synchronizer`, `model_reload_synchronizer`, `world_fetcher`, stops `client_watchdog.presence`, closes `action_server`, and stops `tf_publisher` and `viz_marker_publisher` so a surviving `World` never publishes on a destroyed ROS node.

**Contract (Docstring):** Deregister everything Giskard attached to the world and destroy its ros
entities.

The world outlives the ros node whenever Giskard is torn down while the world is
kept, and a callback that publishes on a destroyed node fails. Nothing may
therefore stay registered on the world.

> **Note:** Giskard can fail before all of them exist, so only the ones that were
    created are closed.

**Implementation Details:**
- Key calls: `self.viz_marker_publisher.stop`, `self.tf_publisher.stop`, `self.motion_server.client_watchdog.presence.stop`, `self.motion_server.action_server.close`, `self.world_fetcher.close`, `self.model_reload_synchronizer.close`, `self.world_synchronizer.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:432 (Giskard.live)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:104 (GiskardTester.close)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_universal_robot.py:150 (connected_giskard)`

#### `Giskard.sanity_check`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L391-L392`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L391-L392) (2 LOC)

```python
def sanity_check(self)
```

**Explanation:** Runs post-setup validation checks on the assembled robot world before entering the motion server loop, currently delegating to `_controlled_joints_sanity_check`.

**Implementation Details:**
- Key calls: `self._controlled_joints_sanity_check`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:231 (Giskard.setup)`

#### `Giskard.robot`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L395-L396`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L395-L396) (2 LOC)

```python
@property
def robot(self) -> AbstractRobot
```

**Explanation:** Property returning the primary `AbstractRobot` semantic annotation in `self.world` (`self.robots[0]`). Used by `RobotInterfaceConfig` subclasses when wiring per-robot topics and hardware interfaces.

**Returns:** `AbstractRobot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:92 (RobotInterfaceConfig.robot)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:339 (test_a_chain_read_from_the_robot_is_applied_by_the_motion_server)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:376 (test_the_base_pose_is_read_by_both_loops_from_one_source)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:399 (BaseReadingInterface.setup)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:418 (test_syncing_one_part_applies_that_part)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:432 (test_syncing_one_part_leaves_the_other_parts_reading_the_world)`

#### `Giskard.robots`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L399-L400`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L399-L400) (2 LOC)

```python
@property
def robots(self) -> list[AbstractRobot]
```

**Explanation:** Property querying `self.world.get_semantic_annotations_by_type(AbstractRobot)` to return all robot semantic annotations present in Giskard's world.

**Returns:** `list[AbstractRobot]`

**Implementation Details:**
- Key calls: `self.world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:396 (Giskard.robot)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:55 (urdfs_read_by)`, `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:64 (robot_classes_of)`

#### `Giskard._controlled_joints_sanity_check`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L402-L413`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L402-L413) (12 LOC)

```python
def _controlled_joints_sanity_check(self)
```

**Explanation:** Inspects all `ActiveConnection` instances in `self.world`, splits them into controlled vs. uncontrolled joints via `joint.is_controlled`, and raises `NoControlledJointsError` if the world has connections but zero controlled joints. Logs an informational message listing any movable joints that remain uncontrolled.

**Implementation Details:**
- Key calls: `len`, `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `NoControlledJointsError`, `set(movable_joints).difference`, `set`, `world.get_connections_by_type`
- Raises: `NoControlledJointsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:392 (Giskard.sanity_check)`

#### `Giskard.live`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard.py:L415-L434`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard.py#L415-L434) (20 LOC)

```python
def live(self)
```

**Explanation:** Start Giskard and wait for goals until ROS shuts down.

An error is raised after Giskard has cleaned up, so that a robot that could not
be set up makes the process fail.

**Implementation Details:**
- Key calls: `GracefulShutdownSignals`, `self.setup`, `self.motion_server.live`, `background_node.spinner_thread.join`, `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`, `self.close_world_model_ros_interface`, `rclpy.ok`, `rclpy.try_shutdown`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py:42 (main)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_velocity.py:81 (main)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_giskard_shutdown.py:70 (test_an_interrupt_while_waiting_for_goals_shuts_ros_down)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_shutdown.py:135 (test_an_interface_that_fails_to_connect_makes_giskard_fail)`, `test/giskardpy_test/test_ros2_stuff/test_giskard_shutdown.py:151 (test_a_world_that_fails_to_build_makes_giskard_fail_with_that_error)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1440 (TestRobotIsStoppedOnInterrupt.test_the_robot_is_stopped_when_interrupted_while_idle)`
