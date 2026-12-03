[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.camera_rendering`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py) (339 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 12 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Defines color and depth rendering strategies (`ColorRenderingMode`, `BodyColorRenderingMode`, `TexturedColorRenderingMode`, `DepthMode`, `OpticalAxisDepthMode`, `RayDistanceDepthMode`) and frame containers (`BodyColorAssignment`, `SegmentationDepthFrame`) used by `RayTracer`.

> **Module docstring:** Color and depth conventions for aligned ray-traced camera images.

## Contents

- **Classes:** [`BodyColorAssignment`](#class-bodycolorassignment) (0 methods), [`ColorRenderingMode`](#class-colorrenderingmode) (2 methods), [`BodyColorRenderingMode`](#class-bodycolorrenderingmode) (3 methods), [`TexturedColorRenderingMode`](#class-texturedcolorrenderingmode) (2 methods), [`DepthMode`](#class-depthmode) (1 methods), [`OpticalAxisDepthMode`](#class-opticalaxisdepthmode) (1 methods), [`RayDistanceDepthMode`](#class-raydistancedepthmode) (1 methods), [`SegmentationDepthFrame`](#class-segmentationdepthframe) (0 methods), [`RenderedRGBDFrame`](#class-renderedrgbdframe) (0 methods), [`CameraRays`](#class-camerarays) (0 methods), [`RayIntersections`](#class-rayintersections) (0 methods), [`RenderedColorFrame`](#class-renderedcolorframe) (0 methods)

## Classes

### Class `BodyColorAssignment`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L33-L46`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L33-L46) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 8 test

Associate a geometry color with the visible bodies sharing it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color` | `Color` | *(required)* | Collision geometry color assigned to the bodies. |
| `bodies` | `list[Body]` | *(required)* | Visible bodies sharing the color. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ColorRenderingMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L51-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L51-L83) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 6 prod, 2 test

Produce aligned BGR images and visible bodies grouped by color.

#### `ColorRenderingMode.validate_camera_model`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L57-L64`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L57-L64) (8 LOC)

```python
@abstractmethod
def validate_camera_model(self, camera_model: PinholeCameraModel) -> None
```

**Explanation:** Reject projection models that this color renderer cannot represent.

**Parameters:**
- `camera_model`: `PinholeCameraModel` — Effective projection model of the rendered frame.

**Returns:** `None`

**Implementation Details:**
- Raises: `UnsupportedCameraProjection` (If the projection cannot be represented.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.datastructures.camera_rendering.BodyColorRenderingMode.validate_camera_model`, `semantic_digital_twin.datastructures.camera_rendering.TexturedColorRenderingMode.validate_camera_model`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:453 (RayTracer.render)`

#### `ColorRenderingMode.render`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L67-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L67-L83) (17 LOC)

```python
@abstractmethod
def render(self, segmentation: npt.NDArray[np.int32], camera_model: PinholeCameraModel, scene: trimesh.Scene, world: World) -> RenderedColorFrame
```

**Explanation:** Render width-first BGR colors aligned with body-index segmentation.

**Parameters:**
- `segmentation`: `npt.NDArray[np.int32]` — Visible body indices, with negative values for background.
- `camera_model`: `PinholeCameraModel` — Validated effective projection model.
- `scene`: `trimesh.Scene` — World geometry with the rendering camera already positioned.
- `world`: `World` — World supplying the bodies identified by the segmentation.

**Returns:** `RenderedColorFrame` — BGR colors and visible bodies grouped by geometry color.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.datastructures.camera_rendering.BodyColorRenderingMode.render`, `semantic_digital_twin.datastructures.camera_rendering.TexturedColorRenderingMode.render`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:467 (RayTracer.render)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_color_modes.py:61 (test_custom_color_mode_controls_rendered_colors)`

### Class `BodyColorRenderingMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L87-L129`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L87-L129) | **Bases:** `ColorRenderingMode` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 4 prod, 5 test

Color each visible body uniformly with its first collision geometry color.

#### `BodyColorRenderingMode.validate_camera_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L92-L93`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L92-L93) (2 LOC)

```python
def validate_camera_model(self, camera_model: PinholeCameraModel) -> None
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.validate_camera_model`):** Reject projection models that this color renderer cannot represent.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `camera_model`: `PinholeCameraModel` — Effective projection model of the rendered frame.

