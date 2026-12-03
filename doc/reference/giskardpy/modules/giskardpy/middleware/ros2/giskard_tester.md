[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.giskard_tester`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py) (181 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract `GiskardTester` harness that spins up an in-process standalone `Giskard` server on a background thread paired with a `GiskardClientExecutorNode` client (`api`). Used by both `giskardpy` integration tests and `experiments` (`BenchmarkRobot`, `CollisionAvoidanceScenario`, `ScenarioRunner`) to run full action-server round trips, mutate the world via `add_box_to_world`/`add_urdf_to_world`, synchronize cycles, and tear down cleanly.

> **Module docstring:** A standalone Giskard with a motion server and a client in one process.

## Contents

- **Classes:** [`GiskardTester`](#class-giskardtester) (8 methods)

## Classes

### Class `GiskardTester`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L33-L181`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L33-L181) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 12 test

A standalone Giskard with a motion server running in the background and a client
talking to it, for tests that go through the action server.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `api` | `GiskardClientExecutorNode` | `field(init=False)` | The client that sends goals to `giskard` and keeps its own copy of the world. |
| `giskard` | `Giskard` | `field(init=False)` | The Giskard under test, built by `setup_giskard`. |

#### `GiskardTester.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L49-L55`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L49-L55) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Constructs the `Giskard` instance via abstract `setup_giskard()`, runs `giskard.setup()`, caches `self.default_root`, starts `giskard.motion_server` on a background thread, waits one completed server cycle, and instantiates `self.api` as a `GiskardClientExecutorNode(node_name='tests')` connected to it.

**Implementation Details:**
- Mutates state: `self.api`, `self.default_root`, `self.giskard`
- Key calls: `GiskardClientExecutorNode`, `self.wait_for_cycles`, `self.giskard.motion_server.start_in_background`, `self.giskard.setup`, `self.setup_giskard`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_hsr.py:43 (HSRTester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:83 (PR2Tester.__post_init__)`, `test/giskardpy_test/test_ros2_stuff/test_integration_stretch.py:50 (StretchTester.__post_init__)`

#### `GiskardTester.setup_giskard`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L58-L61`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L58-L61) (4 LOC)

```python
@abstractmethod
def setup_giskard(self) -> Giskard
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Giskard` — The Giskard to test, not yet set up.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `experiments.control_loop_experiments.scenarios.BenchmarkRobot.setup_giskard`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:50 (GiskardTester.__post_init__)`

#### `GiskardTester.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L64-L69`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L64-L69) (6 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** The world of the Giskard under test, as opposed to the client's copy in
`api`.

**Returns:** `World` — Returns `self.giskard.executor.context.world`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 15, tests: 28)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:52 (GiskardTester.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:75 (GiskardTester.has_odometry_joint)`
- Test references: `test/giskardpy_test/conftest.py:214 (giskard_factory._create_giskard)`, `test/giskardpy_test/conftest.py:227 (giskard_factory._create_giskard)`, `test/giskardpy_test/test_ros2_stuff/test_integration_daisy.py:107 (test_joints1)`, `test/giskardpy_test/test_ros2_stuff/test_integration_daisy.py:117 (test_joints1)`, `test/giskardpy_test/test_ros2_stuff/test_integration_daisy.py:118 (test_joints1)` (+23 more)

#### `GiskardTester.has_odometry_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L71-L76`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L71-L76) (6 LOC)

```python
def has_odometry_joint(self) -> bool
```

**Explanation:** Looks up the primary `AbstractRobot` in `self.world` and returns `True` if `robot.drive` is an `OmniDrive`. Called cross-package by `experiments` (`BenchmarkRobot.teleport_to_configuration`) to decide how base poses are reset between benchmark trials.

**Returns:** `bool` — Whether the robot drives with an omnidirectional drive.

**Implementation Details:**
- Key calls: `isinstance`, `self.world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:257 (BenchmarkRobot.teleport_to_configuration)`
- Test references: `test/giskardpy_test/conftest.py:225 (giskard_factory._create_giskard)`

#### `GiskardTester.wait_for_cycles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L78-L89`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L78-L89) (12 LOC)

```python
def wait_for_cycles(self, *, number_of_cycles: int=5) -> None
```

**Explanation:** Block until the motion server completed that many more cycles.

Control cycles count too, so this also returns while a goal is being executed.

**Parameters:**
- `number_of_cycles`: `int` = `5` — How many cycles to wait for.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sleep`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:54 (GiskardTester.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:143 (GiskardTester.add_box_to_world)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:181 (GiskardTester.add_urdf_to_world)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:338 (test_buffer_zone_scaling_sent_to_the_server_shrinks_the_buffer_zone_near_the_goal)`

