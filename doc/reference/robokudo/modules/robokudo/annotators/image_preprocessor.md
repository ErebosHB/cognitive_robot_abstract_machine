[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.image_preprocessor`

- **Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py) (195 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 4 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ImagePreprocessorAnnotator`, the foundational RGB-D preprocessing node used across RoboKudo pipelines. It scales the color image and effective pinhole camera model by `CAS.color_to_depth_ratio`, constructs an Open3D `RGBDImage` and truncated 3D `PointCloud`, stores `CASViews.CLOUD` and `CAS.pointcloud_camera_model`, and outputs either color or depth imagery for visualization.

> **Module docstring:** Image preprocessing and point cloud generation.

This module provides an annotator for:

* Converting RGB-D camera data to point clouds
* Handling color and depth image synchronization
* Managing camera intrinsic parameters
* Providing visualization modes for debugging

> **Note:**
   Depth values are expected to be in millimeters.

## Contents

- **Classes:** [`ImagePreprocessorAnnotator`](#class-imagepreprocessorannotator) (3 methods), [`ImagePreprocessorAnnotator.ViewMode`](#class-imagepreprocessorannotatorviewmode) (0 methods), [`ImagePreprocessorAnnotator.Descriptor`](#class-imagepreprocessorannotatordescriptor) (0 methods), [`ImagePreprocessorAnnotator.Descriptor.Parameters`](#class-imagepreprocessorannotatordescriptorparameters) (1 methods)

## Classes

### Class `ImagePreprocessorAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L40-L195`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L40-L195) | **Bases:** `BaseAnnotator` | **Class references:** 50 prod, 13 test

RGB-D image preprocessor and point cloud generator.

This annotator:

* Converts RGB-D camera data to point clouds
* Handles color/depth image synchronization
* Manages camera intrinsic parameters
* Provides visualization modes for debugging

> **Warning:**
   Requires properly configured camera intrinsics and color-to-depth ratio.

#### `ImagePreprocessorAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L82-L109`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L82-L109) (28 LOC)

```python
def __init__(self, name: str='ImagePreprocessor', descriptor: ImagePreprocessorAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initializes `ImagePreprocessorAnnotator` by calling `BaseAnnotator.__init__`, setting `self.color` and `self.depth` buffers to `None`, and selecting `ViewMode.COLOR` as the initial `display_mode`.

**Contract (Docstring):** Initialize the image preprocessor.

**Parameters:**
- `name`: `str` = `'ImagePreprocessor'` — Name of this annotator instance
- `descriptor`: `ImagePreprocessorAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.color`, `self.depth`, `self.display_mode`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Test references: `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`

#### `ImagePreprocessorAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L111-L179`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L111-L179) (69 LOC)

```python
def update(self) -> Status
```

**Explanation:** Fetches `CASViews.DEPTH_IMAGE`, `CASViews.COLOR_IMAGE`, and `CAS.color_to_depth_ratio`, scales `effective_camera_model` to depth resolution and converts it to Open3D intrinsics (`Open3DCameraModelAdapter.to_intrinsic`), and resizes the color frame to match depth via `get_scaled_color_image_for_depth_image`. Normalizes depth byte order, constructs an Open3D `RGBDImage` and truncated `PointCloud`, writes `cas.pointcloud_camera_model` and `CASViews.CLOUD` (by reference via `set_ref`), updates 2D/3D visualizer outputs, and returns `Status.SUCCESS`.

**Contract (Docstring):** Process RGB-D images and generate point cloud.

The method:

* Loads color and depth images from CAS
* Synchronizes and scales images
* Converts to Open3D format
* Generates point cloud
* Updates visualization based on view mode

**Returns:** `Status` — SUCCESS after processing

**Implementation Details:**
- Mutates state: `self.camera_intrinsics`, `self.color`, `self.depth`, `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_cas().set_ref`, `self.get_cas`, `open3d.geometry.PointCloud.create_from_rgbd_image`, `open3d.geometry.RGBDImage.create_from_color_and_depth`, `open3d.geometry.Image`, `numpy.ascontiguousarray`, `self.depth.dtype.newbyteorder` (+7 more)
- Raises: `ColorToDepthRatioMissing` (If color-to-depth ratio is not set)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:119 (test_rectified_depth_preprocessor_preserves_metric_pointcloud)`

#### `ImagePreprocessorAnnotator.key_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L181-L195`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L181-L195) (15 LOC)

```python
def key_callback(self, *, key: int) -> None
```

**Explanation:** Handle keyboard input for view mode switching.

Available keys:

* '1': Switch to color view mode
* '2': Switch to depth view mode

**Parameters:**
- `key`: `int` — ASCII value of pressed key

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.display_mode`
- Key calls: `ord`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.key_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.key_callback`

### Class `ImagePreprocessorAnnotator.ViewMode`

**Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L55-L61`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L55-L61) | **Bases:** `StrEnum` | **Class references:** 0 prod, 0 test

Visualization mode enumeration.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ImagePreprocessorAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L63-L80`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L63-L80) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for image preprocessing.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ImagePreprocessorAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L68-L77`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L68-L77) | **Class references:** 1 prod, 0 test

Parameters for configuring preprocessing.

#### `ImagePreprocessorAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/image_preprocessor.py:L73-L77`](../../../../../../robokudo/src/robokudo/annotators/image_preprocessor.py#L73-L77) (5 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes preprocessing parameters for `ImagePreprocessorAnnotator`, setting `depth_trunc` to `9.0` meters so depth readings farther than 9 m are discarded during RGB-D point-cloud reconstruction.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.depth_trunc`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
