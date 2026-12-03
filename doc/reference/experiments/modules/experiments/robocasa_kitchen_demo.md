[Master Index](../../../README.md) / [Package Guide (`experiments`)](../../README.md)

# Module `experiments.robocasa_kitchen_demo`

- **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py) (494 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 3 classes, 7 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Interactive CLI demo and reusable live-session loader (`load_kitchen`, `_spawn_robot_and_prepare_pick_up`, `_start_rviz_publisher`, `KitchenSceneSummary`, `main`) for loading RoboCasa MuJoCo kitchens into a CRAM `World` via `RoboCasaDatasetLoader`. Summarizes attached semantic annotations (`AnnotatedBody`), optionally spawns a PR2 with `OmniDrive` facing the largest `CounterTop` with a RoboCasa `Apple` placed on it to run a park-torso-pickup `Statechart`, and optionally streams live TF and RViz `VizMarkerPublisher` updates on a daemon thread.

> **Module docstring:** Load a RoboCasa kitchen scene into a CRAM
`semantic_digital_twin.world.World`.

RoboCasa ships kitchens as robosuite/MuJoCo assets. This demo drives the
`semantic_digital_twin.adapters.robocasa_dataset.loader.RoboCasaDatasetLoader`
adapter to compose one such kitchen, parse it into CRAM's semantic world model, and
report the bodies and semantic annotations the adapter attached (cabinets, drawers,
handles, doors, ...). With `--robot` it also spawns a PR2 at a counter and has it pick
up an apple resting on the counter surface, and with `--visualize` it publishes the
world as RViz markers so the kitchen can be inspected visually.

Run with (the `experiments` package must be importable)::

    python -m experiments.robocasa_kitchen_demo
    python -m experiments.robocasa_kitchen_demo --layout LAYOUT005 --style STYLE003
    python -m experiments.robocasa_kitchen_demo --robot --visualize

> **Note:**
    The kitchen assets must be downloaded once via
    `python -m robocasa.scripts.download_kitchen_assets` before this demo can build a
    scene.

## Contents

- **Top-Level Functions:** [`_start_rviz_publisher`](#_start_rviz_publisher), [`_counter_top_surface`](#_counter_top_surface), [`_largest_counter_top`](#_largest_counter_top), [`_spawn_robot_and_prepare_pick_up`](#_spawn_robot_and_prepare_pick_up), [`load_kitchen`](#load_kitchen), [`_parse_arguments`](#_parse_arguments), [`main`](#main)
- **Classes:** [`AnnotatedBody`](#class-annotatedbody) (1 methods), [`KitchenSceneSummary`](#class-kitchenscenesummary) (2 methods), [`CounterSurface`](#class-countersurface) (0 methods)

## Top-Level Functions

### `_start_rviz_publisher`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L167-L213`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L167-L213) (47 LOC)

```python
def _start_rviz_publisher(world: World, tf_period_seconds: float=0.1, marker_period_seconds: float=2.0) -> threading.Thread | None
```

**Explanation:** Starts a background ROS 2 daemon thread (`rclpy.spin`) publishing TF frames (`TFPublisher`) every `tf_period_seconds` (0.1 s) and RViz visualization markers (`VizMarkerPublisher` on `/semworld/viz_marker`) every `marker_period_seconds` (2.0 s). Returns `None` with a warning when `rclpy` is unavailable; periodic timers keep RViz frames alive during interactive or plan-execution sessions.

**Contract (Docstring):** Start publishing the world to RViz on a background thread and return immediately, so
the caller can keep driving the world (for example while a robot performs a plan)
and have that motion show up live rather than only the final state.

The tf tree is re-published frequently and the marker array less often, both on
timers. A world that stops changing would otherwise have its tf tree published only
once and expire from RViz's tf buffer (or be missed entirely if RViz connects
later), leaving the markers unplaceable. The tf tree is cheap to publish; rebuilding
the markers is not, hence the two rates.

**Parameters:**
- `world`: `World` — The world to visualize.
- `tf_period_seconds`: `float` = `0.1` — How often to re-publish the tf tree.
- `marker_period_seconds`: `float` = `2.0` — How often to re-publish the marker array.

**Returns:** `threading.Thread | None` — The background spinner thread, or None if ROS 2 is unavailable.

**Implementation Details:**
- Key calls: `spinner.start`, `threading.Thread`, `logger.info`, `str`, `node.create_timer`, `VizMarkerPublisher`, `TFPublisher`, `rclpy.create_node`, `rclpy.ok`, `rclpy.init` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:480 (main)`

### `_counter_top_surface`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L245-L265`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L245-L265) (21 LOC)

```python
def _counter_top_surface(world: World, counter: CounterTop) -> CounterSurface
```

**Explanation:** Compute the placement surface of a counter from its collision geometry.

**Parameters:**
- `world`: `World` — The world the counter belongs to.
- `counter`: `CounterTop` — The counter annotation to measure.

**Returns:** `CounterSurface` — The counter's top surface in the world frame.

**Implementation Details:**
- Key calls: `CounterSurface`, `max`, `min`, `counter.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:326 (_spawn_robot_and_prepare_pick_up)`

### `_largest_counter_top`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L268-L297`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L268-L297) (30 LOC)

```python
def _largest_counter_top(world: World) -> CounterTop
```

**Explanation:** Scans `world.semantic_annotations` for all `CounterTop` instances (raising `LookupError` if none exist) and returns the counter whose world-frame bounding-box horizontal footprint (`width * depth`) is largest, providing a reliable staging surface for object manipulation.

**Contract (Docstring):** Return the counter with the largest footprint, the most convenient one to place an
object on.

**Parameters:**
- `world`: `World` — The kitchen world to search.

**Returns:** `CounterTop` — The counter annotation with the largest footprint.

**Implementation Details:**
- Key calls: `max`, `LookupError`, `isinstance`
- Raises: `LookupError` (if the world has no counter.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:326 (_spawn_robot_and_prepare_pick_up)`

#### `_largest_counter_top.<locals>.footprint`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L285-L295`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L285-L295) (11 LOC)

```python
def footprint(counter: CounterTop) -> float
```

**Explanation:** Compute the horizontal area a counter occupies in the world frame.

**Parameters:**
- `counter`: `CounterTop` — The counter to measure.

**Returns:** `float` — The counter's footprint area.

**Implementation Details:**
- Key calls: `counter.as_bounding_box_collection_in_frame(world.root).bounding_box`, `counter.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_largest_counter_top` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `_spawn_robot_and_prepare_pick_up`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L300-L405`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L300-L405) (106 LOC)

```python
def _spawn_robot_and_prepare_pick_up(world: World, standoff_distance: float=0.55, edge_inset: float=0.15) -> Callable[[], None]
```

**Explanation:** Modifies a loaded RoboCasa kitchen `world` in place by spawning a PR2 robot (attached via `OmniDrive` at `standoff_distance` in front of the largest `CounterTop` facing `-pi/2`) and a RoboCasa `Apple` resting `edge_inset` inside the counter's accessible edge, annotating both `Apple` and `PR2`. Returns a deferred `perform()` closure that compiles and executes a `ParkArmsAction -> MoveTorsoAction(HIGH) -> PickUpAction` plan, allowing callers—including `.claude/skills/cram-live-session/templates/robocasa_session.py`—to attach visualizers or live-session hooks before execution.

**Contract (Docstring):** Spawn a PR2 at a kitchen counter with an apple resting on the counter surface, and
return a callable that performs the pick-up.

Splitting spawning from performing lets the caller start the RViz publisher in between: the
robot and object are added to the world first (a one-off topology change), then the returned
callable runs the plan, so a publisher started in the meantime shows the motion live.

A free graspable object is used rather than one of RoboCasa's articulated fixtures: opening a
RoboCasa door or drawer needs joint velocity/acceleration limits that its MJCF does not provide,
which the motion planner requires.

> **Note:**
    The robot is placed facing the counter's `CounterSurface.accessible_edge_y` edge,
    assuming that edge faces open floor, which holds for the default layout.

**Parameters:**
- `world`: `World` — The kitchen world to spawn the robot into, modified in place.
- `standoff_distance`: `float` = `0.55` — How far in front of the counter edge the robot stands.
- `edge_inset`: `float` = `0.15` — How far in from the counter edge the apple is placed.

**Returns:** `Callable[[], None]` — A callable that performs the pick-up plan and reports the outcome.

**Implementation Details:**
- Key calls: `Sequence`, `ParkArmsAction`, `MoveTorsoAction`, `PickUpAction`, `apple_annotation.grasp_candidates`, `world.get_semantic_annotations_by_type`, `world.get_body_by_name`, `PR2.from_world`, `world.modify_world`, `world.add_semantic_annotation` (+14 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:35 (<module>)`
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:477 (main)`

#### `_spawn_robot_and_prepare_pick_up.<locals>.perform`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L382-L403`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L382-L403) (22 LOC)

