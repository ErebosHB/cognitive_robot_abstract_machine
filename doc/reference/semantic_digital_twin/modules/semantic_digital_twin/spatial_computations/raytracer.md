[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.spatial_computations.raytracer`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py) (527 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RayTracer` over a `trimesh.Scene` synchronized with a `World`, supporting batched ray-intersection queries (`ray_test`), pinhole camera ray generation (`create_camera_rays`), segmentation masks, depth maps, and full aligned RGB-D rendering (`render`).

> **Module docstring:** Ray tracing through a world's geometry, and rendering camera images from it.

## Contents

- **Classes:** [`RayTracer`](#class-raytracer) (15 methods)

## Classes

### Class `RayTracer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L51-L527`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L51-L527) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 16 prod, 20 test

Trace world geometry and render camera segmentation, depth, and color images.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world to use for ray tracing. |
| `_last_world_model` | `int` | `field(default=-1, init=False)` | Last model version of the world to which the ray tracer was updated. |
| `_last_world_state` | `int` | `field(default=-1, init=False)` | Last state version of the world to which the ray tracer was updated. |
| `index_to_body` | `dict[int, Body]` | `field(default_factory=dict, init=False)` | Maps the index of a body to the body itself. |
| `scene_to_index` | `dict[str, int]` | `field(default_factory=dict, init=False)` | Maps the index in the trimesh scene to the index of the body in the world. |
| `scene` | `Scene` | `field(default_factory=Scene, init=False)` | The trimesh scene used for ray tracing which mirrors the world. |

#### `RayTracer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L86-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L86-L90) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Populate the scene from the current world geometry and state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_scene`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RayTracer.update_scene`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L92-L101`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L92-L101) (10 LOC)

```python
def update_scene(self) -> None
```

**Explanation:** Keep collision geometry and poses consistent with the current world.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._last_world_model`, `self._last_world_state`
- Key calls: `self.update_transforms`, `self.world.get_world_model_manager`, `self.add_missing_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:224 (get_visible_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:317 (occluding_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:329 (occluding_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:90 (RayTracer.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:326 (RayTracer.create_camera_rays)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:387 (RayTracer.ray_test)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:28 (test_create_segmentation_mask)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:66 (test_create_depth_map)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:174 (test_ray_test)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:209 (test_ray_test_batch)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:243 (test_min_distance)` (+1 more)

#### `RayTracer.add_missing_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L103-L126`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L103-L126) (24 LOC)

```python
def add_missing_bodies(self) -> None
```

**Explanation:** Add collision geometry for bodies not yet represented in the scene.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.compute_forward_kinematics_np`, `enumerate`, `self.collision_node_name`, `self.scene.add_geometry`, `collision.origin.to_np`, `'\t'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:97 (RayTracer.update_scene)`

#### `RayTracer.update_transforms`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L128-L140`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L128-L140) (13 LOC)

```python
def update_transforms(self) -> None
```

**Explanation:** Update scene geometry to the current world-body poses.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.compute_forward_kinematics_np`, `enumerate`, `collision.origin.to_np`, `self.collision_node_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:100 (RayTracer.update_scene)`

#### `RayTracer.collision_node_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L143-L151`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L143-L151) (9 LOC)

```python
@staticmethod
def collision_node_name(body: Body, geometry_index: int) -> str
```

**Explanation:** Return the scene node identifying a body's collision geometry.

**Parameters:**
- `body`: `Body` — Body owning the collision geometry.
- `geometry_index`: `int` — Position of the geometry in the body's collision list.

**Returns:** `str` — Scene node name identifying the collision geometry.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:118 (RayTracer.add_missing_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:138 (RayTracer.update_transforms)`

#### `RayTracer.create_segmentation_mask`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L154-L181`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L154-L181) (28 LOC)

```python
def create_segmentation_mask(self, camera_pose: GenericSpatialType, resolution: CameraResolution | None=None, min_distance: float=0, max_distance: float=np.inf, field_of_view: FieldOfView | None=None) -> np.ndarray
```

**Explanation:** Convenience wrapper around `create_segmentation_and_depth` that returns only the width-first `int32` body-index segmentation array (`-1` for missed rays).

**Contract (Docstring):** Return world-body indices per pixel, or negative values for missed rays.

Image dimensions follow the ray tracer's width-first pixel convention.

**Parameters:**
- `camera_pose`: `GenericSpatialType` — Camera pose in world coordinates, with its viewing direction along x.
- `resolution`: `CameraResolution | None` = `None` — Pixel dimensions of the rendered image.
- `min_distance`: `float` = `0` — Inclusive minimum ray-hit distance in meters.
- `max_distance`: `float` = `np.inf` — Inclusive maximum ray-hit distance in meters.
- `field_of_view`: `FieldOfView | None` = `None` — Horizontal and vertical viewing angles.

**Returns:** `np.ndarray` — Width-first body indices, with negative values for missed rays.

**Implementation Details:**
- Key calls: `self.create_segmentation_and_depth`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:226 (get_visible_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:319 (occluding_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:331 (occluding_bodies)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:46 (test_create_segmentation_mask)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:126 (test_create_segmentation_mask_with_rectangular_resolution)`

#### `RayTracer.create_depth_map`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L183-L214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L183-L214) (32 LOC)

```python
def create_depth_map(self, camera_pose: GenericSpatialType, resolution: CameraResolution | None=None, min_distance: float=0, max_distance: float=np.inf, field_of_view: FieldOfView | None=None, depth_mode: DepthMode=RayDistanceDepthMode()) -> np.ndarray
```

**Explanation:** Convenience wrapper around `create_segmentation_and_depth` that returns only the width-first `float32` meter depth array (`-1.0` for missed rays) under the chosen `depth_mode`.

**Contract (Docstring):** Return meter depths per pixel, or negative values for missed rays.

Depth defaults to distance along the viewing ray. Optical-axis depth is
available through `semantic_digital_twin.datastructures.camera_rendering.DepthMode`.
Image dimensions follow the ray tracer's width-first pixel convention.

**Parameters:**
- `camera_pose`: `GenericSpatialType` — Camera pose in world coordinates, with its viewing direction along x.
- `resolution`: `CameraResolution | None` = `None` — Pixel dimensions of the rendered image.
- `min_distance`: `float` = `0` — Inclusive minimum ray-hit distance in meters.
- `max_distance`: `float` = `np.inf` — Inclusive maximum ray-hit distance in meters.
- `field_of_view`: `FieldOfView | None` = `None` — Horizontal and vertical viewing angles.
- `depth_mode`: `DepthMode` = `RayDistanceDepthMode()` — Distance convention represented by the depth values.

**Returns:** `np.ndarray` — Width-first meter depths, with negative values for missed rays.

**Implementation Details:**
- Key calls: `self.create_segmentation_and_depth`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:561 (VisibilityCostmap._create_images)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:390 (test_depth_map_supports_explicit_depth_mode)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:78 (test_create_depth_map)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:148 (test_create_depth_map_with_rectangular_resolution)`

#### `RayTracer.create_segmentation_and_depth`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L216-L293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L216-L293) (78 LOC)

```python
def create_segmentation_and_depth(self, camera_pose: GenericSpatialType, resolution: CameraResolution | None=None, min_distance: float=0, max_distance: float=np.inf, field_of_view: FieldOfView | None=None, depth_mode: DepthMode=RayDistanceDepthMode(), camera_model: PinholeCameraModel | None=None) -> SegmentationDepthFrame
```

**Explanation:** Generates camera rays via `create_camera_rays`, executes `self.ray_test(..., multiple_hits=True)` within `[min_distance, max_distance]`, selects the first valid hit per ray via `np.unique(ray_indices, return_index=True)`, writes body indices into `segmentation`, evaluates per-hit depths via `depth_mode.hit_depth`, and returns an aligned `SegmentationDepthFrame`.

**Contract (Docstring):** Return aligned body indices and meter depths from one intersection query.

Missed rays have negative segmentation and depth values. Distance limits apply
along the viewing ray for both depth conventions. Arrays use the width-first
pixel convention of `create_camera_rays`.

**Parameters:**
- `camera_pose`: `GenericSpatialType` — Camera pose in world coordinates, with its viewing direction along x.
- `resolution`: `CameraResolution | None` = `None` — Pixel dimensions of the rendered image.
- `min_distance`: `float` = `0` — Inclusive minimum ray-hit distance in meters.
- `max_distance`: `float` = `np.inf` — Inclusive maximum ray-hit distance in meters.
- `field_of_view`: `FieldOfView | None` = `None` — Horizontal and vertical viewing angles.
- `depth_mode`: `DepthMode` = `RayDistanceDepthMode()` — Distance convention represented by the depth values.
- `camera_model`: `PinholeCameraModel | None` = `None` — Full calibration, overriding resolution and angular extent.

**Returns:** `SegmentationDepthFrame` — Aligned body indices and meter depths from the same ray query.

**Implementation Details:**
- Key calls: `SegmentationDepthFrame`, `hit_depths.astype`, `depth_mode.hit_depth`, `HomogeneousTransformationMatrix`, `np.asarray`, `np.unique`, `len`, `self.ray_test`, `self.create_camera_rays`, `np.full` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:175 (RayTracer.create_segmentation_mask)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:207 (RayTracer.create_depth_map)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:459 (RayTracer.render)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:136 (test_combined_render_uses_requested_depth_convention)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:176 (test_combined_render_handles_no_hits)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:372 (test_combined_render_uses_same_first_hit_for_depth_and_segmentation)`, `test/semantic_digital_twin_test/test_raytracer/test_depth_modes.py:131 (test_depth_mode_receives_spatial_camera_pose)`, `test/semantic_digital_twin_test/test_raytracer/test_depth_modes.py:151 (test_custom_depth_mode_controls_hit_depths)`

#### `RayTracer.create_camera_rays`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L295-L362`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L295-L362) (68 LOC)

```python
def create_camera_rays(self, camera_pose: GenericSpatialType, resolution: CameraResolution | None=None, field_of_view: FieldOfView | None=None, camera_model: PinholeCameraModel | None=None) -> CameraRays
```

**Explanation:** Synchronizes the `trimesh.Scene`, validates that `camera_model.distortion` is `NoCameraDistortion` (`UnsupportedCameraProjection` otherwise), positions the scene camera from `camera_pose` via `forward_view_R_image_axes @ image_axes_R_optical`, and unprojects width-first pixel centers `(u + 0.5, v + 0.5)` through `focal_length` and `principal_point` into unit world-space `CameraRays`.

**Contract (Docstring):** Return world-space rays and width-first, top-left-origin pixels for an x-forward
camera pose.

**Parameters:**
- `camera_pose`: `GenericSpatialType` — Camera pose in world coordinates, with its viewing direction along x.
- `resolution`: `CameraResolution | None` = `None` — Pixel dimensions of the rendered image.
- `field_of_view`: `FieldOfView | None` = `None` — Horizontal and vertical viewing angles.
- `camera_model`: `PinholeCameraModel | None` = `None` — Full calibration, overriding resolution and angular extent.

**Returns:** `CameraRays` — World-space ray origins and directions with corresponding width-first pixels.

**Implementation Details:**
- Key calls: `CameraRays`, `np.broadcast_to(world_T_image_axes[:3, 3], directions.shape).copy`, `np.broadcast_to`, `np.array`, `np.linalg.norm`, `np.column_stack`, `float`, `np.ones`, `len`, `np.stack(np.meshgrid(np.arange(resolution.width), np.arange(resolution.height), indexing='ij'), axis=-1).reshape` (+10 more)
- Raises: `UnsupportedCameraProjection` (If lens distortion is requested.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:252 (RayTracer.create_segmentation_and_depth)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:97 (test_create_camera_rays_with_rectangular_resolution)`

#### `RayTracer.ray_test`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L364-L419`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L364-L419) (56 LOC)

```python
def ray_test(self, origin_points: np.ndarray, target_points: np.ndarray, multiple_hits: bool=False, min_distance: float=0, max_distance: float=np.inf) -> RayIntersections
```

**Explanation:** Updates the `trimesh.Scene`, validates matching `(-1, 3)` shapes for `origin_points` and `target_points` (`RayPointShapeMismatch`), flattens scene triangles into a `trimesh.Trimesh`, runs `intersects_location`, filters hits to `[min_distance, max_distance]`, and maps hit triangle nodes back to `World` `Body` instances in `RayIntersections`.

**Contract (Docstring):** Return ray intersections within the inclusive distance interval.

**Parameters:**
- `origin_points`: `np.ndarray` — World-space starting points of the rays.
- `target_points`: `np.ndarray` — World-space points defining the ray directions.
- `multiple_hits`: `bool` = `False` — Whether to return every intersection instead of the first hit.
- `min_distance`: `float` = `0` — Inclusive minimum ray-hit distance in meters.
- `max_distance`: `float` = `np.inf` — Inclusive maximum ray-hit distance in meters.

**Returns:** `RayIntersections` — Hit points, source ray indices, and intersected world bodies.

**Implementation Details:**
- Key calls: `RayIntersections`, `np.where`, `np.linalg.norm`, `scene_geometry.ray.intersects_location`, `trimesh.Trimesh`, `trimesh.triangles.to_kwargs`, `RayPointShapeMismatch`, `target_points.reshape`, `origin_points.reshape`, `self.update_scene` (+1 more)
- Raises: `RayPointShapeMismatch` (If origins and targets contain different point counts.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 2, tests: 11)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:417 (OccupancyCostmap.create_ray_mask_around_origin)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:261 (RayTracer.create_segmentation_and_depth)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:454 (test_camera_intersections_return_nearest_surface_first)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:481 (test_ray_query_rejects_mismatched_point_counts)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:52 (test_create_segmentation_mask)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:176 (test_ray_test)`, `test/semantic_digital_twin_test/test_raytracer/test_raytracer.py:186 (test_ray_test)` (+6 more)

#### `RayTracer.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L422-L479`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L422-L479) (58 LOC)

```python
def render(self, camera: Camera, rgb_mode: ColorRenderingMode=BodyColorRenderingMode(), depth_mode: DepthMode=OpticalAxisDepthMode()) -> RenderedRGBDFrame
```

**Explanation:** End-to-end RGB-D renderer for a `Camera`: converts non-pinhole models to `PinholeCameraModel`, rejects lens distortion (`UnsupportedCameraProjection`), validates `rgb_mode`, transforms optical pose to forward-view pose, runs `create_segmentation_and_depth` within `camera.camera_range`, renders color via `rgb_mode.render`, converts depth to unsigned millimeters, and returns a `RenderedRGBDFrame`.

**Contract (Docstring):** Render camera colors, body labels, and unsigned millimeter depths.

Depth defaults to the optical-axis convention for pinhole back-projection.
Textured rendering errors propagate to the caller.

**Parameters:**
- `camera`: `Camera` — Camera supplying pose, calibration, resolution, and usable range.
- `rgb_mode`: `ColorRenderingMode` = `BodyColorRenderingMode()` — Source of the rendered color values.
- `depth_mode`: `DepthMode` = `OpticalAxisDepthMode()` — Distance convention represented by the depth values.

**Returns:** `RenderedRGBDFrame` — Aligned BGR colors, millimeter depths, segmentation, and effective calibration.

**Implementation Details:**
- Key calls: `RenderedRGBDFrame`, `self.convert_depth_to_millimeters`, `rgb_mode.render`, `self.create_segmentation_and_depth`, `HomogeneousTransformationMatrix`, `world_T_optical.to_np`, `camera.optical_R_forward_view.to_np`, `rgb_mode.validate_camera_model`, `isinstance`, `UnsupportedCameraProjection` (+1 more)
- Raises: `UnsupportedCameraProjection` (If distortion is requested, or textured rendering cannot represent the calibration.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:333 (MujocoVideoRecorder._on_world_state_change)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:214 (test_body_color_assignments_preserve_bodies_sharing_a_color)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:232 (test_body_color_rgbd_render_preserves_encodings)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:265 (test_render_derives_pinhole_calibration)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:301 (test_mesh_render_preserves_rgb_channels)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:334 (test_textured_render_propagates_backend_errors)` (+4 more)

#### `RayTracer.convert_depth_to_millimeters`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L482-L498`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L482-L498) (17 LOC)

```python
@staticmethod
def convert_depth_to_millimeters(depth_in_meters: np.ndarray) -> np.ndarray
```

**Explanation:** Round and saturate meter depths to unsigned millimeters, encoding misses as
zero.

**Parameters:**
- `depth_in_meters`: `np.ndarray` — Meter depths, with negative values marking missed rays.

**Returns:** `np.ndarray` — Rounded unsigned millimeter depths, saturated to the supported range, with zero for misses.

**Implementation Details:**
- Key calls: `np.clip(np.round(depth_in_meters[valid_mask] * RayTracer.millimeters_per_meter), 0, np.iinfo(np.uint16).max).astype`, `np.clip`, `np.round`, `np.iinfo`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:475 (RayTracer.render)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:241 (test_body_color_rgbd_render_preserves_encodings)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:279 (test_depth_conversion_preserves_millimeter_encoding)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:409 (test_rgbd_render_supports_explicit_depth_mode)`

#### `RayTracer.millimeters_per_meter`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L501-L507`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L501-L507) (7 LOC)

```python
@classproperty
def millimeters_per_meter(cls: type[RayTracer]) -> float
```

**Explanation:** Classproperty returning `1000.0`, the metric conversion factor used when converting meter depth maps to millimeter depth images.

**Contract (Docstring):** Number of millimeters in one meter.

**Returns:** `float` — Metric conversion factor from meters to millimeters.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:171 (RectifiedDepthFrame.millimeter_depth)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:494 (RayTracer.convert_depth_to_millimeters)`

#### `RayTracer.image_axes_R_optical`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L510-L518`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L510-L518) (9 LOC)

```python
@classproperty
def image_axes_R_optical(cls: type[RayTracer]) -> np.ndarray
```

**Explanation:** Map the optical negative-z viewing axis onto the intermediate x-forward axes.

**Returns:** `np.ndarray` — Rotation from optical axes to the intermediate image axes.

**Implementation Details:**
- Key calls: `trimesh.transformations.rotation_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:335 (RayTracer.create_camera_rays)`

#### `RayTracer.forward_view_R_image_axes`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:L521-L527`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py#L521-L527) (7 LOC)

```python
@classproperty
def forward_view_R_image_axes(cls: type[RayTracer]) -> np.ndarray
```

**Explanation:** Map image axes onto the camera's forward-view convention.

**Returns:** `np.ndarray` — Rotation from intermediate image axes to the forward-view axes.

**Implementation Details:**
- Key calls: `trimesh.transformations.rotation_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:334 (RayTracer.create_camera_rays)`
