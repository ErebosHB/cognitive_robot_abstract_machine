[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.spatial_computations.mesh_rendering`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py) (213 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CameraRing`, `ViewDirection`, and `RenderedViews` to ray-cast multi-view orthographic shaded images and per-pixel triangle face indices of a `trimesh.Trimesh` for vision-language part localization.

> **Module docstring:** Rendering a mesh from cameras around it, keeping for each pixel the face it shows.

## Contents

- **Classes:** [`ViewDirection`](#class-viewdirection) (3 methods), [`RenderedViews`](#class-renderedviews) (1 methods), [`CameraRing`](#class-cameraring) (2 methods)

## Classes

### Class `ViewDirection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L23-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L23-L89) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Where a camera looks at a mesh from, as seen from the mesh's center: the reference
plane is the mesh's horizontal plane, the reference direction its x-axis and the
zenith its z-axis.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `azimuth` | `float` | *(required)* | The angle from the reference direction to the camera projected onto the reference plane, counterclockwise as seen from the zenith, in radians. |
| `elevation` | `float` | *(required)* | The angle from the reference plane up to the camera, in radians. |

#### `ViewDirection.around`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L42-L52`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L42-L52) (11 LOC)

```python
@staticmethod
def around(perspectives: int, elevation: float) -> list[ViewDirection]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `perspectives`: `int` — How many directions.
- `elevation`: `float` — The elevation of each direction, in radians.

**Returns:** `list[ViewDirection]` — Directions evenly spaced in azimuth all around, the first along the reference direction.

**Implementation Details:**
- Key calls: `ViewDirection`, `np.linspace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:127 (CameraRing)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:126 (CameraRing)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:115 (all_around)`

#### `ViewDirection.towards_camera`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L55-L65`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L55-L65) (11 LOC)

```python
@property
def towards_camera(self) -> NDArray[np.float64]
```

**Explanation:** Read-only property returning `np.array([np.cos(self.elevation) * np.cos(self.azimuth), np.cos(self.elevation) * np.sin(self.azimuth), np.sin(self.elevation)])`.

**Returns:** `NDArray[np.float64]` — The unit vector from the mesh's center towards the camera.

**Implementation Details:**
- Key calls: `np.array`, `np.cos`, `np.sin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:80 (ViewDirection.camera_pose)`

#### `ViewDirection.camera_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L67-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L67-L89) (23 LOC)

```python
def camera_pose(self, target: NDArray[np.float64], distance: float) -> HomogeneousTransformationMatrix
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `NDArray[np.float64]` — The point the camera looks at.
- `distance`: `float` — How far the camera is from it.

**Returns:** `HomogeneousTransformationMatrix` — The pose of the camera in the mesh's frame, in the convention of `semantic_digital_twin.robots.robot_parts.Camera` and `semantic_digital_twin.spatial_computations.raytracer.RayTracer.create_camera_rays`: its x-axis is the direction the camera looks, its negative y-axis points to the top and its negative z-axis to the right of the image, so that the zenith is up in the image.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3`, `RotationMatrix.from_vectors`, `Vector3`, `np.linalg.norm`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:186 (CameraRing._render_view)`

### Class `RenderedViews`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L93-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L93-L114) | **Decorators:** `@dataclass` | **Class references:** 14 prod, 0 test

Gray images of a mesh, each with the face that each of its pixels shows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `images` | `NDArray[np.uint8]` | *(required)* | The images, as an array of views, rows and columns. |
| `faces` | `NDArray[np.int64]` | *(required)* | For each pixel of each image, the index of the face it shows; -1 where it shows the background. |

#### `RenderedViews.silhouettes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L110-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L110-L114) (5 LOC)

```python
@property
def silhouettes(self) -> NDArray[np.bool_]
```

**Explanation:** Read-only property returning `self.faces >= 0`.

**Returns:** `NDArray[np.bool_]` — For each pixel of each image, whether it shows the mesh.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:172 (FilledBoxSegmenter.segment)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:207 (ViewVote.belongs_to_part_mask)`

### Class `CameraRing`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L118-L213`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L118-L213) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Cameras around a mesh that render it as gray images, shaded by how directly each
face looks at the camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directions` | `list[ViewDirection]` | `field(default_factory=lambda: ViewDirection.around(8, np.radians(25.0)) + ViewDirection.around(3, np.radians(65.0)))` | The directions the mesh is looked at from.  By default eight all around, 25 degrees from above, and three steeper ones, 65 degrees from above, so that handles on any side and flat objects are seen; in the handle finder benchmark these eleven views were a good compromise between accuracy and speed. |
| `resolution` | `CameraResolution` | `field(default_factory=lambda: CameraResolution(width=448, height=448))` | The size of each image, in pixels. |
| `margin` | `float` | `1.05` | How much larger than the mesh the square each camera sees is. |
| `darkest_shade` | `int` | `40` | The brightness of a face seen edge-on. |
| `brightest_shade` | `int` | `240` | The brightness of a face seen head-on. |
| `background` | `int` | `255` | The brightness of the background. |

#### `CameraRing.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L166-L175`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L166-L175) (10 LOC)

```python
def render(self, mesh: trimesh.Trimesh) -> RenderedViews
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh, its z-axis pointing up.

**Returns:** `RenderedViews` — One orthographic view of the mesh from each of `directions`.

**Implementation Details:**
- Key calls: `RenderedViews`, `np.concatenate`, `self._render_view`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:286 (VisionLanguagePartLocator.locate)`

#### `CameraRing._render_view`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:L177-L213`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py#L177-L213) (37 LOC)

```python
def _render_view(self, mesh: trimesh.Trimesh, direction: ViewDirection) -> RenderedViews
```

**Explanation:** Builds an orthographic camera grid sized by `mesh.extents` diagonal and `self.margin` along `direction.camera_pose`, casts single-hit rays via `mesh.ray.intersects_id`, records hit triangle indices (`-1` on miss), and computes Lambertian-style grayscale shading from `abs(face_normals @ forward)` into a `RenderedViews` batch.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh.
- `direction`: `ViewDirection` — Where the camera looks from.

**Returns:** `RenderedViews` — The single orthographic view from there.

**Implementation Details:**
- Key calls: `RenderedViews`, `image.reshape(shape_of_views).astype`, `image.reshape`, `faces.reshape`, `np.abs`, `np.full`, `float`, `mesh.ray.intersects_id`, `origins.reshape`, `np.broadcast_to` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/mesh_rendering.py:171 (CameraRing.render)`
