[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.ray_tracing_context`

- **Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py) (209 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (4 active, 1 test-only, 0 unreferenced)

## Overview

Implements `RayTracingContext` and `RayTracingContextResolver`, which resolves and caches the `(World, Camera)` pair rendered by `RayTracingCameraInterface` from either a standalone `WorldDescriptorSource` (with optional pose override via `Connection6DoF`) or a live `RuntimeRobotWorldSource` (`AbstractRobot.get_default_camera()`).

> **Module docstring:** Resolve the Semantic Digital Twin world and camera used for rendering.

## Contents

- **Classes:** [`RayTracingContext`](#class-raytracingcontext) (0 methods), [`RayTracingContextResolver`](#class-raytracingcontextresolver) (5 methods)

## Classes

### Class `RayTracingContext`

**Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py:L32-L45`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py#L32-L45) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Pair the semantic world with the camera used to render it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | Semantic world rendered for the current camera source. |
| `camera` | `Camera` | *(required)* | Semantic camera that supplies pose, calibration, and range. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RayTracingContextResolver`

**Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py:L52-L209`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py#L52-L209) | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 16 test

Resolve and cache a ray-tracing context from a configured world source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera_config` | `RayTracingCameraConfiguration` | *(required)* | Camera configuration whose source is resolved. |
| `module_loader` | `ModuleLoader` | `field(default_factory=ModuleLoader)` | Loader for configured Semantic Digital Twin world descriptors. |
| `_context` | `RayTracingContext \| None` | `field(default=None, init=False, repr=False)` | Cached world-camera pair after successful source resolution. |

#### `RayTracingContextResolver.resolve`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py:L72-L98`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py#L72-L98) (27 LOC)

```python
def resolve(self, *, perception_world: World) -> RayTracingContext
```

**Explanation:** Lazily resolves and caches a `RayTracingContext` pairing a `semantic_digital_twin` `World` with the `Camera` used for ray-tracing synthesis. If `camera_config.source` is a `WorldDescriptorSource`, it loads the descriptor world via `_load_descriptor_world`, picks the configured camera via `_select_descriptor_camera`, and optionally overrides its initial mount pose with `_apply_camera_pose`; otherwise it binds to `perception_world` and resolves the runtime robot's default camera via `_select_runtime_robot_camera`. Failed runtime resolutions raise before setting `self._context`, allowing subsequent ticks to retry once world synchronization completes.

**Contract (Docstring):** Resolve and cache a complete world-camera pair.

A descriptor source renders a scene world of its own; a runtime robot source
renders `perception_world`. Failed runtime resolution remains uncached so a
later synchronization attempt can make the robot and its camera available.

**Parameters:**
- `perception_world`: `World` — The world perception perceives into.

**Returns:** `RayTracingContext` — World and camera used for rendered frames.

**Implementation Details:**
- Mutates state: `self._context`
- Key calls: `RayTracingContext`, `isinstance`, `self._load_descriptor_world`, `self._select_descriptor_camera`, `self._apply_camera_pose`, `self._select_runtime_robot_camera`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/robokudo_test/test_ray_tracing_context.py:94 (test_resolver_uses_runtime_robots_default_camera)`, `test/robokudo_test/test_ray_tracing_context.py:118 (test_resolver_retries_runtime_lookup_after_world_becomes_available)`, `test/robokudo_test/test_ray_tracing_context.py:120 (test_resolver_retries_runtime_lookup_after_world_becomes_available)`, `test/robokudo_test/test_ray_tracing_context.py:189 (test_resolver_preserves_camera_pose_without_override)`, `test/robokudo_test/test_ray_tracing_context.py:219 (test_resolver_applies_camera_pose_override_once)` (+1 more)

#### `RayTracingContextResolver._apply_camera_pose`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py:L101-L133`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py#L101-L133) (33 LOC)

```python
@staticmethod
def _apply_camera_pose(*, world: World, camera: Camera, camera_pose: HomogeneousTransformationMatrix) -> None
```

**Explanation:** Applies an explicit initial `HomogeneousTransformationMatrix` override to a ray-tracing `Camera` inside `world`. It verifies that `camera.root.parent_connection` is a mutable `Connection6DoF` (raising `CameraPoseOverrideUnavailable` otherwise), resolves `reference_frame` from `camera_pose.reference_frame` or `parent_connection.parent`, and writes the wrapped transform to `parent_connection.origin` inside a `world.modify_world()` transaction.

**Contract (Docstring):** Apply the configured initial camera pose.

**Parameters:**
- `world`: `World` — Scene world that owns the camera connection.
- `camera`: `Camera` — Selected semantic camera.
- `camera_pose`: `HomogeneousTransformationMatrix` — Initial camera-root pose.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `HomogeneousTransformationMatrix`, `isinstance`, `CameraPoseOverrideUnavailable`
- Raises: `CameraPoseOverrideUnavailable` (If the camera attachment is immutable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/ray_tracing_context.py:91 (RayTracingContextResolver.resolve)`
- Test references: `test/robokudo_test/test_ray_tracing_context.py:186 (test_resolver_preserves_camera_pose_without_override)`, `test/robokudo_test/test_ray_tracing_context.py:257 (test_resolver_rejects_pose_override_for_world_root_camera)`

#### `RayTracingContextResolver._select_descriptor_camera`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py:L136-L168`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py#L136-L168) (33 LOC)

```python
@staticmethod
def _select_descriptor_camera(*, world: World, source: WorldDescriptorSource) -> Camera
```

**Explanation:** Selects the semantic `Camera` annotation to render from a standalone descriptor `World`. When `source.camera_name` is specified, it filters `world.get_semantic_annotations_by_type(Camera)` by exact `camera.name`, raising `CameraAnnotationMissing` if none match or `CameraAnnotationAmbiguous` if multiple share that name. When `source.camera_name` is `None`, it returns the unique `Camera` annotation in the world or raises `CameraAnnotationAmbiguous` / `CameraAnnotationMissing` if zero or multiple cameras exist.

**Contract (Docstring):** Select a camera declared by a standalone world descriptor.

**Parameters:**
- `world`: `World` — Descriptor world containing camera annotations.
- `source`: `WorldDescriptorSource` — Descriptor source carrying the optional exact camera name.

**Returns:** `Camera` — Camera that provides the rendered frame.

**Implementation Details:**
- Key calls: `CameraAnnotationMissing`, `len`, `CameraAnnotationAmbiguous`, `tuple`, `str`, `world.get_semantic_annotations_by_type`
- Raises: `CameraAnnotationAmbiguous` (If automatic selection is ambiguous.); `CameraAnnotationMissing` (If a configured camera does not exist.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/io/ray_tracing_context.py:89 (RayTracingContextResolver.resolve)`
- Test references: `test/robokudo_test/test_ray_tracing_context.py:49 (test_resolver_selects_named_descriptor_camera)`, `test/robokudo_test/test_ray_tracing_context.py:64 (test_resolver_rejects_unknown_camera_name)`, `test/robokudo_test/test_ray_tracing_context.py:73 (test_resolver_rejects_world_without_camera_annotation)`

#### `RayTracingContextResolver._load_descriptor_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py:L170-L181`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py#L170-L181) (12 LOC)

```python
def _load_descriptor_world(self, *, source: WorldDescriptorSource) -> World
```

**Explanation:** Load the standalone world described by `source`.

**Parameters:**
- `source`: `WorldDescriptorSource` — Descriptor module coordinates.

**Returns:** `World` — Newly constructed descriptor world.

**Implementation Details:**
- Key calls: `self.module_loader.load_world_descriptor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/ray_tracing_context.py:88 (RayTracingContextResolver.resolve)`

#### `RayTracingContextResolver._select_runtime_robot_camera`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_context.py:L184-L209`](../../../../../../robokudo/src/robokudo/io/ray_tracing_context.py#L184-L209) (26 LOC)

```python
@staticmethod
def _select_runtime_robot_camera(*, world: World, source: RuntimeRobotWorldSource) -> Camera
```

**Explanation:** Locates the target `AbstractRobot` semantic annotation in the runtime `perception_world` and retrieves its default sensor via `robot.get_default_camera()`. If `source.robot_name` is provided, it filters `world.get_semantic_annotations_by_type(AbstractRobot)` to that name before validating uniqueness. Raises `RobotAnnotationMissing` when no matching robot exists or `RobotAnnotationAmbiguous` when multiple candidate robots are present.

**Contract (Docstring):** Select the runtime robot and return its default camera.

**Parameters:**
- `world`: `World` — Runtime world containing robot annotations.
- `source`: `RuntimeRobotWorldSource` — Runtime source carrying the optional exact robot name.

**Returns:** `Camera` — Default camera selected through the robot's Coraplex-compatible API.

**Implementation Details:**
- Key calls: `RobotAnnotationMissing`, `len`, `RobotAnnotationAmbiguous`, `tuple`, `str`, `robots[0].get_default_camera`, `world.get_semantic_annotations_by_type`
- Raises: `RobotAnnotationAmbiguous`; `RobotAnnotationMissing`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/ray_tracing_context.py:96 (RayTracingContextResolver.resolve)`
- Test references: `test/robokudo_test/test_ray_tracing_context.py:141 (test_resolver_selects_named_robot_default_camera)`, `test/robokudo_test/test_ray_tracing_context.py:162 (test_resolver_rejects_ambiguous_runtime_robot_selection)`