**Returns:** `None`

**Implementation Details:**
- Raises: `UnsupportedCameraProjection` (If the projection cannot be represented.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.validate_camera_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.validate_camera_model`

#### `BodyColorRenderingMode.render`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L95-L115`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L95-L115) (21 LOC)

```python
def render(self, segmentation: npt.NDArray[np.int32], camera_model: PinholeCameraModel, scene: trimesh.Scene, world: World) -> RenderedColorFrame
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.render`):** Render width-first BGR colors aligned with body-index segmentation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `segmentation`: `npt.NDArray[np.int32]` — Visible body indices, with negative values for background.
- `camera_model`: `PinholeCameraModel` — Validated effective projection model.
- `scene`: `trimesh.Scene` — World geometry with the rendering camera already positioned.
- `world`: `World` — World supplying the bodies identified by the segmentation.

**Returns:** `RenderedColorFrame` — BGR colors and visible bodies grouped by geometry color.

**Implementation Details:**
- Key calls: `RenderedColorFrame`, `color_rgb[:, :, ::-1].copy`, `list`, `body_colors.values`, `np.unique`, `int`, `self.get_body_color`, `body_colors.setdefault(color, BodyColorAssignment(color=color, bodies=[])).bodies.append`, `body_colors.setdefault`, `BodyColorAssignment` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.render) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.render`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:214 (test_body_color_assignments_preserve_bodies_sharing_a_color)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:232 (test_body_color_rgbd_render_preserves_encodings)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:265 (test_render_derives_pinhole_calibration)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:301 (test_mesh_render_preserves_rgb_channels)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:334 (test_textured_render_propagates_backend_errors)` (+4 more)

#### `BodyColorRenderingMode.get_body_color`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L118-L129`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L118-L129) (12 LOC)

```python
@staticmethod
def get_body_color(body: Body) -> npt.NDArray[np.uint8]
```

**Explanation:** Return the first collision geometry's unsigned-byte RGB color.

**Parameters:**
- `body`: `Body` — Body with collision geometry supplying the color.

**Returns:** `npt.NDArray[np.uint8]` — Unsigned-byte RGB channels for the selected body color.

**Implementation Details:**
- Key calls: `np.clip(np.round(np.asarray(color.to_rgb()) * channel_maximum), 0, channel_maximum).astype`, `np.clip`, `np.round`, `np.asarray`, `color.to_rgb`, `np.iinfo`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:106 (BodyColorRenderingMode.render)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:425 (test_body_color_uses_collision_geometry)`

### Class `TexturedColorRenderingMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L133-L166`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L133-L166) | **Bases:** `ColorRenderingMode` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 0 prod, 5 test

Render surface textures and materials with a centered, equal-focal-length camera.

#### `TexturedColorRenderingMode.validate_camera_model`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L138-L149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L138-L149) (12 LOC)

```python
def validate_camera_model(self, camera_model: PinholeCameraModel) -> None
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.validate_camera_model`):** Reject projection models that this color renderer cannot represent.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `camera_model`: `PinholeCameraModel` — Effective projection model of the rendered frame.

**Returns:** `None`

**Implementation Details:**
- Key calls: `math.isclose`, `float`, `UnsupportedCameraProjection`
- Raises: `UnsupportedCameraProjection` (If the projection cannot be represented.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.validate_camera_model) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.validate_camera_model`

#### `TexturedColorRenderingMode.render`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L151-L166`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L151-L166) (16 LOC)

