[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.testing`

- **Source:** [`coraplex/src/coraplex/testing.py`](../../../../../coraplex/src/coraplex/testing.py) (336 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 4 top-level functions, 9 total functions/methods (6 active, 1 test-only, 2 unreferenced)

## Overview

Provides shared world builders, visualization helpers, tool mounting, scan-pose generation, and subprocess lifecycle utilities used across `coraplex` tests, demos, and `experiments` scripts. Exposes cross-package utilities `setup_world` (PR2 in the IAI apartment with milk and cereal), `attach_tool`, `selected_visualizations`, test-only `_make_sine_scan_poses`, and the `StandaloneProcess` context manager.

> **Module docstring:** Worlds, visualizations and processes shared by the coraplex tests and demos.

## Contents

- **Top-Level Functions:** [`selected_visualizations`](#selected_visualizations), [`attach_tool`](#attach_tool), [`setup_world`](#setup_world), [`_make_sine_scan_poses`](#_make_sine_scan_poses)
- **Classes:** [`StandaloneProcess`](#class-standaloneprocess) (5 methods)

## Top-Level Functions

### `selected_visualizations`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/testing.py:L57-L69`](../../../../../coraplex/src/coraplex/testing.py#L57-L69) (13 LOC)

```python
def selected_visualizations(ros_node: Node | None) -> list[ExecutorExtension]
```

**Explanation:** Returns `[RvizVisualization(ros_node=ros_node)]` when `VizMarkerPublisher` is importable and `ros_node` is provided, or an empty list in headless/non-ROS environments. Used cross-package by `experiments/tool_based_actions/simple_demo/` (`demo_cutting`, `demo_mixing`, `demo_pouring`, `demo_wiping`) and `coraplex` tests.

**Contract (Docstring):** > **Note:**
    Add the same visualizations to every executor of one demo. Each call returns a
    new one.

**Parameters:**
- `ros_node`: `Node | None` — The ROS node RViz publishes through.

**Returns:** `list[ExecutorExtension]` — An RViz visualization when ROS is available and `ros_node` is given, as executor extensions; empty when headless.

**Implementation Details:**
- Key calls: `RvizVisualization`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:99 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:84 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:92 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py:75 (main)`
- Intra-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:256 (<module>)`
- Test references: `test/coraplex_test/test_optional_visualization.py:187 (test_testing_helper_stays_headless_without_ros)`, `test/coraplex_test/test_optional_visualization.py:191 (test_testing_helper_stays_headless_without_a_ros_node)`, `test/coraplex_test/test_optional_visualization.py:195 (test_testing_helper_shows_rviz_with_ros)`

### `attach_tool`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/testing.py:L72-L92`](../../../../../coraplex/src/coraplex/testing.py#L72-L92) (21 LOC)

```python
def attach_tool(world: World, arm: Arm, tool_world: World, mount: dict) -> Body
```

**Explanation:** Rigidly mounts a parsed `tool_world` onto `arm.end_effector.tool_frame` inside `world` by creating a `FixedConnection` with transform `HomogeneousTransformationMatrix.from_xyz_rpy(reference_frame=tool_frame, **mount)` and merging `tool_world` inside `world.modify_world()`. Returns the mounted tool root `Body`; called cross-package by tool-based experiment demos (`demo_cutting`, `demo_mixing`, `demo_pouring`).

**Contract (Docstring):** Rigidly attach a tool mesh to the arm's tool frame.

**Parameters:**
- `world`: `World` — The world the robot lives in.
- `arm`: `Arm` — The arm the tool is mounted on.
- `tool_world`: `World` — The world containing the parsed tool mesh.
- `mount`: `dict` — Keyword arguments describing the mount transform.

**Returns:** `Body` — The tool's root body inside `world`.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.merge_world`, `FixedConnection`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:59 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:53 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:54 (main)`

### `setup_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`coraplex/src/coraplex/testing.py:L95-L141`](../../../../../coraplex/src/coraplex/testing.py#L95-L141) (47 LOC)

```python
def setup_world() -> World
```

**Explanation:** Builds a standard test and experiment apartment world containing a PR2 robot on an `OmniDrive` at `(1.5, 2.5, 0)` together with `milk.stl` (annotated as `Milk`) and `breakfast_cereal.stl` placed on the kitchen counter. Parses URDF/STL assets from `iai_pr2_description`, `iai_apartment`, and `iai_objects`; used cross-package by `experiments/src/experiments/querying.py` (`build_executor`) and all four `tool_based_actions/simple_demo` scripts.

**Contract (Docstring):** The apartment with a PR2 on an omnidirectional drive and a milk carton and a cereal box
on a counter.

**Returns:** `World`

**Implementation Details:**
- Key calls: `apartment_world.modify_world`, `apartment_world.add_semantic_annotation`, `Milk`, `apartment_world.get_body_by_name`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `pr2_sem_world.get_body_by_name`, `OmniDrive.create_with_dofs`, `apartment_world.merge_world`, `STLParser('package://iai_objects/objects/breakfast_cereal.stl').create_world`, `STLParser` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/querying.py:153 (build_executor)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:46 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:41 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:42 (main)`, `experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py:36 (main)`

### `_make_sine_scan_poses`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/testing.py:L144-L238`](../../../../../coraplex/src/coraplex/testing.py#L144-L238) (95 LOC)

```python
def _make_sine_scan_poses(anchor: Pose, lanes: int=6, lane_spacing: float=0.03, y_span: float=0.18, amplitude: float=0.005, wiggles: float=1.0, points_per_lane: int=16, lane_axis: str='z') -> list[Pose]
```

**Explanation:** Test-only utility that generates a boustrophedon multi-lane 3D sinusoidal scanning trajectory around `anchor`, preserving `anchor.quaternion` and `anchor.reference_frame`. Iterates over `lanes` alternating travel direction along `y` over `y_span`, superimposing `amplitude * sin(...)` wiggles with `wiggles` cycles onto either the `x` or `z` lane axis (raising `ValueError` for invalid `lane_axis`).

**Contract (Docstring):** Generates a set of 3D poses following a sine wave pattern for scanning purposes.

This function creates a series of 3D positions and orientations based on a
sine wave pattern. The generated poses are arranged into multiple parallel
lanes, with configurable parameters such as lane spacing, sine wave amplitude,
number of waves (wiggles), and number of points per lane. The lanes can be
aligned along either the x-axis or z-axis, and the scanning pattern is centered
around the anchor pose provided.

**Parameters:**
- `anchor`: `Pose` — The starting pose that defines the reference frame, initial position, and orientation for the generated poses.
- `lanes`: `int` = `6` — The number of parallel lanes to generate in the scanning pattern. Default is 6.
- `lane_spacing`: `float` = `0.03` — The spacing between adjacent lanes. Default is 0.03.
- `y_span`: `float` = `0.18` — The range of y-coordinates over which the sine wave pattern is distributed in each lane. Default is 0.18.
- `amplitude`: `float` = `0.005` — The amplitude of the sine wave defining the deviation from the lane center. Default is 0.005.
- `wiggles`: `float` = `1.0` — The number of complete sine wave oscillations in each lane. Default is 1.0.
- `points_per_lane`: `int` = `16` — The number of discrete poses generated per lane. Default is 16.
- `lane_axis`: `str` = `'z'` — The axis along which the lanes are arranged. Accepted values are "x" or "z". Default is "z".

**Returns:** `list[Pose]` — A list of PoseStamped objects, where each object defines a 3D pose in the generated scanning pattern.

**Implementation Details:**
- Key calls: `range`, `np.linspace(y_min, y_max, points_per_lane).flatten`, `np.linspace`, `max`, `np.sin`, `np.full_like`, `zip`, `poses.append`, `Pose.from_xyz_quaternion`, `float` (+1 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:395 (test_move_tcp_follows_sine_waypoints)`

## Classes

### Class `StandaloneProcess`

**Source:** [`coraplex/src/coraplex/testing.py:L246-L336`](../../../../../coraplex/src/coraplex/testing.py#L246-L336) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 6 test

A component launched as its own process and stopped again when the test is done.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `launcher_path` | `Path` | *(required)* | Script to run. |
| `is_ready` | `Callable[[], bool]` | *(required)* | Whether the launched component is up yet.  Supplied by the caller because only it knows what the component announces and which node to look from. |
| `arguments` | `list[str]` | `field(default_factory=list)` | Command-line arguments passed to the script. |
| `ready_timeout` | `float` | `READY_TIMEOUT` | How long to wait for `is_ready` to hold. |
| `shutdown_timeout` | `float` | `SHUTDOWN_TIMEOUT` | How long to let the process shut down after SIGINT before killing it. |
| `process` | `subprocess.Popen \| None` | `field(init=False, default=None)` | The launched process, once started. |

#### `StandaloneProcess.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/testing.py:L284-L298`](../../../../../coraplex/src/coraplex/testing.py#L284-L298) (15 LOC)

```python
def start(self) -> None
```

**Explanation:** Launch the process and block until it is ready.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.process`
- Key calls: `self.wait_until_ready`, `subprocess.Popen`, `str`, `os.pathsep.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/testing.py:332 (StandaloneProcess.__enter__)`
- Test references: `test/coraplex_test/test_perception_process_boundary.py:81 (pipeline_process_reporting.start)`

#### `StandaloneProcess.wait_until_ready`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/testing.py:L300-L316`](../../../../../coraplex/src/coraplex/testing.py#L300-L316) (17 LOC)

```python
def wait_until_ready(self) -> None
```

**Explanation:** Block until the launched component announces itself.

**Returns:** `None`

**Implementation Details:**
- Key calls: `TimeoutError`, `time.monotonic`, `self.process.poll`, `pytest.fail`, `self.is_ready`, `time.sleep`
- Raises: `TimeoutError` (If it does not within `ready_timeout`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/testing.py:298 (StandaloneProcess.start)`

#### `StandaloneProcess.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/testing.py:L318-L329`](../../../../../coraplex/src/coraplex/testing.py#L318-L329) (12 LOC)

```python
def stop(self) -> None
```

**Explanation:** Interrupt the process, killing it if it outstays its shutdown budget.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.process.wait`, `self.process.kill`, `os.killpg`, `os.getpgid`, `self.process.poll`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/testing.py:336 (StandaloneProcess.__exit__)`

#### `StandaloneProcess.__enter__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`coraplex/src/coraplex/testing.py:L331-L333`](../../../../../coraplex/src/coraplex/testing.py#L331-L333) (3 LOC)

```python
def __enter__(self) -> StandaloneProcess
```

**Explanation:** Context-manager entry hook that invokes `self.start()` to launch the subprocess and block until `self.is_ready()` becomes true, then returns `self`.

**Returns:** `StandaloneProcess`

**Implementation Details:**
- Key calls: `self.start`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StandaloneProcess.__exit__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`coraplex/src/coraplex/testing.py:L335-L336`](../../../../../coraplex/src/coraplex/testing.py#L335-L336) (2 LOC)

```python
def __exit__(self, exception_type, exception, traceback) -> None
```

**Explanation:** Context-manager exit hook that invokes `self.stop()`, sending `SIGINT` to the subprocess's process group and escalating to `kill()` if it fails to terminate within `shutdown_timeout`.

**Parameters:**
- `exception_type`
- `exception`
- `traceback`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.stop`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