#### `GiskardTester.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L91-L105`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L91-L105) (15 LOC)

```python
def close(self) -> None
```

**Explanation:** Stops `giskard.motion_server`'s background thread first (preventing concurrent world/ROS access), calls `giskard.close_world_model_ros_interface()`, and closes `self.api`. Used cross-package by `experiments` (`ScenarioRunner.run`) and integration test fixtures for leak-free shutdown.

**Contract (Docstring):** Stop the motion server and the client, and detach Giskard from the world.

The motion server's background thread is stopped first: it is the only thing
that could still touch the ros node or the world once this method returns. The
ros node is destroyed between tests while worlds are kept alive, so a callback
left registered here would publish on a node that is already gone.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.api.close`, `self.giskard.close_world_model_ros_interface`, `self.giskard.motion_server.stop`
- Raises: `MotionServerThreadStillRunningError` (If the background thread does not stop in time.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:781 (ScenarioRunner.run)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:312 (benchmark_robot)`

#### `GiskardTester.add_box_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L109-L143`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L109-L143) (35 LOC)

```python
def add_box_to_world(self, *, name: str, size: tuple[float, float, float], pose: HomogeneousTransformationMatrix, parent_link: KinematicStructureEntity | None=None) -> None
```

**Explanation:** Transforms `pose` into `parent_link` (defaulting to `api.world.root`), creates a `Body` with matching collision and visual `Box` geometry of dimensions `size`, attaches it via a `FixedConnection` inside `api.world.modify_world()`, and calls `wait_for_cycles()` so the background `MotionServer` ingests the synchronized obstacle. Used cross-package by `experiments` (`CollisionAvoidanceScenario.prepare`).

**Contract (Docstring):** Adds a box to the client's world, attached to `parent_link` at `pose`, and
waits for the motion server to pick it up.

**Parameters:**
- `name`: `str`
- `size`: `tuple[float, float, float]` — Edge lengths along x, y and z.
- `pose`: `HomogeneousTransformationMatrix`
- `parent_link`: `KinematicStructureEntity | None` = `None` — The entity the box is fixed to, the world's root if `None`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.wait_for_cycles`, `self.api.world.modify_world`, `Body`, `PrefixedName`, `Box`, `Scale`, `box.collision.append`, `box.visual.append`, `FixedConnection`, `self.api.world.add_connection` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:392 (CollisionAvoidanceScenario.prepare)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:235 (test_bodies_added_relative_to_the_gripper_are_placed_there_on_the_server)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:241 (test_bodies_added_relative_to_the_gripper_are_placed_there_on_the_server)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:244 (test_bodies_added_relative_to_the_gripper_are_placed_there_on_the_server)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:247 (test_bodies_added_relative_to_the_gripper_are_placed_there_on_the_server)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:297 (test_buffer_zone_scaling_sent_to_the_server_shrinks_the_buffer_zone_near_the_goal)` (+1 more)

#### `GiskardTester.add_urdf_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py:L145-L181`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/giskard_tester.py#L145-L181) (37 LOC)

```python
def add_urdf_to_world(self, *, name: str, file_path: str, pose: HomogeneousTransformationMatrix, parent_link: str | PrefixedName | None=None) -> None
```

**Explanation:** Resolves `parent_link` (accepting a string, `PrefixedName`, or `None` for the root), parses the URDF/xacro at `file_path` with `prefix=name` via `URDFParser.from_file`, merges the resulting world into `self.api.world` via a `FixedConnection` at `pose`, and waits for server cycles to sync the new bodies. Called cross-package by `experiments` (`BenchmarkRobot.add_environment`).

**Contract (Docstring):** Merges the bodies described by the URDF or xacro file at `file_path` into the
client's world at `pose` and waits for the motion server to pick them up.

**Parameters:**
- `name`: `str` — Prefix of the merged bodies' names.
- `file_path`: `str` — The path to the URDF or xacro file, `package://` paths included.
- `pose`: `HomogeneousTransformationMatrix`
- `parent_link`: `str | PrefixedName | None` = `None` — Name of the entity the URDF's root is fixed to, the world's root if `None`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.wait_for_cycles`, `self.api.world.modify_world`, `FixedConnection`, `self.api.world.merge_world`, `urdf_parser.create_world`, `URDFParser.from_file`, `self.api.world.get_kinematic_structure_entity_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:282 (BenchmarkRobot.add_environment)`
