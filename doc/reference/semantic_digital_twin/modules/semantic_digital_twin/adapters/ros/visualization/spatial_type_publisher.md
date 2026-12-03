[Master Index](../../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.visualization.spatial_type_publisher`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py) (367 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 14 total functions/methods (11 active, 3 test-only, 0 unreferenced)

## Overview

Implements `SpatialTypePublisher`, `CompiledSpatialTypeVisualizations`, and `EvaluatedSpatialTypePublisher` to compile, batch-evaluate, publish, and garbage-collect RViz `MarkerArray` visualizations of symbolic spatial types.

> **Module docstring:** Publishes spatial types as RViz markers.

## Contents

- **Classes:** [`MarkerIdentity`](#class-markeridentity) (0 methods), [`EvaluatedSpatialTypeVisualization`](#class-evaluatedspatialtypevisualization) (0 methods), [`EvaluatedSpatialTypePublisher`](#class-evaluatedspatialtypepublisher) (4 methods), [`CompiledSpatialTypeVisualizations`](#class-compiledspatialtypevisualizations) (2 methods), [`SpatialTypePublisher`](#class-spatialtypepublisher) (8 methods)

## Classes

### Class `MarkerIdentity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L43-L56`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L43-L56) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 3 prod, 0 test

Identifies a published marker by the fields RViz uses to track it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace` | `str` | *(required)* | The marker namespace (`Marker.ns`). |
| `marker_id` | `int` | *(required)* | The marker id within the namespace (`Marker.id`). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EvaluatedSpatialTypeVisualization`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L60-L75`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L60-L75) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 4 test

The markers of a visualization together with the value they are to be drawn from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spatial_type_markers` | `SpatialTypeMarkers` | *(required)* | The markers of the visualization. |
| `rendered_value` | `np.ndarray` | *(required)* | The evaluated `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.rendered_expression` of the spatial type. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EvaluatedSpatialTypePublisher`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L82-L170`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L82-L170) | **Bases:** `HasROS2Node` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 5 prod, 6 test

Publishes already evaluated spatial type visualizations as one RViz marker array.

Markers of the previous call that are no longer rendered are deleted. It evaluates
no expression, so it may run on a thread other than the one evaluating them.

> **Warning:** Publish through one instance from one thread at a time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | `'/semworld/viz_marker'` | The topic the markers are published on. |
| `qos_profile` | `QoSProfile` | `field(default_factory=lambda: QoSProfile(depth=10, durability=DurabilityPolicy.TRANSIENT_LOCAL))` | The QoS profile of the publisher.  Latched so RViz sees the last markers on connect. |
| `publisher` | `Publisher` | `field(init=False)` | The ROS2 marker array publisher. |
| `_published_marker_identities` | `set[MarkerIdentity]` | `field(init=False, default_factory=set)` | Identities of the markers published on the previous call, used to delete stale ones. |

#### `EvaluatedSpatialTypePublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L120-L123`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L120-L123) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Creates the ROS 2 `MarkerArray` publisher on `self.node` for `self.topic_name` using `self.qos_profile`.

**Implementation Details:**
- Mutates state: `self.publisher`
- Key calls: `self.node.create_publisher`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EvaluatedSpatialTypePublisher.publish`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L125-L153`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L125-L153) (29 LOC)

```python
def publish(self, *, evaluated_visualizations: Iterable[EvaluatedSpatialTypeVisualization]) -> None
```

**Explanation:** Updates every `SpatialTypeMarkers` from its evaluated `rendered_value`, collects the resulting `MarkerArray`, appends `DELETE` markers for any `MarkerIdentity` previously published but absent in `current_identities`, publishes the array, and updates `_published_marker_identities`.

**Contract (Docstring):** Draw the markers of the visualizations from their values and publish them,
deleting markers no longer published.

> **Warning:** The rendered values must not change during the call; pass copies
    when they are views on a buffer another thread writes to.

**Parameters:**
- `evaluated_visualizations`: `Iterable[EvaluatedSpatialTypeVisualization]` — The visualizations to show; all others are deleted.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._published_marker_identities`
- Key calls: `self.publisher.publish`, `marker_array.markers.append`, `self._delete_marker`, `MarkerIdentity`, `spatial_type_markers.update`, `marker_array.markers.extend`, `MarkerArray`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:161 (BackgroundMarkerPublisher._publish_next_submission)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:333 (SpatialTypePublisher.publish)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:67 (test_marker_publisher_draws_markers_from_the_given_values)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:93 (test_marker_publisher_deletes_markers_no_longer_published)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:104 (test_marker_publisher_deletes_markers_no_longer_published)`

#### `EvaluatedSpatialTypePublisher.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L155-L159`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L155-L159) (5 LOC)

```python
def close(self) -> None
```

**Explanation:** Destroys the underlying ROS 2 `MarkerArray` publisher on `self.node`, releasing ROS resources cleanly.

**Contract (Docstring):** Remove the publisher from `node`; nothing can be published afterwards.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.node.destroy_publisher`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:247 (DebugExpressionPublishing.after_compile)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:118 (test_closing_the_marker_publisher_removes_its_publisher_from_the_node)`

#### `EvaluatedSpatialTypePublisher._delete_marker`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L162-L170`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L162-L170) (9 LOC)

