[Master Index](../../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py) (449 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 23 total functions/methods (23 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SpatialTypeMarkerRenderer` and type-specific renderers (`Point3MarkerRenderer`, `Vector3MarkerRenderer`, `PoseLikeMarkerRenderer`, `SpatialTypeMarkers`) that convert evaluated spatial types into RViz `Marker` triads, arrows, and spheres.

> **Module docstring:** Renders evaluated spatial types as RViz markers.

## Contents

- **Classes:** [`SpatialTypeVisualization`](#class-spatialtypevisualization) (0 methods), [`SpatialTypeMarkerRenderer`](#class-spatialtypemarkerrenderer) (9 methods), [`Point3MarkerRenderer`](#class-point3markerrenderer) (3 methods), [`Vector3MarkerRenderer`](#class-vector3markerrenderer) (3 methods), [`PoseLikeMarkerRenderer`](#class-poselikemarkerrenderer) (6 methods), [`SpatialTypeMarkers`](#class-spatialtypemarkers) (2 methods)

## Classes

### Class `SpatialTypeVisualization`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L49-L78`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L49-L78) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 21 test

A spatial type together with the display metadata needed to render it as markers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spatial_type` | `SpatialType` | *(required)* | The spatial type to visualize. Its markers are drawn from the evaluated value of its `SpatialTypeMarkerRenderer.rendered_expression`. |
| `color` | `Color` | `field(default_factory=Color)` | The color of the markers. Ignored for the fixed RGB axes of pose-like spatial types. |
| `namespace` | `str` | `field(default_factory=lambda: f'spatial_type_{uuid.uuid4().hex}')` | The marker namespace. RViz scopes marker ids per namespace, so it must be unique per request.  Defaults to a random value so unrelated requests don't silently collide; pass an explicit, stable namespace when a request's markers should be updated in place across republishes. |
| `marker_id_offset` | `int` | `0` | The offset added to each marker's local id. The first marker of a request uses it directly, further markers add small increments. |
| `label` | `str \| None` | `None` | An optional text label rendered alongside the markers. |
| `lifetime_seconds` | `float` | `0.0` | How long the markers stay alive. `0` keeps them indefinitely. |
| `arrow_length` | `float` | `0.25` | The length of the axis arrows used to visualize orientations. |
| `sphere_diameter` | `float` | `0.05` | The diameter of the sphere used to visualize a point. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SpatialTypeMarkerRenderer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L85-L220`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L85-L220) | **Bases:** `Generic[SpatialTypeInput]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Renders a single category of spatial type into one or more RViz markers.

Each subclass handles one spatial-type category. It declares the column vector it
draws from in `rendered_expression`, builds the markers once in
`create_markers` and writes each evaluated value of that vector into them in
`update_markers`, so rendering never evaluates anything.

#### `SpatialTypeMarkerRenderer.input_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L96-L98`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L96-L98) (3 LOC)

```python
@classmethod
def input_type(cls) -> type[SpatialTypeInput]
```

**Explanation:** The spatial type category handled by this renderer.

**Returns:** `type[SpatialTypeInput]` — Returns `cls.get_generic_type_parameters()[0]`.

**Implementation Details:**
- Key calls: `cls.get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:107 (SpatialTypeMarkerRenderer.can_render)`

#### `SpatialTypeMarkerRenderer.can_render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L101-L107`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L101-L107) (7 LOC)

```python
@classmethod
def can_render(cls, spatial_type: SpatialType) -> bool
```

**Explanation:** Whether this renderer can render the given spatial type.

**Parameters:**
- `spatial_type`: `SpatialType` — The spatial type to check.

**Returns:** `bool` — Returns `isinstance(spatial_type, cls.input_type())`.

**Implementation Details:**
- Key calls: `isinstance`, `cls.input_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.PoseLikeMarkerRenderer.can_render`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:120 (SpatialTypeMarkerRenderer.find_spatial_type_renderer)`

#### `SpatialTypeMarkerRenderer.find_spatial_type_renderer`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L110-L122`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L110-L122) (13 LOC)

