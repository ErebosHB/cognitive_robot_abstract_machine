[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.visualization`

- **Source:** [`cramph/src/cramph/visualization.py`](../../../../../cramph/src/cramph/visualization.py) (246 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 3 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Provides optional `ExecutorExtension` plugins (`WorldVisualization`, `RvizVisualization`, `RerunVisualization`) that automatically start visualizing `executor.context.world` on `after_compile` and cleanly release resources via `contextlib.ExitStack` on `after_run`. Soft-imports ROS `VizMarkerPublisher`/`TFPublisher` (raising `RvizUnavailableError` only if `RvizVisualization` is actually started without ROS) alongside native `RerunAdapter` recording.

> **Module docstring:** Optional world visualization, added to the executor that runs a statechart.

## Contents

- **Classes:** [`WorldVisualization`](#class-worldvisualization) (6 methods), [`RvizVisualization`](#class-rvizvisualization) (4 methods), [`RerunVisualization`](#class-rerunvisualization) (3 methods)

## Classes

### Class `WorldVisualization`

**Source:** [`cramph/src/cramph/visualization.py:L39-L99`](../../../../../cramph/src/cramph/visualization.py#L39-L99) | **Bases:** `ExecutorExtension`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Shows the world of the executor it is added to while that executor runs a
statechart: from the moment the statechart is compiled until the run stops.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_cleanup` | `ExitStack` | `field(default_factory=ExitStack, init=False, repr=False)` | Releases what the running visualization acquired, in reverse acquisition order. |

#### `WorldVisualization.is_rendering`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L52-L55`](../../../../../cramph/src/cramph/visualization.py#L52-L55) (4 LOC)

```python
@property
@abstractmethod
def is_rendering(self) -> bool
```

**Explanation:** Whether this visualization is started and not yet stopped.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `cramph.visualization.RvizVisualization.is_rendering`, `cramph.visualization.RerunVisualization.is_rendering`
- Intra-package callers: `cramph/src/cramph/visualization.py:76 (WorldVisualization.start)`
- Test references: `test/coraplex_test/test_optional_visualization.py:113 (test_a_visualization_shows_the_world_of_its_executor_while_it_runs)`, `test/coraplex_test/test_optional_visualization.py:117 (test_a_visualization_shows_the_world_of_its_executor_while_it_runs)`

#### `WorldVisualization._start`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L58-L65`](../../../../../cramph/src/cramph/visualization.py#L58-L65) (8 LOC)

```python
@abstractmethod
def _start(self, *, world: World, cleanup: ExitStack) -> None
```

**Explanation:** Acquire what showing `world` needs, registering its release on `cleanup` as soon
as each part is acquired.

**Parameters:**
- `world`: `World` — The world to show.
- `cleanup`: `ExitStack` — Releases the acquired parts, also if a later part fails.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.visualization.RvizVisualization._start`, `cramph.visualization.RerunVisualization._start`
- Intra-package callers: `cramph/src/cramph/visualization.py:79 (WorldVisualization.start)`

#### `WorldVisualization.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L67-L81`](../../../../../cramph/src/cramph/visualization.py#L67-L81) (15 LOC)

```python
def start(self, *, world: World) -> Self
```

**Explanation:** Start showing `world`, unless this visualization already shows a world.

A failing start releases what it acquired before it failed.

**Parameters:**
- `world`: `World` — The world to show.

**Returns:** `Self` — This visualization.

**Implementation Details:**
- Mutates state: `self._cleanup`
- Key calls: `ExitStack`, `self._start`, `cleanup.pop_all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/visualization.py:93 (WorldVisualization.after_compile)`
- Test references: `test/coraplex_test/test_optional_visualization.py:223 (test_rviz_shows_a_world_without_an_executor)`, `test/coraplex_test/test_optional_visualization.py:249 (test_rerun_save_uses_existing_native_recording)`

#### `WorldVisualization.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L83-L87`](../../../../../cramph/src/cramph/visualization.py#L83-L87) (5 LOC)

```python
def stop(self) -> None
```

**Explanation:** Release what this visualization acquired, keeping borrowed resources.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._cleanup.close`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `cramph/src/cramph/visualization.py:99 (WorldVisualization.after_run)`
- Test references: `test/coraplex_test/test_optional_visualization.py:227 (test_rviz_shows_a_world_without_an_executor)`, `test/coraplex_test/test_optional_visualization.py:250 (test_rerun_save_uses_existing_native_recording)`, `test/coraplex_test/test_visualization_lifecycle.py:72 (test_publisher_stop_failure_still_ends_the_visualization)`, `test/coraplex_test/test_visualization_lifecycle.py:74 (test_publisher_stop_failure_still_ends_the_visualization)`

#### `WorldVisualization.after_compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/visualization.py:L89-L93`](../../../../../cramph/src/cramph/visualization.py#L89-L93) (5 LOC)

```python
def after_compile(self, *, executor: Executor) -> None
```

**Explanation:** Start showing the world of `executor`.

**Parameters:**
- `executor`: `Executor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.start`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_compile`

#### `WorldVisualization.after_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L95-L99`](../../../../../cramph/src/cramph/visualization.py#L95-L99) (5 LOC)

```python
def after_run(self, *, executor: Executor) -> None
```

**Explanation:** Stop showing the world of `executor`.

**Parameters:**
- `executor`: `Executor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_run`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:397 (Executor.finish_run)`

### Class `RvizVisualization`

**Source:** [`cramph/src/cramph/visualization.py:L104-L199`](../../../../../cramph/src/cramph/visualization.py#L104-L199) | **Bases:** `WorldVisualization` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 18 test

Publishes the world as ROS markers for RViz.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node` | `Node` | `field(kw_only=True)` | The ROS node the markers are published through, which stays with its owner. |
| `collision_visualization` | `bool` | `field(default=False, kw_only=True)` | Whether collision results are published as well. |
| `frame_prefix` | `str` | `field(default='', kw_only=True)` | Put in front of every tf frame of the world, so a copy can be shown next to the world it copies.  Empty publishes the frames under their own names. |
| `marker_topic` | `str \| None` | `field(default=None, kw_only=True)` | The topic the markers are published on, or `None` for the marker publisher's own. |
| `marker_alpha` | `float \| None` | `field(default=None, kw_only=True)` | The opacity the markers are drawn with, in [0.0, 1.0], or `None` for the marker publisher's own. |
| `publisher` | `VizMarkerPublisher \| None` | `field(default=None, init=False)` | The marker publisher, while this visualization runs. |

#### `RvizVisualization.is_rendering`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/visualization.py:L144-L145`](../../../../../cramph/src/cramph/visualization.py#L144-L145) (2 LOC)

```python
@property
def is_rendering(self) -> bool
```

**Explanation (Inherited from `cramph.visualization.WorldVisualization.is_rendering`):** Whether this visualization is started and not yet stopped.

Read-only property returning `self.publisher is not None`.

**Returns:** `bool` — Returns `self.publisher is not None`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.visualization.WorldVisualization.is_rendering) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Overrides: `cramph.visualization.WorldVisualization.is_rendering`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:860 (test_a_trial_publishes_its_copy_while_debugging)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1041 (test_a_trial_stops_publishing_its_copy_once_the_candidate_has_run)`, `test/coraplex_test/test_optional_visualization.py:113 (test_a_visualization_shows_the_world_of_its_executor_while_it_runs)`, `test/coraplex_test/test_optional_visualization.py:117 (test_a_visualization_shows_the_world_of_its_executor_while_it_runs)`, `test/coraplex_test/test_optional_visualization.py:212 (test_rviz_publishes_through_its_node_while_its_executor_runs)` (+5 more)

#### `RvizVisualization._start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/visualization.py:L147-L169`](../../../../../cramph/src/cramph/visualization.py#L147-L169) (23 LOC)

```python
def _start(self, *, world: World, cleanup: ExitStack) -> None
```

**Explanation:** Start publishing markers through `ros_node`.

**Parameters:**
- `world`: `World` — The world to show.
- `cleanup`: `ExitStack` — Releases the acquired parts, also if a later part fails.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.publisher`
- Key calls: `self.publisher.with_collision_visualization`, `cleanup.callback`, `VizMarkerPublisher`, `self._prefixed_tf_publisher`, `RvizUnavailableError`
- Raises: `RvizUnavailableError` (If ROS is not installed.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.visualization.WorldVisualization._start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.visualization.WorldVisualization._start`

#### `RvizVisualization._prefixed_tf_publisher`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L171-L188`](../../../../../cramph/src/cramph/visualization.py#L171-L188) (18 LOC)

```python
def _prefixed_tf_publisher(self, *, world: World, cleanup: ExitStack) -> TFPublisher | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world whose frames are published.
- `cleanup`: `ExitStack` — Stops the tf publisher with this visualization.

**Returns:** `TFPublisher | None` — A tf publisher of `world` under `frame_prefix`, or `None` to let the marker publisher find or start the world's own.

**Implementation Details:**
- Key calls: `cleanup.callback`, `TFPublisher`, `TfFrameNames`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/visualization.py:155 (RvizVisualization._start)`

#### `RvizVisualization._stop_publisher`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L190-L199`](../../../../../cramph/src/cramph/visualization.py#L190-L199) (10 LOC)

```python
def _stop_publisher(self, *, publisher: VizMarkerPublisher) -> None
```

**Explanation:** Stop publishing markers.

**Parameters:**
- `publisher`: `VizMarkerPublisher` — The running marker publisher.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.publisher`
- Key calls: `publisher.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/visualization.py:167 (RvizVisualization._start)`

### Class `RerunVisualization`

**Source:** [`cramph/src/cramph/visualization.py:L204-L246`](../../../../../cramph/src/cramph/visualization.py#L204-L246) | **Bases:** `WorldVisualization` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Records the world with the native Rerun adapter.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mode` | `RerunMode` | `field(default=RerunMode.SPAWN, kw_only=True)` | Where the recording is sent. |
| `target` | `str \| None` | `field(default=None, kw_only=True)` | The Rerun output file or server. |
| `adapter` | `RerunAdapter \| None` | `field(default=None, init=False)` | The Rerun adapter, while this visualization runs. |

#### `RerunVisualization.is_rendering`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/visualization.py:L225-L226`](../../../../../cramph/src/cramph/visualization.py#L225-L226) (2 LOC)

```python
@property
def is_rendering(self) -> bool
```

**Explanation (Inherited from `cramph.visualization.WorldVisualization.is_rendering`):** Whether this visualization is started and not yet stopped.

Read-only property returning `self.adapter is not None`.

**Returns:** `bool` — Returns `self.adapter is not None`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.visualization.WorldVisualization.is_rendering) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `cramph.visualization.WorldVisualization.is_rendering`
- Test references: `test/coraplex_test/test_optional_visualization.py:113 (test_a_visualization_shows_the_world_of_its_executor_while_it_runs)`, `test/coraplex_test/test_optional_visualization.py:117 (test_a_visualization_shows_the_world_of_its_executor_while_it_runs)`, `test/coraplex_test/test_optional_visualization.py:252 (test_rerun_save_uses_existing_native_recording)`

#### `RerunVisualization._start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/visualization.py:L228-L235`](../../../../../cramph/src/cramph/visualization.py#L228-L235) (8 LOC)

```python
def _start(self, *, world: World, cleanup: ExitStack) -> None
```

**Explanation (Inherited from `cramph.visualization.WorldVisualization._start`):** Acquire what showing `world` needs, registering its release on `cleanup` as soon
as each part is acquired.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to show.
- `cleanup`: `ExitStack` — Releases the acquired parts, also if a later part fails.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.adapter`
- Key calls: `cleanup.callback`, `RerunAdapter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.visualization.WorldVisualization._start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.visualization.WorldVisualization._start`

#### `RerunVisualization._stop_adapter`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/visualization.py:L237-L246`](../../../../../cramph/src/cramph/visualization.py#L237-L246) (10 LOC)

```python
def _stop_adapter(self, *, adapter: RerunAdapter) -> None
```

**Explanation:** Stop recording.

**Parameters:**
- `adapter`: `RerunAdapter` — The running Rerun adapter.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.adapter`
- Key calls: `adapter.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/visualization.py:235 (RerunVisualization._start)`