```python
@staticmethod
def _delete_marker(*, identity: MarkerIdentity) -> Marker
```

**Explanation:** Build a marker that deletes the previously published marker with this identity.

**Parameters:**
- `identity`: `MarkerIdentity`

**Returns:** `Marker` — Returns `marker`.

**Implementation Details:**
- Key calls: `Marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:151 (EvaluatedSpatialTypePublisher.publish)`

### Class `CompiledSpatialTypeVisualizations`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L177-L260`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L177-L260) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 3 test

Visualizations whose rendered expressions are compiled together once, so their
values are evaluated in one call of a function of their free variables, and whose
markers are built once.

> **Warning:** Builds and evaluates CasADi expressions; use it from one thread only.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `visualizations` | `list[SpatialTypeVisualization]` | `field(default_factory=list)` | The visualizations, in the order `evaluate` returns their values. |
| `root_frame_name` | `str` | *(required)* | The frame used when a spatial type has no reference frame. |
| `_spatial_type_markers` | `list[SpatialTypeMarkers]` | `field(init=False)` | The markers of each visualization, in the order of `visualizations`. |
| `_variables` | `list[FloatVariable]` | `field(init=False)` | The free variables of the rendered expressions, in the order `_compiled_rendered_values` takes their values. |
| `_compiled_rendered_values` | `CompiledFunctionWithViews` | `field(init=False)` | Evaluates the rendered expression of every visualization at once. |

#### `CompiledSpatialTypeVisualizations.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L212-L237`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L212-L237) (26 LOC)

```python
def __post_init__(self)
```

**Explanation:** Builds `SpatialTypeMarkers` for each visualization in `self.visualizations`, collects their symbolic `rendered_expression`s, extracts all free variables, and compiles them into a single `CompiledFunctionWithViews` for fast batch evaluation.

**Contract (Docstring):** Build the markers and compile the rendered expressions of
`visualizations`.

**Implementation Details:**
- Mutates state: `self._compiled_rendered_values`, `self._spatial_type_markers`, `self._variables`
- Key calls: `CompiledFunctionWithViews`, `VariableParameters.from_lists`, `Matrix.vstack(list_of_matrices=rendered_expressions).free_variables`, `Matrix.vstack`, `spatial_type_markers.renderer.rendered_expression`, `zip`, `SpatialTypeMarkers.from_visualization`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CompiledSpatialTypeVisualizations.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L239-L260`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L239-L260) (22 LOC)

```python
def evaluate(self) -> list[EvaluatedSpatialTypeVisualization]
```

**Explanation:** Resolves all free variables into a `float64` vector, evaluates `_compiled_rendered_values` in one pass, and returns a list of `EvaluatedSpatialTypeVisualization` records with `.copy()` snapshots of each rendered value so subsequent evaluations cannot mutate published buffers.

**Contract (Docstring):** Evaluate every visualization against the current values of its variables.

**Returns:** `list[EvaluatedSpatialTypeVisualization]` — The markers of the visualizations with copies of their rendered values, which later evaluations leave unchanged.

**Implementation Details:**
- Key calls: `EvaluatedSpatialTypeVisualization`, `rendered_value.copy`, `zip`, `self._compiled_rendered_values`, `np.array`, `variable.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:305 (DebugExpressionPublishing.after_tick)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:334 (SpatialTypePublisher.publish)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:148 (test_compiled_visualizations_evaluate_the_current_variable_values)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:172 (test_compiled_visualizations_return_values_later_evaluations_leave_unchanged)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:175 (test_compiled_visualizations_return_values_later_evaluations_leave_unchanged)`

### Class `SpatialTypePublisher`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L267-L367`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L267-L367) | **Bases:** `StateChangeCallback`, `HasROS2Node` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 13 test

Publishes spatial types as RViz markers and keeps them updated as the robot moves.

The registered spatial types are compiled together once per change of the
registration and evaluated once per joint-state update, so symbolic expressions
track motion.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `marker_publisher` | `EvaluatedSpatialTypePublisher` | `field(init=False)` | Publishes the evaluated spatial types on `node`. |
| `_compiled_visualizations` | `CompiledSpatialTypeVisualizations` | `field(init=False)` | The spatial types that are re-evaluated and republished on every state change. |