```python
@classmethod
def find_spatial_type_renderer(cls, *, spatial_type: SpatialType) -> type[SpatialTypeMarkerRenderer]
```

**Explanation:** Find the renderer responsible for the given spatial type.

**Parameters:**
- `spatial_type`: `SpatialType` — The spatial type to find a renderer for.

**Returns:** `type[SpatialTypeMarkerRenderer]` — The renderer responsible for rendering the spatial type.

**Implementation Details:**
- Key calls: `CannotRenderSpatialTypeError`, `type`, `recursive_subclasses`, `subclass.can_render`
- Raises: `CannotRenderSpatialTypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:430 (SpatialTypeMarkers.from_visualization)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:37 (rendered_value)`

#### `SpatialTypeMarkerRenderer.rendered_expression`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L126-L133`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L126-L133) (8 LOC)

```python
@classmethod
@abstractmethod
def rendered_expression(cls, *, spatial_type: SpatialTypeInput) -> SymbolicVector
```

**Explanation:** The column vector of the spatial type that the markers are drawn from.

**Parameters:**
- `spatial_type`: `SpatialTypeInput` — The spatial type to render.

**Returns:** `SymbolicVector` — The expression whose evaluated value `update_markers` takes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.Point3MarkerRenderer.rendered_expression`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.Vector3MarkerRenderer.rendered_expression`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.PoseLikeMarkerRenderer.rendered_expression`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:224 (CompiledSpatialTypeVisualizations.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:40 (rendered_value)`

#### `SpatialTypeMarkerRenderer.create_markers`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L137-L149`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L137-L149) (13 LOC)

```python
@classmethod
@abstractmethod
def create_markers(cls, *, request: SpatialTypeVisualization, root_frame_name: str) -> list[Marker]
```

**Explanation:** Build the markers for the spatial type of the given request, with every field
set that does not depend on the evaluated value.

**Parameters:**
- `request`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `root_frame_name`: `str` — The frame used when the spatial type has no reference frame.

**Returns:** `list[Marker]` — The markers representing the spatial type, to be passed to `update_markers` before they are published.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.Point3MarkerRenderer.create_markers`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.Vector3MarkerRenderer.create_markers`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.PoseLikeMarkerRenderer.create_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:435 (SpatialTypeMarkers.from_visualization)`

#### `SpatialTypeMarkerRenderer.update_markers`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L153-L162`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L153-L162) (10 LOC)

```python
@classmethod
@abstractmethod
def update_markers(cls, *, markers: list[Marker], rendered_value: np.ndarray) -> None
```

**Explanation:** Draw the markers from a new value.

**Parameters:**
- `markers`: `list[Marker]` — Markers that `create_markers` of this renderer built.
- `rendered_value`: `np.ndarray` — The evaluated `rendered_expression` of the spatial type.

**Returns:** `None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.Point3MarkerRenderer.update_markers`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.Vector3MarkerRenderer.update_markers`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.PoseLikeMarkerRenderer.update_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:447 (SpatialTypeMarkers.update)`

#### `SpatialTypeMarkerRenderer._reference_frame_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L165-L176`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L165-L176) (12 LOC)

```python
@staticmethod
def _reference_frame_name(spatial_type: SpatialType, root_frame_name: str) -> str
```

**Explanation:** The name of the spatial type's reference frame, falling back to the root frame.

**Parameters:**
- `spatial_type`: `SpatialType` — The spatial type to resolve the reference frame of.
- `root_frame_name`: `str` — The frame used when the spatial type has no reference frame.

**Returns:** `str` — The name of the spatial type's reference frame, or the root frame.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:235 (Point3MarkerRenderer.create_markers)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:276 (Vector3MarkerRenderer.create_markers)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:344 (PoseLikeMarkerRenderer.create_markers)`

#### `SpatialTypeMarkerRenderer._base_marker`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L179-L198`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L179-L198) (20 LOC)

```python
@classmethod
def _base_marker(cls, *, request: SpatialTypeVisualization, marker_id: int, frame_id: str) -> Marker
```

**Explanation:** Create a marker with the shared fields filled in.

