[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.tsdf_annotator`

- **Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py) (375 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `TSDFAnnotator`, a threaded volumetric reconstruction annotator that integrates masked RGB-D observations for posed `ObjectHypothesis` instances into per-object Open3D `ScalableTSDFVolume` structures, attaches `TSDFAnnotation` records, and visualizes fused meshes or point clouds plus 2D green mask overlays.

> **Module docstring:** Per-object TSDF volume integration.

## Contents

- **Classes:** [`VolumeIntegrationInput`](#class-volumeintegrationinput) (0 methods), [`TSDFAnnotatorVisualizationModes`](#class-tsdfannotatorvisualizationmodes) (0 methods), [`TSDFAnnotator`](#class-tsdfannotator) (5 methods), [`TSDFAnnotator.Descriptor`](#class-tsdfannotatordescriptor) (0 methods), [`TSDFAnnotator.Descriptor.Parameters`](#class-tsdfannotatordescriptorparameters) (1 methods)

## Classes

### Class `VolumeIntegrationInput`

**Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L39-L49`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L39-L49) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

An object's pose and image region for volume integration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_hypothesis` | `ObjectHypothesis` | *(required)* | Object whose volume is integrated. |
| `pose` | `PoseAnnotation` | *(required)* | Object pose relative to the camera. |
| `depth_image_region` | `Rect` | *(required)* | Object bounds in depth-image coordinates. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TSDFAnnotatorVisualizationModes`

**Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L55-L63`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L55-L63) | **Bases:** `Enum` | **Class references:** 7 prod, 0 test

Enumeration of supported visualization modes for TSDF volumes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TSDFAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L66-L375`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L66-L375) | **Bases:** `ThreadedAnnotator` | **Class references:** 0 prod, 5 test

Annotator for per-object TSDF volume integration.

> **Note:**
    The annotator requires a camera to world transform and object poses to integrate the TSDF volumes.
    To segment objects out of the image a mask is required too. Higher quality masks yield better results.

#### `TSDFAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L116-L133`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L116-L133) (18 LOC)

```python
def __init__(self, name: str='TSDFAnnotator', descriptor: TSDFAnnotator.Descriptor | None=None) -> None
```

**Explanation (Inherited from `robokudo.annotators.core.ThreadedAnnotator.__init__`):** Initialize the ThreadedAnnotator.

Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` = `'TSDFAnnotator'` — Name of the annotator instance
- `descriptor`: `TSDFAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.tracked_objects`, `self.translation_comparator`
- Key calls: `TranslationComparator`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `TSDFAnnotator.find_tracked_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L135-L155`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L135-L155) (21 LOC)

```python
def find_tracked_object(self, *, pose: PoseAnnotation, threshold: float=0.75) -> dict[str, Any] | None
```

**Explanation:** Check whether the given bounding box is similar to one that has been seen before.

**Parameters:**
- `pose`: `PoseAnnotation` — The pose to check
- `threshold`: `float` = `0.75` — The similarity threshold between 0.0 and 1.0 for considering the bounding box similar.

**Returns:** `dict[str, Any] | None` — The most similar tracked object or none if no similar object was found.

**Implementation Details:**
- Key calls: `self.translation_comparator.compute_similarity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/tsdf_annotator.py:268 (TSDFAnnotator.compute)`

#### `TSDFAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L157-L314`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L157-L314) (158 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Filters `ObjectHypothesis` annotations that carry at least one `PoseAnnotation` (returning `Status.FAILURE` if none exist), scales color and camera intrinsics to depth resolution, and masks color/depth frames per hypothesis ROI. Matches each posed object to an existing tracked `ScalableTSDFVolume` via `find_tracked_object` or allocates a new RGB8 volume, integrates the masked `RGBDImage` using the object's camera-frame pose, attaches a `TSDFAnnotation`, and publishes 2D mask overlays and optional 3D meshes/clouds.