#### `SpatialTypePublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L286-L291`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L286-L291) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Registers on world state changes via `super().__post_init__()`, creates an `EvaluatedSpatialTypePublisher`, and initializes an empty `CompiledSpatialTypeVisualizations` anchored at `self._world.root.name`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._compiled_visualizations`, `self.marker_publisher`
- Key calls: `CompiledSpatialTypeVisualizations`, `str`, `EvaluatedSpatialTypePublisher`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `SpatialTypePublisher.add`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L293-L297`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L293-L297) (5 LOC)

```python
def add(self, *, request: SpatialTypeVisualization) -> None
```

**Explanation:** Register a spatial type for visualization and publish immediately.

**Parameters:**
- `request`: `SpatialTypeVisualization`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_all`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:207 (test_markers_update_on_state_change)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:222 (test_set_requests_replaces_previous)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:276 (test_clear_deletes_previously_published_markers)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:349 (test_state_change_reuses_the_compiled_function)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:370 (test_state_change_builds_no_markers)`

#### `SpatialTypePublisher.add_all`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L299-L305`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L299-L305) (7 LOC)

```python
def add_all(self, *, requests: Iterable[SpatialTypeVisualization]) -> None
```

**Explanation:** Register several spatial types for visualization and publish immediately.

**Parameters:**
- `requests`: `Iterable[SpatialTypeVisualization]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.set_requests`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:297 (SpatialTypePublisher.add)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1152 (_populated_sqlite_engine)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:253 (test_add_all_publishes_all_requests)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:299 (test_publish_deletes_only_removed_request_markers)`

#### `SpatialTypePublisher.set_requests`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L307-L314`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L307-L314) (8 LOC)

```python
def set_requests(self, *, requests: Iterable[SpatialTypeVisualization]) -> None
```

**Explanation:** Replace all registered spatial types and publish immediately.

**Parameters:**
- `requests`: `Iterable[SpatialTypeVisualization]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_visualizations`
- Key calls: `self.publish`, `CompiledSpatialTypeVisualizations`, `list`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:303 (SpatialTypePublisher.add_all)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:320 (SpatialTypePublisher.clear)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:230 (test_set_requests_replaces_previous)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:312 (test_publish_deletes_only_removed_request_markers)`

#### `SpatialTypePublisher.clear`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L316-L320`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L316-L320) (5 LOC)

```python
def clear(self) -> None
```

**Explanation:** Remove all registered spatial types and delete their markers.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.set_requests`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:285 (test_clear_deletes_previously_published_markers)`

#### `SpatialTypePublisher.on_state_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L322-L326`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L322-L326) (5 LOC)

```python
def on_state_change(self, **kwargs) -> None
```

**Explanation:** Republish all registered spatial types whenever the world state changes.

**Parameters:**
- `**kwargs`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.publish`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`

#### `SpatialTypePublisher.publish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L328-L335`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L328-L335) (8 LOC)

```python
def publish(self) -> None
```

**Explanation:** Evaluate all registered spatial types against the current world state and
publish them, deleting the markers of spatial types no longer registered.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.marker_publisher.publish`, `self._compiled_visualizations.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:314 (SpatialTypePublisher.set_requests)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:326 (SpatialTypePublisher.on_state_change)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:190 (test_publish_once_publishes_expected_markers)`

#### `SpatialTypePublisher.publish_once`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:L338-L367`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py#L338-L367) (30 LOC)

```python
@classmethod
def publish_once(cls, *, spatial_type: SpatialType, node: Node, color: Color | None=None, label: str | None=None, world: World | None=None) -> SpatialTypePublisher
```

**Explanation:** Convenience debugging constructor that resolves `world` from `spatial_type.reference_frame._world` when omitted (raising `WorldNotResolvableError` if unavailable), creates a `SpatialTypePublisher`, adds `spatial_type` with optional `color` and `label`, and returns the live publisher.

**Contract (Docstring):** Render and publish a single spatial type immediately.

Convenience entry point for debugging: resolves the world from the spatial
type's reference frame when not given. The returned publisher keeps tracking
the spatial type until `stop` is called.

**Parameters:**
- `spatial_type`: `SpatialType`
- `node`: `Node`
- `color`: `Color | None` = `None`
- `label`: `str | None` = `None`
- `world`: `World | None` = `None`

**Returns:** `SpatialTypePublisher`

**Implementation Details:**
- Key calls: `publisher.add`, `SpatialTypeVisualization`, `Color`, `cls`, `WorldNotResolvableError`
- Raises: `WorldNotResolvableError` (When no world is given and the spatial type has no reference frame.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:186 (test_publish_once_publishes_expected_markers)`
