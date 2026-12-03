[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.demonstrations`

- **Source:** [`coraplex/src/coraplex/demonstrations.py`](../../../../../coraplex/src/coraplex/demonstrations.py) (453 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 22 total functions/methods (21 active, 1 test-only, 0 unreferenced)

## Overview

Provides the reusable execution harness (`RobotDemonstrationRosSession` and abstract `RobotDemonstration`) shared by `coraplex` demos and cross-package real-robot demos in `experiments`. `RobotDemonstrationRosSession` manages rclpy lifecycle and a background `MultiThreadedExecutor` spin thread, while `RobotDemonstration` unifies scene construction, simulated-vs-real world acquisition (including `join_shared_world` and idempotent scene merging), optional MuJoCo stepped physics settling, RViz visualization, event segmentation, repetition loops, and deterministic teardown.

> **Module docstring:** Scaffolding shared by real-world robot demonstrations.

A demonstration acquires a world holding its robot and its scene, and performs one plan
against it. The parts that do not vary between demonstrations -- ROS session ownership,
fetching the world from a running controller, merging the scene into it and wrapping
execution in the right environment -- live here, so a demonstration only writes its own
scene and plan.

## Contents

- **Classes:** [`RobotDemonstrationRosSession`](#class-robotdemonstrationrossession) (5 methods), [`RobotDemonstration`](#class-robotdemonstration) (17 methods)

## Classes

### Class `RobotDemonstrationRosSession`

**Source:** [`coraplex/src/coraplex/demonstrations.py:L66-L139`](../../../../../coraplex/src/coraplex/demonstrations.py#L66-L139) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 7 test

A ROS node whose executor is spun on a background thread.

> **Note:** Service responses are delivered by the executor, so a node that is not spun
    blocks every call until its timeout.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Node` | *(required)* | The node that service calls and synchronizers are attached to. |
| `executor` | `MultiThreadedExecutor` | *(required)* | Executor delivering this node's callbacks, those of different callback groups at the same time. |
| `owns_context` | `bool` | *(required)* | Whether this session initialized rclpy and must therefore shut it down again. |
| `spin_thread` | `threading.Thread` | `field(init=False)` | Thread running `executor`'s spin loop, joined again in `stop`. |

#### `RobotDemonstrationRosSession.start`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L96-L113`](../../../../../coraplex/src/coraplex/demonstrations.py#L96-L113) (18 LOC)

```python
@classmethod
def start(cls, *, node_name: str) -> RobotDemonstrationRosSession
```

**Explanation:** Classmethod that starts a background ROS 2 node session for demos and experiments. It checks `rclpy.ok()` to record `owns_context` (initializing `rclpy` only when needed), creates a node named `node_name`, attaches it to a `MultiThreadedExecutor`, and spawns a daemon thread spinning `executor.spin` so service calls and synchronizers receive callbacks concurrently; used across `experiments/tool_based_actions/simple_demo/` and `RobotDemonstration`.

**Contract (Docstring):** Create a node and spin its executor, initializing rclpy if nothing else has.

**Parameters:**
- `node_name`: `str` — Name to register the node under.

**Returns:** `RobotDemonstrationRosSession`

**Implementation Details:**
- Key calls: `session.spin_thread.start`, `threading.Thread`, `cls`, `executor.add_node`, `MultiThreadedExecutor`, `rclpy.create_node`, `rclpy.init`, `rclpy.ok`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 2, dynamic: 0, tests: 4)
- Cross-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:93 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:78 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:86 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py:69 (main)`
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:255 (<module>)`, `coraplex/src/coraplex/demonstrations.py:360 (RobotDemonstration.acquire_world)`
- Test references: `test/coraplex_test/test_demonstrations.py:438 (test_session_releases_a_context_it_started)`, `test/coraplex_test/test_demonstrations.py:451 (test_session_leaves_a_context_somebody_else_started)`, `test/coraplex_test/test_demonstrations.py:467 (test_a_callback_of_another_group_runs_while_one_is_busy)`, `test/experiments_test/real_stretch_demo_test/conftest.py:60 (StandaloneControllerProcess.start)`

#### `RobotDemonstrationRosSession.fetch_world`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/demonstrations.py:L115-L123`](../../../../../coraplex/src/coraplex/demonstrations.py#L115-L123) (9 LOC)

```python
def fetch_world(self, *, timeout_seconds: float=WORLD_FETCH_TIMEOUT_SECONDS) -> World
```