```python
def perform() -> None
```

**Explanation:** Deferred execution closure returned by `_spawn_robot_and_prepare_pick_up` that records the apple's initial world-frame z-coordinate, runs the PR2 pick-up `Statechart` via `KinematicallySimulatedPlanExecutor` (catching `PlanFailure` with a warning), and logs whether the apple was lifted by more than 1 cm.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `float`, `world.compute_forward_kinematics(world.root, apple).to_np`, `world.compute_forward_kinematics`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `Statechart`, `statechart.add_node`, `executor.compile` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_spawn_robot_and_prepare_pick_up` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `load_kitchen`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L408-L422`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L408-L422) (15 LOC)

```python
def load_kitchen(layout: LayoutType, style: StyleType) -> World
```

**Explanation:** Loads a RoboCasa kitchen scene into a CRAM `World` for the specified `(layout, style)` via `RoboCasaDatasetLoader.load_kitchen`. Checks upfront that `loader.directory` exists and raises a clear `FileNotFoundError` pointing to `python -m robocasa.scripts.download_kitchen_assets` if missing; actively imported cross-package by `.claude/skills/cram-live-session/templates/robocasa_session.py`.

**Contract (Docstring):** Load a RoboCasa kitchen into a CRAM world.

**Parameters:**
- `layout`: `LayoutType` — The RoboCasa layout to compose.
- `style`: `StyleType` — The RoboCasa visual style to compose.

