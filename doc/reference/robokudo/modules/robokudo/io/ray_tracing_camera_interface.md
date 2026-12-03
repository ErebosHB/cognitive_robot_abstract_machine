[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.ray_tracing_camera_interface`

- **Source:** [`robokudo/src/robokudo/io/ray_tracing_camera_interface.py`](../../../../../../robokudo/src/robokudo/io/ray_tracing_camera_interface.py) (143 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RayTracingCameraInterface`, a synthetic RGB-D sensor interface that resolves a scene world and `Camera` via `RayTracingContextResolver`, renders color/depth frames using `semantic_digital_twin`'s ray tracer, and writes the rendered frame and exact camera pose into the `CAS`.

> **Module docstring:** Simulated RGB-D camera interface backed by the SemDT ray tracer.

## Contents

- **Classes:** [`RayTracingCameraInterface`](#class-raytracingcamerainterface) (4 methods)

## Classes

### Class `RayTracingCameraInterface`

**Source:** [`robokudo/src/robokudo/io/ray_tracing_camera_interface.py:L26-L143`](../../../../../../robokudo/src/robokudo/io/ray_tracing_camera_interface.py#L26-L143) | **Bases:** `CameraInterface` | **Class references:** 2 prod, 14 test

Render RGB-D camera data from a Semantic Digital Twin world.

The interface orchestrates context resolution, rendering, and publication of one
coherent semantic camera observation into the CAS.

#### `RayTracingCameraInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_camera_interface.py:L34-L44`](../../../../../../robokudo/src/robokudo/io/ray_tracing_camera_interface.py#L34-L44) (11 LOC)

```python
def __init__(self, camera_config: RayTracingCameraConfiguration) -> None
```

**Explanation:** Initialize the camera interface.

**Parameters:**
- `camera_config`: `RayTracingCameraConfiguration` — Ray-tracer camera configuration descriptor.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.context_resolver`
- Key calls: `RayTracingContextResolver`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.__init__`

#### `RayTracingCameraInterface.has_new_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_camera_interface.py:L46-L52`](../../../../../../robokudo/src/robokudo/io/ray_tracing_camera_interface.py#L46-L52) (7 LOC)

```python
def has_new_data(self) -> bool
```

**Explanation:** Report whether rendered camera data is available.

**Returns:** `bool` — Always `True` because simulated frames are rendered on demand.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.has_new_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.has_new_data`

#### `RayTracingCameraInterface.set_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_camera_interface.py:L54-L78`](../../../../../../robokudo/src/robokudo/io/ray_tracing_camera_interface.py#L54-L78) (25 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> None
```

**Explanation:** Resolves the rendering world and `Camera` via `self.context_resolver.resolve(perception_world=world)`, invokes `context.world.ray_tracer.render(context.camera, rgb_mode=...)` to synthesize an RGB-D frame, timestamps it with `time.time_ns()`, and writes the rendered images, camera model, and exact camera pose into `cas` via `_write_frame_to_cas`.

**Contract (Docstring):** Render a simulated RGB-D frame and write it into the CAS.

A camera rendering a scene world of its own is placed in `world` at its pose
in that scene.

**Parameters:**
- `cas`: `CAS` — CAS that receives rendered camera data and frame metadata.
- `world`: `World` — The world perception perceives into.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._write_frame_to_cas`, `time.time_ns`, `context.world.ray_tracer.render`, `self.context_resolver.resolve`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.set_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `robokudo.io.camera_interface.CameraInterface.set_data`
- Test references: `test/robokudo_test/test_ray_tracing_camera_interface.py:54 (test_interface_publishes_aligned_body_color_rgbd_frame)`, `test/robokudo_test/test_ray_tracing_camera_interface.py:78 (test_rendering_camera_is_placed_in_the_world_perception_perceives_into)`, `test/robokudo_test/test_ray_tracing_camera_interface.py:114 (test_interface_publishes_effective_model_for_field_of_view_camera)`, `test/robokudo_test/test_ray_tracing_camera_interface.py:157 (test_interface_publishes_shared_rendered_frame)`, `test/robokudo_test/test_raytracer_optical_observation.py:113 (test_interface_publishes_row_first_pixels)` (+4 more)

#### `RayTracingCameraInterface._write_frame_to_cas`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ray_tracing_camera_interface.py:L80-L143`](../../../../../../robokudo/src/robokudo/io/ray_tracing_camera_interface.py#L80-L143) (64 LOC)

```python
def _write_frame_to_cas(self, *, cas: CAS, world: World, context: RayTracingContext, frame: RenderedRGBDFrame, camera_model: PinholeCameraModel, timestamp_ns: int) -> None
```

**Explanation:** Populates the target `CAS` with a rendered ray-tracing frame by transposing the `(W, H)` image arrays via `swapaxes(0, 1).copy()` into OpenCV `(H, W)` layout for `CASViews.COLOR_IMAGE`, `CASViews.DEPTH_IMAGE` (in millimeters), and `CASViews.OBJECT_IMAGE` (segmentation), and also stores `CASViews.COLOR_TO_DEPTH_RATIO`, `CASViews.BODY_COLORS`, and a reference to `context.world` under `CASViews.GROUND_TRUTH_WORLD_REFERENCE`. When the rendered world is the same object as `world`, it assigns `cas.camera_observation` directly using `camera.root.global_transform`. When rendering from a separate descriptor world, it delegates to `store_camera_observation` and `bind_world_T_camera` to register the camera pose relative to `context.world.root` in the perception world.

**Contract (Docstring):** Publish one rendered frame and its semantic camera state.

**Parameters:**
- `cas`: `CAS` — CAS receiving the frame.
- `world`: `World` — The world perception perceives into.
- `context`: `RayTracingContext` — World and camera used to render the frame.
- `frame`: `RenderedRGBDFrame` — Aligned rendered image products.
- `camera_model`: `PinholeCameraModel` — Effective pinhole model used for rendering.
- `timestamp_ns`: `int` — Frame timestamp in nanoseconds since the epoch.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.store_camera_observation`, `self.bind_world_T_camera`, `CameraObservation`, `cas.set_ref`, `cas.set`, `frame.segmentation.swapaxes(0, 1).copy`, `frame.segmentation.swapaxes`, `frame.depth_in_millimeters.swapaxes(0, 1).copy`, `frame.depth_in_millimeters.swapaxes`, `frame.color_bgr.swapaxes(0, 1).copy` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:71 (RayTracingCameraInterface.set_data)`