**Parameters:**
- `request`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `marker_id`: `int` — The marker's local id.
- `frame_id`: `str` — The frame the marker is expressed in.

**Returns:** `Marker` — The marker with the shared fields filled in.

**Implementation Details:**
- Key calls: `Duration`, `round`, `ColorToRos2Converter.convert`, `Header`, `Marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:213 (SpatialTypeMarkerRenderer._text_marker)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:236 (Point3MarkerRenderer.create_markers)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:277 (Vector3MarkerRenderer.create_markers)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:381 (PoseLikeMarkerRenderer._axis_marker)`

#### `SpatialTypeMarkerRenderer._text_marker`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L201-L220`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L201-L220) (20 LOC)

```python
@classmethod
def _text_marker(cls, *, request: SpatialTypeVisualization, marker_id: int, frame_id: str) -> Marker
```

**Explanation:** Create the optional label marker shared by the renderers, at the origin of its
frame.

**Parameters:**
- `request`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `marker_id`: `int` — The marker's local id.
- `frame_id`: `str` — The frame the label is expressed in.

**Returns:** `Marker` — The marker representing the label.

**Implementation Details:**
- Key calls: `ColorRGBA`, `RosVector3`, `cls._base_marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:244 (Point3MarkerRenderer.create_markers)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:284 (Vector3MarkerRenderer.create_markers)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:351 (PoseLikeMarkerRenderer.create_markers)`

### Class `Point3MarkerRenderer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L224-L254`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L224-L254) | **Bases:** `SpatialTypeMarkerRenderer[Point3]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Renders a point, drawn from its position `[x, y, z]`, as a single sphere.

#### `Point3MarkerRenderer.rendered_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L228-L229`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L228-L229) (2 LOC)

```python
@classmethod
def rendered_expression(cls, *, spatial_type: Point3) -> SymbolicVector
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.rendered_expression`):** The column vector of the spatial type that the markers are drawn from.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `spatial_type`: `Point3` — The spatial type to render.

**Returns:** `SymbolicVector` — The expression whose evaluated value `update_markers` takes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.rendered_expression`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:224 (CompiledSpatialTypeVisualizations.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:40 (rendered_value)`

#### `Point3MarkerRenderer.create_markers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L232-L246`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L232-L246) (15 LOC)

```python
@classmethod
def create_markers(cls, *, request: SpatialTypeVisualization, root_frame_name: str) -> list[Marker]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.create_markers`):** Build the markers for the spatial type of the given request, with every field
set that does not depend on the evaluated value.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `request`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `root_frame_name`: `str` — The frame used when the spatial type has no reference frame.

**Returns:** `list[Marker]` — The markers representing the spatial type, to be passed to `update_markers` before they are published.

**Implementation Details:**
- Key calls: `markers.append`, `cls._text_marker`, `RosVector3`, `cls._base_marker`, `cls._reference_frame_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.create_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:435 (SpatialTypeMarkers.from_visualization)`

#### `Point3MarkerRenderer.update_markers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L249-L254`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L249-L254) (6 LOC)

```python
@classmethod
def update_markers(cls, *, markers: list[Marker], rendered_value: np.ndarray) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.update_markers`):** Draw the markers from a new value.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `markers`: `list[Marker]` — Markers that `create_markers` of this renderer built.
- `rendered_value`: `np.ndarray` — The evaluated `rendered_expression` of the spatial type.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.update_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:447 (SpatialTypeMarkers.update)`

### Class `Vector3MarkerRenderer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L258-L293`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L258-L293) | **Bases:** `SpatialTypeMarkerRenderer[Vector3]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Renders a vector, drawn from its components `[x, y, z]`, as a single arrow
anchored at the origin of its visualisation frame.

#### `Vector3MarkerRenderer.rendered_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L265-L266`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L265-L266) (2 LOC)

```python
@classmethod
def rendered_expression(cls, *, spatial_type: Vector3) -> SymbolicVector
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.rendered_expression`):** The column vector of the spatial type that the markers are drawn from.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `spatial_type`: `Vector3` — The spatial type to render.