```python
def render(self, segmentation: npt.NDArray[np.int32], camera_model: PinholeCameraModel, scene: trimesh.Scene, world: World) -> RenderedColorFrame
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.render`):** Render width-first BGR colors aligned with body-index segmentation.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `segmentation`: `npt.NDArray[np.int32]` — Visible body indices, with negative values for background.
- `camera_model`: `PinholeCameraModel` — Validated effective projection model.
- `scene`: `trimesh.Scene` — World geometry with the rendering camera already positioned.
- `world`: `World` — World supplying the bodies identified by the segmentation.

**Returns:** `RenderedColorFrame` — BGR colors and visible bodies grouped by geometry color.

**Implementation Details:**
- Key calls: `RenderedColorFrame`, `image.transpose(1, 0, 2)[:, :, ::-1].copy`, `image.transpose`, `np.array`, `Image.open(io.BytesIO(image_bytes)).convert`, `Image.open`, `io.BytesIO`, `scene.save_image`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.render) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.datastructures.camera_rendering.ColorRenderingMode.render`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:214 (test_body_color_assignments_preserve_bodies_sharing_a_color)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:232 (test_body_color_rgbd_render_preserves_encodings)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:265 (test_render_derives_pinhole_calibration)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:301 (test_mesh_render_preserves_rgb_channels)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:334 (test_textured_render_propagates_backend_errors)` (+4 more)

### Class `DepthMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L171-L193`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L171-L193) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 6 prod, 9 test

Compute one meter depth per surface hit, using negative values for invalid depths.

#### `DepthMode.hit_depth`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L177-L193`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L177-L193) (17 LOC)

```python
@abstractmethod
def hit_depth(self, hit_points: npt.NDArray[np.float64], ray_origins: npt.NDArray[np.float64], ray_directions: npt.NDArray[np.float64], world_T_camera: HomogeneousTransformationMatrix) -> npt.NDArray[np.float64]
```

**Explanation:** Return depths aligned with the input hits.

**Parameters:**
- `hit_points`: `npt.NDArray[np.float64]` — World-space surface points, one row per hit.
- `ray_origins`: `npt.NDArray[np.float64]` — World-space ray origins aligned with the hits.
- `ray_directions`: `npt.NDArray[np.float64]` — World-space unit ray directions aligned with the hits.
- `world_T_camera`: `HomogeneousTransformationMatrix` — Pose of the rendering camera, looking along its negative z axis.

**Returns:** `npt.NDArray[np.float64]` — Meter depths, with negative values for invalid depths.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.datastructures.camera_rendering.OpticalAxisDepthMode.hit_depth`, `semantic_digital_twin.datastructures.camera_rendering.RayDistanceDepthMode.hit_depth`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:283 (RayTracer.create_segmentation_and_depth)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_depth_modes.py:76 (test_depth_mode_with_translated_and_rotated_camera)`

### Class `OpticalAxisDepthMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L197-L215`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L197-L215) | **Bases:** `DepthMode` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 12 test

Measure depth along the rendering camera's negative z axis.

#### `OpticalAxisDepthMode.hit_depth`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L202-L215`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L202-L215) (14 LOC)

```python
def hit_depth(self, hit_points: npt.NDArray[np.float64], ray_origins: npt.NDArray[np.float64], ray_directions: npt.NDArray[np.float64], world_T_camera: HomogeneousTransformationMatrix) -> npt.NDArray[np.float64]
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_rendering.DepthMode.hit_depth`):** Return depths aligned with the input hits.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `hit_points`: `npt.NDArray[np.float64]` — World-space surface points, one row per hit.
- `ray_origins`: `npt.NDArray[np.float64]` — World-space ray origins aligned with the hits.
- `ray_directions`: `npt.NDArray[np.float64]` — World-space unit ray directions aligned with the hits.
- `world_T_camera`: `HomogeneousTransformationMatrix` — Pose of the rendering camera, looking along its negative z axis.

**Returns:** `npt.NDArray[np.float64]` — Meter depths, with negative values for invalid depths.