**Explanation:** Fetch the world that a controller is serving.

**Parameters:**
- `timeout_seconds`: `float` = `WORLD_FETCH_TIMEOUT_SECONDS` — How long to wait for the service to answer.

**Returns:** `World` — Returns `fetch_world_from_service(node=self.node, timeout_seconds=timeout_seconds)`.

**Implementation Details:**
- Key calls: `fetch_world_from_service`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/experiments_test/real_stretch_demo_test/test_carry_process_boundary.py:33 (test_a_carry_runs_against_a_controller_in_another_process)`, `test/experiments_test/real_stretch_demo_test/test_collision_avoidance_process_boundary.py:28 (test_a_plan_avoiding_collisions_runs_against_a_controller_in_another_process)`, `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:59 (test_demonstration_runs_against_a_controller_in_another_process)`

#### `RobotDemonstrationRosSession.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L125-L133`](../../../../../coraplex/src/coraplex/demonstrations.py#L125-L133) (9 LOC)

```python
def stop(self) -> None
```

**Explanation:** Destroy the node, and release the ROS context if this session created it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `rclpy.ok`, `rclpy.shutdown`, `self.node.destroy_node`, `self.spin_thread.join`, `self.executor.shutdown`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:139 (RobotDemonstrationRosSession.__exit__)`, `coraplex/src/coraplex/demonstrations.py:452 (RobotDemonstration.tear_down)`
- Test references: `test/coraplex_test/test_demonstrations.py:442 (test_session_releases_a_context_it_started)`, `test/coraplex_test/test_demonstrations.py:455 (test_session_leaves_a_context_somebody_else_started)`, `test/coraplex_test/test_demonstrations.py:492 (test_a_callback_of_another_group_runs_while_one_is_busy)`

#### `RobotDemonstrationRosSession.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L135-L136`](../../../../../coraplex/src/coraplex/demonstrations.py#L135-L136) (2 LOC)

```python
def __enter__(self) -> RobotDemonstrationRosSession
```

**Explanation:** Context-manager entry hook returning `self` so a `RobotDemonstrationRosSession` can be scoped cleanly with a `with` statement in demos and cross-package experiment scripts.

**Returns:** `RobotDemonstrationRosSession`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RobotDemonstrationRosSession.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L138-L139`](../../../../../coraplex/src/coraplex/demonstrations.py#L138-L139) (2 LOC)

```python
def __exit__(self, exception_type, exception, traceback) -> None
```

**Explanation:** Context-manager exit hook that invokes `self.stop()` unconditionally on block exit, shutting down the `MultiThreadedExecutor`, joining the daemon spin thread within `SPIN_THREAD_JOIN_TIMEOUT_SECONDS`, destroying the ROS node, and shutting down `rclpy` if the session initialized it.

**Parameters:**
- `exception_type`
- `exception`
- `traceback`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.stop`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `RobotDemonstration`