**Contract (Docstring):** Generate a TSDF volume for each object hypothesis or integrate into existing volumes.

**Returns:** `Status` — Whether the TSDF integration was successful or not.

**Implementation Details:**
- Key calls: `logger.debug`, `len`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_image`, `self.get_visualization_image`, `volume_integration_input.depth_image_region.get_corner_points`, `mask.max`, `np.clip`, `get_scaled_color_image_for_depth_image` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_annotation_source.py:281 (test_renamed_tsdf_annotator_names_its_class)`

#### `TSDFAnnotator.get_visualization_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L316-L355`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L316-L355) (40 LOC)

```python
def get_visualization_image(self, *, image: npt.NDArray[np.uint8], volume_integration_inputs: list[VolumeIntegrationInput], masks: list[npt.NDArray[np.uint8]]) -> npt.NDArray[np.uint8]
```

**Explanation:** Draws green bounding rectangles onto `image` for every `VolumeIntegrationInput`, accumulates binary object masks into a full-frame `combined_mask`, paints them onto the green channel of an overlay buffer, and returns a 50/50 alpha-blended visualization image via `cv2.addWeighted`.

**Contract (Docstring):** Get an image containing the bounding boxes and masks of objects.

**Parameters:**
- `image`: `npt.NDArray[np.uint8]` — The image to add the visualizations to.
- `volume_integration_inputs`: `list[VolumeIntegrationInput]` — Objects with poses and depth-image bounds.
- `masks`: `list[npt.NDArray[np.uint8]]` — The masks to visualize.

**Returns:** `npt.NDArray[np.uint8]` — The image with the visualizations.

**Implementation Details:**
- Key calls: `cv2.addWeighted`, `overlay.astype`, `enumerate`, `volume_integration_input.depth_image_region.get_corner_points`, `cv2.rectangle`, `np.maximum`, `np.zeros`, `np.zeros_like`, `logger.debug`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/tsdf_annotator.py:302 (TSDFAnnotator.compute)`
- Test references: `test/robokudo_test/test_tsdf_annotator.py:37 (test_visualization_places_object_mask_in_its_roi)`

#### `TSDFAnnotator.get_visualization_geometries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L357-L375`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L357-L375) (19 LOC)

```python
def get_visualization_geometries(self, *, volume: TSDFAnnotation) -> list[open3d.geometry.Geometry]
```

**Explanation:** Get visualization geometries for the TSDF volume depending on the visualization mode.

**Parameters:**
- `volume`: `TSDFAnnotation` — The TSDF volume annotation to visualize.

**Returns:** `list[open3d.geometry.Geometry]` — List of visualization geometries for the given volume annotation.

**Implementation Details:**
- Key calls: `volume.get_point_cloud`, `volume.get_coordinate_frame`, `volume.get_voxel_point_cloud`, `volume.get_mesh`, `logger.warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/tsdf_annotator.py:299 (TSDFAnnotator.compute)`

### Class `TSDFAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L75-L114`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L75-L114) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for the TSDF annotator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TSDFAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L80-L111`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L80-L111) | **Bases:** `BaseAnnotator.Descriptor.Parameters` | **Class references:** 1 prod, 0 test

Parameters for configuring the TSDF annotator.

#### `TSDFAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/tsdf_annotator.py:L85-L111`](../../../../../../robokudo/src/robokudo/annotators/tsdf_annotator.py#L85-L111) (27 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes Open3D `ScalableTSDFVolume` integration parameters for `TSDFAnnotator`: `voxel_length = 0.005` m, `signed_distance_truncation = 0.04` m, `depth_scale = 1000.0`, `depth_truncation = 3.0` m, and `geometry_visualization_mode = TSDFAnnotatorVisualizationModes.MESH`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.depth_scale`, `self.depth_truncation`, `self.geometry_visualization_mode`, `self.signed_distance_truncation`, `self.voxel_length`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
