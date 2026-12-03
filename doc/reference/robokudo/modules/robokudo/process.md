[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.process`

- **Source:** [`robokudo/src/robokudo/process.py`](../../../../../robokudo/src/robokudo/process.py) (301 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RoboKudo`, the top-level perception runtime process orchestrator. Spins the ROS 2 node in a background `SingleThreadedExecutor`, discovers and joins a shared `semantic_digital_twin` world (or creates and optionally publishes an isolated local world), registers the blackboard singleton, builds and sets up the behavior tree via `grow_tree`, and drives the rate-limited tick loop.

> **Module docstring:** The RoboKudo perception process.

A `RoboKudo` runs one analysis engine on the semantic digital twin perception
perceives into: the world another process serves, kept in sync with it in both
directions, or else an empty world of its own.

## Contents

- **Classes:** [`RoboKudo`](#class-robokudo) (6 methods)

## Classes

### Class `RoboKudo`

**Source:** [`robokudo/src/robokudo/process.py:L58-L301`](../../../../../robokudo/src/robokudo/process.py#L58-L301) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 50 test

The RoboKudo perception process, running an analysis engine on a world.

The engine's pipelines perceive into `world`; annotators reach it through
their pipeline. Only one RoboKudo runs per process, since the blackboard its
behaviour tree uses is shared by the whole process.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Node` | *(required)* | The node perception communicates through, served by `executor` until `close`. |
| `analysis_engine` | `AnalysisEngineInterface` | *(required)* | The engine whose behaviour tree perceives. |
| `world_discovery_timeout` | `timedelta` | `timedelta(seconds=2)` | How long to look for a process serving a shared world before perceiving into a world of its own. |
| `world_fetch_timeout` | `timedelta` | `timedelta(seconds=300)` | How long the process serving a shared world may take to send it. |
| `publishes_own_world` | `bool` | `False` | Whether to publish a world of its own to RViz, as markers and as the tf frames of the objects in it.  A shared world is published by the process serving it. |
| `world` | `World` | `field(init=False)` | The world perception perceives into: the shared world, or an empty world of its own if no process serves one. |
| `world_publisher` | `VizMarkerPublisher \| None` | `field(init=False, default=None)` | Publishes a world of its own, from the first pass on that gave it a world frame, if `publishes_own_world`; None until then. |
| `synchronizer` | `WorldSynchronizer \| None` | `field(init=False, default=None)` | Shares the world with other processes; None while perception keeps its world to itself. |
| `tree` | `BehaviourTree \| None` | `field(init=False, default=None)` | The behaviour tree of `analysis_engine`; None until `start`. |
| `pipeline` | `Pipeline \| None` | `field(init=False, default=None)` | The pipeline at the root of the tree of `analysis_engine`; None until `start`. |
| `executor` | `SingleThreadedExecutor` | `field(init=False)` | Serves the services, actions and subscriptions of `node`. |
| `executor_thread` | `Thread` | `field(init=False)` | The thread `executor` serves `node` in. |

#### `RoboKudo.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/process.py:L136-L169`](../../../../../robokudo/src/robokudo/process.py#L136-L169) (34 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Starts the background ROS 2 `SingleThreadedExecutor` thread spinning `self.node` and resolves the `semantic_digital_twin` `World` for the process. Probes for a shared world service via `find_world_fetcher_service` (within `world_discovery_timeout`); if found, joins the synchronized world via `join_shared_world` and captures `WorldSynchronizer.of_world(self.world)`, otherwise falls back to an isolated local `World()`. Uses an `ExitStack` rollback callback to guarantee `self.close()` runs if initialization or world fetching fails.

**Contract (Docstring):** Serve `node` in the background and join the world a process serves,
keeping it in sync in both directions, or else perceive into an empty world of
its own. If joining fails, `node` is no longer served.

> **Note:** No other executor may serve `node`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.executor`, `self.executor_thread`, `self.synchronizer`, `self.world`
- Key calls: `ExitStack`, `closing_on_failure.callback`, `find_world_fetcher_service`, `self.world_discovery_timeout.total_seconds`, `logging.getLogger(LOGGING_IDENTIFIER_MAIN_EXECUTABLE).warning`, `logging.getLogger`, `World`, `join_shared_world`, `self.world_fetch_timeout.total_seconds`, `WorldSynchronizer.of_world` (+5 more)
- Raises: `TimeoutError` (If the process serving a shared world does not send it within `world_fetch_timeout`.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RoboKudo.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/process.py:L173-L207`](../../../../../robokudo/src/robokudo/process.py#L173-L207) (35 LOC)

```python
def start(self, *, include_gui: bool=True, visualizer_types: list[type] | None=None) -> None
```

**Explanation:** Registers this `RoboKudo` instance as the process singleton on the `py_trees` `Blackboard` under `BBIdentifier.ROBOKUDO` (raising `RoboKudoAlreadyRunningError` if already set) and materializes the analysis engine's behavior tree via `analysis_engine.implementation()`. Verifies that the tree root is a `Pipeline` (else raising `EngineRootIsNotAPipelineError`), binds `behaviour.world = self.world` across all nested `Pipeline` nodes, wraps the tree with visualization/blackboard infrastructure via `grow_tree`, and runs `setup_with_descendants_on_behavior`.

**Contract (Docstring):** Become the RoboKudo of this process and build the behaviour tree, whose
pipelines perceive into `world`.

**Parameters:**
- `include_gui`: `bool` = `True` — Whether to show the visualizers.
- `visualizer_types`: `list[type] | None` = `None` — The visualizers to show; all of them when None.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.pipeline`, `self.tree`
- Key calls: `setup_with_descendants_on_behavior`, `grow_tree`, `engine_tree.iterate`, `isinstance`, `blackboard.set`, `EngineRootIsNotAPipelineError`, `self.analysis_engine.name`, `type`, `self.analysis_engine.implementation`, `blackboard.exists` (+2 more)
- Raises: `EngineRootIsNotAPipelineError` (If the tree of `analysis_engine` is not rooted at a pipeline.); `RoboKudoAlreadyRunningError` (If another RoboKudo runs in this process.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/scripts/main.py:202 (main)`
- Test references: `test/robokudo_test/test_process.py:914 (TestPublishingItsOwnWorld.test_leaves_publishing_a_shared_world_to_the_process_serving_it)`

#### `RoboKudo.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/process.py:L209-L246`](../../../../../robokudo/src/robokudo/process.py#L209-L246) (38 LOC)

```python
def run(self, *, tick_rate: float=5.0) -> None
```

**Explanation:** Main perception execution loop invoked by the CLI (`robokudo.scripts.main`) that paces calls to `self.tick_tree()` at `tick_rate` Hz while `rclpy.ok(context=self.node.context)` remains true. Initializes the blackboard `CAS` key to `None`, sleeps for the remaining monotonic interval between ticks, measures per-tick duration, exits cleanly if the root's first top-level child transitions to `Status.FAILURE`, and catches/logs unexpected tick exceptions without crashing the perception loop.

**Contract (Docstring):** Tick the behaviour tree until its first top-level child fails or the ROS context
of `node` shuts down, as it does on SIGINT and SIGTERM.

An exception raised while ticking is logged and ticking goes on.

**Parameters:**
- `tick_rate`: `float` = `5.0` — How often to tick per second.

**Returns:** `None`

**Implementation Details:**
- Key calls: `rclpy.ok`, `time.monotonic`, `time.sleep`, `logger.debug`, `timer`, `self.tick_tree`, `logger.error`, `traceback.format_exc`, `Blackboard().set`, `Blackboard` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/main.py:206 (main)`

#### `RoboKudo.tick_tree`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/process.py:L248-L262`](../../../../../robokudo/src/robokudo/process.py#L248-L262) (15 LOC)

```python
def tick_tree(self) -> None
```

**Explanation:** Tick the behaviour tree once.

Publishing a world of its own starts once it has a world frame, as
`publishes_own_world` asks.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.start_publishing_own_world`, `self.tree.tick`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/process.py:236 (RoboKudo.run)`
- Test references: `test/robokudo_test/test_process.py:798 (TestObjectsOfAFinishedPass.test_objects_of_a_finished_pass_reach_the_world)`, `test/robokudo_test/test_process.py:812 (TestObjectsOfAFinishedPass.test_failed_pass_puts_nothing_into_the_world)`, `test/robokudo_test/test_process.py:828 (TestObjectsOfAFinishedPass.test_pass_without_a_world_updating_annotator_puts_nothing_into_the_world)`, `test/robokudo_test/test_process.py:862 (TestPublishingItsOwnWorld.test_publishes_its_objects_without_claiming_the_frames_of_the_camera_pose)`, `test/robokudo_test/test_process.py:885 (TestPublishingItsOwnWorld.test_publishes_markers_of_its_objects)` (+4 more)

#### `RoboKudo.start_publishing_own_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/process.py:L264-L280`](../../../../../robokudo/src/robokudo/process.py#L264-L280) (17 LOC)

```python
def start_publishing_own_world(self) -> None
```

**Explanation:** Publish `world` as markers and as tf frames named under the package name,
joined to the unprefixed world frame.

Its frames thus never claim those of the tf tree perception reads the camera
poses from, which also holds its cameras.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.world_publisher`
- Key calls: `VizMarkerPublisher`, `TFPublisher`, `TfFrameNames`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/process.py:262 (RoboKudo.tick_tree)`

#### `RoboKudo.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/process.py:L282-L301`](../../../../../robokudo/src/robokudo/process.py#L282-L301) (20 LOC)

```python
def close(self) -> None
```

**Explanation:** Stop sharing and publishing the world and serving `node`, and make room
for another RoboKudo in this process.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.synchronizer`, `self.world_publisher`
- Key calls: `blackboard.exists`, `blackboard.get`, `blackboard.unset`, `Blackboard`, `self.executor_thread.join`, `self.executor.shutdown`, `self.synchronizer.close`, `self.world_publisher.stop`, `self.world_publisher.tf_publisher.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/process.py:154 (RoboKudo.__post_init__)`, `robokudo/src/robokudo/scripts/main.py:212 (main)`
- Test references: `test/robokudo_test/test_process.py:482 (TestJoiningSharedWorld.test_closed_robokudo_no_longer_shares_its_world)`, `test/robokudo_test/test_process.py:919 (TestPublishingItsOwnWorld.test_leaves_publishing_a_shared_world_to_the_process_serving_it)`