**Returns:** `World` — The loaded world, with semantic annotations attached by the adapter.

**Implementation Details:**
- Key calls: `loader.load_kitchen`, `loader.directory.exists`, `FileNotFoundError`, `RoboCasaDatasetLoader`
- Raises: `FileNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:34 (<module>)`
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:469 (main)`

### `_parse_arguments`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L425-L455`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L425-L455) (31 LOC)

```python
def _parse_arguments() -> argparse.Namespace
```

**Explanation:** Parses CLI options for `robocasa_kitchen_demo`: `--layout` (choices from `LayoutType`), `--style` (choices from `StyleType`), `--visualize` (start background RViz publisher), and `--robot` (spawn PR2 and pick up an apple).

**Contract (Docstring):** Parse command-line arguments selecting the kitchen layout, style, and whether to
visualize.

**Returns:** `argparse.Namespace` — The parsed arguments.

**Implementation Details:**
- Key calls: `parser.parse_args`, `parser.add_argument`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:465 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L458-L490`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L458-L490) (33 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.robocasa_kitchen_demo`) that parses flags, loads the requested RoboCasa kitchen via `load_kitchen`, logs its `KitchenSceneSummary`, optionally prepares the PR2 apple pick-up before starting the RViz publisher so live motion is broadcast, executes the pick-up, and blocks on the RViz spinner thread until interrupted.

**Contract (Docstring):** Load a RoboCasa kitchen, report a summary of its bodies and semantic annotations,
optionally spawn a PR2 that picks up an apple off a counter, and optionally publish
the scene to RViz.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `spinner.join`, `perform_pick_up`, `_start_rviz_publisher`, `_spawn_robot_and_prepare_pick_up`, `KitchenSceneSummary.from_world(world, layout, style).render`, `KitchenSceneSummary.from_world`, `load_kitchen`, `_parse_arguments`, `logging.basicConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:494 (<module>)`

## Classes

### Class `AnnotatedBody`

**Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L80-L96`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L80-L96) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One semantic annotation the loader attached to the kitchen, described for display.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotation_type` | `str` | *(required)* | Name of the `SemanticAnnotation` subclass (for example `"HingeCabinet"`). |
| `body_name` | `str` | *(required)* | Name of the world body the annotation is rooted at. |

#### `AnnotatedBody.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L95-L96`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L95-L96) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats an `AnnotatedBody` record as an aligned single-line mapping `'<annotation_type> -> <body_name>'` for `KitchenSceneSummary.render()`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `KitchenSceneSummary`

**Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L100-L164`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L100-L164) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A human-readable summary of a loaded kitchen world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layout` | `LayoutType` | *(required)* | The RoboCasa layout the kitchen was composed from. |
| `style` | `StyleType` | *(required)* | The RoboCasa visual style the kitchen was composed from. |
| `number_of_bodies` | `int` | *(required)* | Total number of bodies in the parsed world. |
| `annotated_bodies` | `list[AnnotatedBody]` | *(required)* | The semantically annotated bodies, one entry per attached annotation. |

#### `KitchenSceneSummary.from_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L126-L149`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L126-L149) (24 LOC)

```python
@classmethod
def from_world(cls, world: World, layout: LayoutType, style: StyleType) -> KitchenSceneSummary
```

**Explanation:** Build a summary from a loaded kitchen world.

**Parameters:**
- `world`: `World` — The world produced by the RoboCasa loader.
- `layout`: `LayoutType` — The layout the kitchen was composed from.
- `style`: `StyleType` — The style the kitchen was composed from.

**Returns:** `KitchenSceneSummary` — The summary.

**Implementation Details:**
- Key calls: `cls`, `len`, `AnnotatedBody`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:471 (main)`

#### `KitchenSceneSummary.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L151-L164`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L151-L164) (14 LOC)

```python
def render(self) -> str
```

**Explanation:** Render the summary as a printable multi-line report.

**Returns:** `str` — The report text.

**Implementation Details:**
- Key calls: `'\n'.join`, `lines.extend`, `str`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:471 (main)`

### Class `CounterSurface`

**Source:** [`experiments/src/experiments/robocasa_kitchen_demo.py:L217-L242`](../../../../../experiments/src/experiments/robocasa_kitchen_demo.py#L217-L242) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

The horizontal top surface of a kitchen counter, expressed in the world frame, that
an object can be placed on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `top_z` | `float` | *(required)* | Height of the counter's top surface. |
| `accessible_edge_y` | `float` | *(required)* | The `y` coordinate of the counter edge that faces the open floor, where the robot stands. |
| `min_x` | `float` | *(required)* | Lower `x` bound of the counter surface. |
| `max_x` | `float` | *(required)* | Upper `x` bound of the counter surface. |

*No methods defined directly on this class (pure data/enum/marker class).*