**Source:** [`coraplex/src/coraplex/demonstrations.py:L146-L453`](../../../../../coraplex/src/coraplex/demonstrations.py#L146-L453) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 2 test

A robot demonstration that runs either in simulation or against a real controller.

The scene, the map the robot acts in together with the objects the plan acts on, is
built the same way for both kinds of run, by `build_scene`, and holds no robot.

A real run takes its world, with the robot in it, from the controller and keeps it
synchronized, and merges the scene into it unless the controller already holds it,
so the scene reaches the controller before the plan needs it. A simulated run puts
the robot into the scene instead, and publishes it to Rviz, so its progress can be
watched the same way a real run's can. A physically simulated run performs its plan
in the physics of `build_simulation`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `used_robot` | `type[AbstractRobot]` | *(required)* | The robot this demonstration uses. |
| `ros_node_name` | `str` | `'robot_demonstration'` | Name of the node a real run registers. |
| `executor_type` | `type[PlanExecutor]` | `KinematicallySimulatedPlanExecutor` | The executor running the plan, which decides whether it drives the real robot or a simulated one. |
| `collision_avoidance` | `bool` | `False` | Whether collision avoidance is added to every motion state chart of this run. |
| `event_segmentation` | `bool` | `True` | Whether the events of this run are segmented while the plan is performed, as `segment_events` describes. |
| `debug` | `bool` | `False` | Whether the plan runs in debug mode, publishing every copy of the world a candidate is tried in. |
| `repetitions` | `int` | `1` | How often the plan is performed against the scene.  Repeating only makes sense for a plan that leaves the scene as it found it, such as one carrying an object away and back again. |
| `simulation_time_per_action` | `timedelta \| None` | `None` | The simulated time every action a simulated run starts adds to the time it may take; `None` keeps the budget of the executor. |
| `headless` | `bool` | `False` | Whether the physics of a physically simulated run steps without a viewer. |
| `settling_duration` | `timedelta` | `timedelta(seconds=1)` | How long the physics of a physically simulated run steps before the plan starts, for the scene to come to rest. |
| `visualization` | `WorldVisualization \| None` | `None` | Shows every simulated run of this demonstration. Left `None`, a simulated run is shown in RViz through `ros_node`, if there is one; a real run is never shown. |
| `ros_session` | `RobotDemonstrationRosSession \| None` | `field(init=False, default=None)` | Session held for the duration of a real run, and `None` in simulation. |
| `simulation` | `MujocoSim \| None` | `field(init=False, default=None)` | The physics a physically simulated run performs its plan in while it runs, and `None` otherwise. |

#### `RobotDemonstration.scene_specification`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L237-L241`](../../../../../coraplex/src/coraplex/demonstrations.py#L237-L241) (5 LOC)

```python
@abstractmethod
def scene_specification(self) -> WorldSpecification
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `WorldSpecification` — The map this demonstration acts in, without any robot, see `build_scene`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_bullet_world_demo.demo.BulletWorldDemonstration.scene_specification`, `coraplex.demos.coraplex_failure_handling_demo.demo.FailureHandlingDemonstration.scene_specification`, `coraplex.demos.coraplex_garmi_clean_up_demo.demo.GarmiCleanUpDemonstration.scene_specification`, `coraplex.demos.coraplex_hsr_mujoco_demo.demo.MilkTransportDemonstration.scene_specification`, `experiments.daisy_gripper_demo.demo.DAiSyGripperDemonstration.scene_specification`, `experiments.real_stretch_apartment_demo.demo.StretchApartmentDemonstration.scene_specification`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:317 (RobotDemonstration.build_scene)`

#### `RobotDemonstration.robot_specification`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L244-L251`](../../../../../coraplex/src/coraplex/demonstrations.py#L244-L251) (8 LOC)

```python
@abstractmethod
def robot_specification(self) -> RobotSpecification
```

**Explanation:** How a simulated run puts `used_robot` into the scene. A real run takes the
robot from the controller instead.

**Returns:** `RobotSpecification` — The robot to put into the scene, with where it starts and how fast its drive is.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_bullet_world_demo.demo.BulletWorldDemonstration.robot_specification`, `coraplex.demos.coraplex_failure_handling_demo.demo.FailureHandlingDemonstration.robot_specification`, `coraplex.demos.coraplex_garmi_clean_up_demo.demo.GarmiCleanUpDemonstration.robot_specification`, `coraplex.demos.coraplex_hsr_mujoco_demo.demo.MilkTransportDemonstration.robot_specification`, `experiments.daisy_gripper_demo.demo.DAiSyGripperDemonstration.robot_specification`, `experiments.real_stretch_apartment_demo.demo.StretchApartmentDemonstration.robot_specification`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:329 (RobotDemonstration.build_simulated_world)`

#### `RobotDemonstration.is_scene_populated`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L254-L262`](../../../../../coraplex/src/coraplex/demonstrations.py#L254-L262) (9 LOC)

```python
@abstractmethod
def is_scene_populated(self, *, world: World) -> bool
```

**Explanation:** Whether `world` already holds the scene, for instance because the controller
serving it was given the scene by an earlier run, in which case a real run does
not merge it in a second time.

**Parameters:**
- `world`: `World` — The world the controller serves.

**Returns:** `bool` — Whether `world` holds the scene already.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_bullet_world_demo.demo.BulletWorldDemonstration.is_scene_populated`, `coraplex.demos.coraplex_failure_handling_demo.demo.FailureHandlingDemonstration.is_scene_populated`, `coraplex.demos.coraplex_garmi_clean_up_demo.demo.GarmiCleanUpDemonstration.is_scene_populated`, `coraplex.demos.coraplex_hsr_mujoco_demo.demo.MilkTransportDemonstration.is_scene_populated`, `experiments.daisy_gripper_demo.demo.DAiSyGripperDemonstration.is_scene_populated`, `experiments.real_stretch_apartment_demo.demo.StretchApartmentDemonstration.is_scene_populated`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:345 (RobotDemonstration.fetch_real_world)`

#### `RobotDemonstration.populate_scene`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L264-L273`](../../../../../coraplex/src/coraplex/demonstrations.py#L264-L273) (10 LOC)

```python
def populate_scene(self, *, world: World) -> None
```

**Explanation:** Add what the plan needs to the freshly built map in `world`, such as the
objects it acts on and the semantic annotations of the furniture, see
`build_scene`.

Adds nothing unless a demonstration says what it needs.

**Parameters:**
- `world`: `World` — The scene, which holds no robot yet.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_bullet_world_demo.demo.BulletWorldDemonstration.populate_scene`, `coraplex.demos.coraplex_failure_handling_demo.demo.FailureHandlingDemonstration.populate_scene`, `coraplex.demos.coraplex_garmi_clean_up_demo.demo.GarmiCleanUpDemonstration.populate_scene`, `coraplex.demos.coraplex_hsr_mujoco_demo.demo.MilkTransportDemonstration.populate_scene`, `experiments.real_stretch_apartment_demo.demo.StretchApartmentDemonstration.populate_scene`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:318 (RobotDemonstration.build_scene)`

#### `RobotDemonstration.build_context_extensions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L276-L282`](../../../../../coraplex/src/coraplex/demonstrations.py#L276-L282) (7 LOC)

```python
@abstractmethod
def build_context_extensions(self, *, world: World) -> list[ContextExtension]
```

**Explanation:** Build what the plan's nodes read from their context, at least the
`coraplex.plans.context_extensions.RobotAccess` of the robot resolved in
`world`, and the `coraplex.plans.plan_transformation.PlanRewriting`
if the plan is to be rewritten.

**Parameters:**
- `world`: `World`

**Returns:** `list[ContextExtension]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_bullet_world_demo.demo.BulletWorldDemonstration.build_context_extensions`, `coraplex.demos.coraplex_failure_handling_demo.demo.FailureHandlingDemonstration.build_context_extensions`, `coraplex.demos.coraplex_garmi_clean_up_demo.demo.GarmiCleanUpDemonstration.build_context_extensions`, `coraplex.demos.coraplex_hsr_mujoco_demo.demo.MilkTransportDemonstration.build_context_extensions`, `experiments.daisy_gripper_demo.demo.DAiSyGripperDemonstration.build_context_extensions`, `experiments.real_stretch_apartment_demo.demo.StretchApartmentDemonstration.build_context_extensions`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:404 (RobotDemonstration.create_executor)`

#### `RobotDemonstration.build_statechart`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L285-L288`](../../../../../coraplex/src/coraplex/demonstrations.py#L285-L288) (4 LOC)

```python
@abstractmethod
def build_statechart(self, *, context: StatechartContext) -> Statechart
```

**Explanation:** Build the statechart this demonstration performs, in `context`.

**Parameters:**
- `context`: `StatechartContext`

**Returns:** `Statechart`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_bullet_world_demo.demo.BulletWorldDemonstration.build_statechart`, `coraplex.demos.coraplex_failure_handling_demo.demo.FailureHandlingDemonstration.build_statechart`, `coraplex.demos.coraplex_garmi_clean_up_demo.demo.GarmiCleanUpDemonstration.build_statechart`, `coraplex.demos.coraplex_hsr_mujoco_demo.demo.MilkTransportDemonstration.build_statechart`, `experiments.daisy_gripper_demo.demo.DAiSyGripperDemonstration.build_statechart`, `experiments.real_stretch_apartment_demo.demo.StretchApartmentDemonstration.build_statechart`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:428 (RobotDemonstration.run)`

#### `RobotDemonstration.segment_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L290-L299`](../../../../../coraplex/src/coraplex/demonstrations.py#L290-L299) (10 LOC)

```python
def segment_events(self, *, world: World) -> AbstractContextManager
```

**Explanation:** Segment what happens in `world` into events while the plan is performed.

Segments nothing unless a demonstration says what it wants detected.

**Parameters:**
- `world`: `World` — The world the plan is performed in.

**Returns:** `AbstractContextManager` — A context manager that segments the events while it is entered.

**Implementation Details:**
- Key calls: `nullcontext`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_bullet_world_demo.demo.BulletWorldDemonstration.segment_events`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:430 (RobotDemonstration.run)`

#### `RobotDemonstration.ros_node`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L302-L308`](../../../../../coraplex/src/coraplex/demonstrations.py#L302-L308) (7 LOC)

```python
@property
def ros_node(self) -> Node | None
```

**Explanation:** The node a real run drives the controller through.

**Returns:** `Node | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 6, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:366 (RobotDemonstration.acquire_world)`, `coraplex/src/coraplex/demonstrations.py:364 (RobotDemonstration.acquire_world)`, `coraplex/src/coraplex/demonstrations.py:406 (RobotDemonstration.create_executor)`
- Test references: `test/coraplex_test/test_demonstrations.py:199 (test_simulated_run_still_builds_its_own_world)`, `test/coraplex_test/test_optional_visualization.py:313 (test_a_debugging_action_trial_is_shown_apart_from_the_world_it_copies)`, `test/coraplex_test/test_optional_visualization.py:314 (test_a_debugging_action_trial_is_shown_apart_from_the_world_it_copies)`

#### `RobotDemonstration.build_scene`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L310-L319`](../../../../../coraplex/src/coraplex/demonstrations.py#L310-L319) (10 LOC)

```python
def build_scene(self) -> World
```

**Explanation:** Build the scene: the map of `scene_specification`, populated by
`populate_scene`.

**Returns:** `World` — A world holding the scene and no robot.

**Implementation Details:**
- Key calls: `self.populate_scene`, `self.scene_specification().create_world`, `self.scene_specification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:328 (RobotDemonstration.build_simulated_world)`, `coraplex/src/coraplex/demonstrations.py:346 (RobotDemonstration.fetch_real_world)`

#### `RobotDemonstration.build_simulated_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L321-L330`](../../../../../coraplex/src/coraplex/demonstrations.py#L321-L330) (10 LOC)

```python
def build_simulated_world(self) -> World
```

**Explanation:** Build the world for a simulated run, without contacting a controller: the scene,
with the robot of `robot_specification` put into it.

**Returns:** `World` — A world holding the scene and the robot.

**Implementation Details:**
- Key calls: `self.robot_specification().spawn`, `self.robot_specification`, `self.build_scene`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:368 (RobotDemonstration.acquire_world)`
- Test references: `test/coraplex_test/test_demonstrations.py:133 (RecordingDemonstration.build_simulated_world)`, `test/coraplex_test/test_demonstrations.py:207 (test_simulated_run_puts_the_robot_into_the_scene_it_builds)`, `test/experiments_test/daisy_gripper_demo_test/test_demo.py:55 (demonstration_world)`

#### `RobotDemonstration.fetch_real_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L332-L351`](../../../../../coraplex/src/coraplex/demonstrations.py#L332-L351) (20 LOC)

```python
def fetch_real_world(self) -> World
```

**Explanation:** Fetch the world the controller serves and keep it synchronized with it, and
merge the scene into it unless `is_scene_populated` finds it there already.

The scene's root is fixed to the root of the fetched world, which is the map frame
the robot localizes in.

**Returns:** `World` — The world the controller serves, holding the scene.

**Implementation Details:**
- Key calls: `self.is_scene_populated`, `self.build_scene`, `world.merge_world`, `FixedConnection`, `join_shared_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:369 (RobotDemonstration.acquire_world)`

#### `RobotDemonstration.acquire_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L353-L369`](../../../../../coraplex/src/coraplex/demonstrations.py#L353-L369) (17 LOC)

```python
def acquire_world(self) -> World
```

**Explanation:** Obtain the world to act on: built by `build_simulated_world` for a
simulated run, and by `fetch_real_world` otherwise.

**Returns:** `World` — The world the plan is performed in.

**Implementation Details:**
- Mutates state: `self.ros_session`, `self.visualization`
- Key calls: `self.fetch_real_world`, `issubclass`, `RvizVisualization`, `self.build_simulated_world`, `RobotDemonstrationRosSession.start`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:424 (RobotDemonstration.run)`
- Test references: `test/coraplex_test/test_demonstrations.py:195 (test_simulated_run_still_builds_its_own_world)`, `test/coraplex_test/test_demonstrations.py:237 (test_real_run_merges_the_scene_into_a_world_that_does_not_have_it)`, `test/coraplex_test/test_demonstrations.py:265 (test_real_run_does_not_merge_the_scene_into_a_world_that_has_it)`

#### `RobotDemonstration.build_simulation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L371-L376`](../../../../../coraplex/src/coraplex/demonstrations.py#L371-L376) (6 LOC)

```python
def build_simulation(self, *, world: World) -> MujocoSim
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the plan is performed in.

**Returns:** `MujocoSim` — The physics of a physically simulated run, not started yet.

**Implementation Details:**
- Key calls: `MujocoSim`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.demos.coraplex_hsr_mujoco_demo.demo.MilkTransportDemonstration.build_simulation`
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:388 (RobotDemonstration.start_simulation)`

#### `RobotDemonstration.start_simulation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L378-L390`](../../../../../coraplex/src/coraplex/demonstrations.py#L378-L390) (13 LOC)

```python
def start_simulation(self, *, world: World) -> None
```

**Explanation:** Start the physics of a run of a
`coraplex.plans.executors.PhysicallySimulatedPlanExecutor`, and let it
step for `settling_duration`. Starts nothing for any other run.

**Parameters:**
- `world`: `World` — The world the plan is performed in.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.simulation`
- Key calls: `self.simulation.step_simulation`, `self.simulation.start_stepped_simulation`, `self.build_simulation`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:425 (RobotDemonstration.run)`

#### `RobotDemonstration.create_executor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L392-L415`](../../../../../coraplex/src/coraplex/demonstrations.py#L392-L415) (24 LOC)

```python
def create_executor(self, *, world: World) -> PlanExecutor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world the plan is performed in.

**Returns:** `PlanExecutor` — An executor of `executor_type`, set up the way this demonstration performs its plan in `simulation`, if there is one, showing its runs with `visualization`.

**Implementation Details:**
- Key calls: `isinstance`, `executor_type`, `StatechartContext.with_extensions`, `self.build_context_extensions`, `partial`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:427 (RobotDemonstration.run)`
- Test references: `test/coraplex_test/test_demonstrations.py:175 (RecordingDemonstration.create_executor)`

#### `RobotDemonstration.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L417-L440`](../../../../../coraplex/src/coraplex/demonstrations.py#L417-L440) (24 LOC)

```python
def run(self) -> World
```

**Explanation:** Main template-method entry point executing a demonstration end-to-end and returning the resulting `World`. Inside a `try`/`finally` block guaranteeing `tear_down()`, it acquires either a simulated or shared real-robot world (`acquire_world()`), starts and settles MuJoCo physics when using `PhysicallySimulatedPlanExecutor`, and for `self.repetitions` iterations creates an executor, builds the statechart, compiles and executes it inside optional `segment_events(world=world)`, and closes the executor; called cross-package by `experiments` real-robot demos (`daisy_gripper_demo`, `real_stretch_apartment_demo`).

**Contract (Docstring):** Acquire a world, and perform the plan against it.

**Returns:** `World` — The world the demonstration acted on.

**Implementation Details:**
- Key calls: `self.acquire_world`, `self.start_simulation`, `range`, `self.create_executor`, `self.build_statechart`, `self.segment_events`, `nullcontext`, `executor.compile`, `executor.execute`, `executor.close` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 4, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/daisy_gripper_demo/demo.py:216 (main)`, `experiments/src/experiments/real_stretch_apartment_demo/demo.py:299 (main)`
- Intra-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:397 (main)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:524 (main)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:639 (main)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:313 (main)`
- Test references: `test/experiments_test/daisy_gripper_demo_test/test_demo.py:202 (test_the_plan_performs_in_the_simulation)`, `test/experiments_test/real_stretch_demo_test/test_real_stretch_demo_process_boundary.py:55 (test_demonstration_runs_against_a_controller_in_another_process)`

#### `RobotDemonstration.tear_down`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/demonstrations.py:L442-L453`](../../../../../coraplex/src/coraplex/demonstrations.py#L442-L453) (12 LOC)

```python
def tear_down(self) -> None
```

**Explanation:** Stop the physics, and release the ROS session if this demonstration started the
ROS context.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.ros_session`, `self.simulation`
- Key calls: `self.ros_session.stop`, `self.simulation.stop_simulation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/demonstrations.py:439 (RobotDemonstration.run)`
- Test references: `test/coraplex_test/test_demonstrations.py:180 (RecordingDemonstration.tear_down)`, `test/coraplex_test/test_demonstrations.py:201 (test_simulated_run_still_builds_its_own_world)`, `test/coraplex_test/test_demonstrations.py:239 (test_real_run_merges_the_scene_into_a_world_that_does_not_have_it)`, `test/coraplex_test/test_demonstrations.py:267 (test_real_run_does_not_merge_the_scene_into_a_world_that_has_it)`
