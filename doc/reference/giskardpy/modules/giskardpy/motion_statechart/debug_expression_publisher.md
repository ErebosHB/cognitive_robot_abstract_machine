[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.debug_expression_publisher`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py) (363 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements `DebugExpressionPublishing` (`TickingExecutorExtension`) and `BackgroundMarkerPublisher` (`MarkerSubmission`) to compile spatial `DebugExpression` objects from all `MotionStatechartNode` instances, evaluate them on the control loop at a configurable frequency, and offload RViz marker rendering/publishing onto a dedicated daemon thread with latest-submission coalescing.

> **Module docstring:** Visualizes the debug expressions of running motion statechart nodes as RViz markers.

## Contents

- **Classes:** [`MarkerSubmission`](#class-markersubmission) (0 methods), [`BackgroundMarkerPublisher`](#class-backgroundmarkerpublisher) (5 methods), [`DebugExpressionPublishing`](#class-debugexpressionpublishing) (6 methods)

## Classes

### Class `MarkerSubmission`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L41-L49`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L41-L49) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 9 test

Evaluated visualizations handed over to be published together.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `evaluated_visualizations` | `list[EvaluatedSpatialTypeVisualization]` | *(required)* | The visualizations to show; the markers of all others are deleted. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BackgroundMarkerPublisher`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L53-L168`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L53-L168) | **Bases:** `HasROS2Node` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 2 test

Renders and publishes submitted visualizations on a daemon thread of its own, so the
submitting thread never waits for it.

Only the newest submission is published; a submission that is replaced before the
thread takes it is dropped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `marker_publisher` | `EvaluatedSpatialTypePublisher` | `field(init=False)` | Renders and publishes the submissions on `node`. |
| `_submission` | `MarkerSubmission \| None` | `field(init=False, default=None)` | The submission that waits to be published. |
| `_submission_being_published` | `MarkerSubmission \| None` | `field(init=False, default=None)` | The submission the thread took and publishes right now. |
| `_condition` | `threading.Condition` | `field(init=False, default_factory=threading.Condition)` | Guards `_submission`, `_submission_being_published` and `publishing_error`, and signals their changes. |
| `publishing_error` | `BaseException \| None` | `field(init=False, default=None)` | The exception a publish raised, which ended the thread; nothing submitted is published from then on.  None while the thread publishes. |
| `_thread` | `threading.Thread` | `field(init=False)` | Publishes the submissions until publishing raises. |

#### `BackgroundMarkerPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L100-L110`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L100-L110) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Start the thread publishing the submissions.

**Implementation Details:**
- Mutates state: `self._thread`, `self.marker_publisher`
- Key calls: `self._thread.start`, `threading.Thread`, `EvaluatedSpatialTypePublisher`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BackgroundMarkerPublisher.submit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L112-L125`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L112-L125) (14 LOC)

```python
def submit(self, *, submission: MarkerSubmission) -> None
```

**Explanation:** Publish `submission` as soon as the thread is free, replacing a submission that
still waits.

**Parameters:**
- `submission`: `MarkerSubmission` — Visualizations whose rendered values nothing changes anymore.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._submission`
- Key calls: `MarkerPublishingThreadEndedError`, `self._condition.notify_all`
- Raises: `MarkerPublishingThreadEndedError` (If publishing raised before, caused by `publishing_error`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:300 (DebugExpressionPublishing.after_tick)`, `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:324 (DebugExpressionPublishing.after_run)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:591 (test_a_submission_replaced_before_it_is_published_is_dropped)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:588 (test_a_submission_replaced_before_it_is_published_is_dropped)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:615 (test_submitting_after_publishing_raised_raises)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:619 (test_submitting_after_publishing_raised_raises)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:649 (test_waiting_for_publishes_returns_after_publishing_raised_with_a_submission_pending)` (+3 more)

#### `BackgroundMarkerPublisher.wait_until_published`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L127-L141`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L127-L141) (15 LOC)

```python
def wait_until_published(self) -> None
```

**Explanation:** Block until every submission was published or dropped and the thread holds none,
or until publishing stopped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._condition.wait_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:319 (DebugExpressionPublishing.after_run)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:102 (publishing)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:252 (published_namespaces)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:515 (test_markers_show_the_current_values_without_recompiling)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:594 (test_a_submission_replaced_before_it_is_published_is_dropped)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:654 (test_waiting_for_publishes_returns_after_publishing_raised_with_a_submission_pending)` (+1 more)

#### `BackgroundMarkerPublisher._publish_submissions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L143-L148`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L143-L148) (6 LOC)

```python
def _publish_submissions(self) -> None
```

**Explanation:** Publish every submission the thread takes, until publishing raises.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._publish_next_submission`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:106 (BackgroundMarkerPublisher.__post_init__)`

#### `BackgroundMarkerPublisher._publish_next_submission`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L150-L168`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L150-L168) (19 LOC)

```python
def _publish_next_submission(self) -> None
```

**Explanation:** Wait for a submission and publish it, releasing it afterwards even if publishing
raises, in which case publishing stops.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._submission`, `self._submission_being_published`, `self.publishing_error`
- Key calls: `self.marker_publisher.publish`, `sys.exception`, `self._condition.notify_all`, `self._condition.wait_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:148 (BackgroundMarkerPublisher._publish_submissions)`

### Class `DebugExpressionPublishing`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L175-L363`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L175-L363) | **Bases:** `TickingExecutorExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 11 test

Publishes the spatial debug expressions of every running node as RViz markers.

They are compiled with the statechart, evaluated on the control loop at
`publish_frequency` and rendered and published on a thread of its own.

> **Warning:** Switch on `publishes_markers` only while debugging, because the
    evaluation slows down the control loop.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node` | `Node` | *(required)* | The ROS2 node used to create the marker publisher. |