**Returns:** `SymbolicVector` — The expression whose evaluated value `update_markers` takes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.rendered_expression`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:224 (CompiledSpatialTypeVisualizations.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:40 (rendered_value)`

#### `Vector3MarkerRenderer.create_markers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L269-L286`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L269-L286) (18 LOC)

```python
@classmethod
def create_markers(cls, *, request: SpatialTypeVisualization, root_frame_name: str) -> list[Marker]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.create_markers`):** Build the markers for the spatial type of the given request, with every field
set that does not depend on the evaluated value.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `request`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `root_frame_name`: `str` — The frame used when the spatial type has no reference frame.

**Returns:** `list[Marker]` — The markers representing the spatial type, to be passed to `update_markers` before they are published.

**Implementation Details:**
- Key calls: `markers.append`, `cls._text_marker`, `RosVector3`, `RosPoint`, `cls._base_marker`, `str`, `cls._reference_frame_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.create_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:435 (SpatialTypeMarkers.from_visualization)`

#### `Vector3MarkerRenderer.update_markers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L289-L293`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L289-L293) (5 LOC)

```python
@classmethod
def update_markers(cls, *, markers: list[Marker], rendered_value: np.ndarray) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.update_markers`):** Draw the markers from a new value.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `markers`: `list[Marker]` — Markers that `create_markers` of this renderer built.
- `rendered_value`: `np.ndarray` — The evaluated `rendered_expression` of the spatial type.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.update_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:447 (SpatialTypeMarkers.update)`

### Class `PoseLikeMarkerRenderer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L297-L393`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L297-L393) | **Bases:** `SpatialTypeMarkerRenderer[Pose]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Renders any orientation-carrying spatial type, drawn from its position and
quaternion `[x, y, z, qx, qy, qz, qw]`, as an RGB axis triad.

Types without a position, such as `Quaternion`, are placed at the origin.

#### `PoseLikeMarkerRenderer.renderable_types`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L306-L316`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L306-L316) (11 LOC)

```python
@classproperty
def renderable_types(cls) -> tuple[type[SpatialType], ...]
```

**Explanation:** The spatial types rendered as an axis triad.

**Returns:** `tuple[type[SpatialType], ...]` — Returns `(Pose, Pose2D, HomogeneousTransformationMatrix, RotationMatrix, Quaternion)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:320 (PoseLikeMarkerRenderer.can_render)`

#### `PoseLikeMarkerRenderer.can_render`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L319-L320`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L319-L320) (2 LOC)

```python
@classmethod
def can_render(cls, spatial_type: SpatialType) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.can_render`):** Whether this renderer can render the given spatial type.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `spatial_type`: `SpatialType` — The spatial type to check.

**Returns:** `bool` — Returns `isinstance(spatial_type, cls.renderable_types)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.can_render`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:120 (SpatialTypeMarkerRenderer.find_spatial_type_renderer)`

#### `PoseLikeMarkerRenderer.rendered_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L323-L338`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L323-L338) (16 LOC)

```python
@classmethod
def rendered_expression(cls, *, spatial_type: SpatialType) -> SymbolicVector
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.rendered_expression`):** The column vector of the spatial type that the markers are drawn from.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `spatial_type`: `SpatialType` — The spatial type to render.

**Returns:** `SymbolicVector` — The expression whose evaluated value `update_markers` takes.

**Implementation Details:**
- Key calls: `SymbolicVector`, `Matrix.vstack`, `isinstance`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.rendered_expression`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:224 (CompiledSpatialTypeVisualizations.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:40 (rendered_value)`

#### `PoseLikeMarkerRenderer.create_markers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L341-L353`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L341-L353) (13 LOC)

```python
@classmethod
def create_markers(cls, *, request: SpatialTypeVisualization, root_frame_name: str) -> list[Marker]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.create_markers`):** Build the markers for the spatial type of the given request, with every field
set that does not depend on the evaluated value.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `request`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `root_frame_name`: `str` — The frame used when the spatial type has no reference frame.

**Returns:** `list[Marker]` — The markers representing the spatial type, to be passed to `update_markers` before they are published.

**Implementation Details:**
- Key calls: `markers.append`, `cls._text_marker`, `cls._axis_marker`, `range`, `cls._reference_frame_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.create_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:435 (SpatialTypeMarkers.from_visualization)`

#### `PoseLikeMarkerRenderer.update_markers`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L356-L364`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L356-L364) (9 LOC)