**Implementation Details:**
- Key calls: `np.where`, `np.concatenate`, `np.ones`, `len`, `world_T_camera.inverse().to_np`, `world_T_camera.inverse`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_rendering.DepthMode.hit_depth) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.datastructures.camera_rendering.DepthMode.hit_depth`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_depth_modes.py:40 (test_optical_axis_depth_accepts_spatial_camera_pose)`, `test/semantic_digital_twin_test/test_raytracer/test_depth_modes.py:88 (test_optical_axis_depth_rejects_hits_outside_forward_half_space)`

### Class `RayDistanceDepthMode`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L219-L231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L219-L231) | **Bases:** `DepthMode` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 11 test

Measure depth from each ray origin along its viewing direction.

#### `RayDistanceDepthMode.hit_depth`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L224-L231`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L224-L231) (8 LOC)

```python
def hit_depth(self, hit_points: npt.NDArray[np.float64], ray_origins: npt.NDArray[np.float64], ray_directions: npt.NDArray[np.float64], world_T_camera: HomogeneousTransformationMatrix) -> npt.NDArray[np.float64]
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_rendering.DepthMode.hit_depth`):** Return depths aligned with the input hits.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `hit_points`: `npt.NDArray[np.float64]` — World-space surface points, one row per hit.
- `ray_origins`: `npt.NDArray[np.float64]` — World-space ray origins aligned with the hits.
- `ray_directions`: `npt.NDArray[np.float64]` — World-space unit ray directions aligned with the hits.
- `world_T_camera`: `HomogeneousTransformationMatrix` — Pose of the rendering camera, looking along its negative z axis.

**Returns:** `npt.NDArray[np.float64]` — Meter depths, with negative values for invalid depths.

**Implementation Details:**
- Key calls: `trimesh.util.diagonal_dot`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_rendering.DepthMode.hit_depth) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_rendering.DepthMode.hit_depth`

### Class `SegmentationDepthFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L236-L248`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L236-L248) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Segmentation and meter depths produced by one camera intersection query.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `segmentation` | `np.ndarray` | *(required)* | World-body indices with negative values for pixels without a hit. |
| `depth` | `np.ndarray` | *(required)* | Depths in meters with negative values for pixels without a valid depth. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RenderedRGBDFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L253-L281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L253-L281) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 14 test

Contain aligned width-first images with their origin at the top-left pixel.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_bgr` | `np.ndarray` | *(required)* | Color image encoded in BGR channel order. |
| `depth_in_millimeters` | `np.ndarray` | *(required)* | Depth in the selected convention, encoded in unsigned millimeters. |
| `segmentation` | `np.ndarray` | *(required)* | Body-index segmentation image aligned with the color and depth images. |
| `body_colors` | `list[BodyColorAssignment]` | *(required)* | Visible bodies grouped by their collision geometry color. |
| `camera_model` | `PinholeCameraModel` | *(required)* | Effective projection model used to render the frame. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CameraRays`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L286-L302`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L286-L302) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

World-space viewing rays and the image pixels they represent.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `origin_points` | `np.ndarray` | *(required)* | World-space starting point for each viewing ray. |
| `direction_vectors` | `np.ndarray` | *(required)* | World-space viewing direction of each ray. |
| `pixel_coordinates` | `np.ndarray` | *(required)* | Width-first image coordinates with their origin at the top-left pixel. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RayIntersections`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L306-L322`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L306-L322) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 8 test

Surface intersections and their source rays and world bodies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hit_points` | `np.ndarray` | *(required)* | World-space points where rays intersect world geometry. |
| `ray_indices` | `np.ndarray` | *(required)* | Source ray index for each intersection. |
| `bodies` | `list[Body]` | *(required)* | World body intersected at each hit point. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RenderedColorFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:L327-L339`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py#L327-L339) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 8 test

BGR image values and the associated bodies grouped by color.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_image` | `np.ndarray` | *(required)* | Width-first color image in BGR channel order. |
| `body_colors` | `list[BodyColorAssignment]` | *(required)* | Visible bodies grouped by their collision geometry color. |

*No methods defined directly on this class (pure data/enum/marker class).*