| `publish_frequency` | `float` | `10.0` | How often per second of control time the markers are published. |
| `publishes_markers` | `bool` | `True` | Whether the statecharts compiled from now on publish their debug expressions; while off, none are collected, compiled, evaluated or published. |
| `_marker_publisher` | `BackgroundMarkerPublisher` | `field(init=False)` | Renders and publishes the evaluated debug expressions off the control loop. |
| `_visualizations_per_node` | `dict[MotionStatechartNode, list[SpatialTypeVisualization]]` | `field(init=False, default_factory=dict)` | The visualizations of the spatial debug expressions of each node that has any. |
| `_compiled_visualizations` | `CompiledSpatialTypeVisualizations \| None` | `field(init=False, default=None)` | Evaluates the visualizations of every node in `_visualizations_per_node`, in its order; None while the current statechart publishes no markers. |
| `_owning_nodes` | `list[MotionStatechartNode]` | `field(init=False, default_factory=list)` | The node of each visualization `_compiled_visualizations` evaluates, in the order it returns their values. |
| `_last_published_tick` | `int \| None` | `field(init=False, default=None)` | The tick count of the last publish, None if nothing was published since compiling. |

#### `DebugExpressionPublishing.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L233-L237`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L233-L237) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Create the publisher whose thread publishes the debug markers.

**Implementation Details:**
- Mutates state: `self._marker_publisher`
- Key calls: `BackgroundMarkerPublisher`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DebugExpressionPublishing.after_compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L239-L278`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L239-L278) (40 LOC)

```python
def after_compile(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Releases previous visualizations, restarts `BackgroundMarkerPublisher` if a previous publish raised an error, and returns immediately if `publishes_markers` is `False`. Otherwise collects every `SpatialType` `DebugExpression` from all `MotionStatechartNode` instances in `executor.statechart`, builds `SpatialTypeVisualization` specs via `_create_visualization`, and compiles them into a single `CompiledSpatialTypeVisualizations` batch.

**Contract (Docstring):** Collect and compile the spatial debug expressions of every node of the compiled
statechart, replacing those of the previous one, and start publishing again if a
publish raised before.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_visualizations`, `self._marker_publisher`, `self._owning_nodes`
- Key calls: `CompiledSpatialTypeVisualizations`, `self._visualizations_per_node.values`, `str`, `self._visualizations_per_node.items`, `executor.statechart.get_nodes_by_type`, `self._create_visualization`, `isinstance`, `self._marker_publisher.marker_publisher.close`, `BackgroundMarkerPublisher`, `self._release_visualizations`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_compile`

#### `DebugExpressionPublishing.after_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L280-L312`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L280-L312) (33 LOC)

```python
def after_tick(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Checks whether enough ticks have elapsed since `_last_published_tick` according to `publish_frequency` and `context.require_tick_duration()`. When due, evaluates `_compiled_visualizations.evaluate()`, filters to visualizations whose owning node is currently `LifeCycleValue.RUNNING`, and submits them asynchronously as a `MarkerSubmission` to `_marker_publisher`.

**Contract (Docstring):** Publish the debug expressions of the running nodes, if a publish period passed
since the last publish.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._last_published_tick`
- Key calls: `self._marker_publisher.submit`, `MarkerSubmission`, `zip`, `self._compiled_visualizations.evaluate`, `max`, `round`, `executor.context.require_tick_duration`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.TickingExecutorExtension.after_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.TickingExecutorExtension.after_tick`

#### `DebugExpressionPublishing.after_run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L314-L327`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L314-L327) (14 LOC)

```python
def after_run(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Delete the markers published since compiling, unless publishing stopped.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._release_visualizations`, `self._marker_publisher.submit`, `MarkerSubmission`, `self._marker_publisher.wait_until_published`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_run`

#### `DebugExpressionPublishing._release_visualizations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L329-L336`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L329-L336) (8 LOC)

```python
def _release_visualizations(self) -> None
```

**Explanation:** Forget the visualizations of the previous statechart.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_visualizations`, `self._last_published_tick`, `self._owning_nodes`, `self._visualizations_per_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:245 (DebugExpressionPublishing.after_compile)`, `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:327 (DebugExpressionPublishing.after_run)`

#### `DebugExpressionPublishing._create_visualization`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:L339-L363`](../../../../../../giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py#L339-L363) (25 LOC)

```python
@staticmethod
def _create_visualization(*, debug_expression: DebugExpression, node: MotionStatechartNode, world: World) -> SpatialTypeVisualization
```

**Explanation:** Converts a `DebugExpression` into a `SpatialTypeVisualization` with a unique per-node marker namespace `f"{debug_expression.name}#{node.index}"`. If `expression` is a `Vector3` whose `visualisation_frame` differs from its `reference_frame`, transforms it into `visualisation_frame` using `world.transform` so RViz renders the arrow at the intended origin.

**Parameters:**
- `debug_expression`: `DebugExpression` — A debug expression whose expression is a spatial type.
- `node`: `MotionStatechartNode` — The node that registered `debug_expression`.
- `world`: `World` — The world the expression is expressed in.

**Returns:** `SpatialTypeVisualization` — The visualization of `debug_expression`, labelled with its name, in a marker namespace no other node shares, and with a vector expressed in its visualisation frame so the arrow starts there.

**Implementation Details:**
- Key calls: `SpatialTypeVisualization`, `isinstance`, `world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:256 (DebugExpressionPublishing.after_compile)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:359 (test_vector_is_expressed_in_its_visualisation_frame)`