```python
@classmethod
def update_markers(cls, *, markers: list[Marker], rendered_value: np.ndarray) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.update_markers`):** Draw the markers from a new value.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `markers`: `list[Marker]` — Markers that `create_markers` of this renderer built.
- `rendered_value`: `np.ndarray` — The evaluated `rendered_expression` of the spatial type.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.ros.visualization.spatial_type_marker_renderer.SpatialTypeMarkerRenderer.update_markers`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:447 (SpatialTypeMarkers.update)`

#### `PoseLikeMarkerRenderer._axis_marker`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L367-L393`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L367-L393) (27 LOC)

```python
@classmethod
def _axis_marker(cls, *, request: SpatialTypeVisualization, axis_index: int, frame_id: str) -> Marker
```

**Explanation:** Constructs one RGB-colored `Marker.ARROW` representing axis `axis_index` (`0=X/R`, `1=Y/G`, `2=Z/B`) of a coordinate triad with length `request.arrow_length`, starting from `_base_marker`.

**Contract (Docstring):** Create one colored arrow for the given axis of the triad.

**Parameters:**
- `request`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `axis_index`: `int` — The index of the axis to render.
- `frame_id`: `str` — The frame used when the spatial type has no reference frame.

**Returns:** `Marker`

**Implementation Details:**
- Key calls: `ColorRGBA`, `RosVector3`, `RosPoint`, `cls._base_marker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:346 (PoseLikeMarkerRenderer.create_markers)`

### Class `SpatialTypeMarkers`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L400-L449`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L400-L449) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 8 test

The markers of one visualization, built once and drawn from each new value of its
spatial type.

It holds no expression, so any thread may update and publish it.

> **Warning:** Update and publish it from one thread at a time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `renderer` | `type[SpatialTypeMarkerRenderer]` | *(required)* | The renderer that built `markers` and updates them. |
| `markers` | `list[Marker]` | *(required)* | The markers, drawn from the value of the last `update`. |

#### `SpatialTypeMarkers.from_visualization`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L421-L438`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L421-L438) (18 LOC)

```python
@classmethod
def from_visualization(cls, *, visualization: SpatialTypeVisualization, root_frame_name: str) -> SpatialTypeMarkers
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `visualization`: `SpatialTypeVisualization` — The spatial type and its display metadata.
- `root_frame_name`: `str` — The frame used when the spatial type has no reference frame.

**Returns:** `SpatialTypeMarkers` — The markers of `visualization`, built by the renderer responsible for its spatial type and not yet drawn from any value.

**Implementation Details:**
- Key calls: `cls`, `renderer.create_markers`, `SpatialTypeMarkerRenderer.find_spatial_type_renderer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:218 (CompiledSpatialTypeVisualizations.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:47 (render)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:214 (test_markers_are_drawn_from_the_given_value)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:240 (test_markers_updated_again_show_only_the_latest_value)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:243 (test_markers_updated_again_show_only_the_latest_value)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:70 (test_marker_publisher_draws_markers_from_the_given_values)` (+1 more)

#### `SpatialTypeMarkers.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:L440-L449`](../../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py#L440-L449) (10 LOC)

```python
def update(self, *, rendered_value: np.ndarray) -> None
```

**Explanation:** Draw `markers` from a new value.

**Parameters:**
- `rendered_value`: `np.ndarray` — The evaluated `SpatialTypeMarkerRenderer.rendered_expression` of the spatial type.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.renderer.update_markers`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:51 (render)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:219 (test_markers_are_drawn_from_the_given_value)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:247 (test_markers_updated_again_show_only_the_latest_value)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:248 (test_markers_updated_again_show_only_the_latest_value)`, `test/semantic_digital_twin_test/test_ros/test_spatial_type_marker_renderer.py:249 (test_markers_updated_again_show_only_the_latest_value)`
