[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_tracy_montessori_demo.real_demo`

- **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py) (160 lines)
- **Package / Subpackage:** `coraplex`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Real-robot runner (`RealRunner` and `RunningRobot`) for the Tracy Montessori shape-sorting demo. Launches `giskardpy_ros` with the configured `TracyGiskardLaunchFile`, spins a background `MultiThreadedExecutor` to call `join_shared_world`, populates the board and pieces into the shared world, and executes `ShapeSortingPlan` via `RealRobotPlanExecutor`.

> **Module docstring:** The montessori demo carried out by the real Tracy, through giskard.

Run it from this folder::

    python real_demo.py

The world is not built here but fetched from the running stack, so the robot the plan
addresses is the one the controllers already hold, and a synchronizer keeps it in step
with what the robot actually does. The board and the pieces are then stood in that world.

## Contents

- **Classes:** [`RunningRobot`](#class-runningrobot) (0 methods), [`RealRunner`](#class-realrunner) (3 methods)

## Classes

### Class `RunningRobot`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:L50-L64`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py#L50-L64) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The real Tracy's stack, up and reachable: its world and the node the demo talks
through.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world fetched from the stack, kept in step with what the robot does. |
| `node` | `Node` | *(required)* | The demo's own node, spun on a thread of its own. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RealRunner`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:L68-L153`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py#L68-L153) | **Bases:** `DemoRunner` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Carries the sorting plan out on the real robot, bringing its controllers up first.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `giskard_launch_file` | `TracyGiskardLaunchFile` | `TracyGiskardLaunchFile.STANDALONE` | The launch file that brings up the giskard controlling the robot. |
| `controller_start_up_time` | `timedelta` | `timedelta(seconds=8)` | How long the controllers are given to come up before anything talks to them. |
| `world_fetch_timeout` | `timedelta` | `timedelta(seconds=300)` | How long fetching the world may take: as long as giskardpy's own client waits, since the server may still be parsing the robot's description. |
| `node_name` | `str` | `'tracy_montessori_demo_real'` | The name of the demo's own ROS node. |

#### `RealRunner.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:L94-L112`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py#L94-L112) (19 LOC)

```python
def run(self) -> None
```

**Explanation:** Entry point for running the Tracy Montessori demo on the real robot or standalone Giskard stack: enters `self.running_robot()`, populates the board and pieces into the synchronized `robot.world`, constructs a `RealRobotPlanExecutor` with `self.plan_adaptations()`, and compiles, executes, and closes `ShapeSortingPlan`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.running_robot`, `self.scene.populate`, `robot.world.get_semantic_annotations_by_type`, `RealRobotPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `self.plan_adaptations`, `executor.compile`, `ShapeSortingPlan(scene=self.scene).build`, `ShapeSortingPlan` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:160 (<module>)`

#### `RealRunner.plan_adaptations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:L114-L123`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py#L114-L123) (10 LOC)

```python
def plan_adaptations(self) -> list[PlanTransformation]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[PlanTransformation]` — The plan transformations of a `RealRobotPlanExecutor`, without `DriveRobotiqGrippersThroughTheirActionServers` when `giskard_launch_file` is `TracyGiskardLaunchFile.STANDALONE`.

**Implementation Details:**
- Key calls: `DriveRobotiqGrippersThroughTheirActionServers`, `CloseFingersToObjectWidth`, `DetectWithRoboKudo`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:104 (RealRunner.run)`

#### `RealRunner.running_robot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:L126-L153`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py#L126-L153) (28 LOC)

```python
@contextmanager
def running_robot(self) -> Iterator[RunningRobot]
```

**Explanation:** Context manager that launches `ros2 launch giskardpy_ros <giskard_launch_file>` in its own process group, waits `controller_start_up_time`, initializes `rclpy` with a background-spun `MultiThreadedExecutor`, synchronizes `world` via `join_shared_world`, yields `RunningRobot(world, node)`, and terminates the launched controller process group with `SIGTERM` in `finally`.

**Contract (Docstring):** Bring the robot's controllers up and fetch the world they hold; shut them down
when the demo is done.

**Returns:** `Iterator[RunningRobot]` — The running robot, for as long as the context lasts.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `rclpy.init`, `rclpy.create_node`, `MultiThreadedExecutor`, `executor.add_node`, `threading.Thread(target=executor.spin, daemon=True, name='rclpy-executor').start`, `threading.Thread`, `join_shared_world`, `self.world_fetch_timeout.total_seconds`, `RunningRobot`, `os.killpg` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:95 (RealRunner.run)`
